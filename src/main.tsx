import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import App from './App';
import './styles.css';
import { initFileSync } from './utils/progressFile';
import { initStorageSync, isProjectSync } from './utils/storage';

// Nạp tiến trình từ tien-trinh/progress.json (khi mở qua `npm run app` / dev server);
// mở bằng file:// thì dùng file tiến trình người học đã chọn (nếu có). Xong mới hiển thị app.
initStorageSync()
  .then(() => (isProjectSync() ? undefined : initFileSync()))
  .finally(() => {
    createRoot(document.getElementById('root')!).render(
      <StrictMode>
        <App />
      </StrictMode>,
    );
  });
