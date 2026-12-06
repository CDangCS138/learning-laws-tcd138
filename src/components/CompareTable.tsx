import type { Comparison } from '../types';

interface Props {
  data: Comparison;
  /** true: thu gọn được (trang chương); mặc định luôn mở (sau khi trả lời) */
  collapsible?: boolean;
}

export default function CompareTable({ data, collapsible }: Props) {
  const table = (
    <div className="compare-scroll">
      <table className="compare-table">
        <thead>
          <tr>
            {data.columns.map((c, i) => (
              <th key={i}>{c}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {data.rows.map((row, r) => (
            <tr key={r}>
              {row.map((cell, i) => (i === 0 ? <th key={i} scope="row">{cell}</th> : <td key={i}>{cell}</td>))}
            </tr>
          ))}
        </tbody>
      </table>
      {data.note && <p className="compare-note">{data.note}</p>}
    </div>
  );
  if (collapsible) {
    return (
      <details className="compare">
        <summary>{data.title}</summary>
        {table}
      </details>
    );
  }
  return (
    <div className="compare">
      <div className="compare-title">{data.title}</div>
      {table}
    </div>
  );
}
