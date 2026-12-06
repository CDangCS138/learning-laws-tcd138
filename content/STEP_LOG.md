# STEP LOG — tiến độ soạn câu hỏi

> AI đọc file này mỗi lần nhận lệnh "next step" để biết chương tiếp theo (thứ tự Phần C: 1 → 7).

| Bước | Ngày | Chương | Trạng thái | Số câu TN | Phân bố A/B/C/D | Nhớ/Hiểu/VD | Tự luận | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| 1 | 05/12/2026 | Chương 1 — Kế hoạch tuyển dụng 2026 & NĐ 259/2026 | **Xong** | 40 (15 mồi + 25 mới) | 10/10/10/10 (25% mỗi chữ) | 20/11/9 | 0 | Đã dựng app, tạo stub Chương 2–7, viết `samples/STYLE_GUIDE.md`. Nguồn: `sources/chuong-01/` (Kế hoạch 1412/QĐ-SGDĐT, NĐ 259/2026/NĐ-CP). Đúng = dài nhất 10%, phủ định 1 câu, "Tất cả" 0. keyPoints 15 ý. `npm run check-data` đạt. |

## Bộ câu hỏi NĐ 259/2026 theo từng điều — Chương 1B (`src/data/chapters/chuong-01b-nd259.md`)

> Theo `sources/chuong-01/prompt_sinh_cau_hoi_ND259.md`. Nguồn duy nhất: `sources/chuong-01/259_2026_ND-CP.md`. Lệnh tiếp: "next 259".

| Phần | Ngày | Điều | Trạng thái | Số câu | Phân bố A/B/C/D | Nhớ/Hiểu/VD | Ghi chú |
|---|---|---|---|---|---|---|---|
| ND259 – Phần 1 | 05/12/2026 (+ bổ sung 06/12/2026) | Điều 1–10 | **Xong** | 64 (34 + 30 bổ sung) | 16/16/16/16 | 30/21/13 | Đúng = dài nhất 27%, phủ định 3. Lượt đầu 34 câu; bổ sung 30 câu (q035–q064) theo bảng mức độ cần thiết v2. App: thứ tự 1.5 → "1B", danh sách phần (Học/Thi từng phần), Thi thử Vòng 1 lấy các chương Vòng 1. |
| ND259 – Phần 2 | 06/12/2026 | Điều 11–16 | **Xong** | 58 | 15/15/14/14 (26/26/24/24%) | 26/20/12 | Đ11:18 Đ12:10 Đ13:6 Đ14:7 Đ15:13 Đ16:4. Đúng = dài nhất 29%, phủ định 3. Đã tránh trùng Chương 1 (60 câu/60 phút, 50%, 180 phút, 70–30, 30+15 phút, không bảo lưu…). |
| ND259 – Phần 3 | 06/12/2026 | Điều 17–23 | **Xong** | 60 | 15/15/15/15 (25% mỗi chữ) | 26/20/14 | Đ17:10 Đ18:18 Đ19:4 Đ20:14 Đ21:5 Đ22:2 Đ23:7. Đúng = dài nhất 25%, phủ định 1. Đã tránh trùng Chương 1 (30 ngày nhận Phiếu, thay đổi thông báo 1 lần/10 ngày, Vòng 1 ≤ 30 ngày, 15 ngày hoàn thiện hồ sơ, 03 ngày gửi hồ sơ, hợp đồng như quyết định tuyển dụng, ai yêu cầu cấp LLTP…) bằng cách hỏi góc khác. |
| ND259 – Phần 4 | 06/12/2026 | Điều 24–34 | **Xong** | 66 | 17/17/16/16 (26/26/24/24%) | 35/18/13 | Đ24:4 Đ25:14 Đ26:5 Đ27:12 Đ28:2 Đ29:6 Đ30:3 Đ31:9 Đ32:3 Đ33:5 Đ34:3. Đúng = dài nhất 26%, phủ định 1. Điều ★ (Đ28–34, viên chức quản lý) chỉ hỏi mốc, tỷ lệ, thẩm quyền, điều kiện chính. |
| ND259 – Phần 5 | 06/12/2026 | Điều 35–46 | **Xong** | 63 | 16/16/16/15 (25/25/25/24%) | 29/26/8 | Đ35:7 Đ36:1 Đ37:3 Đ38:4 Đ39:3 Đ40:1 Đ41:2 Đ42:8 Đ43:5 Đ44:1 Đ45:6 Đ46:22. Đúng = dài nhất 22%, phủ định 0. Đã rà từng đáp án với văn bản. Vận dụng chỉ 8 câu (13%) vì phần lớn là điều của viên chức quản lý. Bản sao lưu trước khi chạy: `content/chuong-01b-nd259.bak-p5.md`. |
| ND259 – Phần 6 | | Điều 47–54 | Chưa | (63) | | | Đ48:9 Đ51:10 Đ52:11 Đ53:9 Đ54:10 … |
| ND259 – Phần 7 | | Điều 55–63 + Phụ lục | Chưa | (55) | | | Đ62:20 (nhiều số liệu), Phụ lục:6 |

> Số câu từng điều lấy theo **bảng đánh giá mức độ cần thiết (v2)** ở cuối `sources/chuong-01/prompt_sinh_cau_hoi_ND259.md` (tổng 429 câu). Quy trình "next 259" nằm trong `CLAUDE.md`.

## Bảng so sánh (06/12/2026)
- Thêm khối `comparisons` + `compare` trong JSON; 14 bảng cho chương 1B (thi/xét tuyển, bài thi Vòng 2, điểm ưu tiên, Hội đồng tuyển dụng, tiếp nhận, thôi chức/từ chức/miễn nhiệm, bố trí sau thôi chức, bổ nhiệm lại/kéo dài, hội nghị bổ nhiệm lại, tạm đình chỉ ×2, bậc/vị trí/biệt phái, bổ nhiệm nguồn tại chỗ/nơi khác ×2); gắn vào 190/311 câu. Nguồn: `tools/nd259/compare.py`.

## Ghi chú
- Chưa có trong `sources/chuong-01/`: Thông báo tuyển dụng 2026 kèm phụ lục, Thông báo điều chỉnh chỉ tiêu (cuối 11/2026). Chưa soạn câu về chỉ tiêu cụ thể của từng trường; nếu bổ sung file thì có thể thêm câu.
- Đề mẫu có Hiến pháp/NQ 203, Luật TCCP, Luật TCCQĐP, Luật TC Quốc hội, Chỉ thị 29 — chưa thuộc chương nào (chờ người học quyết định có thêm chương hay không).

## Bước tiếp theo
- **Chương 2 — Luật Viên chức 129/2025/QH15.** Cần `sources/chuong-02/`: file PDF hoặc Word của Luật 129/2025/QH15 (link trong app / Phần C).
