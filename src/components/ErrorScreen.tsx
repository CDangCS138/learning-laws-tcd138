import type { DataError } from '../types';

export default function ErrorScreen({ errors }: { errors: DataError[] }) {
  const byFile = new Map<string, string[]>();
  for (const e of errors) byFile.set(e.file, [...(byFile.get(e.file) ?? []), e.message]);

  return (
    <div className="error-screen">
      <h1>Dữ liệu câu hỏi bị lỗi</h1>
      <p>
        Ứng dụng không thể nạp dữ liệu vì các lỗi dưới đây. Hãy sửa file tương ứng (hoặc nhờ AI sửa), sau đó chạy{' '}
        <code>npm run check-data</code> để kiểm tra lại.
      </p>
      {[...byFile.entries()].map(([file, messages]) => (
        <div className="card" key={file}>
          <h3>{file}</h3>
          <ul>
            {messages.map((m, i) => (
              <li key={i}>{m}</li>
            ))}
          </ul>
        </div>
      ))}
    </div>
  );
}
