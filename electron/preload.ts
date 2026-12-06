import { contextBridge, ipcRenderer } from 'electron';

// API an toàn duy nhất cho giao diện: mở liên kết http/https bằng trình duyệt mặc định.
contextBridge.exposeInMainWorld('api', {
  openExternal: (url: string): Promise<boolean> => ipcRenderer.invoke('open-external', url),
});
