import { defineConfig, type Plugin } from 'vite';
import react from '@vitejs/plugin-react';
import fs from 'node:fs';
import path from 'node:path';

// Bản Electron: thêm Content-Security-Policy khi build (bản dev cần script nội tuyến của React Refresh).
const cspOnBuild: Plugin = {
  name: 'csp-on-build',
  apply: 'build',
  transformIndexHtml(html) {
    const csp =
      "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:";
    return html.replace(
      '<meta charset="UTF-8" />',
      `<meta charset="UTF-8" />\n    <meta http-equiv="Content-Security-Policy" content="${csp}" />`,
    );
  },
};

// Bản web: nhúng toàn bộ JS + CSS vào một file index.html duy nhất,
// mở trực tiếp bằng trình duyệt (file://) hoặc đưa lên hosting tĩnh bất kỳ.
const singleFile: Plugin = {
  name: 'single-file',
  apply: 'build',
  enforce: 'post',
  generateBundle(_options, bundle) {
    const html = Object.values(bundle).find((f) => f.fileName === 'index.html');
    if (!html || html.type !== 'asset') return;
    let source = String(html.source);
    for (const [name, file] of Object.entries(bundle)) {
      if (file.type === 'chunk' && file.isEntry) {
        const tag = new RegExp(`<script[^>]*src="[^"]*${file.fileName}"[^>]*></script>`);
        const code = file.code.replace(/<\/script/gi, '<\\/script');
        source = source.replace(tag, () => `<script type="module">\n${code}\n</script>`);
        delete bundle[name];
      } else if (file.type === 'asset' && file.fileName.endsWith('.css')) {
        const tag = new RegExp(`<link[^>]*href="[^"]*${file.fileName}"[^>]*>`);
        source = source.replace(tag, () => `<style>\n${String(file.source)}\n</style>`);
        delete bundle[name];
      }
    }
    html.source = source;
  },
};

// Lưu tiến trình học vào src/data/progress.json (chỉ khi chạy `npm run dev:web` / `npm run dev`).
// Không phải backend: chỉ là middleware của dev server ghi một file JSON cố định, để commit lên git và dùng ở máy khác.
const progressFile: Plugin = {
  name: 'progress-file',
  apply: 'serve',
  configureServer(server) {
    const file = path.resolve(server.config.root, 'src/data/progress.json');
    server.middlewares.use('/__progress', (req, res) => {
      res.setHeader('Content-Type', 'application/json; charset=utf-8');
      const origin = req.headers.origin;
      if (origin && new URL(origin).host !== req.headers.host) {
        res.statusCode = 403;
        res.end('{"error":"origin"}');
        return;
      }
      if (req.method === 'GET') {
        try {
          res.end(fs.readFileSync(file, 'utf-8'));
        } catch {
          res.end('{}');
        }
        return;
      }
      if (req.method === 'POST') {
        const chunks: Buffer[] = [];
        let size = 0;
        req.on('data', (c: Buffer) => {
          size += c.length;
          if (size <= 4_000_000) chunks.push(c);
        });
        req.on('end', () => {
          try {
            if (size > 4_000_000) throw new Error('quá lớn');
            const obj = JSON.parse(Buffer.concat(chunks).toString('utf-8'));
            if (typeof obj !== 'object' || obj === null || Array.isArray(obj)) throw new Error('không phải đối tượng');
            const sorted = Object.fromEntries(Object.keys(obj).sort().map((k) => [k, obj[k]]));
            fs.writeFileSync(file, JSON.stringify(sorted, null, 2) + '\n', 'utf-8');
            res.end('{"ok":true}');
          } catch (e) {
            res.statusCode = 400;
            res.end(JSON.stringify({ error: String((e as Error).message) }));
          }
        });
        return;
      }
      res.statusCode = 405;
      res.end('{}');
    });
  },
};

export default defineConfig(({ mode }) => {
  const web = mode === 'web';
  return {
    base: './',
    plugins: [react(), progressFile, web ? singleFile : cspOnBuild],
    server: {
      host: '127.0.0.1',
      port: 5173,
      strictPort: true,
    },
    build: {
      outDir: web ? 'dist-web' : 'dist',
      emptyOutDir: true,
      modulePreload: false,
      assetsInlineLimit: 100_000_000,
    },
  };
});
