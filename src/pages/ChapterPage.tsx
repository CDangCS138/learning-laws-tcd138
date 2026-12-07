import { useMemo, useState, type CSSProperties } from 'react';
import CompareViewer from '../components/CompareViewer';
import ExternalLink from '../components/ExternalLink';
import Rich from '../components/Rich';
import type { Chapter, Route } from '../types';
import { chapterLabel, questionsOf, statKey } from '../utils/quiz';
import { KEYS, useStored, type ChapterStat } from '../utils/storage';

interface Props {
  chapter: Chapter;
  onNavigate: (r: Route) => void;
}

/** "P6 · Nội dung…" → nhóm "P6"; ý không có tiền tố → nhóm chung. */
function groupKeyPoints(points: string[]): { key: string; items: string[] }[] {
  const groups: { key: string; items: string[] }[] = [];
  for (const p of points) {
    const m = /^(P\d+)\s*·\s*/.exec(p);
    const key = m ? m[1] : '';
    const text = m ? p.slice(m[0].length) : p;
    let g = groups.find((x) => x.key === key);
    if (!g) groups.push((g = { key, items: [] }));
    g.items.push(text);
  }
  return groups;
}

/** "Bổ nhiệm (Điều 28–30): …" → tiêu đề in đậm + phần còn lại. */
function splitHead(text: string): [string, string] {
  const i = text.indexOf(': ');
  return i > 0 && i < 90 ? [text.slice(0, i), text.slice(i + 2)] : ['', text];
}

function partShortTitle(title: string): string {
  return title.replace(/^Phần\s*\d+\s*[—–-]\s*/, '');
}

