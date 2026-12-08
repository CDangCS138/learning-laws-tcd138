# STEP LOG — tiến độ soạn câu hỏi

> AI đọc file này mỗi lần nhận lệnh "next step" để biết chương tiếp theo (thứ tự Phần C: 1 → 7).

| Bước | Ngày | Chương | Trạng thái | Số câu TN | Phân bố A/B/C/D | Nhớ/Hiểu/VD | Tự luận | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| 1 | 05/12/2026 | Chương 1 — Kế hoạch tuyển dụng 2026 & NĐ 259/2026 | **Xong** | 40 (15 mồi + 25 mới) | 10/10/10/10 (25% mỗi chữ) | 20/11/9 | 0 | Đã dựng app, tạo stub Chương 2–7, viết `samples/STYLE_GUIDE.md`. Nguồn: `sources/chuong-01/` (Kế hoạch 1412/QĐ-SGDĐT, NĐ 259/2026/NĐ-CP). Đúng = dài nhất 10%, phủ định 1 câu, "Tất cả" 0. keyPoints 15 ý. `npm run check-data` đạt. |
| 2 | 08/12/2026 | Chương 2 — Luật Viên chức 129/2025/QH15 | **Xong** | 116 (3 phần: 36 + 47 + 33) | 30/29/29/28 (26/25/25/24%) | 61/33/22 | 0 | Nguồn: `sources/chuong-02/luat-129-2025-qh15.pdf` (tải từ LuatVietnam) → `129_2025_QH15.md` (43 điều). Vượt mức 50 câu của Phần C để phủ đủ 43 điều (Luật là phần chính của Vòng 1). Phần 1 Đ1–14 (quy định chung, nghĩa vụ, quyền); Phần 2 Đ15–32 (tuyển dụng, hợp đồng, vị trí việc làm, đánh giá, đào tạo, bổ nhiệm, thôi việc); Phần 3 Đ33–43 (khen thưởng, kỷ luật, quản lý, hiệu lực). Đúng = dài nhất 19%, phủ định 4, "Tất cả" 0. keyPoints 18 ý (6/phần). 10 bảng so sánh, gắn 77/116 câu. Script: `tools/luatvc/part1–3.py`, `tools/luatvc/compare.py`. |

## Bộ câu hỏi NĐ 259/2026 theo từng điều — Chương 1B (`src/data/chapters/chuong-01b-nd259.md`)

> Theo `sources/chuong-01/prompt_sinh_cau_hoi_ND259.md`. Nguồn duy nhất: `sources/chuong-01/259_2026_ND-CP.md`. Lệnh tiếp: "next 259".

