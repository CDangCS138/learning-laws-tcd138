import { useState } from 'react';
import type { OptionId } from '../types';
import CompareTable from './CompareTable';
import Rich from './Rich';
import { LETTERS, LEVEL_LABEL, type PreparedQuestion } from '../utils/quiz';
import { useStored } from '../utils/storage';

interface Props {
  item: PreparedQuestion;
  selected: OptionId | null;
  /** true: tô màu đúng/sai và hiện giải thích */
  revealed: boolean;
  onSelect?: (id: OptionId) => void;
  number?: number;
  showChapter?: boolean;
}

/** Khóa nhớ lựa chọn mở/thu gọn bảng so sánh sau khi trả lời (dùng chung mọi câu). */
const COMPARE_OPEN_KEY = 'compareOpen';

export default function QuestionView({ item, selected, revealed, onSelect, number, showChapter }: Props) {
  const q = item.question;
  const comps = q.comparisons ?? [];
  const [open, setOpen] = useStored<boolean>(COMPARE_OPEN_KEY, false);
  const [tab, setTab] = useState(0);
  const correctIdx = item.options.findIndex((o) => o.id === q.correctAnswer);
  const isRight = selected === q.correctAnswer;

  return (
    <div className="question">
      <div className="question-meta">
        {number !== undefined && <span className="chip">Câu {number}</span>}
        {showChapter && <span className="chip">{q.chapterTitle}</span>}
        <span className={'chip lvl-' + q.level}>{LEVEL_LABEL[q.level]}</span>
        {revealed && q.article && <span className="chip chip-article">{q.article}</span>}
      </div>
      <p className="question-text">{q.question}</p>
      <div className="options">
        {item.options.map((opt, i) => {
          let cls = 'option';
          if (selected === opt.id) cls += ' selected';
          if (revealed && opt.id === q.correctAnswer) cls += ' correct';
          if (revealed && selected === opt.id && opt.id !== q.correctAnswer) cls += ' wrong';
          if (revealed && opt.id !== q.correctAnswer && selected !== opt.id) cls += ' dim';
          return (
            <button
              key={opt.id}
              type="button"
              className={cls}
              disabled={revealed || !onSelect}
              onClick={() => onSelect?.(opt.id)}
            >
              <span className="option-letter">{LETTERS[i]}</span>
              <span className="option-text">{opt.text}</span>
            </button>
          );
        })}
      </div>
      {revealed && (
        <div className={'feedback ' + (isRight ? 'ok' : 'bad')}>
          <div className="feedback-head">
            <span className="feedback-icon" aria-hidden="true">
              {selected === null ? '•' : isRight ? '✓' : '✗'}
            </span>
            <strong>{selected === null ? 'Chưa trả lời' : isRight ? 'Chính xác!' : 'Chưa đúng'}</strong>
            <span className="feedback-answer">
              Đáp án đúng: <b>{LETTERS[correctIdx]}</b>
            </span>
          </div>
          <p className="feedback-text">
            <Rich text={q.explanation} />
          </p>
          <p className="source">📖 {q.source}</p>
        </div>
      )}
      {revealed && comps.length > 0 && (
        <section className={'cmp-panel' + (open ? ' open' : '')}>
          <button type="button" className="cmp-panel-head" aria-expanded={open} onClick={() => setOpen((o) => !o)}>
            <span className="cmp-panel-icon" aria-hidden="true">
              📊
            </span>
            <span className="cmp-panel-label">
              <b>So sánh để nhớ lâu</b>
              <small>{comps.map((c) => c.title).join(' · ')}</small>
            </span>
            <span className="cmp-panel-toggle">
              {open ? 'Thu gọn' : comps.length > 1 ? `Mở ${comps.length} bảng` : 'Mở bảng'}
              <span className="chev" aria-hidden="true" />
            </span>
          </button>
          {open && (
            <div className="cmp-panel-body">
              {comps.length > 1 && (
                <div className="cmp-tabs" role="tablist">
                  {comps.map((c, i) => (
                    <button
                      key={c.id}
                      type="button"
                      role="tab"
                      aria-selected={i === tab}
                      className={'cmp-tab' + (i === tab ? ' active' : '')}
                      onClick={() => setTab(i)}
                    >
                      {c.title}
                    </button>
                  ))}
                </div>
              )}
              <CompareTable data={comps[Math.min(tab, comps.length - 1)]} hideTitle={comps.length > 1} />
            </div>
          )}
        </section>
      )}
    </div>
  );
}
