# Tiến trình học

- `progress.json` — tiến trình hiện tại (câu sai, điểm, bài làm dở, bản nháp tự luận…). App tự ghi mỗi khi có thay đổi.
- `sao-luu/progress-YYYY-MM-DD.json` — bản sao lưu đầu mỗi ngày (giữ 30 ngày gần nhất).

Mở app bằng `Mo-app-on-thi.command` (bấm đúp) hoặc `npm run app`.
Khôi phục một ngày cũ: tắt app, chép file trong `sao-luu/` đè lên `progress.json`, mở lại app.
