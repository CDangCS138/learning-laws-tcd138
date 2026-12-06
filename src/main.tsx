import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import App from './App';
import './styles.css';
import { initStorageSync } from './utils/storage';

// Nạp tiến trình từ src/data/progress.json (nếu có dev server) rồi mới hiển thị app.
initStorageSync().finally(() => {
  createRoot(document.getElementById('root')!).render(
    <StrictMode>
      <App />
    </StrictMode>,
  );
});
