import { useMemo, useState } from 'react';
import ConfirmBox from '../components/ConfirmBox';
import PracticeSession from '../components/PracticeSession';
import type { Chapter, QuestionWithChapter, Route } from '../types';
import { allQuestions, shuffle } from '../utils/quiz';
import { KEYS, markAnswer, useStored } from '../utils/storage';

interface Props {
  chapters: Chapter[];
  onNavigate: (r: Route) => void;
}

export default function WrongPage({ chapters, onNavigate }: Props) {
  const [ids, setIds] = useStored<string[]>(KEYS.incorrect, []);
  const [session, setSession] = useState<{ key: number; questions: QuestionWithChapter[] } | null>(null);
  const [confirmClear, setConfirmClear] = useState(false);

  const byId = useMemo(() => new Map(allQuestions(chapters).map((q) => [q.id, q])), [chapters]);
  // Bỏ qua id không còn trong ngân hàng câu hỏi (câu đã bị xóa/sửa id).
  const wrong = ids.map((id) => byId.get(id)).filter((q): q is QuestionWithChapter => !!q);

  function start() {
    setSession({ key: Date.now(), questions: shuffle(wrong) });
  }

  if (session) {
    return (
      <div>
        <h1>Ôn câu sai</h1>
        <PracticeSession
          key={session.key}
          questions={session.questions}
          onAnswer={(q, ok) => markAnswer(q.id, ok, true)}
          onRestart={start}
          onExit={() => setSession(null)}
          exitLabel="Về danh sách câu sai"
          showChapter
        />
      </div>
    );
  }

  const countByChapter = new Map<string, number>();
  for (const q of wrong) countByChapter.set(q.chapterTitle, (countByChapter.get(q.chapterTitle) ?? 0) + 1);

  return (
    <div>
      <h1>Ôn câu sai</h1>
      {wrong.length === 0 ? (
        <div className="card">
          <p>Chưa có câu sai nào. Làm trắc nghiệm chương hoặc thi thử, câu trả lời sai sẽ được lưu ở đây.</p>
          <button className="btn" onClick={() => onNavigate({ page: 'home' })}>
            Về trang chủ
          </button>
        </div>
      ) : (
        <div className="card">
          <p>
            Đang có <strong>{wrong.length}</strong> câu sai. Trả lời đúng câu nào thì câu đó được bỏ khỏi danh sách.
          </p>
          <ul>
            {[...countByChapter.entries()].map(([title, n]) => (
              <li key={title}>
                {title}: {n} câu
              </li>
            ))}
          </ul>
          <div className="row">
            <button className="btn primary" onClick={start}>
              Bắt đầu ôn ({wrong.length} câu)
            </button>
            <button className="btn danger-outline" onClick={() => setConfirmClear(true)}>
              Xóa danh sách
            </button>
          </div>
        </div>
      )}
      {confirmClear && (
        <ConfirmBox
          message="Xóa toàn bộ danh sách câu sai? Thao tác này không hoàn tác được."
          confirmLabel="Xóa"
          danger
          onCancel={() => setConfirmClear(false)}
          onConfirm={() => {
            setIds([]);
            setConfirmClear(false);
          }}
        />
      )}
    </div>
  );
}
