import type { OptionId } from '../types';
import CompareTable from './CompareTable';
import { LETTERS, LEVEL_LABEL, type PreparedQuestion } from '../utils/quiz';

interface Props {
  item: PreparedQuestion;
  selected: OptionId | null;
  /** true: tô màu đúng/sai và hiện giải thích */
  revealed: boolean;
  onSelect?: (id: OptionId) => void;
  number?: number;
  showChapter?: boolean;
}

export default function QuestionView({ item, selected, revealed, onSelect, number, showChapter }: Props) {
  const q = item.question;
  return (
    <div className="question">
      <div className="question-meta">
        {number !== undefined && <span className="chip">Câu {number}</span>}
        {showChapter && <span className="chip">{q.chapterTitle}</span>}
        <span className={'chip lvl-' + q.level}>{LEVEL_LABEL[q.level]}</span>
        {revealed && q.article && <span className="chip">{q.article}</span>}
      </div>
      <p className="question-text">{q.question}</p>
      <div className="options">
        {item.options.map((opt, i) => {
          let cls = 'option';
          if (selected === opt.id) cls += ' selected';
          if (revealed && opt.id === q.correctAnswer) cls += ' correct';
          if (revealed && selected === opt.id && opt.id !== q.correctAnswer) cls += ' wrong';
          return (
            <button
              key={opt.id}
              type="button"
              className={cls}
              disabled={revealed || !onSelect}
              onClick={() => onSelect?.(opt.id)}
            >
              <span className="option-letter">{LETTERS[i]}</span>
              <span>{opt.text}</span>
            </button>
          );
        })}
      </div>
      {revealed && (
        <div className={'feedback ' + (selected === q.correctAnswer ? 'ok' : 'bad')}>
          <strong>
            {selected === null
              ? 'Chưa trả lời. '
              : selected === q.correctAnswer
                ? 'Đúng! '
                : 'Sai. '}
            Đáp án đúng: {LETTERS[item.options.findIndex((o) => o.id === q.correctAnswer)]}
          </strong>
          <p>{q.explanation}</p>
          <p className="source">Nguồn: {q.source}</p>
        </div>
      )}
      {revealed && q.comparisons && q.comparisons.length > 0 && (
        <div className="compare-box">
          <div className="compare-head">📊 So sánh để nhớ lâu</div>
          {q.comparisons.map((c) => (
            <CompareTable key={c.id} data={c} />
          ))}
        </div>
      )}
    </div>
  );
}
