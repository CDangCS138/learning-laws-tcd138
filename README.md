# Ôn thi viên chức — Quản trị công sở (Trường THPT Võ Văn Kiệt, Cà Mau 2026)

Ứng dụng máy tính chạy **offline** để ôn thi viên chức vị trí *Chuyên viên về quản trị công sở* (mã ngạch 01.003): đọc tài liệu theo chương, làm trắc nghiệm, ôn câu sai, thi thử Vòng 1 có bấm giờ, luyện bài viết và phỏng vấn Vòng 2, theo dõi lộ trình 1 tuần.

Không có máy chủ, không đăng nhập, không gửi dữ liệu đi đâu. Tiến độ (câu sai, điểm, lộ trình, bản nháp tự luận) lưu trong máy (localStorage).

## 1. Cài đặt (một lần)

Cần **Node.js 20 trở lên** (https://nodejs.org).

```bash
npm install
```

## 2. Chạy khi đang phát triển

```bash
npm run dev        # mở Vite + cửa sổ Electron, sửa code/dữ liệu là tự tải lại
npm run dev:web    # chỉ chạy giao diện trên trình duyệt: http://127.0.0.1:5173
```

## 3. Build bản web (khuyên dùng)

```bash
npm run build:web
```

Lệnh này kiểm tra dữ liệu rồi tạo **một file duy nhất** `dist-web/index.html` (đã nhúng sẵn JS + CSS). Mở file đó bằng Chrome/Edge là dùng được ngay, không cần cài đặt hay chạy server; cũng có thể chép sang máy khác/USB hoặc đưa lên hosting tĩnh bất kỳ. Tiến độ học lưu trong trình duyệt (localStorage) — mở bằng cùng trình duyệt, cùng đường dẫn file thì tiến độ được giữ.

Xem thử qua server cục bộ: `npm run preview:web`.

## 3b. (Tùy chọn) Đóng gói file cài đặt .exe (Windows)

```bash
npm run dist
```

Lệnh này kiểm tra dữ liệu → build → tạo bộ cài NSIS trong thư mục `release/` (ví dụ `release/On thi vien chuc QTCS Setup 1.0.0.exe`). Chạy file đó để cài như phần mềm bình thường.

Chạy thử bản build mà không cần cài: `npm start`.

## 4. Quy trình soạn câu hỏi theo từng bước ("next step")

Câu hỏi được soạn **từng chương một**, theo file `ban_giao_vscode_app_on_thi.md` (Phần B, C, D).

1. Học xong chương hiện tại trong app.
2. Nếu chương tiếp theo cần văn bản pháp luật: tải theo link trong app (trang Chương → "Tài liệu cần học trước") hoặc Phần C, lưu vào `sources/chuong-XX/` (ví dụ `sources/chuong-02/`).
3. Nhắn cho AI trong VS Code: **`next step`**.
4. AI đọc `content/STEP_LOG.md`, soạn câu hỏi cho đúng một chương vào `src/data/chapters/chuong-XX.md`, chạy `npm run check-data`, cập nhật STEP_LOG.
5. Mở lại app (hoặc app tự tải lại nếu đang `npm run dev`) — chương mới đã có câu hỏi.

Yêu cầu khác (ví dụ "thêm 20 câu chương 2") thì AI chỉ làm đúng việc đó.

## 5. Thêm / sửa câu hỏi bằng tay

Mỗi chương là một file `src/data/chapters/chuong-XX.md`, nội dung là **JSON thuần** (không có khung markdown):

```json
{
  "id": "c02", "order": 2, "status": "da-soan",
  "round": "Vòng 1", "day": "Ngày 2 — T2 07/12",
  "title": "…", "summary": "…",
  "studyLinks": [ { "title": "…", "url": "https://…", "note": "…" } ],
  "keyPoints": [ "…" ],
  "questions": [
    {
      "id": "c02-q001",
      "question": "Theo Luật Viên chức 2025, …?",
      "options": [
        { "id": "A", "text": "…" }, { "id": "B", "text": "…" },
        { "id": "C", "text": "…" }, { "id": "D", "text": "…" }
      ],
      "correctAnswer": "B",
      "extraDistractors": [ "…", "…" ],
      "explanation": "Vì sao B đúng (1–3 câu).",
      "source": "Luật Viên chức 129/2025/QH15, khoản 1 Điều …",
      "level": "nho"
    }
  ],
  "essays": [
    { "id": "c07-e001", "type": "viet", "title": "…", "prompt": "…", "outline": "…" }
  ]
}
```

- `status`: `da-soan` (đã soạn) hoặc `chua-soan` (app hiện "Chưa soạn câu hỏi — nhắn 'next step' cho AI").
- `extraDistractors` (không bắt buộc): kho phương án sai bổ sung; mỗi lần hiện câu app rút ngẫu nhiên 3 phương án sai trong (3 phương án sai của `options` + kho), nên người học phải nhớ nội dung chứ không nhớ mặt phương án. Mọi phương án trong kho phải sai chắc chắn theo văn bản.
- `level`: `nho` / `hieu` / `van-dung`. `essays[].type`: `viet` (180 phút) / `phong-van` (30 phút).
- `id` câu hỏi phải **duy nhất** và **không nên đổi** sau khi đã học (danh sách câu sai lưu theo id).
- Thêm chương mới = thêm file `.md` mới vào `src/data/chapters/`, **không cần sửa code**.
- Lộ trình và hạn chót: `src/data/roadmap.md`.

Sau khi sửa, luôn chạy:

```bash
npm run check-data
```

Lệnh in bảng thống kê từng chương và báo lỗi nếu: JSON hỏng, trùng id, không đủ 4 phương án, `correctAnswer` không tồn tại, thiếu nguồn, phân bố đáp án A/B/C/D lệch khỏi 22–28% hoặc có 3 câu liền cùng đáp án, phương án chênh độ dài (ngắn nhất < 70% dài nhất, tính cả kho), phương án đúng là dài nhất ở hơn 30% số câu (câu có kho tính theo xác suất khi rút 3), kho trùng phương án hoặc có "Tất cả / Cả A và B", "Tất cả đều đúng" vượt 5% hoặc luôn đúng, câu phủ định vượt 15% hoặc không viết HOA. Nếu dữ liệu lỗi, app cũng hiện màn hình báo lỗi ghi rõ file và trường bị sai.

## 6. Sử dụng app

| Mục | Chức năng |
|---|---|
| **Trang chủ** | 7 chương theo thứ tự ngày học, số câu, điểm cao nhất, ô "Đã đọc tài liệu"; đếm ngược hạn nộp phiếu. |
| **Trang Chương** | 1) Tài liệu cần học trước (mở bằng trình duyệt) → 2) Ý chính cần nhớ → 3) "Tôi đã đọc xong" → 4) Làm trắc nghiệm chương. |
| **Trắc nghiệm** | Từng câu, phương án xáo trộn mỗi lần, chấm ngay, hiện giải thích + nguồn. Câu sai tự vào "Ôn câu sai". |
| **Ôn câu sai** | Làm lại các câu sai; trả lời đúng thì câu được bỏ khỏi danh sách. |
| **Thi thử** | "Vòng 1 (Chương 1–3)": 60 câu / 60 phút / đạt 50%, hoặc "Tổng hợp" tự chọn chương. Bấm giờ (bật/tắt), lưới câu chưa làm, hết giờ tự nộp, xem lại toàn bộ bài. |
| **Tự luận & phỏng vấn** | Bấm giờ 180'/30', viết nháp (tự lưu), xem dàn ý gợi ý. |
| **Lộ trình** | Danh sách việc theo ngày, đánh dấu hoàn thành, % tiến độ. |

**Phím tắt:** `1–4` hoặc `A–D` chọn đáp án · `Enter` sang câu tiếp / xác nhận.

## 7. Cấu trúc thư mục

```
electron/            main.ts (cửa sổ), preload.ts (API mở link an toàn duy nhất)
src/
  App.tsx, main.tsx, styles.css
  components/        Sidebar, QuestionView, PracticeSession, ConfirmBox, ErrorScreen, ExternalLink
  pages/             Home, Chapter, Quiz, Wrong, Exam, Essays, Roadmap
  data/chapters/     chuong-01.md … chuong-07.md   (JSON câu hỏi)
  data/roadmap.md    (JSON lộ trình)
  types/, utils/     kiểu dữ liệu, nạp + kiểm tra dữ liệu, localStorage, xáo trộn
scripts/check-data.mjs
samples/             đề mẫu + STYLE_GUIDE.md (phong cách ra đề)
sources/chuong-XX/   văn bản pháp luật dùng để soạn câu hỏi
content/STEP_LOG.md  nhật ký các bước "next step"
```
