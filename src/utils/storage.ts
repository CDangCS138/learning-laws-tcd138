import { useCallback, useEffect, useState } from 'react';

const PREFIX = 'onthi-qtcs:';

export const KEYS = {
  incorrect: 'incorrect', // string[] — id câu đang trả lời sai
  stats: 'stats', // Record<chapterId, ChapterStat>
  roadmap: 'roadmap', // Record<taskId, boolean>
  read: 'read', // Record<chapterId, boolean> — "đã đọc tài liệu"
  essays: 'essays', // Record<essayId, string> — bản nháp tự luận
  shuffleQuestions: 'shuffleQuestions', // boolean
  route: 'route', // Route — trang đang mở (để mở lại đúng chỗ khi tải lại trang)
  progress: 'progress', // Record<khóa phiên, PracticeSnapshot> — phiên trắc nghiệm đang làm dở
  exam: 'exam', // ExamSnapshot — bài thi thử đang làm dở
} as const;

export interface ChapterStat {
  best: number; // % cao nhất
  last: number; // % lần gần nhất
  attempts: number;
}

/* ───────── Đồng bộ với src/data/progress.json (chỉ khi chạy dev server có plugin progress-file) ─────────
 * localStorage vẫn là nơi đọc/ghi chính; mỗi lần ghi, bản sao được đẩy sang file (trễ 0,5 giây).
 * Khi mở app: nếu file có dữ liệu thì file là bản đúng (ghi đè localStorage); nếu file trống mà
 * localStorage có dữ liệu thì chép localStorage vào file. Bản localStorage cũ trước khi bị ghi đè
 * được giữ ở khóa `onthi-qtcs-backup`.
 * Bản build (dist-web, file://) không có plugin nên chỉ dùng localStorage. */
const SYNC_URL = '/__progress';
const SYNC_SKIP = new Set<string>(['route']); // trang đang mở: riêng từng máy, không đưa vào file
let syncOn = false;
let syncTimer: ReturnType<typeof setTimeout> | undefined;

function localKeys(): string[] {
  const out: string[] = [];
  for (let i = 0; i < localStorage.length; i++) {
    const k = localStorage.key(i);
    if (k && k.startsWith(PREFIX) && !SYNC_SKIP.has(k.slice(PREFIX.length))) out.push(k.slice(PREFIX.length));
  }
  return out;
}

function collect(): Record<string, unknown> {
  const out: Record<string, unknown> = {};
  for (const k of localKeys()) {
    try {
      out[k] = JSON.parse(localStorage.getItem(PREFIX + k) ?? 'null');
    } catch {
      /* bỏ qua khóa hỏng */
    }
  }
  return out;
}

function pushNow(keepalive = false): void {
  fetch(SYNC_URL, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(collect()),
    keepalive,
  }).catch(() => {});
}

function schedulePush(): void {
  if (!syncOn) return;
  clearTimeout(syncTimer);
  syncTimer = setTimeout(() => pushNow(), 500);
}

/** Gọi một lần trước khi hiển thị app. Không có plugin (bản build) thì không làm gì. */
export async function initStorageSync(): Promise<void> {
  if (!import.meta.env.DEV) return;
  try {
    const ctrl = new AbortController();
    const t = setTimeout(() => ctrl.abort(), 2000);
    const res = await fetch(SYNC_URL, { signal: ctrl.signal });
    clearTimeout(t);
    if (!res.ok || !(res.headers.get('content-type') ?? '').includes('json')) return;
    const file = (await res.json()) as Record<string, unknown>;
    if (typeof file !== 'object' || file === null || Array.isArray(file)) return;
    syncOn = true;
    if (Object.keys(file).length > 0) {
      const before = collect();
      if (JSON.stringify(before) !== JSON.stringify(file) && Object.keys(before).length > 0) {
        try {
          localStorage.setItem('onthi-qtcs-backup', JSON.stringify({ at: new Date().toISOString(), data: before }));
        } catch {
          /* bỏ qua */
        }
      }
      for (const k of localKeys()) if (!(k in file)) localStorage.removeItem(PREFIX + k);
      for (const [k, v] of Object.entries(file)) localStorage.setItem(PREFIX + k, JSON.stringify(v));
    } else if (Object.keys(collect()).length > 0) {
      pushNow();
    }
    window.addEventListener('pagehide', () => pushNow(true));
  } catch {
    /* không có dev server / hết giờ chờ: dùng localStorage như cũ */
  }
}

