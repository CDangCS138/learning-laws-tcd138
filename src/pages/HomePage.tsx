import type { Chapter, Roadmap, Route } from '../types';
import { chapterLabel } from '../utils/quiz';
import { KEYS, useStored, type ChapterStat } from '../utils/storage';

interface Props {
  chapters: Chapter[];
  roadmap: Roadmap;
  wrongCount: number;
  onNavigate: (r: Route) => void;
}

function daysUntil(date: string): number {
  const [y, m, d] = date.split('-').map(Number);
  const target = new Date(y, m - 1, d);
  const now = new Date();
  const today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  return Math.round((target.getTime() - today.getTime()) / 86400000);
}

function formatDate(date: string): string {
  const [y, m, d] = date.split('-');
  return `${d}/${m}/${y}`;
}

export default function HomePage({ chapters, roadmap, wrongCount, onNavigate }: Props) {
  const [stats] = useStored<Record<string, ChapterStat>>(KEYS.stats, {});
  const [read, setRead] = useStored<Record<string, boolean>>(KEYS.read, {});

  const totalQuestions = chapters.reduce((n, c) => n + c.questions.length, 0);
  const written = chapters.filter((c) => c.questions.length > 0).length;
  const bests = chapters.map((c) => stats[c.id]?.best).filter((b): b is number => typeof b === 'number');
  const avgBest = bests.length ? Math.round(bests.reduce((a, b) => a + b, 0) / bests.length) : null;

  return (
    <div>
      <section className="hero">
        <h1>Ôn thi viên chức — Quản trị công sở</h1>
        <p>Trường THPT Võ Văn Kiệt · Cà Mau 2026 · Mỗi ngày một ít, câu nào sai thì ôn lại.</p>
        <div className="hero-pills">
          {roadmap.deadlines.map((d) => {
            const n = daysUntil(d.date);
            return (
              <span key={d.label} className={'pill' + (n <= 3 ? ' urgent' : '')}>
                {d.label} ({formatDate(d.date)}):{' '}
                {n > 0 ? `còn ${n} ngày` : n === 0 ? 'HÔM NAY là hạn cuối!' : `đã qua ${-n} ngày`}
              </span>
            );
          })}
        </div>
      </section>

      <div className="stat-row">
        <div className="stat">
          <b>{totalQuestions}</b>
          <span>câu trắc nghiệm</span>
        </div>
        <div className="stat">
          <b>
            {written}/{chapters.length}
          </b>
          <span>chương đã có câu hỏi</span>
        </div>
        <div className="stat">
          <b>{wrongCount}</b>
          <span>câu sai cần ôn</span>
        </div>
        <div className="stat">
          <b>{avgBest === null ? '—' : `${avgBest}%`}</b>
          <span>điểm cao nhất trung bình</span>
        </div>
      </div>

      <div className="tiles">
        <button className="tile" onClick={() => onNavigate({ page: 'wrong' })}>
          <span className="tile-icon">🎯</span>
          <b>Ôn câu sai</b>
          <span>{wrongCount > 0 ? `${wrongCount} câu đang chờ bạn` : 'Chưa có câu sai — tốt lắm!'}</span>
        </button>
        <button className="tile" onClick={() => onNavigate({ page: 'exam' })}>
          <span className="tile-icon">📝</span>
          <b>Thi thử</b>
          <span>Tính giờ như thi thật</span>
        </button>
        <button className="tile" onClick={() => onNavigate({ page: 'essays' })}>
          <span className="tile-icon">💬</span>
          <b>Tự luận &amp; phỏng vấn</b>
          <span>Luyện viết và trả lời</span>
        </button>
        <button className="tile" onClick={() => onNavigate({ page: 'roadmap' })}>
          <span className="tile-icon">🗺️</span>
          <b>Lộ trình</b>
          <span>Việc cần làm từng ngày</span>
        </button>
      </div>

      <h2>Các chương (học theo thứ tự)</h2>
      <div className="chapter-grid">
        {chapters.map((c) => {
          const st = stats[c.id];
          const empty = c.questions.length === 0;
          return (
            <div key={c.id} className={'chapter-card' + (empty ? ' empty' : '')}>
              <div className="chip-row">
                <span className="chip">{c.day}</span>
                <span className="chip">{c.round}</span>
                {c.status === 'chua-soan' && <span className="chip">Chưa soạn</span>}
                {c.status === 'dang-soan' && c.parts && (
                  <span className="chip lvl-hieu">
                    Đang soạn {c.parts.filter((p) => c.questions.some((q) => q.part === p.part)).length}/{c.parts.length} phần
                  </span>
                )}
              </div>
              <button className="link ch-title" onClick={() => onNavigate({ page: 'chapter', chapterId: c.id })}>
                {chapterLabel(c.order)}. {c.title}
              </button>
              <div className="ch-bar" title="Điểm cao nhất">
                <div style={{ width: `${st ? st.best : 0}%` }} />
              </div>
              <div className="foot">
                <span>
                  {c.questions.length} câu{c.essays.length > 0 && ` · ${c.essays.length} tự luận`} ·{' '}
                  {st ? `cao nhất ${st.best}%` : 'chưa làm'}
                </span>
                <label className="check" style={{ margin: 0 }}>
                  <input
                    type="checkbox"
                    aria-label={`Đã đọc tài liệu chương ${chapterLabel(c.order)}`}
                    checked={!!read[c.id]}
                    onChange={(e) => setRead((prev) => ({ ...prev, [c.id]: e.target.checked }))}
                  />
                  Đã đọc
                </label>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
