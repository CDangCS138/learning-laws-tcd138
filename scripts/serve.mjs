// Mở app ôn thi và tự lưu tiến trình vào tien-trinh/progress.json của dự án.
// Chạy: bấm đúp "Mo-app-on-thi.command" (macOS) hoặc `npm run app`. Đóng cửa sổ Terminal = tắt.
// Không cần thư viện ngoài: chỉ phục vụ dist-web/index.html (bản build) và đường /__progress.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { exec } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { handleProgress, progressPaths } from './progress-store.mjs';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const HOST = '127.0.0.1';
const PORT = 5174;
const URL_APP = `http://${HOST}:${PORT}/`;
const page = path.join(root, 'dist-web', 'index.html');

function openBrowser() {
  const cmd = process.platform === 'darwin' ? 'open' : process.platform === 'win32' ? 'start ""' : 'xdg-open';
  exec(`${cmd} ${URL_APP}`);
}

const server = http.createServer((req, res) => {
  const url = new URL(req.url ?? '/', URL_APP);
  if (url.pathname === '/__progress') return handleProgress(root, req, res);
  if (url.pathname === '/' || url.pathname === '/index.html') {
    try {
      res.setHeader('Content-Type', 'text/html; charset=utf-8');
      res.setHeader('Cache-Control', 'no-store');
      res.end(fs.readFileSync(page));
    } catch {
      res.statusCode = 500;
      res.end('Chưa có bản build. Chạy: npm run build:web');
    }
    return;
  }
  res.statusCode = 404;
  res.end('Không có');
});

server.on('error', (e) => {
  if (e.code === 'EADDRINUSE') {
    console.log(`App đã chạy sẵn → mở ${URL_APP}`);
    if (!process.argv.includes('--no-open')) openBrowser();
    setTimeout(() => process.exit(0), 500);
  } else {
    console.error(e);
    process.exit(1);
  }
});

server.listen(PORT, HOST, () => {
  if (!fs.existsSync(page)) console.log('⚠ Chưa có dist-web/index.html — chạy: npm run build:web');
  console.log(`App ôn thi: ${URL_APP}`);
  console.log(`Tiến trình lưu tại: ${path.relative(root, progressPaths(root).file)} (sao lưu mỗi ngày trong tien-trinh/sao-luu/)`);
  console.log('Đóng cửa sổ này để tắt app.');
  if (!process.argv.includes('--no-open')) openBrowser();
});