| Phần | Ngày | Điều | Trạng thái | Số câu | Phân bố A/B/C/D | Nhớ/Hiểu/VD | Ghi chú |
|---|---|---|---|---|---|---|---|
| ND259 – Phần 1 | 05/12/2026 (+ bổ sung 06/12/2026) | Điều 1–10 | **Xong** | 64 (34 + 30 bổ sung) | 16/16/16/16 | 30/21/13 | Đúng = dài nhất 27%, phủ định 3. Lượt đầu 34 câu; bổ sung 30 câu (q035–q064) theo bảng mức độ cần thiết v2. App: thứ tự 1.5 → "1B", danh sách phần (Học/Thi từng phần), Thi thử Vòng 1 lấy các chương Vòng 1. |
| ND259 – Phần 2 | 06/12/2026 | Điều 11–16 | **Xong** | 58 | 15/15/14/14 (26/26/24/24%) | 26/20/12 | Đ11:18 Đ12:10 Đ13:6 Đ14:7 Đ15:13 Đ16:4. Đúng = dài nhất 29%, phủ định 3. Đã tránh trùng Chương 1 (60 câu/60 phút, 50%, 180 phút, 70–30, 30+15 phút, không bảo lưu…). |
| ND259 – Phần 3 | 06/12/2026 | Điều 17–23 | **Xong** | 60 | 15/15/15/15 (25% mỗi chữ) | 26/20/14 | Đ17:10 Đ18:18 Đ19:4 Đ20:14 Đ21:5 Đ22:2 Đ23:7. Đúng = dài nhất 25%, phủ định 1. Đã tránh trùng Chương 1 (30 ngày nhận Phiếu, thay đổi thông báo 1 lần/10 ngày, Vòng 1 ≤ 30 ngày, 15 ngày hoàn thiện hồ sơ, 03 ngày gửi hồ sơ, hợp đồng như quyết định tuyển dụng, ai yêu cầu cấp LLTP…) bằng cách hỏi góc khác. |
| ND259 – Phần 4 | 06/12/2026 | Điều 24–34 | **Xong** | 66 | 17/17/16/16 (26/26/24/24%) | 35/18/13 | Đ24:4 Đ25:14 Đ26:5 Đ27:12 Đ28:2 Đ29:6 Đ30:3 Đ31:9 Đ32:3 Đ33:5 Đ34:3. Đúng = dài nhất 26%, phủ định 1. Điều ★ (Đ28–34, viên chức quản lý) chỉ hỏi mốc, tỷ lệ, thẩm quyền, điều kiện chính. |
| ND259 – Phần 5 | 06/12/2026 | Điều 35–46 | **Xong** | 63 | 16/16/16/15 (25/25/25/24%) | 29/26/8 | Đ35:7 Đ36:1 Đ37:3 Đ38:4 Đ39:3 Đ40:1 Đ41:2 Đ42:8 Đ43:5 Đ44:1 Đ45:6 Đ46:22. Đúng = dài nhất 22%, phủ định 0. Đã rà từng đáp án với văn bản. Vận dụng chỉ 8 câu (13%) vì phần lớn là điều của viên chức quản lý. Bản sao lưu trước khi chạy: `content/chuong-01b-nd259.bak-p5.md`. |
| ND259 – Phần 6 | 07/12/2026 | Điều 47–54 | **Xong** | 63 | 16/16/16/15 (25/25/25/24%) | 30/19/14 | Đ47:4 Đ48:9 Đ49:6 Đ50:4 Đ51:10 Đ52:11 Đ53:9 Đ54:10. Đúng = dài nhất 21%, phủ định 2. Không trùng Chương 1 (Chương 1 chưa hỏi đào tạo, thôi việc, nghỉ hưu). Thêm 6 bảng so sánh (bồi dưỡng, đào tạo sau đại học, thôi việc, trợ cấp thôi việc, mốc nghỉ hưu, lùi nghỉ hưu) → 20 bảng, gắn 63/63 câu P6. Script: `tools/nd259/part6.py`. |
| ND259 – Phần 7 | 07/12/2026 | Điều 55–63 + Phụ lục | **Xong** | 55 | 14/14/14/13 (25/25/25/24%) | 27/16/12 | Đ55:8 Đ56:2 Đ57:2 Đ58:4 Đ59:2 Đ60:4 Đ61:4 Đ62:21 Đ63:2 Phụ lục:6. Đúng = dài nhất 20%, phủ định 1. Tránh trùng Chương 1 (hiệu lực 01/7/2026, Phiếu = Mẫu 01, 02 nguyện vọng) và P3/P4 (Mẫu 02/03/04, giao quyền ≤ 12 tháng): hỏi nghị định hết hiệu lực, mốc chuyển tiếp, ảnh 4 x 6, 60 ngày, số bản hợp đồng. Thêm 4 bảng (nội dung quản lý điểm a–h, ai làm gì, chuyển tiếp, mẫu Phụ lục) → 24 bảng, gắn 53/55 câu P7. Script: `tools/nd259/part7.py`. **Chương 1B đặt `status: da-soan` — tổng 429 câu (A25 B25 C25 D24, đúng = dài nhất 24%, phủ định 11, nhớ/hiểu/VD 203/140/86).** |

> Số câu từng điều lấy theo **bảng đánh giá mức độ cần thiết (v2)** ở cuối `sources/chuong-01/prompt_sinh_cau_hoi_ND259.md` (tổng 429 câu). Quy trình "next 259" nằm trong `CLAUDE.md`.

