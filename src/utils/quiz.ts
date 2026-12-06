import type { Chapter, Option, Question, QuestionWithChapter } from '../types';

export const LETTERS = ['A', 'B', 'C', 'D'];

export function shuffle<T>(items: T[]): T[] {
  const a = [...items];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

/** Câu hỏi đã xáo phương án. Đúng/sai luôn so theo option.id; chữ A–D hiển thị gán lại theo vị trí. */
export interface PreparedQuestion {
  question: QuestionWithChapter;
  options: Option[];
}

export function prepare(questions: QuestionWithChapter[]): PreparedQuestion[] {
  return questions.map((q) => ({ question: q, options: shuffle(q.options) }));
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
