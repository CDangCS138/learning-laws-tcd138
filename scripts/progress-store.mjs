// Lưu tiến trình học vào thư mục tien-trinh/ của dự án. Dùng chung cho:
//  - scripts/serve.mjs (mở app bằng "Mo-app-on-thi.command" / `npm run app`)
//  - plugin progress-file trong vite.config.mts (`npm run dev:web`)
// Mỗi lần ghi: ghi ra file tạm rồi đổi tên (không bao giờ để file dở dang).
// Lần ghi đầu tiên của mỗi ngày: chép bản cũ vào tien-trinh/sao-luu/progress-YYYY-MM-DD.json (giữ 30 bản).
import fs from 'node:fs';
import path from 'node:path';

const KEEP_BACKUPS = 30;
const MAX_BYTES = 4_000_000;

export function progressPaths(root) {
  const dir = path.join(root, 'tien-trinh');
  return { dir, file: path.join(dir, 'progress.json'), backups: path.join(dir, 'sao-luu') };
}

function today() {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
}

function backupIfNeeded(p) {
  if (!fs.existsSync(p.file)) return;
  const target = path.join(p.backups, `progress-${today()}.json`);
  if (fs.existsSync(target)) return;
  fs.mkdirSync(p.backups, { recursive: true });
  fs.copyFileSync(p.file, target);
  const old = fs
    .readdirSync(p.backups)
    .filter((f) => /^progress-\d{4}-\d{2}-\d{2}\.json$/.test(f))
    .sort();
  for (const f of old.slice(0, Math.max(0, old.length - KEEP_BACKUPS))) fs.unlinkSync(path.join(p.backups, f));
}

function save(p, obj) {
  fs.mkdirSync(p.dir, { recursive: true });
  backupIfNeeded(p);
  const sorted = Object.fromEntries(Object.keys(obj).sort().map((k) => [k, obj[k]]));
  const tmp = p.file + '.tmp';
  fs.writeFileSync(tmp, JSON.stringify(sorted, null, 2) + '\n', 'utf-8');
  fs.renameSync(tmp, p.file);
}

/** Xử lý GET/POST /__progress. */
export function handleProgress(root, req, res) {
  const p = progressPaths(root);
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'no-store');
  const origin = req.headers.origin;
  if (origin && new URL(origin).host !== req.headers.host) {
    res.statusCode = 403;
    res.end('{"error":"origin"}');
    return;
  }
  if (req.method === 'GET') {
    try {
      res.end(fs.readFileSync(p.file, 'utf-8'));
    } catch {
      res.end('{}');
    }
    return;
  }
  if (req.method === 'POST') {
    const chunks = [];
    let size = 0;
    req.on('data', (c) => {
      size += c.length;
      if (size <= MAX_BYTES) chunks.push(c);
    });
    req.on('end', () => {
      try {
        if (size > MAX_BYTES) throw new Error('quá lớn');
        const obj = JSON.parse(Buffer.concat(chunks).toString('utf-8'));
        if (typeof obj !== 'object' || obj === null || Array.isArray(obj)) throw new Error('không phải đối tượng');
        save(p, obj);
        res.end('{"ok":true}');
      } catch (e) {
        res.statusCode = 400;
        res.end(JSON.stringify({ error: String(e.message) }));
      }
    });
    return;
  }
  res.statusCode = 405;
  res.end('{}');
}
