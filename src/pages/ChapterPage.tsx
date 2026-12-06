import CompareTable from '../components/CompareTable';
import ExternalLink from '../components/ExternalLink';
import type { Chapter, Route } from '../types';
import { chapterLabel, questionsOf, statKey } from '../utils/quiz';
import { KEYS, useStored, type ChapterStat } from '../utils/storage';

interface Props {
  chapter: Chapter;
  onNavigate: (r: Route) => void;
}

export default function ChapterPage({ chapter, onNavigate }: Props) {
  const [read, setRead] = useStored<Record<string, boolean>>(KEYS.read, {});
  const [stats] = useStored<Record<string, ChapterStat>>(KEYS.stats, {});
  const [shuffleQ, setShuffleQ] = useStored<boolean>(KEYS.shuffleQuestions, false);
  const isRead = !!read[chapter.id];
  const st = stats[chapter.id];
  const notWritten = chapter.status === 'chua-soan';

  return (
    <div>
      <button className="link back" onClick={() => onNavigate({ page: 'home' })}>
        ← Trang chủ
      </button>
      <h1>
        Chương {chapterLabel(chapter.order)}: {chapter.title}
      </h1>
      <p className="muted">
        {chapter.day} · {chapter.round}
      </p>
      <p>{chapter.summary}</p>

      <section className="card">
        <h2>1. Tài liệu cần học trước</h2>
        {chapter.studyLinks.length === 0 && <p className="muted">Chương này không có tài liệu mới.</p>}
        <ul className="links">
          {chapter.studyLinks.map((l) => (
            <li key={l.url}>
              <ExternalLink url={l.url}>{l.title}</ExternalLink>
              {l.note && <div className="note">{l.note}</div>}
            </li>
          ))}
        </ul>
      </section>

      <section className="card">
        <h2>2. Ý chính cần nhớ</h2>
        {chapter.keyPoints.length === 0 ? (
          <p className="muted">Chưa có — sẽ được bổ sung khi soạn câu hỏi cho chương này.</p>
        ) : (
          <ul>
            {chapter.keyPoints.map((k, i) => (
              <li key={i}>{k}</li>
            ))}
          </ul>
        )}
      </section>

      {chapter.comparisons && chapter.comparisons.length > 0 && (
        <section className="card">
          <h2>📊 Bảng so sánh ({chapter.comparisons.length})</h2>
          <p className="muted small">Đặt các nội dung dễ nhầm cạnh nhau. Các bảng này cũng hiện sau khi bạn trả lời câu hỏi liên quan.</p>
          {chapter.comparisons.map((c) => (
            <CompareTable key={c.id} data={c} collapsible />
          ))}
        </section>
      )}

      <section className="card">
        <h2>3. Xác nhận</h2>
        <label className="check">
          <input
            type="checkbox"
            checked={isRead}
            onChange={(e) => setRead((prev) => ({ ...prev, [chapter.id]: e.target.checked }))}
          />
          Tôi đã đọc xong tài liệu chương này
        </label>
      </section>

      <section className="card">
        <h2>4. Làm trắc nghiệm</h2>
        {notWritten ? (
          <p className="notice">Chưa soạn câu hỏi — nhắn 'next step' cho AI.</p>
        ) : chapter.questions.length === 0 ? (
          <p className="muted">Chương này không có câu trắc nghiệm.</p>
        ) : (
          <>
            {!isRead && (
              <p className="hint-box">
                Gợi ý: nên đọc tài liệu và phần "Ý chính cần nhớ" trước khi làm trắc nghiệm để nhớ lâu hơn.
              </p>
            )}
            <label className="check">
              <input type="checkbox" checked={shuffleQ} onChange={(e) => setShuffleQ(e.target.checked)} />
              Xáo trộn thứ tự câu hỏi
            </label>
            {chapter.parts && chapter.parts.length > 0 && (
              <table className="chapter-table parts-table">
                <thead>
                  <tr>
                    <th>Phần</th>
                    <th>Số câu</th>
                    <th>Điểm cao nhất</th>
                    <th></th>
                  </tr>
                </thead>
                <tbody>
                  {chapter.parts.map((p) => {
                    const n = questionsOf(chapter, p.part).length;
                    const ps = stats[statKey(chapter.id, p.part)];
                    return (
                      <tr key={p.part}>
                        <td>{p.title}</td>
                        <td>{n || <span className="muted small">chưa soạn</span>}</td>
                        <td>{ps ? `${ps.best}%` : '—'}</td>
                        <td className="nowrap">
                          <button
                            className="btn"
                            disabled={n === 0}
                            onClick={() => onNavigate({ page: 'quiz', chapterId: chapter.id, part: p.part })}
                          >
                            Học
                          </button>{' '}
                          <button
                            className="btn"
                            disabled={n === 0}
                            onClick={() => onNavigate({ page: 'exam', chapterId: chapter.id, part: p.part })}
                          >
                            Thi
                          </button>
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            )}
            <div className="row">
              <button className="btn primary" onClick={() => onNavigate({ page: 'quiz', chapterId: chapter.id })}>
                {chapter.parts?.length ? 'Học tất cả các phần' : 'Làm trắc nghiệm chương'} ({chapter.questions.length} câu)
              </button>
              {chapter.parts?.length ? (
                <button className="btn" onClick={() => onNavigate({ page: 'exam', chapterId: chapter.id })}>
                  Thi tất cả các phần
                </button>
              ) : null}
              {st && (
                <span className="muted">
                  Cao nhất: {st.best}% · Lần gần nhất: {st.last}% · Số lần: {st.attempts}
                </span>
              )}
            </div>
          </>
        )}
        {chapter.essays.length > 0 && (
          <div className="row">
            <button className="btn" onClick={() => onNavigate({ page: 'essays' })}>
              Đề tự luận / phỏng vấn của chương ({chapter.essays.length})
            </button>
          </div>
        )}
      </section>
    </div>
  );
}
