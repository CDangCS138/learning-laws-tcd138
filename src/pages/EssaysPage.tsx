import { useEffect, useState } from 'react';
import type { Chapter, Essay, Route } from '../types';
import { chapterLabel, formatTime } from '../utils/quiz';
import { KEYS, useStored } from '../utils/storage';

interface Props {
  chapters: Chapter[];
  essayId?: string;
  onNavigate: (r: Route) => void;
}

const TYPE_LABEL = { viet: 'Bài viết (180 phút)', 'phong-van': 'Phỏng vấn (30 phút)' };

export default function EssaysPage({ chapters, essayId, onNavigate }: Props) {
  const [drafts] = useStored<Record<string, string>>(KEYS.essays, {});
  const all = chapters.flatMap((c) => c.essays.map((e) => ({ essay: e, chapter: c })));
  const current = all.find((x) => x.essay.id === essayId);

  if (current) {
    return <EssayWorkspace key={current.essay.id} essay={current.essay} onBack={() => onNavigate({ page: 'essays' })} />;
  }

  const groups: { type: Essay['type']; label: string }[] = [
    { type: 'viet', label: 'Đề viết' },
    { type: 'phong-van', label: 'Tình huống phỏng vấn' },
  ];

  return (
    <div>
      <h1>Ôn tự luận & phỏng vấn</h1>
      <p className="muted">
        Khung bài viết: Nêu quy định → Phân tích → Liên hệ thực tế trường học → Đề xuất giải pháp. Bản nháp được lưu tự
        động trên máy.
      </p>
      {all.length === 0 && (
        <div className="card">
          <p>Chưa có đề tự luận / phỏng vấn. Đề sẽ được soạn ở Chương 7 (nhắn 'next step' cho AI khi đến bước đó).</p>
        </div>
      )}
      {groups.map((g) => {
        const list = all.filter((x) => x.essay.type === g.type);
        if (list.length === 0) return null;
        return (
          <section key={g.type}>
            <h2>
              {g.label} ({list.length})
            </h2>
            <div className="essay-list">
              {list.map(({ essay, chapter }) => (
                <button
                  key={essay.id}
                  className="card essay-item"
                  onClick={() => onNavigate({ page: 'essays', essayId: essay.id })}
                >
                  <strong>{essay.title}</strong>
                  <span className="muted small">
                    Chương {chapterLabel(chapter.order)} · {TYPE_LABEL[essay.type]}
                    {drafts[essay.id]?.trim() ? ' · đã có bản nháp' : ''}
                  </span>
                </button>
              ))}
            </div>
          </section>
        );
      })}
    </div>
  );
}

function EssayWorkspace({ essay, onBack }: { essay: Essay; onBack: () => void }) {
  const [drafts, setDrafts] = useStored<Record<string, string>>(KEYS.essays, {});
  const [showOutline, setShowOutline] = useState(false);
  const totalSeconds = essay.type === 'viet' ? 180 * 60 : 30 * 60;
  const [remaining, setRemaining] = useState(totalSeconds);
  const [running, setRunning] = useState(false);
  const text = drafts[essay.id] ?? '';

  useEffect(() => {
    if (!running) return;
    const end = Date.now() + remaining * 1000;
    const t = setInterval(() => {
      const left = Math.round((end - Date.now()) / 1000);
      setRemaining(Math.max(0, left));
      if (left <= 0) setRunning(false);
    }, 500);
    return () => clearInterval(t);
    // chỉ khởi động lại khi bấm Bắt đầu / Tạm dừng
  }, [running]);

  const words = text.trim() ? text.trim().split(/\s+/).length : 0;

  return (
    <div>
      <button className="link back" onClick={onBack}>
        ← Danh sách đề
      </button>
      <h1>{essay.title}</h1>
      <div className="card">
        <p className="muted small">{TYPE_LABEL[essay.type]}</p>
        <p className="prompt">{essay.prompt}</p>
      </div>

      <div className="row">
        <span className={'timer' + (remaining === 0 ? ' urgent' : '')}>
          {remaining === 0 ? 'Hết giờ!' : formatTime(remaining)}
        </span>
        <button className="btn primary" disabled={remaining === 0} onClick={() => setRunning(!running)}>
          {running ? 'Tạm dừng' : remaining === totalSeconds ? 'Bắt đầu bấm giờ' : 'Tiếp tục'}
        </button>
        <button
          className="btn"
          onClick={() => {
            setRunning(false);
            setRemaining(totalSeconds);
          }}
        >
          Đặt lại giờ
        </button>
        <button className="btn" onClick={() => setShowOutline(!showOutline)}>
          {showOutline ? 'Ẩn dàn ý gợi ý' : 'Xem dàn ý gợi ý'}
        </button>
      </div>

      {showOutline && (
        <div className="card outline">
          <h3>Dàn ý gợi ý</h3>
          <div className="pre">{essay.outline}</div>
        </div>
      )}

      <textarea
        className="essay-text"
        value={text}
        placeholder={essay.type === 'viet' ? 'Viết bài làm tại đây…' : 'Ghi ý trả lời phỏng vấn tại đây…'}
        onChange={(e) => setDrafts((d) => ({ ...d, [essay.id]: e.target.value }))}
      />
      <p className="muted small">{words} từ · bản nháp tự lưu</p>
    </div>
  );
}
