import type { ReactNode } from 'react';

export function openExternal(url: string): void {
  if (!/^https?:\/\//i.test(url)) return;
  if (window.api) void window.api.openExternal(url);
  else window.open(url, '_blank', 'noopener'); // chạy bằng trình duyệt (npm run dev:web)
}

export default function ExternalLink({ url, children }: { url: string; children: ReactNode }) {
  return (
    <button type="button" className="btn link-btn" onClick={() => openExternal(url)} title={url}>
      {children}
    </button>
  );
}
