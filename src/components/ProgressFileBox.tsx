import { useRef, useState } from 'react';
import {
  createFile,
  exportFile,
  grantPermission,
  importFile,
  openFile,
  resolveConflict,
  unlinkFile,
  useFileStatus,
} from '../utils/progressFile';
import { useProjectSync } from '../utils/storage';

function time(t: number): string {
  const d = new Date(t);
  return `${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`;
}

/** Ô nhỏ cuối thanh bên: lưu tiến trình vào file .json trên máy. */
export default function ProgressFileBox() {
  const st = useFileStatus();
  const project = useProjectSync();
  const [more, setMore] = useState(false);
  const [err, setErr] = useState('');
  const input = useRef<HTMLInputElement>(null);

  const pick = (
    <div className="pf-actions">
      <button className="pf-btn" onClick={createFile} title="Chọn nơi lưu (nên để trong thư mục dự án)">
        Tạo file lưu
      </button>
      <button className="pf-btn" onClick={openFile} title="Dùng file tiến trình đã có, vd. từ máy khác">
        Mở file đã có
      </button>
    </div>
  );

  const manual = (
    <div className="pf-actions">
      <button className="pf-btn" onClick={exportFile}>
        Xuất file
      </button>
      <button className="pf-btn" onClick={() => input.current?.click()}>
        Nhập file
      </button>
      <input
        ref={input}
        type="file"
        accept=".json,application/json"
        hidden
        onChange={(e) => {
          const f = e.target.files?.[0];
          e.target.value = '';
          if (f) importFile(f).catch(() => setErr('File không phải file tiến trình hợp lệ.'));
        }}
      />
    </div>
  );

  let body;
  if (project.on) {
    body = project.failed ? (
      <div className="pf-line warn">
        ⚠ Không ghi được vào dự án — cửa sổ Terminal chạy app đã bị đóng? Mở lại "Mo-app-on-thi.command" rồi tải lại trang.
      </div>
    ) : (
      <div className="pf-line ok">
        ✓ Tự lưu vào <b>tien-trinh/progress.json</b>
        {project.savedAt ? ` · ${time(project.savedAt)}` : ''}
      </div>
    );
  } else switch (st.kind) {
    case 'unsupported':
      body = (
        <>
          <div className="pf-line">Trình duyệt này không tự ghi file được (dùng Chrome hoặc Edge để tự lưu).</div>
          {manual}
        </>
      );
      break;
    case 'none':
      body = (
        <>
          <div className="pf-line">Tiến trình mới chỉ nằm trong trình duyệt.</div>
          {pick}
        </>
      );
      break;
    case 'needs-permission':
      body = (
        <>
          <div className="pf-line warn">Chưa ghi vào {st.name}: trình duyệt cần bạn cho phép lại.</div>
          <div className="pf-actions">
            <button className="pf-btn primary" onClick={grantPermission}>
              Cho phép ghi file
            </button>
          </div>
        </>
      );
      break;
    case 'conflict':
      body = (
        <>
          <div className="pf-line warn">Tiến trình trong {st.name} và trong trình duyệt khác nhau. Giữ bản nào?</div>
          <div className="pf-actions">
            <button className="pf-btn primary" onClick={() => resolveConflict(true)}>
              Bản trong file
            </button>
            <button className="pf-btn" onClick={() => resolveConflict(false)}>
              Bản trình duyệt
            </button>
          </div>
        </>
      );
      break;
    case 'error':
      body = (
        <>
          <div className="pf-line warn">{st.message}</div>
          {pick}
        </>
      );
      break;
    case 'linked':
      body = (
        <>
          <div className="pf-line ok">
            ✓ Đang lưu vào <b>{st.name}</b>
            {st.savedAt ? ` · ${time(st.savedAt)}` : ''}
          </div>
          <button className="pf-link" onClick={() => setMore((m) => !m)}>
            {more ? 'Ẩn tùy chọn' : 'Tùy chọn…'}
          </button>
          {more && (
            <>
              {pick}
              <div className="pf-actions">
                <button className="pf-btn" onClick={exportFile}>
                  Xuất bản sao
                </button>
                <button className="pf-btn" onClick={unlinkFile}>
                  Ngừng lưu file
                </button>
              </div>
            </>
          )}
        </>
      );
      break;
  }

  return (
    <div className="pf-box">
      <div className="pf-title">💾 Lưu tiến trình</div>
      {body}
      {err && <div className="pf-line warn">{err}</div>}
    </div>
  );
}
