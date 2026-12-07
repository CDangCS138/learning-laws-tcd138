#!/bin/bash
# Bấm đúp để mở app ôn thi. Tiến trình tự lưu vào tien-trinh/progress.json. Đóng cửa sổ này = tắt app.
cd "$(dirname "$0")" || exit 1
node scripts/serve.mjs
