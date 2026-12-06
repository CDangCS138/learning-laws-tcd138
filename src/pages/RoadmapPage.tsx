import type { Roadmap } from '../types';
import { KEYS, useStored } from '../utils/storage';

export default function RoadmapPage({ roadmap }: { roadmap: Roadmap }) {
  const [done, setDone] = useStored<Record<string, boolean>>(KEYS.roadmap, {});
  const tasks = roadmap.days.flatMap((d) => d.tasks);
  const finished = tasks.filter((t) => done[t.id]).length;
  const pct = tasks.length ? Math.round((finished / tasks.length) * 100) : 0;

  return (
    <div>
      <h1>Lộ trình ôn tập</h1>
      <p className="big">
        Đã hoàn thành {finished}/{tasks.length} việc ({pct}%)
      </p>
      <p className="muted">
        Mỗi ngày: Sáng (2h) đọc tài liệu theo link → Chiều (1,5h) làm trắc nghiệm → Tối (1h) ôn câu sai + tự ghi 10 ý
        chính.
      </p>
      {roadmap.days.map((day) => {
        const n = day.tasks.filter((t) => done[t.id]).length;
        return (
          <section className="card" key={day.id}>
            <h2>
              {day.name}{' '}
              <span className="muted small">
                ({n}/{day.tasks.length})
              </span>
            </h2>
            {day.tasks.map((t) => (
              <label key={t.id} className={'check task' + (done[t.id] ? ' done' : '')}>
                <input
                  type="checkbox"
                  checked={!!done[t.id]}
                  onChange={(e) => setDone((prev) => ({ ...prev, [t.id]: e.target.checked }))}
                />
                {t.text}
              </label>
            ))}
          </section>
        );
      })}
    </div>
  );
}
