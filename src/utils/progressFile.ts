/* ───────── Lưu tiến trình vào một file .json trên máy ─────────
 * Người học chọn file một lần (Chrome/Edge: File System Access API). Từ đó mỗi lần dữ liệu đổi,
 * app tự ghi đè file (trễ 0,6 giây). Handle của file được giữ trong IndexedDB để lần sau mở app
 * vẫn nhớ; trình duyệt có thể hỏi lại quyền ghi sau khi khởi động lại → hiện nút "Cho phép".
 *
 * Khi mở app / nối lại file: so tiến trình trong trình duyệt và trong file với dấu của lần đồng bộ
 * gần nhất (khóa `onthi-qtcs-filesync`) để biết bên nào mới hơn; cả hai cùng đổi → hỏi người học.
 * Trình duyệt không hỗ trợ (Safari, Firefox) → chỉ có Xuất / Nhập file thủ công.
 * File có cùng định dạng với src/data/progress.json: { khóa: giá trị }. */
import { useSyncExternalStore } from 'react';
import { applyData, collectData, onDataChange } from './storage';

type PermState = 'granted' | 'denied' | 'prompt';
interface Handle extends FileSystemFileHandle {
  queryPermission(o: { mode: 'readwrite' }): Promise<PermState>;
  requestPermission(o: { mode: 'readwrite' }): Promise<PermState>;
}
const fsWin = window as unknown as {
  showSaveFilePicker?: (o?: object) => Promise<Handle>;
  showOpenFilePicker?: (o?: object) => Promise<Handle[]>;
};

export type FileStatus =
  | { kind: 'unsupported' }
  | { kind: 'none' }
  | { kind: 'needs-permission'; name: string }
  | { kind: 'linked'; name: string; savedAt?: number }
  | { kind: 'conflict'; name: string }
  | { kind: 'error'; name?: string; message: string };

const SYNC_KEY = 'onthi-qtcs-filesync';
const PICKER_TYPES = [{ description: 'Tiến trình ôn thi (JSON)', accept: { 'application/json': ['.json'] } }];
const DEFAULT_NAME = 'onthi-tien-trinh.json';

let status: FileStatus = { kind: 'none' };
let handle: Handle | null = null;
let pendingFile: Record<string, unknown> | null = null; // dữ liệu trong file khi đang hỏi "dùng bản nào"
const subs = new Set<() => void>();

function setStatus(s: FileStatus) {
  status = s;
  subs.forEach((cb) => cb());
}

export function useFileStatus(): FileStatus {
  return useSyncExternalStore(
    (cb) => {
      subs.add(cb);
      return () => subs.delete(cb);
    },
    () => status,
  );
}

export const fileSyncSupported = typeof fsWin.showSaveFilePicker === 'function';

/* ── tiện ích ── */

function sorted(obj: Record<string, unknown>): Record<string, unknown> {
  return Object.fromEntries(Object.keys(obj).sort().map((k) => [k, obj[k]]));
}
function toText(obj: Record<string, unknown>): string {
  return JSON.stringify(sorted(obj), null, 2) + '\n';
}
function sig(obj: Record<string, unknown>): string {
  // cyrb53 trên chuỗi chuẩn hóa: đủ để biết hai bản có giống nhau không
  const str = JSON.stringify(sorted(obj));
  let h1 = 0xdeadbeef ^ str.length;
  let h2 = 0x41c6ce57 ^ str.length;
  for (let i = 0; i < str.length; i++) {
    const c = str.charCodeAt(i);
    h1 = Math.imul(h1 ^ c, 2654435761);
    h2 = Math.imul(h2 ^ c, 1597334677);
  }
  h1 = Math.imul(h1 ^ (h1 >>> 16), 2246822507) ^ Math.imul(h2 ^ (h2 >>> 13), 3266489909);
  h2 = Math.imul(h2 ^ (h2 >>> 16), 2246822507) ^ Math.imul(h1 ^ (h1 >>> 13), 3266489909);
  return (h2 >>> 0).toString(16) + (h1 >>> 0).toString(16);
}
function setLastSig(obj: Record<string, unknown>) {
  try {
    localStorage.setItem(SYNC_KEY, sig(obj));
  } catch {
    /* bỏ qua */
  }
}
function isEmpty(obj: Record<string, unknown>) {
  return Object.keys(obj).length === 0;
}
function parse(text: string): Record<string, unknown> {
  if (text.trim() === '') return {};
  const obj = JSON.parse(text);
  if (typeof obj !== 'object' || obj === null || Array.isArray(obj)) throw new Error('not-object');
  return obj as Record<string, unknown>;
}

