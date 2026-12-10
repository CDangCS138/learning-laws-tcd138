# Ôn thi viên chức — Quản trị công sở (THPT Võ Văn Kiệt, Cà Mau 2026)

App ôn thi offline: React 19 + TypeScript + Vite 8, CSS thuần, không backend. Dữ liệu câu hỏi là JSON thô trong file `.md`.
Trả lời người dùng bằng **tiếng Việt**, ngắn gọn.

## Lệnh hay dùng
- `npm run app` hoặc bấm đúp `Mo-app-on-thi.command` → http://127.0.0.1:5174, **cách người dùng mở app hằng ngày**: phục vụ `dist-web/index.html`, tiến trình tự lưu vào `tien-trinh/progress.json` (+ sao lưu mỗi ngày ở `tien-trinh/sao-luu/`, giữ 30 bản). Code: `scripts/serve.mjs`, `scripts/progress-store.mjs`.
- `npm run dev:web` → http://localhost:5173 (xem thử; cũng lưu vào `tien-trinh/progress.json`)
- `npm run build:web` → `dist-web/index.html` (mở thẳng bằng file://). **Luôn dùng bản web, KHÔNG build Electron/exe.**
- `npm run check-data` → kiểm tra dữ liệu (chạy sau mỗi lần sửa câu hỏi, phải ra "✓ Dữ liệu hợp lệ").

## Cấu trúc
- `src/data/chapters/chuong-XX.md` — dữ liệu từng chương; `chuong-01b-nd259.md` = bộ câu hỏi NĐ 259 theo từng điều (có `parts`).
- `sources/chuong-01/259_2026_ND-CP.md` — văn bản NĐ 259/2026 (nguồn DUY NHẤT, không dùng trí nhớ).
- `sources/chuong-01/prompt_sinh_cau_hoi_ND259.md` — prompt + **bảng đánh giá mức độ cần thiết & số câu từng điều** (cuối file).
- `content/STEP_LOG.md` — nhật ký tiến độ. Đọc file này đầu tiên để biết đang ở bước nào.
- `tools/nd259/` — script sinh câu hỏi: `lib.py` (ghép câu + cân đáp án A/B/C/D, `lencheck`), `part1.py`, `part2.py` (mẫu).
- `src/data/chapters/chuong-02.md` — Luật Viên chức 129/2025 (3 phần, 142 câu, **phong cách v2: mọi câu có kho phương án sai**); nguồn `sources/chuong-02/129_2025_QH15.md`; script `tools/luatvc/part1–3.py` + `compare.py` (dùng `lib.py` với `law='Luật Viên chức 129/2025/QH15'`). Sinh lại cả chương: đặt `questions=[]`, `keyPoints=[]`, bỏ `comparisons` rồi chạy part1→3 và compare.py. Mỗi phần có `prev` riêng nên sau khi sinh nhớ chạy check-data để bắt 3 câu liền cùng chữ ở chỗ nối hai phần (đổi `seed` nếu bị). Bản v1 (116 câu, 4 phương án cố định) lưu ở `content/chuong-02-v1/`.
- `src/data/chapters/chuong-03.md` — 6 phần (Luật Nhà giáo, NĐ 93, Điều lệ trường TT 15, NQ 71, NQ 248, Luật 123), 161 câu v2; nguồn `sources/chuong-03/`; script `tools/ch3/part1–6.py` + `compare.py`. "Điều N" lặp giữa các văn bản nên bảng so sánh gắn theo `(part, article[, từ khóa])`; nhãn `article` của NQ 71 không chứa chữ số (ChapterPage tách số từ nhãn). Sinh lại: `questions=[]`, `keyPoints=[]`, bỏ `comparisons`, chạy part1→6 rồi compare.py.
- `src/data/chapters/chuong-04.md` — 5 phần (Luật TSC ×2, NĐ 186/286, CSVC THPT TT 13/23 + phòng học bộ môn VBHN 04, thư viện TT 16/2022), 124 câu v2; nguồn `sources/chuong-04/`; script `tools/ch4/part1–5.py` + `compare.py` (part4 gọi `append_items` 2 lần vì 2 văn bản). Mức vận dụng ghi `'van-dung'` (không phải `'vd'`). Sinh lại: `questions=[]`, `keyPoints=[]`, bỏ `comparisons`, chạy part1→5 rồi compare.py.
- `samples/STYLE_GUIDE.md` — văn phong câu hỏi.

## Lệnh "next 259" (soạn phần tiếp theo của bộ NĐ 259) — làm đúng thế này, KHÔNG đọc lại cả dự án
1. Đọc `content/STEP_LOG.md` (bảng "ND259") → biết phần kế tiếp.
2. Đọc `sources/chuong-01/prompt_sinh_cau_hoi_ND259.md`: phần "PROMPT" và **bảng cuối file** (số câu từng điều).
3. Đọc ĐÚNG các điều của phần đó trong `259_2026_ND-CP.md` (dùng Grep `^\*\*Điều` để lấy số dòng rồi Read đoạn).
4. Kiểm tra trùng với `src/data/chapters/chuong-01.md` (40 câu: số vòng/60 câu/180 phút/30+15 phút phỏng vấn/50%/70-30/không bảo lưu/ưu tiên 5 – 2,5 điểm/05–07 thành viên HĐTD/30 ngày hoàn thiện hồ sơ…). Hỏi góc khác hoặc bỏ.
5. Viết `tools/nd259/partN.py` theo mẫu `part2.py` (tuple: level, điều, nguồn, câu hỏi, đáp án đúng, [3 nhiễu], giải thích). Chạy `python tools/nd259/partN.py src/data/chapters/chuong-01b-nd259.md` từ gốc dự án. Muốn bổ sung câu vào phần đã có thì dùng lại `append_items` (id nối tiếp, `counts=` để cân đáp án).
   Sao lưu file dữ liệu trước khi chạy; nếu phải sinh lại thì khôi phục bản sao lưu (script từ chối câu trùng).
6. `python -c "import partN; from lib import lencheck; lencheck(partN.Q)"` (trong `tools/nd259`) để thấy phương án lệch độ dài trước khi chạy check-data.
7. `npm run check-data` → sửa tới khi sạch (cả hàng "└ phần N").
8. Tự rà từng đáp án với văn bản luật. Không chắc → bỏ. Giải thích chỉ trích từ nguồn.
9. Cập nhật STEP_LOG (số câu, phân bố A/B/C/D, nhớ/hiểu/VD, ngày), `npm run build:web`.
10. Báo cáo tiếng Việt: số câu, điều đã phủ, điều hỏi ít và vì sao; kết thúc bằng "Làm xong Phần N trong app thì nhắn: next 259". Sau Phần 7 đặt `"status": "da-soan"`.

## Quy tắc câu hỏi (check-data kiểm tra tự động, tính cả theo từng phần)
- Mỗi chữ A/B/C/D chiếm 22–28% đáp án; không có 3 câu liền cùng chữ (lib.py tự cân).
- Phương án ngắn nhất ≥ 70% phương án dài nhất (trừ khi chênh ≤ 5 ký tự; tính cả kho); đáp án đúng là phương án dài nhất ≤ 30% số câu (câu có kho tính theo xác suất khi rút 3; nhắm ~10–20%) và cũng không hay là ngắn nhất.
- **Kho phương án sai (v2, `samples/STYLE_GUIDE.md` mục 8)**: tuple có 5–8 nhiễu → 3 cái đầu vào `options`, còn lại vào `extraDistractors`; app rút ngẫu nhiên 3 mỗi lần hiện. Mọi nhiễu phải SAI chắc chắn theo văn bản (không đúng một phần, không tập con, không đồng nghĩa). Câu có kho không được dùng "Tất cả / Cả A và B". `lencheck` in `p=` = xác suất đáp án đúng dài nhất.
- "Tất cả/Cả A và B…" ≤ 5% — regex bắt cả "Cả hai…", "Cả C và D…": tránh mở đầu phương án bằng "Cả".
- Câu phủ định ≤ 15%, viết HOA chữ KHÔNG; đừng dùng "không thuộc", "không phải là" chữ thường.
- Mức: ~50% nhớ / 30% hiểu / 20% vận dụng (vận dụng đặt trong bối cảnh trường THPT, vị trí Quản trị công sở).
- Explanation: trích ngắn ý luật + vì sao nhiễu sai. `source`: "NĐ 259/2026/NĐ-CP, Điều X khoản Y (điểm z)". Mỗi câu có `part` và `article`.
- Nhiễu lấy từ con số/chủ thể có thật ở điều khác; tránh nhiễu có thể đúng theo cách hiểu khác (vd. "cơ quan quản lý" vs "cơ quan có thẩm quyền tuyển dụng").

## Bảng so sánh (compare)
- Chương có khối `comparisons: [{id, title, columns, rows, note?}]` (ô đầu mỗi hàng = tên tiêu chí; mỗi hàng đúng bằng số cột). Câu hỏi tham chiếu bằng `compare: [id…]`; bảng hiện sau khi trả lời và ở trang chương.
- Chương 1B: định nghĩa trong `tools/nd259/compare.py` (gắn theo `article`); sửa/thêm bảng rồi chạy `python tools/nd259/compare.py src/data/chapters/chuong-01b-nd259.md` (chạy lại an toàn). Sau mỗi lần "next 259" nên chạy lại để câu mới được gắn bảng, và thêm bảng mới cho các điều mới (Phần 6–7: thôi việc, nghỉ hưu, đào tạo/đền bù…). Nội dung bảng chỉ lấy từ văn bản NĐ 259.

## Ghi chú kỹ thuật
- Tiến trình làm dở được lưu localStorage (`progress`, `exam`, `route`) để khôi phục sau khi tải lại trang.
- Mở bằng file:// thì không có server: `src/utils/progressFile.ts` + ô "💾 Lưu tiến trình" (`ProgressFileBox`) cho chọn file .json để tự ghi (Chrome/Edge) hoặc Xuất/Nhập. Khi chạy qua server, ô này chỉ báo trạng thái lưu vào dự án.
- localStorage prefix `onthi-qtcs:`; thống kê theo phần dùng key `${chapterId}#p${part}`.
- Chương order 1.5 hiển thị "1B" (`chapterLabel` trong `src/utils/quiz.ts`). Thi thử Vòng 1 lấy chương 1, 1B, 2, 3.
- Chương 2 đã soạn (08/12/2026), Chương 3 và Chương 4 đã soạn (10/12/2026). "next step" tiếp theo = Chương 5 (Đấu thầu); cần `sources/chuong-05/` (xem STEP_LOG). Nếu văn bản có link tải trực tiếp (PDF/Word) thì có thể tự tải về `sources/chuong-XX/` rồi chuyển sang .md để tra cứu.
