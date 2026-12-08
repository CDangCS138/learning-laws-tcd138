export type OptionId = 'A' | 'B' | 'C' | 'D';
export type Level = 'nho' | 'hieu' | 'van-dung';
export type ChapterStatus = 'da-soan' | 'dang-soan' | 'chua-soan';

export interface Option {
  id: OptionId;
  text: string;
}

/** Bảng so sánh các nội dung liên quan; lưu ở cấp chương, câu hỏi tham chiếu bằng id (Question.compare). */
export interface Comparison {
  id: string;
  title: string;
  /** dòng tiêu đề; cột đầu là tên tiêu chí */
  columns: string[];
  /** mỗi hàng có đúng bằng số cột; ô đầu là tên tiêu chí của hàng */
  rows: string[][];
  note?: string;
}

export interface Question {
  id: string;
  question: string;
  options: Option[];
  correctAnswer: OptionId;
  /**
   * Kho phương án sai bổ sung (không bắt buộc). Mỗi lần hiện câu, app lấy ngẫu nhiên 3 phương án sai
   * từ 3 phương án sai trong options + kho này, nên phải nhớ đúng đáp án chứ không nhớ mặt phương án.
   */
  extraDistractors?: string[];
  explanation: string;
  source: string;
  level: Level;
  /** số thứ tự phần (chỉ có ở chương chia phần, ví dụ chương 1B) */
  part?: number;
  /** điều luật được hỏi, ví dụ "Điều 8" */
  article?: string;
  /** id các bảng so sánh (Chapter.comparisons) liên quan đến câu này, hiện sau khi trả lời */
  compare?: string[];
}

export interface ChapterPart {
  part: number;
  title: string;
}

export interface StudyLink {
  title: string;
  url: string;
  note: string;
}

export interface Essay {
  id: string;
  type: 'viet' | 'phong-van';
  title: string;
  prompt: string;
  outline: string;
}

export interface Chapter {
  id: string;
  order: number;
  status: ChapterStatus;
  round: string;
  day: string;
  title: string;
  summary: string;
  studyLinks: StudyLink[];
  keyPoints: string[];
  /** chia chương thành các phần học riêng (không bắt buộc) */
  parts?: ChapterPart[];
  /** các bảng so sánh dùng chung cho nhiều câu hỏi */
  comparisons?: Comparison[];
  questions: Question[];
  essays: Essay[];
}

export interface Roadmap {
  deadlines: { label: string; date: string }[];
  days: { id: string; name: string; tasks: { id: string; text: string }[] }[];
}

/** Câu hỏi kèm thông tin chương (dùng cho ôn câu sai, thi thử). */
export interface QuestionWithChapter extends Question {
  chapterId: string;
  chapterTitle: string;
  /** bảng so sánh đã tra theo Question.compare */
  comparisons?: Comparison[];
}

export interface DataError {
  file: string;
  message: string;
}

export interface AppData {
  chapters: Chapter[];
  roadmap: Roadmap;
  errors: DataError[];
}

export type Route =
  | { page: 'home' }
  | { page: 'chapter'; chapterId: string }
  | { page: 'quiz'; chapterId: string; part?: number }
  | { page: 'wrong' }
  | { page: 'exam'; chapterId?: string; part?: number }
  | { page: 'essays'; essayId?: string }
  | { page: 'roadmap' };

declare global {
  interface Window {
    api?: { openExternal: (url: string) => Promise<boolean> };
  }
}
