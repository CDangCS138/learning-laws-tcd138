import type { AppData, Chapter, DataError, Roadmap } from '../types';
import roadmapRaw from '../data/roadmap.md?raw';

// Thêm file chương mới vào src/data/chapters/ là đủ, không cần sửa code.
const chapterFiles = import.meta.glob('../data/chapters/*.md', {
  query: '?raw',
  import: 'default',
  eager: true,
}) as Record<string, string>;

const OPTION_IDS = ['A', 'B', 'C', 'D'];
const LEVELS = ['nho', 'hieu', 'van-dung'];

function fileName(path: string): string {
  return 'src/data/' + path.replace(/^.*\/data\//, '');
}

function isObj(v: unknown): v is Record<string, unknown> {
  return typeof v === 'object' && v !== null && !Array.isArray(v);
}

function needString(obj: Record<string, unknown>, key: string, where: string, errs: string[]) {
  if (typeof obj[key] !== 'string' || (obj[key] as string).trim() === '') {
    errs.push(`${where}: thiếu hoặc sai kiểu trường "${key}" (cần chuỗi không rỗng)`);
  }
}

function needArray(obj: Record<string, unknown>, key: string, where: string, errs: string[]): unknown[] {
  if (!Array.isArray(obj[key])) {
    errs.push(`${where}: thiếu trường "${key}" hoặc không phải mảng`);
    return [];
  }
  return obj[key] as unknown[];
}

export function validateChapter(data: unknown): string[] {
  const errs: string[] = [];
  if (!isObj(data)) return ['Nội dung không phải một đối tượng JSON { ... }'];

  for (const k of ['id', 'round', 'day', 'title', 'summary']) needString(data, k, 'Chương', errs);
  if (typeof data.order !== 'number') errs.push('Chương: trường "order" phải là số');
  if (data.status !== 'da-soan' && data.status !== 'dang-soan' && data.status !== 'chua-soan') {
    errs.push('Chương: "status" phải là "da-soan", "dang-soan" hoặc "chua-soan"');
  }

  const partNumbers: number[] = [];
  if (data.parts !== undefined) {
    needArray(data, 'parts', 'Chương', errs).forEach((p, i) => {
      if (!isObj(p) || typeof p.part !== 'number' || typeof p.title !== 'string') {
        errs.push(`parts[${i}]: cần "part" (số) và "title" (chuỗi)`);
      } else partNumbers.push(p.part);
    });
  }

  needArray(data, 'studyLinks', 'Chương', errs).forEach((l, i) => {
    const where = `studyLinks[${i}]`;
    if (!isObj(l)) return errs.push(`${where}: không phải đối tượng`);
    needString(l, 'title', where, errs);
    needString(l, 'url', where, errs);
    if (typeof l.note !== 'string') errs.push(`${where}: thiếu trường "note"`);
    if (typeof l.url === 'string' && !/^https?:\/\//.test(l.url)) {
      errs.push(`${where}: "url" phải bắt đầu bằng http:// hoặc https://`);
    }
  });

  needArray(data, 'keyPoints', 'Chương', errs).forEach((k, i) => {
    if (typeof k !== 'string') errs.push(`keyPoints[${i}]: phải là chuỗi`);
  });

  const compareIds = new Set<string>();
  if (data.comparisons !== undefined) {
    needArray(data, 'comparisons', 'Chương', errs).forEach((c, i) => {
      const where = `comparisons[${i}] (${isObj(c) && typeof c.id === 'string' ? c.id : 'không có id'})`;
      if (!isObj(c)) return errs.push(`${where}: không phải đối tượng`);
      needString(c, 'id', where, errs);
      needString(c, 'title', where, errs);
      if (typeof c.id === 'string') {
        if (compareIds.has(c.id)) errs.push(`${where}: id bị trùng`);
        compareIds.add(c.id);
      }
      const cols = needArray(c, 'columns', where, errs);
      if (cols.length < 2 || cols.some((x) => typeof x !== 'string')) errs.push(`${where}: "columns" cần ít nhất 2 chuỗi`);
      needArray(c, 'rows', where, errs).forEach((r, j) => {
        if (!Array.isArray(r) || r.length !== cols.length || r.some((x) => typeof x !== 'string')) {
          errs.push(`${where}: rows[${j}] phải có đúng ${cols.length} ô chuỗi`);
        }
      });
    });
  }

  needArray(data, 'questions', 'Chương', errs).forEach((q, i) => {
    if (!isObj(q)) return errs.push(`questions[${i}]: không phải đối tượng`);
    const where = `questions[${i}] (${typeof q.id === 'string' ? q.id : 'không có id'})`;
    for (const k of ['id', 'question', 'explanation', 'source']) needString(q, k, where, errs);
    if (q.part !== undefined && !partNumbers.includes(q.part as number)) {
      errs.push(`${where}: "part" = ${String(q.part)} không có trong danh sách "parts"`);
    }
    if (q.article !== undefined && typeof q.article !== 'string') errs.push(`${where}: "article" phải là chuỗi`);
    if (q.compare !== undefined) {
      if (!Array.isArray(q.compare) || q.compare.some((id) => typeof id !== 'string' || !compareIds.has(id))) {
        errs.push(`${where}: "compare" phải là mảng id có trong "comparisons"`);
      }
    }
    if (!LEVELS.includes(q.level as string)) {
      errs.push(`${where}: "level" phải là nho / hieu / van-dung`);
    }
    const opts = needArray(q, 'options', where, errs);
    if (opts.length !== 4) errs.push(`${where}: cần đúng 4 phương án, đang có ${opts.length}`);
    const ids = opts.map((o) => (isObj(o) ? o.id : undefined));
    opts.forEach((o, j) => {
      if (!isObj(o) || !OPTION_IDS.includes(o.id as string) || typeof o.text !== 'string' || !o.text.trim()) {
        errs.push(`${where}: options[${j}] cần có "id" (A–D) và "text"`);
      }
    });
    if (new Set(ids).size !== ids.length) errs.push(`${where}: id phương án bị trùng`);
    if (q.extraDistractors !== undefined) {
      const extra = q.extraDistractors;
      if (!Array.isArray(extra) || extra.some((t) => typeof t !== 'string' || !t.trim())) {
        errs.push(`${where}: "extraDistractors" phải là mảng chuỗi không rỗng`);
      } else {
        const texts = [...opts.map((o) => (isObj(o) ? String(o.text) : '')), ...extra].map((t) => t.trim().toLowerCase());
        if (new Set(texts).size !== texts.length) errs.push(`${where}: "extraDistractors" trùng với phương án khác`);
      }
    }
    if (!ids.includes(q.correctAnswer)) {
      errs.push(`${where}: correctAnswer "${String(q.correctAnswer)}" không có trong options`);
    }
  });

  needArray(data, 'essays', 'Chương', errs).forEach((e, i) => {
    if (!isObj(e)) return errs.push(`essays[${i}]: không phải đối tượng`);
    const where = `essays[${i}] (${typeof e.id === 'string' ? e.id : 'không có id'})`;
    for (const k of ['id', 'title', 'prompt', 'outline']) needString(e, k, where, errs);
    if (e.type !== 'viet' && e.type !== 'phong-van') errs.push(`${where}: "type" phải là viet hoặc phong-van`);
  });

  return errs;
}

export function validateRoadmap(data: unknown): string[] {
  const errs: string[] = [];
  if (!isObj(data)) return ['Nội dung không phải một đối tượng JSON { ... }'];
  needArray(data, 'deadlines', 'Lộ trình', errs).forEach((d, i) => {
    if (!isObj(d) || typeof d.label !== 'string' || typeof d.date !== 'string' || isNaN(Date.parse(d.date))) {
      errs.push(`deadlines[${i}]: cần "label" và "date" dạng YYYY-MM-DD`);
    }
  });
  needArray(data, 'days', 'Lộ trình', errs).forEach((d, i) => {
    if (!isObj(d)) return errs.push(`days[${i}]: không phải đối tượng`);
    needString(d, 'id', `days[${i}]`, errs);
    needString(d, 'name', `days[${i}]`, errs);
    needArray(d, 'tasks', `days[${i}]`, errs).forEach((t, j) => {
      if (!isObj(t) || typeof t.id !== 'string' || typeof t.text !== 'string') {
        errs.push(`days[${i}].tasks[${j}]: cần "id" và "text"`);
      }
    });
  });
  return errs;
}

function parseJson(raw: string, file: string, errors: DataError[]): unknown {
  try {
    return JSON.parse(raw);
  } catch (e) {
    errors.push({ file, message: `JSON không hợp lệ: ${(e as Error).message}` });
    return undefined;
  }
}

export function loadAppData(): AppData {
  const errors: DataError[] = [];
  const chapters: Chapter[] = [];

  for (const [path, raw] of Object.entries(chapterFiles)) {
    const file = fileName(path);
    const data = parseJson(raw, file, errors);
    if (data === undefined) continue;
    const errs = validateChapter(data);
    if (errs.length) errs.forEach((message) => errors.push({ file, message }));
    else chapters.push(data as Chapter);
  }

  // Id phải duy nhất trên toàn bộ dữ liệu (danh sách câu sai lưu theo id).
  const seen = new Map<string, string>();
  for (const c of chapters) {
    for (const item of [c, ...c.questions, ...c.essays]) {
      const prev = seen.get(item.id);
      if (prev) errors.push({ file: `chương ${c.id}`, message: `id "${item.id}" bị trùng (đã có ở ${prev})` });
      else seen.set(item.id, c.id);
    }
  }

  let roadmap: Roadmap = { deadlines: [], days: [] };
  const roadmapData = parseJson(roadmapRaw, 'src/data/roadmap.md', errors);
  if (roadmapData !== undefined) {
    const errs = validateRoadmap(roadmapData);
    if (errs.length) errs.forEach((message) => errors.push({ file: 'src/data/roadmap.md', message }));
    else roadmap = roadmapData as Roadmap;
  }

  chapters.sort((a, b) => a.order - b.order);
  return { chapters, roadmap, errors };
}
