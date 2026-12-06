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
  } catch {
    /* bỏ qua */
  }
}

export function writeStored<T>(key: string, value: T): void {
  try {
    localStorage.setItem(PREFIX + key, JSON.stringify(value));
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
