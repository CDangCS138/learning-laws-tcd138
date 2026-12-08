import type { Chapter, Option, OptionId, Question, QuestionWithChapter } from '../types';

export const LETTERS = ['A', 'B', 'C', 'D'];

export function shuffle<T>(items: T[]): T[] {
  const a = [...items];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

/**
 * Câu hỏi đã xáo phương án. Đúng/sai luôn so theo option.id; chữ A–D hiển thị gán lại theo vị trí.
 * Câu có kho phương án sai (extraDistractors): mỗi lần lấy ngẫu nhiên 3 phương án sai từ phương án sai gốc + kho;
 * phương án lấy từ kho nhận id còn trống (khác correctAnswer) nên cách so đúng/sai không đổi.
 */
export interface PreparedQuestion {
  question: QuestionWithChapter;
  options: Option[];
  /** vị trí trong candidates(question) của từng phương án đang hiện (cùng thứ tự với options) */
  picks: number[];
}

/** Mọi phương án có thể hiện: 4 phương án gốc (theo thứ tự trong options) rồi tới kho phương án sai. */
function candidates(q: Question): string[] {
  return [...q.options.map((o) => o.text), ...(q.extraDistractors ?? [])];
}

function sample(q: QuestionWithChapter): PreparedQuestion {
  const all = candidates(q);
  const correctIdx = q.options.findIndex((o) => o.id === q.correctAnswer);
  const wrong = shuffle(all.map((_, i) => i).filter((i) => i !== correctIdx)).slice(0, 3);
  // phương án gốc giữ id của nó; phương án từ kho nhận các id sai còn trống
  const freeIds = q.options.map((o) => o.id).filter((id) => id !== q.correctAnswer && !wrong.some((i) => q.options[i]?.id === id));
  const shown = shuffle([correctIdx, ...wrong]).map((i) => ({
    pick: i,
    option: { id: i < q.options.length ? q.options[i].id : freeIds.shift()!, text: all[i] },
  }));
  return { question: q, options: shown.map((s) => s.option), picks: shown.map((s) => s.pick) };
}

/** Mã hóa cách hiện câu ("C2A5B0D7": id + vị trí trong candidates) để lưu và khôi phục y nguyên. */
export function layoutOf(item: PreparedQuestion): string {
  return item.options.map((o, i) => `${o.id}${item.picks[i]}`).join('');
}

/** Dựng lại câu từ layoutOf; dữ liệu đã đổi (không khớp) → null. */
export function fromLayout(q: QuestionWithChapter, layout: string): PreparedQuestion | null {
  const all = candidates(q);
  const parts = [...String(layout).matchAll(/([ABCD])(\d+)/g)];
  if (parts.length !== q.options.length) return null;
  const options: Option[] = [];
  const picks: number[] = [];
  for (const [, id, n] of parts) {
    const pick = Number(n);
    if (pick >= all.length || picks.includes(pick) || options.some((o) => o.id === id)) return null;
    options.push({ id: id as OptionId, text: all[pick] });
    picks.push(pick);
  }
  const correctIdx = q.options.findIndex((o) => o.id === q.correctAnswer);
  const at = picks.indexOf(correctIdx);
  if (at < 0 || options[at].id !== q.correctAnswer) return null;
  return { question: q, options, picks };
}

/** Xáo phương án cho từng câu; có layouts (đã lưu) thì dựng lại y như lần trước nếu còn khớp dữ liệu. */
export function prepare(questions: QuestionWithChapter[], layouts?: (string | undefined)[]): PreparedQuestion[] {
  return questions.map((q, i) => {
    const saved = layouts?.[i];
    return (saved && fromLayout(q, saved)) || sample(q);
  });
}

export function withChapter(chapter: Chapter, questions: Question[] = chapter.questions): QuestionWithChapter[] {
  const byId = new Map((chapter.comparisons ?? []).map((c) => [c.id, c]));
  return questions.map((q) => {
    const comparisons = (q.compare ?? []).flatMap((id) => byId.get(id) ?? []);
    return { ...q, chapterId: chapter.id, chapterTitle: chapter.title, ...(comparisons.length ? { comparisons } : {}) };
  });
}

/** Nhãn chương: 1 → "1", 1.5 → "1B", 2.5 → "2B"… */
export function chapterLabel(order: number): string {
  if (Number.isInteger(order)) return String(order);
  const base = Math.floor(order);
  const letter = String.fromCharCode(65 + Math.round((order - base) * 2)); // .5 → B
  return `${base}${letter}`;
}

/** Câu hỏi của một phần (part) hoặc cả chương nếu part không có. */
export function questionsOf(chapter: Chapter, part?: number): Question[] {
  return part === undefined ? chapter.questions : chapter.questions.filter((q) => q.part === part);
}

/** Khóa lưu điểm: theo chương hoặc theo từng phần. */
export function statKey(chapterId: string, part?: number): string {
  return part === undefined ? chapterId : `${chapterId}#p${part}`;
}

export function allQuestions(chapters: Chapter[]): QuestionWithChapter[] {
  return chapters.flatMap((c) => withChapter(c));
}

export function percent(correct: number, total: number): number {
  return total === 0 ? 0 : Math.round((correct / total) * 100);
}

/** Phím 1–4 hoặc A–D → vị trí 0–3; không phải phím chọn → -1. */
export function keyToIndex(key: string): number {
  const k = key.toUpperCase();
  if (k >= '1' && k <= '4') return Number(k) - 1;
  const i = LETTERS.indexOf(k);
  return i;
}

/** Bỏ qua phím tắt khi người dùng đang gõ trong ô nhập. */
export function isTyping(e: KeyboardEvent): boolean {
  const t = e.target as HTMLElement | null;
  return !!t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable);
}

export function formatTime(totalSeconds: number): string {
  const s = Math.max(0, Math.floor(totalSeconds));
  const h = Math.floor(s / 3600);
  const m = Math.floor((s % 3600) / 60);
  const sec = s % 60;
  const mm = String(m).padStart(2, '0');
  const ss = String(sec).padStart(2, '0');
  return h > 0 ? `${h}:${mm}:${ss}` : `${mm}:${ss}`;
}

export const LEVEL_LABEL: Record<string, string> = {
  nho: 'Nhớ',
  hieu: 'Hiểu',
  'van-dung': 'Vận dụng',
};
