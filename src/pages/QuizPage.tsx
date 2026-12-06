import { useState } from 'react';
import PracticeSession from '../components/PracticeSession';
import type { Chapter, Route } from '../types';
import { chapterLabel, percent, questionsOf, shuffle, statKey, withChapter } from '../utils/quiz';
import { KEYS, markAnswer, readStored, recordChapterScore } from '../utils/storage';

interface Props {
  chapter: Chapter;
  /** chỉ học một phần của chương (chương chia phần) */
  part?: number;
  onNavigate: (r: Route) => void;
}

function questionOrder(c: Chapter, part?: number) {
  const qs = withChapter(c, questionsOf(c, part));
  return readStored<boolean>(KEYS.shuffleQuestions, false) ? shuffle(qs) : qs;
}

export default function QuizPage({ chapter, part, onNavigate }: Props) {
  const [session, setSession] = useState(() => ({ key: 0, questions: questionOrder(chapter, part) }));
  const label = chapterLabel(chapter.order);
  const partTitle = part === undefined ? '' : (chapter.parts?.find((p) => p.part === part)?.title ?? `Phần ${part}`);

  return (
    <div>
      <button className="link back" onClick={() => onNavigate({ page: 'chapter', chapterId: chapter.id })}>
        ← Chương {label}
      </button>
      <h1>
        Trắc nghiệm — Chương {label}
        {partTitle && <div className="muted small">{partTitle}</div>}
      </h1>
      <PracticeSession
        key={session.key}
        questions={session.questions}
        persistKey={`quiz:${statKey(chapter.id, part)}`}
        onAnswer={(q, ok) => markAnswer(q.id, ok, false)}
        onFinish={(correct, total) => recordChapterScore(statKey(chapter.id, part), percent(correct, total))}
        onRestart={() => setSession((s) => ({ key: s.key + 1, questions: questionOrder(chapter, part) }))}
        onExit={() => onNavigate({ page: 'chapter', chapterId: chapter.id })}
        exitLabel="Về trang chương"
      />
    </div>
  );
}