export default function ChapterPage({ chapter, onNavigate }: Props) {
  const [read, setRead] = useStored<Record<string, boolean>>(KEYS.read, {});
  const [stats] = useStored<Record<string, ChapterStat>>(KEYS.stats, {});
  const [shuffleQ, setShuffleQ] = useStored<boolean>(KEYS.shuffleQuestions, false);
  const [viewer, setViewer] = useState<number | null>(null);
  const isRead = !!read[chapter.id];
  const st = stats[chapter.id];
  const notWritten = chapter.status === 'chua-soan';
  const comparisons = chapter.comparisons ?? [];

  const kpGroups = useMemo(() => groupKeyPoints(chapter.keyPoints), [chapter.keyPoints]);
  const [kpTab, setKpTab] = useState(() => kpGroups[0]?.key ?? '');
  const kpCurrent = kpGroups.find((g) => g.key === kpTab) ?? kpGroups[0];

  // Bảng so sánh → các điều liên quan và số câu gắn bảng
  const compareInfo = useMemo(() => {
    const info: Record<string, { articles: Set<string>; count: number }> = {};
    for (const q of chapter.questions) {
      for (const id of q.compare ?? []) {
        const x = (info[id] ??= { articles: new Set(), count: 0 });
        x.count++;
        if (q.article) x.articles.add(q.article);
      }
    }
    return info;
  }, [chapter.questions]);

  function articleLabel(set: Set<string> | undefined): string {
    if (!set || set.size === 0) return '';
    const nums = [...set].map((a) => Number(a.replace(/\D/g, ''))).filter((n) => n > 0).sort((a, b) => a - b);
    return nums.length ? `Điều ${nums.join(', ')}` : [...set].join(', ');
  }

  return (
    <div className="chapter-page">
      <button className="link back" onClick={() => onNavigate({ page: 'home' })}>
        ← Trang chủ
      </button>

      <header className="page-head">
        <div className="page-head-main">
          <div className="chip-row">
            <span className="chip chip-strong">Chương {chapterLabel(chapter.order)}</span>
            <span className="chip">{chapter.round}</span>
            <span className="chip">{chapter.day}</span>
            {chapter.questions.length > 0 && <span className="chip">{chapter.questions.length} câu</span>}
            {comparisons.length > 0 && <span className="chip">{comparisons.length} bảng so sánh</span>}
          </div>
          <h1>{chapter.title}</h1>
          <p className="muted">{chapter.summary}</p>
        </div>
        {!notWritten && chapter.questions.length > 0 && (
          <div className="page-head-side">
            <div className="ring" style={{ '--p': `${st?.best ?? 0}` } as CSSProperties}>
              <span>{st ? `${st.best}%` : '—'}</span>
            </div>
            <div className="small muted">{st ? `Cao nhất · ${st.attempts} lần làm` : 'Chưa làm lần nào'}</div>
          </div>
        )}
      </header>

      <section className="card">
        <div className="section-head">
          <h2>📝 Luyện trắc nghiệm</h2>
          {!notWritten && chapter.questions.length > 0 && (
            <label className="switch">
              <input type="checkbox" checked={shuffleQ} onChange={(e) => setShuffleQ(e.target.checked)} />
              <span className="switch-track" aria-hidden="true" />
              Xáo trộn thứ tự câu
            </label>
          )}
        </div>
        {notWritten ? (
          <p className="notice">Chưa soạn câu hỏi — nhắn 'next step' cho AI.</p>
        ) : chapter.questions.length === 0 ? (
          <p className="muted">Chương này không có câu trắc nghiệm.</p>
        ) : (
          <>
            {!isRead && (
              <p className="hint-box">
                💡 Nên lướt "Ý chính cần nhớ" và các bảng so sánh bên dưới trước khi làm để nhớ lâu hơn.
              </p>
            )}
            {chapter.parts && chapter.parts.length > 0 && (
              <div className="part-list">
                {chapter.parts.map((p) => {
                  const n = questionsOf(chapter, p.part).length;
                  const ps = stats[statKey(chapter.id, p.part)];
                  return (
                    <div key={p.part} className={'part-item' + (n === 0 ? ' empty' : '')}>
                      <span className="part-num">P{p.part}</span>
                      <div className="part-main">
                        <div className="part-title">{partShortTitle(p.title)}</div>
                        <div className="part-meta">
                          <span>{n ? `${n} câu` : 'Chưa soạn'}</span>
                          {ps && <span>Cao nhất {ps.best}%</span>}
                        </div>
                        <div className="mini-bar" title="Điểm cao nhất">
                          <div style={{ width: `${ps?.best ?? 0}%` }} />
                        </div>
                      </div>
                      <div className="part-actions">
                        <button
                          className="btn primary sm"
                          disabled={n === 0}
                          onClick={() => onNavigate({ page: 'quiz', chapterId: chapter.id, part: p.part })}
                        >
                          Học
                        </button>
                        <button
                          className="btn sm"
                          disabled={n === 0}
                          onClick={() => onNavigate({ page: 'exam', chapterId: chapter.id, part: p.part })}
                        >
                          Thi
                        </button>
                      </div>
                    </div>
                  );
                })}
              </div>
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
                <span className="muted small">
                  Cao nhất {st.best}% · Gần nhất {st.last}% · {st.attempts} lần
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

      {comparisons.length > 0 && (
        <section className="card">
          <div className="section-head">
            <h2>📊 Bảng so sánh</h2>
            <span className="muted small">Đặt các nội dung dễ nhầm cạnh nhau · bấm thẻ để mở</span>
          </div>
          <div className="cmp-cards">
            {comparisons.map((c, i) => {
              const info = compareInfo[c.id];
              return (
                <button key={c.id} type="button" className={`cmp-card acc-${i % 5}`} onClick={() => setViewer(i)}>
                  <span className="cmp-card-top">
                    <span className="cmp-card-num">{String(i + 1).padStart(2, '0')}</span>
                    {info && <span className="cmp-card-art">{articleLabel(info.articles)}</span>}
                  </span>
                  <span className="cmp-card-title">{c.title}</span>
                  <span className="cmp-card-cols">
                    {c.columns.slice(1).map((col, j) => (
                      <span key={j} className={`cmp-card-col acc-${j % 5}`}>
                        {col.replace(/\s*\(.*\)\s*$/, '')}
                      </span>
                    ))}
                  </span>
                  <span className="cmp-card-foot">
                    <span>{c.rows.length} tiêu chí</span>
                    {info && <span>· {info.count} câu liên quan</span>}
                    <span className="cmp-card-open">Mở →</span>
                  </span>
                </button>
              );
            })}
          </div>
        </section>
      )}

      <section className="card">
        <div className="section-head">
          <h2>🧠 Ý chính cần nhớ</h2>
        </div>
        {chapter.keyPoints.length === 0 ? (
          <p className="muted">Chưa có — sẽ được bổ sung khi soạn câu hỏi cho chương này.</p>
        ) : (
          <>
            {kpGroups.length > 1 && (
              <div className="seg" role="tablist">
                {kpGroups.map((g) => (
                  <button
                    key={g.key}
                    type="button"
                    role="tab"
                    aria-selected={g.key === kpCurrent?.key}
                    className={'seg-btn' + (g.key === kpCurrent?.key ? ' active' : '')}
                    onClick={() => setKpTab(g.key)}
                  >
                    {g.key ? `Phần ${g.key.slice(1)}` : 'Chung'}
                    <span className="seg-count">{g.items.length}</span>
                  </button>
                ))}
              </div>
            )}
            <ol className="kp-list">
              {kpCurrent?.items.map((k, i) => {
                const [head, rest] = splitHead(k);
                return (
                  <li key={i} className="kp-item">
                    {head && <div className="kp-head">{head}</div>}
                    <div className="kp-text">
                      <Rich text={rest} />
                    </div>
                  </li>
                );
              })}
            </ol>
          </>
        )}
      </section>

      <section className="card">
        <div className="section-head">
          <h2>📚 Tài liệu gốc</h2>
        </div>
        {chapter.studyLinks.length === 0 && <p className="muted">Chương này không có tài liệu mới.</p>}
        <ul className="links">
          {chapter.studyLinks.map((l) => (
            <li key={l.url}>
              <ExternalLink url={l.url}>{l.title}</ExternalLink>
              {l.note && <div className="note">{l.note}</div>}
            </li>
          ))}
        </ul>
        <label className="check read-check">
          <input
            type="checkbox"
            checked={isRead}
            onChange={(e) => setRead((prev) => ({ ...prev, [chapter.id]: e.target.checked }))}
          />
          Tôi đã đọc xong tài liệu chương này
        </label>
      </section>

      {viewer !== null && (
        <CompareViewer items={comparisons} index={viewer} onIndex={setViewer} onClose={() => setViewer(null)} />
      )}
    </div>
  );
}
