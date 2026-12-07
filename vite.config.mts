import { defineConfig, type Plugin } from 'vite';
import react from '@vitejs/plugin-react';
import { handleProgress } from './scripts/progress-store.mjs';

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

// Lưu tiến trình học vào tien-trinh/progress.json (chỉ khi chạy `npm run dev:web` / `npm run dev`).
// Dùng chung scripts/progress-store.mjs với scripts/serve.mjs (`npm run app`).
const progressFile: Plugin = {
  name: 'progress-file',
  apply: 'serve',
  configureServer(server) {
    const root = server.config.root;
    server.middlewares.use('/__progress', (req, res) => handleProgress(root, req, res));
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