export function readStored<T>(key: string, fallback: T): T {
  try {
    const raw = localStorage.getItem(PREFIX + key);
    return raw === null ? fallback : (JSON.parse(raw) as T);
  } catch {
    return fallback;
  }
}

export function removeStored(key: string): void {
  try {
    localStorage.removeItem(PREFIX + key);
    if (!SYNC_SKIP.has(key)) schedulePush();
  } catch {
    /* bỏ qua */
  }
}

/** Phiên trắc nghiệm đang làm dở: thứ tự câu, đáp án đã chọn, câu đang xem. */
export interface PracticeSnapshot {
  ids: string[];
  answers: (string | null)[];
  index: number;
}

export function loadProgress(key: string): PracticeSnapshot | null {
  const s = readStored<Record<string, PracticeSnapshot>>(KEYS.progress, {})[key];
  return s && Array.isArray(s.ids) && Array.isArray(s.answers) && s.ids.length === s.answers.length ? s : null;
}

export function saveProgress(key: string, snap: PracticeSnapshot | null): void {
  const all = readStored<Record<string, PracticeSnapshot>>(KEYS.progress, {});
  if (snap) all[key] = snap;
  else delete all[key];
  try {
    localStorage.setItem(PREFIX + KEYS.progress, JSON.stringify(all));
    schedulePush();
  } catch {
    /* bỏ qua */
  }
}

export function writeStored<T>(key: string, value: T): void {
  try {
    localStorage.setItem(PREFIX + key, JSON.stringify(value));
    if (!SYNC_SKIP.has(key)) schedulePush();
    window.dispatchEvent(new CustomEvent('onthi-storage', { detail: key }));
  } catch {
    /* bộ nhớ đầy hoặc bị chặn: bỏ qua */
  }
}

/** useState đồng bộ với localStorage; mọi component dùng cùng key sẽ tự cập nhật. */
export function useStored<T>(key: string, fallback: T): [T, (update: T | ((prev: T) => T)) => void] {
  const [value, setValue] = useState<T>(() => readStored(key, fallback));

  useEffect(() => {
    const onChange = (e: Event) => {
      if ((e as CustomEvent).detail === key) setValue(readStored(key, fallback));
    };
    window.addEventListener('onthi-storage', onChange);
    return () => window.removeEventListener('onthi-storage', onChange);
  }, [key]);

  const update = useCallback(
    (next: T | ((prev: T) => T)) => {
      const prev = readStored(key, fallback);
      const resolved = typeof next === 'function' ? (next as (p: T) => T)(prev) : next;
      writeStored(key, resolved);
      setValue(resolved);
    },
    [key],
  );

  return [value, update];
}

/** Thêm / bớt câu trong danh sách câu sai. */
export function markAnswer(questionId: string, correct: boolean, removeWhenCorrect: boolean): void {
  const list = readStored<string[]>(KEYS.incorrect, []);
  if (!correct && !list.includes(questionId)) writeStored(KEYS.incorrect, [...list, questionId]);
  if (correct && removeWhenCorrect && list.includes(questionId)) {
    writeStored(
      KEYS.incorrect,
      list.filter((id) => id !== questionId),
    );
  }
}

export function recordChapterScore(chapterId: string, percent: number): void {
  const stats = readStored<Record<string, ChapterStat>>(KEYS.stats, {});
  const prev = stats[chapterId];
  stats[chapterId] = {
    best: Math.max(prev?.best ?? 0, percent),
    last: percent,
    attempts: (prev?.attempts ?? 0) + 1,
  };
  writeStored(KEYS.stats, stats);
}
