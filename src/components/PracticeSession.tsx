import { useEffect, useRef, useState } from 'react';
import type { OptionId, QuestionWithChapter } from '../types';
import { isTyping, keyToIndex, layoutOf, percent, prepare } from '../utils/quiz';
import { loadProgress, saveProgress } from '../utils/storage';
import ConfirmBox from './ConfirmBox';
import QuestionView from './QuestionView';

interface Props {
  questions: QuestionWithChapter[];
  /** gọi ngay khi người học chọn đáp án */
  onAnswer: (q: QuestionWithChapter, correct: boolean) => void;
  /** gọi một lần khi kết thúc (câu chưa làm tính là sai) */
  onFinish?: (correct: number, total: number) => void;
  onRestart: () => void;
  onExit: () => void;
  exitLabel: string;
  showChapter?: boolean;
  /** có khóa này thì tiến trình được lưu và tự khôi phục khi mở lại (kể cả sau khi tải lại trang) */
  persistKey?: string;
}

/** Khôi phục phiên đang làm dở nếu đúng bộ câu hỏi; không thì bắt đầu mới. */
function restore(questions: QuestionWithChapter[], persistKey?: string) {
  const snap = persistKey ? loadProgress(persistKey) : null;
  if (snap && snap.ids.length === questions.length) {
    const byId = new Map(questions.map((q) => [q.id, q]));
    if (snap.ids.every((id) => byId.has(id)) && new Set(snap.ids).size === snap.ids.length) {
      return {
        ordered: snap.ids.map((id) => byId.get(id)!),
        answers: snap.answers as (OptionId | null)[],
        index: Math.min(snap.index, snap.ids.length - 1),
        layouts: Array.isArray(snap.layouts) && snap.layouts.length === snap.ids.length ? snap.layouts : undefined,
      };
    }
  }
  return { ordered: questions, answers: null, index: 0, layouts: undefined };
}

/**
 * Học trắc nghiệm từng câu, phản hồi ngay. Dùng cho trắc nghiệm chương và ôn câu sai.
 * Có bảng câu hỏi bên phải để nhảy tới câu bất kỳ; mỗi câu giữ nguyên trạng thái đã làm.
 */
