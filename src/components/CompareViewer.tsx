import { useEffect, useRef } from 'react';
import type { Comparison } from '../types';
import CompareTable from './CompareTable';

interface Props {
  items: Comparison[];
  index: number;
  onIndex: (i: number) => void;
  onClose: () => void;
}

/** Hộp xem bảng so sánh gần toàn màn hình; ← → để chuyển bảng, Esc để đóng. */
export default function CompareViewer({ items, index, onIndex, onClose }: Props) {
  const data = items[index];
  const body = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
      else if (e.key === 'ArrowRight' && index + 1 < items.length) onIndex(index + 1);
      else if (e.key === 'ArrowLeft' && index > 0) onIndex(index - 1);
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [index, items.length, onClose, onIndex]);

  useEffect(() => {
    body.current?.scrollTo(0, 0);
  }, [index]);

  if (!data) return null;
  return (
    <div className="viewer-overlay" role="dialog" aria-modal="true" aria-label={data.title} onClick={onClose}>
      <div className="viewer" onClick={(e) => e.stopPropagation()}>
        <header className="viewer-head">
          <div className="viewer-title">
            <span className="viewer-count">
              Bảng {index + 1}/{items.length}
            </span>
            <h3>{data.title}</h3>
          </div>
          <div className="viewer-actions">
            <button className="btn icon" disabled={index === 0} onClick={() => onIndex(index - 1)} aria-label="Bảng trước">
              ←
            </button>
            <button
              className="btn icon"
              disabled={index + 1 >= items.length}
              onClick={() => onIndex(index + 1)}
              aria-label="Bảng sau"
            >
              →
            </button>
            <button className="btn icon" onClick={onClose} aria-label="Đóng" autoFocus>
              ✕
            </button>
          </div>
        </header>
        <div className="viewer-body" ref={body}>
          <CompareTable data={data} hideTitle />
        </div>
        <footer className="viewer-foot">← → chuyển bảng · Esc đóng</footer>
      </div>
    </div>
  );
}
