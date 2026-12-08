// Kiểm tra dữ liệu câu hỏi: node scripts/check-data.mjs  (npm run check-data)
// Không cần thư viện ngoài. Thoát với mã 1 nếu có LỖI (cảnh báo không làm hỏng).
import { readFileSync, readdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const chaptersDir = join(root, 'src', 'data', 'chapters');
const LETTERS = ['A', 'B', 'C', 'D'];
const LEVELS = ['nho', 'hieu', 'van-dung'];

const errors = [];
const warnings = [];
const err = (file, msg) => errors.push(`${file}: ${msg}`);
const warn = (file, msg) => warnings.push(`${file}: ${msg}`);

// Rule 5: "Tất cả đều đúng / Cả A và B ..."
const ALL_OF_RE =
  /(tất cả (các )?(phương án|đáp án|ý|câu)( trên)?|(cả|gồm) (A|B|C|D|hai|ba|2|3)\b[^.]*\b(và|đều)|đều (đúng|sai)\b|không có phương án nào)/iu;
// Rule 6: câu phủ định — phải viết HOA
const NEG_UPPER_RE = /(?<!\p{L})(KHÔNG|SAI|NGOẠI TRỪ)(?!\p{L})/u;
const NEG_LOWER_RE =
  /(?<!\p{L})(không đúng|không thuộc|không phải là|không bao gồm|không được quy định|ngoại trừ|phương án sai|nào sai|là sai)(?!\p{L})/u;

const len = (s) => [...s.trim()].length;
const pct = (n, total) => (total ? Math.round((n / total) * 100) : 0);

function checkChapter(file, c, seenIds) {
  const isObj = (v) => v && typeof v === 'object' && !Array.isArray(v);

  for (const k of ['id', 'round', 'day', 'title', 'summary']) {
    if (typeof c[k] !== 'string' || !c[k].trim()) err(file, `thiếu trường "${k}"`);
  }
  if (typeof c.order !== 'number') err(file, '"order" phải là số');
  if (!['da-soan', 'dang-soan', 'chua-soan'].includes(c.status)) {
    err(file, '"status" phải là da-soan, dang-soan hoặc chua-soan');
  }
  for (const k of ['studyLinks', 'keyPoints', 'questions', 'essays']) {
    if (!Array.isArray(c[k])) {
      err(file, `"${k}" phải là mảng`);
      c[k] = [];
    }
  }
  if (typeof c.id === 'string') {
    if (seenIds.has(c.id)) err(file, `id chương "${c.id}" bị trùng`);
    seenIds.add(c.id);
  }

  c.studyLinks.forEach((l, i) => {
    if (!isObj(l) || typeof l.title !== 'string' || typeof l.note !== 'string' || !/^https?:\/\//.test(l.url ?? '')) {
      err(file, `studyLinks[${i}] cần "title", "url" (http/https), "note"`);
    }
  });
  c.keyPoints.forEach((k, i) => typeof k !== 'string' && err(file, `keyPoints[${i}] phải là chuỗi`));
  if (c.status === 'da-soan' && !c.parts && c.questions.length > 0 && (c.keyPoints.length < 8 || c.keyPoints.length > 15)) {
    warn(file, `keyPoints nên có 8–15 ý (đang có ${c.keyPoints.length})`);
  }
  if (c.status === 'chua-soan' && c.questions.length > 0) {
    warn(file, 'status "chua-soan" nhưng đã có câu hỏi — nhớ đổi thành "da-soan"');
  }

  // Bảng so sánh — không bắt buộc
  const compareIds = new Set();
  if (c.comparisons !== undefined) {
    if (!Array.isArray(c.comparisons)) err(file, '"comparisons" phải là mảng');
    else {
      c.comparisons.forEach((cmp, i) => {
        const where = `comparisons[${i}] (${cmp?.id ?? 'không id'})`;
        if (!isObj(cmp)) return err(file, `${where} không phải đối tượng`);
        if (typeof cmp.id !== 'string' || !cmp.id.trim()) err(file, `${where}: thiếu "id"`);
        else if (compareIds.has(cmp.id)) err(file, `${where}: id bị trùng`);
        else compareIds.add(cmp.id);
        if (typeof cmp.title !== 'string' || !cmp.title.trim()) err(file, `${where}: thiếu "title"`);
        if (!Array.isArray(cmp.columns) || cmp.columns.length < 2 || cmp.columns.some((x) => typeof x !== 'string' || !x.trim())) {
          return err(file, `${where}: "columns" cần ít nhất 2 chuỗi không rỗng`);
        }
        if (!Array.isArray(cmp.rows) || cmp.rows.length === 0) return err(file, `${where}: "rows" phải là mảng không rỗng`);
        cmp.rows.forEach((r, j) => {
          if (!Array.isArray(r) || r.length !== cmp.columns.length || r.some((x) => typeof x !== 'string' || !x.trim())) {
            err(file, `${where}: rows[${j}] phải có đúng ${cmp.columns.length} ô chuỗi không rỗng`);
          }
        });
      });
    }
  }
  const usedCompare = new Set();
  c.questions.forEach((q) => {
    if (q.compare === undefined) return;
    if (!Array.isArray(q.compare)) return err(file, `${q.id}: "compare" phải là mảng`);
    q.compare.forEach((id) => {
      if (!compareIds.has(id)) err(file, `${q.id}: "compare" trỏ tới id không tồn tại "${id}"`);
      usedCompare.add(id);
    });
  });
  for (const id of compareIds) if (!usedCompare.has(id)) warn(file, `bảng so sánh "${id}" chưa có câu hỏi nào tham chiếu`);

  c.essays.forEach((e, i) => {
    const where = `essays[${i}] (${e?.id ?? 'không id'})`;
    if (!isObj(e)) return err(file, `${where} không phải đối tượng`);
    for (const k of ['id', 'title', 'prompt', 'outline']) {
      if (typeof e[k] !== 'string' || !e[k].trim()) err(file, `${where}: thiếu "${k}"`);
    }
    if (!['viet', 'phong-van'].includes(e.type)) err(file, `${where}: "type" phải là viet hoặc phong-van`);
    if (typeof e.id === 'string') {
      if (seenIds.has(e.id)) err(file, `${where}: id bị trùng`);
      seenIds.add(e.id);
    }
  });

  // Phần (parts) — không bắt buộc
  const partNumbers = new Set();
  if (c.parts !== undefined) {
    if (!Array.isArray(c.parts)) err(file, '"parts" phải là mảng');
    else
      c.parts.forEach((p, i) => {
        if (!isObj(p) || typeof p.part !== 'number' || typeof p.title !== 'string') {
          err(file, `parts[${i}] cần "part" (số) và "title"`);
        } else if (partNumbers.has(p.part)) err(file, `parts[${i}]: số phần ${p.part} bị trùng`);
        else partNumbers.add(p.part);
      });
  }

  // Thông tin từng câu hợp lệ, dùng để tính quy tắc cho cả chương và cho từng phần
  const infos = [];

  c.questions.forEach((q, i) => {
    const where = `questions[${i}] (${q?.id ?? 'không id'})`;
    if (!isObj(q)) return err(file, `${where} không phải đối tượng`);
    for (const k of ['id', 'question', 'explanation', 'source']) {
      if (typeof q[k] !== 'string' || !q[k].trim()) err(file, `${where}: thiếu "${k}"`);
    }
    if (typeof q.id === 'string') {
      if (seenIds.has(q.id)) err(file, `${where}: id bị trùng`);
      seenIds.add(q.id);
    }
    if (!LEVELS.includes(q.level)) err(file, `${where}: "level" phải là nho / hieu / van-dung`);
    if (partNumbers.size > 0 && !partNumbers.has(q.part)) {
      err(file, `${where}: "part" phải là một trong các số phần đã khai báo trong "parts"`);
    }
    if (q.article !== undefined && typeof q.article !== 'string') err(file, `${where}: "article" phải là chuỗi`);

    const opts = Array.isArray(q.options) ? q.options : [];
    if (opts.length !== 4) err(file, `${where}: cần đúng 4 phương án (đang có ${opts.length})`);
    const ids = opts.map((o) => o?.id);
    if (opts.some((o) => !LETTERS.includes(o?.id) || typeof o?.text !== 'string' || !o.text.trim())) {
      err(file, `${where}: mỗi phương án cần "id" (A–D) và "text"`);
      return;
    }
    if (new Set(ids).size !== ids.length) err(file, `${where}: id phương án bị trùng`);
    if (!ids.includes(q.correctAnswer)) {
      err(file, `${where}: correctAnswer "${q.correctAnswer}" không có trong options`);
      return;
    }

    // Kho phương án sai (extraDistractors): app lấy ngẫu nhiên 3 phương án sai từ 3 phương án sai gốc + kho.
    let extra = [];
    if (q.extraDistractors !== undefined) {
      if (!Array.isArray(q.extraDistractors) || q.extraDistractors.some((t) => typeof t !== 'string' || !t.trim())) {
        err(file, `${where}: "extraDistractors" phải là mảng chuỗi không rỗng`);
      } else extra = q.extraDistractors;
    }
    const correctText = opts.find((o) => o.id === q.correctAnswer).text;
    const wrongTexts = [...opts.filter((o) => o.id !== q.correctAnswer).map((o) => o.text), ...extra];
    const norm = [correctText, ...wrongTexts].map((t) => t.trim().toLowerCase());
    if (new Set(norm).size !== norm.length) err(file, `${where}: phương án bị trùng (tính cả kho extraDistractors)`);

    // Rule 2: độ dài phương án đồng đều (xét mọi phương án có thể hiện); phương án đúng không hay là dài nhất.
    const lens = [correctText, ...wrongTexts].map((t) => len(t));
    const max = Math.max(...lens);
    const min = Math.min(...lens);
    if (min / max < 0.7 && max - min > 5) {
      err(file, `${where}: phương án ngắn nhất (${min} ký tự) < 70% phương án dài nhất (${max} ký tự)${extra.length ? ' — tính cả kho' : ''}`);
    }
    // Xác suất phương án đúng là phương án dài nhất duy nhất trong 3 phương án sai được rút (không có kho: 0 hoặc 1).
    const correctLen = lens[0];
    const c3 = (k) => (k * (k - 1) * (k - 2)) / 6;
    const pLongest = c3(lens.slice(1).filter((l) => l < correctLen).length) / c3(wrongTexts.length);

    // Rule 5 — câu có kho thì không dùng "Cả A và B…" (phương án được nhắc tới có thể không hiện).
    const allOfOpt = opts.find((o) => ALL_OF_RE.test(o.text));
    if (extra.length && [correctText, ...wrongTexts].some((t) => ALL_OF_RE.test(t))) {
      err(file, `${where}: câu có kho phương án sai không được dùng "Tất cả / Cả A và B…"`);
    }

    // Rule 6
    const stem = q.question ?? '';
    let neg = NEG_UPPER_RE.test(stem);
    if (!neg && NEG_LOWER_RE.test(stem)) {
      err(file, `${where}: câu phủ định phải viết HOA từ phủ định (KHÔNG, SAI, NGOẠI TRỪ)`);
      neg = true;
    }

    infos.push({
      answer: q.correctAnswer,
      longest: pLongest,
      pool: extra.length > 0,
      allOf: !!allOfOpt,
      allOfCorrect: !!allOfOpt && allOfOpt.id === q.correctAnswer,
      neg,
      level: q.level,
      part: q.part,
    });
  });

  const rows = [summarize(file, c.id ?? '?', c.status ?? '?', c.questions.length, c.essays.length, infos)];
  if (partNumbers.size > 0) {
    for (const p of [...partNumbers].sort((a, b) => a - b)) {
      const sub = infos.filter((x) => x.part === p);
      const n = c.questions.filter((q) => q?.part === p).length;
      rows.push(summarize(`${file} [phần ${p}]`, `  └ phần ${p}`, n ? 'có câu' : 'chưa soạn', n, 0, sub));
    }
  }
  return rows;
}

/** Áp dụng các quy tắc tổng hợp (Rule 1, 2-tỉ lệ, 5, 6, mức độ) cho một nhóm câu. */
function summarize(file, id, status, total, essays, infos) {
  const n = infos.length;
  const answers = infos.map((x) => x.answer);
  const dist = Object.fromEntries(LETTERS.map((l) => [l, answers.filter((a) => a === l).length]));
  const longestCorrect = infos.reduce((s, x) => s + x.longest, 0); // kỳ vọng (câu có kho tính theo xác suất)
  const poolCount = infos.filter((x) => x.pool).length;
  const negCount = infos.filter((x) => x.neg).length;
  const allOfCount = infos.filter((x) => x.allOf).length;
  const allOfCorrect = infos.filter((x) => x.allOfCorrect).length;
  const levels = { nho: 0, hieu: 0, 'van-dung': 0 };
  infos.forEach((x) => levels[x.level] !== undefined && levels[x.level]++);

  if (n > 0) {
    // Rule 1: mỗi chữ 22–28% (làm tròn theo số câu), không 3 câu liền cùng chữ.
    const lo = Math.round(0.22 * n);
    const hi = Math.round(0.28 * n);
    for (const l of LETTERS) {
      if (dist[l] < lo || dist[l] > hi) {
        err(file, `đáp án ${l} chiếm ${dist[l]}/${n} câu (${pct(dist[l], n)}%) — cần từ ${lo} đến ${hi} câu (22–28%)`);
      }
    }
    for (let i = 2; i < answers.length; i++) {
      if (answers[i] === answers[i - 1] && answers[i] === answers[i - 2]) {
        err(file, `3 câu liền nhau có cùng đáp án ${answers[i]} (câu thứ ${i - 1}, ${i}, ${i + 1})`);
      }
    }
    if (longestCorrect / n > 0.3) {
      err(file, `phương án đúng là phương án dài nhất ở ${Math.round(longestCorrect)}/${n} câu (${pct(longestCorrect, n)}%) — tối đa 30%`);
    }
    if (allOfCount / n > 0.05) {
      err(file, `có ${allOfCount}/${n} câu dùng "Tất cả đều đúng / Cả A và B" (${pct(allOfCount, n)}%) — tối đa 5%`);
    }
    if (allOfCount >= 2 && allOfCorrect === allOfCount) {
      err(file, `phương án "Tất cả đều đúng / Cả A và B" luôn là đáp án đúng (${allOfCount}/${allOfCount}) — phải có câu nó sai`);
    }
    if (negCount / n > 0.15) {
      err(file, `có ${negCount}/${n} câu phủ định (${pct(negCount, n)}%) — tối đa 15%`);
    }
    if (n >= 20) {
      const [pn, ph, pv] = [levels.nho, levels.hieu, levels['van-dung']].map((x) => pct(x, n));
      if (Math.abs(pn - 50) > 15 || Math.abs(ph - 30) > 15 || Math.abs(pv - 20) > 12) {
        warn(file, `tỉ lệ mức độ Nhớ/Hiểu/Vận dụng = ${pn}/${ph}/${pv}% (mục tiêu ~50/30/20)`);
      }
    }
  }

  return {
    file,
    id,
    status,
    n: total,
    dist: n ? LETTERS.map((l) => `${l}${pct(dist[l], n)}`).join(' ') : '—',
    longest: n ? `${pct(longestCorrect, n)}%` : '—',
    neg: n ? `${negCount} (${pct(negCount, n)}%)` : '—',
    allOf: n ? `${allOfCount}` : '—',
    levels: n ? `${levels.nho}/${levels.hieu}/${levels['van-dung']}` : '—',
    pool: n ? `${poolCount}` : '—',
    essays,
  };
}

function checkRoadmap() {
  const file = 'src/data/roadmap.md';
  let r;
  try {
    r = JSON.parse(readFileSync(join(root, file), 'utf8'));
  } catch (e) {
    err(file, `JSON không hợp lệ hoặc không đọc được: ${e.message}`);
    return;
  }
  if (!Array.isArray(r.deadlines) || !Array.isArray(r.days)) return err(file, 'cần mảng "deadlines" và "days"');
  r.deadlines.forEach((d, i) => {
    if (typeof d?.label !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(d?.date ?? '')) {
      err(file, `deadlines[${i}] cần "label" và "date" dạng YYYY-MM-DD`);
    }
  });
  const ids = new Set();
  r.days.forEach((d, i) => {
    if (typeof d?.id !== 'string' || typeof d?.name !== 'string' || !Array.isArray(d?.tasks)) {
      return err(file, `days[${i}] cần "id", "name", "tasks"`);
    }
    d.tasks.forEach((t, j) => {
      if (typeof t?.id !== 'string' || typeof t?.text !== 'string') err(file, `days[${i}].tasks[${j}] cần "id", "text"`);
      else if (ids.has(t.id)) err(file, `task id "${t.id}" bị trùng`);
      else ids.add(t.id);
    });
  });
}

// ── Chạy ──
const seenIds = new Set();
const rows = [];
for (const name of readdirSync(chaptersDir).filter((f) => f.endsWith('.md')).sort()) {
  const file = `src/data/chapters/${name}`;
  let data;
  try {
    data = JSON.parse(readFileSync(join(chaptersDir, name), 'utf8'));
  } catch (e) {
    err(file, `JSON không hợp lệ: ${e.message}`);
    continue;
  }
  rows.push(...checkChapter(file, data, seenIds));
}
checkRoadmap();

const cols = [
  ['id', 'Chương'],
  ['status', 'Trạng thái'],
  ['n', 'Số câu'],
  ['dist', 'Phân bố đáp án %'],
  ['longest', 'Đúng=dài nhất'],
  ['neg', 'Phủ định'],
  ['allOf', '"Tất cả"'],
  ['levels', 'Nhớ/Hiểu/VD'],
  ['pool', 'Có kho PA sai'],
  ['essays', 'Tự luận'],
];
const widths = cols.map(([k, h]) => Math.max(len(h), ...rows.map((r) => len(String(r[k])))));
const line = (cells) => cells.map((c, i) => String(c).padEnd(widths[i])).join(' | ');
console.log('\n' + line(cols.map((c) => c[1])));
console.log(widths.map((w) => '-'.repeat(w)).join('-|-'));
for (const r of rows) console.log(line(cols.map(([k]) => r[k])));
const chapterRows = rows.filter((r) => !r.id.startsWith('  '));
const total = chapterRows.reduce((s, r) => s + r.n, 0);
const essays = rows.reduce((s, r) => s + r.essays, 0);
console.log(`\nTổng: ${chapterRows.length} chương, ${total} câu trắc nghiệm, ${essays} đề tự luận/phỏng vấn.`);

if (warnings.length) {
  console.log(`\nCẢNH BÁO (${warnings.length}):`);
  warnings.forEach((w) => console.log('  - ' + w));
}
if (errors.length) {
  console.log(`\nLỖI (${errors.length}):`);
  errors.forEach((e) => console.log('  ✗ ' + e));
  process.exit(1);
}
console.log('\n✓ Dữ liệu hợp lệ.');