/* ── IndexedDB: nhớ file đã chọn ── */

function idb<T>(mode: IDBTransactionMode, run: (store: IDBObjectStore) => IDBRequest): Promise<T> {
  return new Promise((resolve, reject) => {
    const open = indexedDB.open('onthi-qtcs', 1);
    open.onupgradeneeded = () => open.result.createObjectStore('kv');
    open.onerror = () => reject(open.error);
    open.onsuccess = () => {
      const db = open.result;
      const req = run(db.transaction('kv', mode).objectStore('kv'));
      req.onsuccess = () => {
        resolve(req.result as T);
        db.close();
      };
      req.onerror = () => {
        reject(req.error);
        db.close();
      };
    };
  });
}
const saveHandle = (h: Handle | null) =>
  idb<void>('readwrite', (s) => (h ? s.put(h, 'progressFile') : s.delete('progressFile'))).catch(() => {});

/* ── ghi file ── */

let writeTimer: ReturnType<typeof setTimeout> | undefined;
let writing: Promise<void> = Promise.resolve();

function writeNow(): Promise<void> {
  clearTimeout(writeTimer);
  writeTimer = undefined;
  writing = writing.then(async () => {
    const h = handle;
    if (!h || status.kind !== 'linked') return;
    const data = collectData();
    try {
      const w = await h.createWritable();
      await w.write(toText(data));
      await w.close();
      setLastSig(data);
      setStatus({ kind: 'linked', name: h.name, savedAt: Date.now() });
    } catch (e) {
      const name = (e as DOMException).name;
      if (name === 'NotAllowedError') setStatus({ kind: 'needs-permission', name: h.name });
      else if (name === 'NotFoundError')
        setStatus({ kind: 'error', name: h.name, message: 'Không tìm thấy file (đã bị xoá hoặc di chuyển?)' });
      else setStatus({ kind: 'error', name: h.name, message: 'Không ghi được file: ' + (e as Error).message });
    }
  });
  return writing;
}

onDataChange(() => {
  if (status.kind !== 'linked') return;
  clearTimeout(writeTimer);
  writeTimer = setTimeout(writeNow, 600);
});
// rời trang / chuyển tab: ghi ngay phần còn chờ
document.addEventListener('visibilitychange', () => {
  if (document.visibilityState === 'hidden' && writeTimer !== undefined && status.kind === 'linked') writeNow();
});

/* ── nối file ── */

/** Đọc file và so với trình duyệt. Trả về true nếu đã nạp dữ liệu từ file vào trình duyệt. */
async function connect(h: Handle): Promise<boolean> {
  handle = h;
  let file: Record<string, unknown>;
  try {
    file = parse(await (await h.getFile()).text());
  } catch (e) {
    const notFound = (e as DOMException).name === 'NotFoundError';
    setStatus({
      kind: 'error',
      name: h.name,
      message: notFound ? 'Không tìm thấy file (đã bị xoá hoặc di chuyển?)' : 'File này không phải file tiến trình (JSON) hợp lệ',
    });
    return false;
  }
  const local = collectData();
  const last = localStorage.getItem(SYNC_KEY);
  setStatus({ kind: 'linked', name: h.name });

  if (isEmpty(file) || sig(file) === last) {
    // file trống hoặc file chưa đổi từ lần đồng bộ trước → bản trình duyệt là mới nhất
    if (sig(file) !== sig(local)) await writeNow();
    else setLastSig(local);
    return false;
  }
  if (sig(file) === sig(local)) {
    setLastSig(local);
    return false;
  }
  if (isEmpty(local) || sig(local) === last) {
    // trình duyệt chưa đổi gì từ lần trước → lấy bản trong file
    applyData(file);
    setLastSig(file);
    return true;
  }
  pendingFile = file;
  setStatus({ kind: 'conflict', name: h.name });
  return false;
}