## Bảng so sánh (06/12/2026)
- Thêm khối `comparisons` + `compare` trong JSON; 14 bảng cho chương 1B (07/12/2026: thêm 6 bảng Phần 6 → 20 bảng; thêm 4 bảng Phần 7 → 24 bảng, gắn 306/429 câu) (thi/xét tuyển, bài thi Vòng 2, điểm ưu tiên, Hội đồng tuyển dụng, tiếp nhận, thôi chức/từ chức/miễn nhiệm, bố trí sau thôi chức, bổ nhiệm lại/kéo dài, hội nghị bổ nhiệm lại, tạm đình chỉ ×2, bậc/vị trí/biệt phái, bổ nhiệm nguồn tại chỗ/nơi khác ×2); gắn vào 190/311 câu. Nguồn: `tools/nd259/compare.py`.

## Ghi chú
- Chưa có trong `sources/chuong-01/`: Thông báo tuyển dụng 2026 kèm phụ lục, Thông báo điều chỉnh chỉ tiêu (cuối 11/2026). Chưa soạn câu về chỉ tiêu cụ thể của từng trường; nếu bổ sung file thì có thể thêm câu.
- Đề mẫu có Hiến pháp/NQ 203, Luật TCCP, Luật TCCQĐP, Luật TC Quốc hội, Chỉ thị 29 — chưa thuộc chương nào (chờ người học quyết định có thêm chương hay không).

## Chương 2 — Luật Viên chức 129/2025/QH15 (`src/data/chapters/chuong-02.md`)

| Phần | Điều | Số câu | Phân bố A/B/C/D | Nhớ/Hiểu/VD | Số câu từng điều |
|---|---|---|---|---|---|
| Phần 1 | Điều 1–14 | 36 | 9/9/9/9 | 20/10/6 | Đ1:2 Đ2:2 Đ3:2 Đ4:6 Đ5:2 Đ6:2 Đ7:1 Đ8:3 Đ9:2 Đ10:3 Đ11:3 Đ12:2 Đ13:4 Đ14:2 |
| Phần 2 | Điều 15–32 | 47 | 12/12/12/11 | 24/15/8 | Đ15:2 Đ16:2 Đ17:3 Đ18:2 Đ19:6 Đ20:2 Đ21:3 Đ22:3 Đ23:3 Đ24:1 Đ25:5 Đ26:3 Đ27:3 Đ28:1 Đ29:2 Đ30:3 Đ31:1 Đ32:2 |
| Phần 3 | Điều 33–43 | 33 | 9/8/8/8 | 17/8/8 | Đ33:2 Đ34:2 Đ35:5 Đ36:6 Đ37:3 Đ38:1 Đ39:2 Đ40:2 Đ41:2 Đ42:2 Đ43:6 |

- Tránh trùng Chương 1 (đủ 18 tuổi, ai ký hợp đồng làm việc, hiệu lực NĐ 259): hỏi ngoại lệ tuổi (nghề đặc thù), nội dung hợp đồng, hiệu lực của Luật.
- Điều hỏi ít (1 câu): Đ7 (nghĩa vụ chung — đã hỏi lồng với Đ9), Đ24, Đ28, Đ31, Đ38 — nội dung ngắn hoặc giao Chính phủ quy định chi tiết.
- Bản sao lưu trước khi soạn: `content/chuong-02.bak-truoc-soan.md`. `tools/nd259/lib.py` có thêm tham số `law=` để ghi tên văn bản vào `source`.

## Bước tiếp theo
- **Chương 3 — Luật Nhà giáo, NQ 248, NQ 71, Luật Giáo dục, Điều lệ trường THPT (65 câu).** Cần `sources/chuong-03/`: Luật Nhà giáo 73/2025/QH15 (đã có bản đề mẫu `samples/1.5. Luật Nhà giáo 2025.pdf` nhưng cần toàn văn), NĐ 93/2026/NĐ-CP, NQ 248/2025/QH15 (file Word), NQ 71-NQ/TW (đã có đề mẫu `samples/2.2.NQ71-2025.pdf`), Luật Giáo dục + Luật sửa đổi 123/2025/QH15, NĐ 66/2026/NĐ-CP, Thông tư 15/2026/TT-BGDĐT (Điều lệ trường) — link trong Phần C / trang Chương 3 của app.
