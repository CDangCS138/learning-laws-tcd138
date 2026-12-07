import type { ReactNode } from 'react';

/* Làm nổi con số / mốc thời gian / tỷ lệ và chữ IN HOA (KHÔNG, TRƯỚC…) khi hiển thị.
 * Chỉ xử lý lúc render, không đụng vào dữ liệu. Số trong tên văn bản, điều, khoản ("Điều 35",
 * "129/2025/QH15") giữ nguyên dạng chữ thường. */

const UNITS = [
  '%', 'ngày làm việc', 'ngày', 'tháng tuổi', 'tháng', 'năm', 'tuần', 'giờ', 'phút', 'điểm', 'câu',
  'vòng', 'bước', 'lần', 'người', 'thành viên', 'bậc', 'tuổi', 'bài', 'phần',
].join('|');
const QUALIFIERS = ['sau ít nhất', 'từ đủ', 'tối đa', 'không quá', 'ít nhất', 'chậm nhất', 'trên', 'dưới', 'từ', 'đủ'].join('|');
const NUM = String.raw`\d+(?:[.,]\d+)?`;

const RE = new RegExp(
  [
    // tham chiếu văn bản: để nguyên
    String.raw`(?<ref>(?:Điều|[Kk]hoản|[Đđ]iểm|Chương|[Mm]ẫu|[Ss]ố|NĐ|QĐ)\s+[\dIVX][\w/.\-]*)`,
    // con số kèm đơn vị: "03 tháng", "trên 50%", "05–07 thành viên", "90–180 phút"
    String.raw`(?<num>(?:(?:${QUALIFIERS})\s+)?${NUM}(?:\s*[–-]\s*${NUM})?\s*(?:${UNITS})(?![\p{L}\d]))`,
    // phân số: "2/3"
    String.raw`(?<frac>(?<![\d/])\d+/\d+(?![\d/]))`,
    // chữ IN HOA nhấn mạnh
    String.raw`(?<caps>(?<![\p{L}\d])\p{Lu}{2,}(?:\s+\p{Lu}{2,})*(?![\p{L}\d]))`,
  ].join('|'),
  'gu',
);

const ABBR = new Set([
  'UBND', 'BHXH', 'THPT', 'THCS', 'NĐ', 'CP', 'QH', 'QĐ', 'HĐTD', 'KHCN', 'QP', 'AN', 'TW', 'SGDĐT', 'GDĐT',
  'CNTT', 'VD', 'II', 'III', 'IV', 'VI', 'VII', 'NSNN', 'TCCP', 'TCCQĐP',
]);

export function richNodes(text: string): ReactNode[] {
  const out: ReactNode[] = [];
  let last = 0;
  let k = 0;
  for (const m of text.matchAll(RE)) {
    const g = m.groups ?? {};
    const start = m.index ?? 0;
    if (g.ref) continue; // để nguyên trong phần chữ thường
    if (g.caps && g.caps.split(/\s+/).every((w) => ABBR.has(w))) continue;
    if (start > last) out.push(text.slice(last, start));
    if (g.caps) out.push(<strong key={k++} className="hl-caps">{m[0]}</strong>);
    else out.push(<mark key={k++} className="hl-num">{m[0]}</mark>);
    last = start + m[0].length;
  }
  if (last < text.length) out.push(text.slice(last));
  return out;
}

/** Đoạn chữ có làm nổi số liệu. */
export default function Rich({ text }: { text: string }) {
  return <>{richNodes(text)}</>;
}