export default function PracticeSession(props: Props) {
  const { questions, onAnswer, onFinish, onRestart, onExit, exitLabel, showChapter, persistKey } = props;
  const [saved] = useState(() => restore(questions, persistKey));
  const [items] = useState(() => prepare(saved.ordered, saved.layouts));
  const [index, setIndex] = useState(saved.index);
  const [answers, setAnswers] = useState<(OptionId | null)[]>(() => saved.answers ?? items.map(() => null));
  const [askRestart, setAskRestart] = useState(false);
  const [done, setDone] = useState(false);
  const [askFinish, setAskFinish] = useState(false);
  const finished = useRef(false);

  const total = items.length;
  const item = items[index];
  const selected = answers[index] ?? null;
  const answered = selected !== null;
  const isRight = (i: number) => answers[i] !== null && answers[i] === items[i].question.correctAnswer;
  const correctCount = items.reduce((n, _, i) => n + (isRight(i) ? 1 : 0), 0);
  const answeredCount = answers.filter((a) => a !== null).length;
  const unanswered = total - answeredCount;

  // lưu tiến trình mỗi khi đổi đáp án / câu đang xem; đã kết thúc thì xóa
  useEffect(() => {
    if (!persistKey || finished.current) return;
    saveProgress(persistKey, { ids: items.map((it) => it.question.id), answers, index, layouts: items.map(layoutOf) });
  }, [answers, index]);

  function restart() {
    if (persistKey) saveProgress(persistKey, null);
    finished.current = true;
    onRestart();
  }

  function choose(id: OptionId) {
    if (answered || done) return;
    const ok = id === item.question.correctAnswer;
    setAnswers((prev) => prev.map((a, i) => (i === index ? id : a)));
    onAnswer(item.question, ok);
  }

  function go(i: number) {
    if (i >= 0 && i < total) setIndex(i);
  }

  function finish() {
    setAskFinish(false);
    setDone(true);
    if (!finished.current) {
      finished.current = true;
      if (persistKey) saveProgress(persistKey, null);
      onFinish?.(correctCount, total);
    }
  }

  function next() {
    if (!answered) return;
    if (index + 1 < total) go(index + 1);
    else if (unanswered > 0) setAskFinish(true);
    else finish();
  }

  /** nhảy tới câu chưa làm kế tiếp (vòng lại từ đầu nếu cần) */
  function nextUnanswered() {
    for (let k = 1; k <= total; k++) {
      const i = (index + k) % total;
      if (answers[i] === null) {
        go(i);
        return;
      }
    }
  }

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (isTyping(e) || done || askFinish) return;
      if (e.key === 'Enter') {
        e.preventDefault();
        next();
        return;
      }
      if (e.key === 'ArrowRight') {
        go(index + 1);
        return;
      }
      if (e.key === 'ArrowLeft') {
        go(index - 1);
        return;
      }
      const i = keyToIndex(e.key);
      if (i >= 0 && i < item.options.length) choose(item.options[i].id);
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  });

  if (total === 0) {
    return (
      <div className="card">
        <p>Không có câu hỏi nào.</p>
        <button className="btn" onClick={onExit}>
          {exitLabel}
        </button>
      </div>
    );
  }

  if (done) {
    const p = percent(correctCount, total);
    const wrongList = items.map((_, i) => i).filter((i) => answers[i] !== null && !isRight(i));
    return (
      <div className="card result">
        <h2>Kết quả</h2>
        <div className={'score-ring ' + (p >= 50 ? 'pass' : 'fail')}>{p}%</div>
        <p className="big">
          {correctCount}/{total} câu đúng
          {unanswered > 0 && <span className="muted small"> · {unanswered} câu bỏ trống</span>}
        </p>
        <p className={p >= 50 ? 'text-ok' : 'text-bad'}>
          {p >= 80
            ? 'Rất tốt! Giữ vững phong độ nhé.'
            : p >= 50
              ? 'Đạt ngưỡng 50% — thử lại để lên điểm cao hơn.'
              : 'Chưa đạt ngưỡng 50% — xem lại câu sai rồi làm lại nhé.'}
        </p>
        {wrongList.length > 0 && (
          <p className="muted small">
            Câu làm sai: {wrongList.map((i) => i + 1).join(', ')} (đã được thêm vào mục “Ôn câu sai”).
          </p>
        )}
        <div className="row">
          <button className="btn primary" onClick={restart}>
            Làm lại
          </button>
          <button
            className="btn"
            onClick={() => {
              setDone(false);
              setIndex(wrongList[0] ?? 0);
            }}
          >
            Xem lại từng câu
          </button>
          <button className="btn" onClick={onExit}>
            {exitLabel}
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="practice-layout">
      <div>
        <div className="progress-line">
          <span>
            Câu {index + 1}/{total}
          </span>
          <span>
            Đã làm {answeredCount} · Đúng {correctCount}
          </span>
        </div>
        <div className="progress-bar">
          <div style={{ width: `${(answeredCount / total) * 100}%` }} />
        </div>
        <div className="card">
          <QuestionView
            key={item.question.id}
            item={item}
            selected={selected}
            revealed={answered}
            onSelect={choose}
            showChapter={showChapter}
          />
          <div className="row space-between">
            <button className="btn" disabled={index === 0} onClick={() => go(index - 1)}>
              ← Câu trước
            </button>
            <span className="hint">Phím 1–4 / A–D để chọn · Enter hoặc → sang câu tiếp</span>
            <button className="btn primary" disabled={!answered} onClick={next}>
              {index + 1 < total ? 'Câu tiếp →' : 'Kết thúc'}
            </button>
          </div>
        </div>
      </div>

      <aside className="card qnav">
        <h3>Bảng câu hỏi</h3>
        <div className="nav-grid" role="list">
          {items.map((it, i) => {
            const a = answers[i];
            const state = a === null ? 'pending' : a === it.question.correctAnswer ? 'ok' : 'bad';
            return (
              <button
                key={it.question.id}
                role="listitem"
                className={`nav-cell ${state}` + (i === index ? ' current' : '')}
                onClick={() => go(i)}
                title={a === null ? 'Chưa làm' : state === 'ok' ? 'Đúng' : 'Sai'}
              >
                {i + 1}
              </button>
            );
          })}
        </div>
        <div className="legend">
          <span>
            <i className="dot pending" /> Chưa làm
          </span>
          <span>
            <i className="dot ok" /> Đúng
          </span>
          <span>
            <i className="dot bad" /> Sai
          </span>
        </div>
        <div className="qnav-actions">
          <button className="btn full" disabled={unanswered === 0} onClick={nextUnanswered}>
            Tới câu chưa làm ({unanswered})
          </button>
          <button className="btn primary full" onClick={() => (unanswered > 0 ? setAskFinish(true) : finish())}>
            Kết thúc &amp; xem kết quả
          </button>
          {answeredCount > 0 && (
            <button className="btn full" onClick={() => setAskRestart(true)}>
              Làm lại từ đầu
            </button>
          )}
        </div>
      </aside>

      {askRestart && (
        <ConfirmBox
          message="Xóa tiến trình hiện tại và làm lại từ đầu? (Câu đã làm sai vẫn được giữ trong mục “Ôn câu sai”.)"
          confirmLabel="Làm lại"
          danger
          onConfirm={restart}
          onCancel={() => setAskRestart(false)}
        />
      )}

      {askFinish && (
        <ConfirmBox
          message={`Còn ${unanswered} câu chưa làm (sẽ tính là sai). Kết thúc và xem kết quả?`}
          confirmLabel="Kết thúc"
          onConfirm={finish}
          onCancel={() => setAskFinish(false)}
        />
      )}
    </div>
  );
}