/** Gọi một lần trước khi hiển thị app: nối lại file đã chọn lần trước (nếu còn quyền).
 * Chờ tối đa 1,5 giây (IndexedDB có lúc chậm/treo) rồi để app hiển thị; nếu sau đó mới nạp được
 * dữ liệu từ file thì tải lại trang. */
export async function initFileSync(): Promise<void> {
  if (!fileSyncSupported) return setStatus({ kind: 'unsupported' });
  let rendered = false;
  const work = (async () => {
    const h = await idb<Handle | undefined>('readonly', (s) => s.get('progressFile'));
    if (!h) return;
    if ((await h.queryPermission({ mode: 'readwrite' })) === 'granted') {
      if ((await connect(h)) && rendered) location.reload();
    } else {
      handle = h;
      setStatus({ kind: 'needs-permission', name: h.name });
    }
  })().catch(() => {
    /* không có IndexedDB / handle hỏng: coi như chưa chọn file */
  });
  await Promise.race([work, new Promise((r) => setTimeout(r, 1500))]);
  rendered = true;
}

/** Sau khi app đã hiển thị mà dữ liệu bị thay bằng bản trong file → tải lại để mọi trang đọc bản mới. */
async function connectAndRefresh(h: Handle) {
  if (await connect(h)) location.reload();
}

export async function grantPermission(): Promise<void> {
  if (!handle) return;
  if ((await handle.requestPermission({ mode: 'readwrite' })) === 'granted') await connectAndRefresh(handle);
}

/** Tạo file mới và ghi tiến trình hiện tại vào đó. */
export async function createFile(): Promise<void> {
  let h: Handle;
  try {
    h = await fsWin.showSaveFilePicker!({ suggestedName: DEFAULT_NAME, types: PICKER_TYPES });
  } catch {
    return; // bấm Hủy
  }
  handle = h;
  await saveHandle(h);
  setStatus({ kind: 'linked', name: h.name });
  await writeNow();
}

/** Mở file tiến trình đã có (vd. từ máy khác) và dùng làm nơi lưu. */
export async function openFile(): Promise<void> {
  let h: Handle;
  try {
    [h] = await fsWin.showOpenFilePicker!({ types: PICKER_TYPES, multiple: false });
  } catch {
    return;
  }
  if ((await h.requestPermission({ mode: 'readwrite' })) !== 'granted') return;
  await saveHandle(h);
  await connectAndRefresh(h);
}

export async function resolveConflict(useFile: boolean): Promise<void> {
  if (!handle || !pendingFile) return;
  const file = pendingFile;
  pendingFile = null;
  setStatus({ kind: 'linked', name: handle.name });
  if (useFile) {
    applyData(file);
    setLastSig(file);
    location.reload();
  } else await writeNow();
}

export async function unlinkFile(): Promise<void> {
  clearTimeout(writeTimer);
  handle = null;
  pendingFile = null;
  await saveHandle(null);
  setStatus({ kind: fileSyncSupported ? 'none' : 'unsupported' });
}

/* ── Xuất / nhập thủ công (mọi trình duyệt) ── */

export function exportFile(): void {
  const url = URL.createObjectURL(new Blob([toText(collectData())], { type: 'application/json' }));
  const a = document.createElement('a');
  a.href = url;
  a.download = DEFAULT_NAME;
  a.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

/** Nạp tiến trình từ file người học chọn; ném lỗi nếu file không hợp lệ. */
export async function importFile(f: File): Promise<void> {
  const data = parse(await f.text());
  applyData(data);
  location.reload();
}
