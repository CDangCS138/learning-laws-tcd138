import type { Comparison } from '../types';
import Rich from './Rich';

interface Props {
  data: Comparison;
  /** ẩn tiêu đề bảng (khi tiêu đề đã hiện ở ngoài, vd. trong hộp xem bảng) */
  hideTitle?: boolean;
}

/** Ô dài kiểu "a; b; c" hoặc "(1) …; (2) …" → gạch đầu dòng cho dễ quét mắt. */
function splitList(text: string): string[] {
  if (text.length < 70) return [text];
  const bySemi = text.split(/;\s+/).filter(Boolean);
  if (bySemi.length >= 2) return bySemi;
  const byNum = text.split(/\s(?=\(\d+\)\s)/).filter(Boolean);
  return byNum.length >= 2 ? byNum : [text];
}

function Cell({ text }: { text: string }) {
  const t = text.trim();
  if (t === '—' || t === '-' || t === '') return <span className="cmp-empty">—</span>;
  const items = splitList(t);
  if (items.length === 1) return <Rich text={t} />;
  return (
    <ul className="cmp-list">
      {items.map((s, i) => (
        <li key={i}>
          <Rich text={s} />
        </li>
      ))}
    </ul>
  );
}

/**
 * Bảng so sánh: cột đầu là tiêu chí (cố định khi cuộn ngang), mỗi cột lựa chọn một màu nhấn.
 * Khung hẹp (container query) → mỗi hàng thành một thẻ, tiêu chí làm tiêu đề thẻ.
 */
export default function CompareTable({ data, hideTitle }: Props) {
  const n = data.columns.length;
  const accent = (i: number) => `acc-${(i - 1) % 5}`;
  return (
    <div className={`cmp cols-${Math.min(n, 5)}`}>
      {!hideTitle && <h4 className="cmp-title">{data.title}</h4>}
      <div className="cmp-scroll">
        <table className="cmp-table">
          <thead>
            <tr>
              {data.columns.map((c, i) => (
                <th key={i} scope="col" className={i === 0 ? 'cmp-crit' : `cmp-colhead ${accent(i)}`}>
                  {c}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {data.rows.map((row, r) => (
              <tr key={r}>
                {row.map((cell, i) =>
                  i === 0 ? (
                    <th key={i} scope="row" className="cmp-crit">
                      {cell}
                    </th>
                  ) : (
                    <td key={i} className={accent(i)} data-label={data.columns[i]}>
                      <Cell text={cell} />
                    </td>
                  ),
                )}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      {data.note && (
        <div className="cmp-note">
          <span className="cmp-note-icon" aria-hidden="true">
            💡
          </span>
          <div>
            <b>Ghi nhớ</b>
            <p>
              <Rich text={data.note} />
            </p>
          </div>
        </div>
      )}
    </div>
  );
}
