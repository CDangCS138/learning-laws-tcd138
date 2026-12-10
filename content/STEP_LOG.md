# STEP LOG — tiến độ soạn câu hỏi

> AI đọc file này mỗi lần nhận lệnh "next step" để biết chương tiếp theo (thứ tự Phần C: 1 → 7).

| Bước | Ngày | Chương | Trạng thái | Số câu TN | Phân bố A/B/C/D | Nhớ/Hiểu/VD | Tự luận | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| 1 | 05/12/2026 | Chương 1 — Kế hoạch tuyển dụng 2026 & NĐ 259/2026 | **Xong** | 40 (15 mồi + 25 mới) | 10/10/10/10 (25% mỗi chữ) | 20/11/9 | 0 | Đã dựng app, tạo stub Chương 2–7, viết `samples/STYLE_GUIDE.md`. Nguồn: `sources/chuong-01/` (Kế hoạch 1412/QĐ-SGDĐT, NĐ 259/2026/NĐ-CP). Đúng = dài nhất 10%, phủ định 1 câu, "Tất cả" 0. keyPoints 15 ý. `npm run check-data` đạt. |
| 2 | 08/12/2026 | Chương 2 — Luật Viên chức 129/2025/QH15 | **Xong (v2)** | 142 (3 phần: 43 + 57 + 42), mọi câu có kho phương án sai | A26 B25 C25 D24 (%) | 74/52/16 | 0 | Nguồn: `sources/chuong-02/luat-129-2025-qh15.pdf` → `129_2025_QH15.md` (43 điều). Phần 1 Đ1–14; Phần 2 Đ15–32; Phần 3 Đ33–43. Đúng = dài nhất 8% (kỳ vọng khi rút 3 nhiễu), phủ định 4, "Tất cả" 0. keyPoints 18 ý. 10 bảng so sánh, gắn 97/142 câu. Script: `tools/luatvc/part1–3.py`, `tools/luatvc/compare.py`. Bản v1 (116 câu, 4 phương án cố định) ở `content/chuong-02-v1/`. |
| 3 | 10/12/2026 | Chương 3 — Luật Nhà giáo, NĐ 93, Điều lệ trường, NQ 71, NQ 248, Luật 123 | **Xong (v2)** | 161 (6 phần: 44 + 29 + 41 + 18 + 13 + 16), mọi câu có kho phương án sai | A27 B25 C24 D24 (%) | 86/41/34 | 0 | Đúng = dài nhất 7%, phủ định 0, "Tất cả" 0. keyPoints 23 ý. 11 bảng so sánh, gắn 67/161 câu. Script: `tools/ch3/part1–6.py`, `tools/ch3/compare.py`. Chi tiết ở mục "Chương 3" bên dưới. |
| 4 | 10/12/2026 | Chương 4 — Tài sản công & cơ sở vật chất trường THPT | **Xong (v2)** | 124 (5 phần: 25 + 28 + 28 + 29 + 14), mọi câu có kho phương án sai | A25 B25 C25 D25 (%) | 64/34/26 | 0 | Đúng = dài nhất 7%, phủ định 2, "Tất cả" 0. keyPoints 25 ý. 11 bảng so sánh, gắn 87/124 câu. Script: `tools/ch4/part1–5.py`, `tools/ch4/compare.py`. Chi tiết ở mục "Chương 4" bên dưới. |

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
| Phần 1 | Điều 1–14 | 43 | A26 B26 C26 D23 (%) | 23/15/5 | Đ1:3 Đ2:2 Đ3:2 Đ4:13 Đ5:2 Đ6:3 Đ7:1 Đ8:3 Đ9:1 Đ10:1 Đ11:4 Đ13:5 Đ14:3 |
| Phần 2 | Điều 15–32 | 57 | A26 B25 C25 D25 (%) | 31/20/6 | Đ15:1 Đ16:4 Đ17:6 Đ18:1 Đ19:7 Đ20:2 Đ21:2 Đ22:3 Đ23:4 Đ24:2 Đ25:5 Đ26:3 Đ27:6 Đ28:1 Đ29:3 Đ30:4 Đ31:2 Đ32:1 |
| Phần 3 | Điều 33–43 | 42 | A26 B26 C24 D24 (%) | 20/17/5 | Đ33:2 Đ34:2 Đ35:6 Đ36:14 Đ37:3 Đ38:1 Đ39:3 Đ40:1 Đ41:2 Đ42:2 Đ43:6 |

- Tránh trùng Chương 1 (đủ 18 tuổi, ai ký hợp đồng làm việc, hiệu lực NĐ 259): hỏi ngoại lệ tuổi (nghề đặc thù), nội dung hợp đồng, hiệu lực của Luật.
- Điều hỏi ít (1 câu): Đ7 (nghĩa vụ chung — đã hỏi lồng với Đ9), Đ24, Đ28, Đ31, Đ38 — nội dung ngắn hoặc giao Chính phủ quy định chi tiết.
- Bản sao lưu trước khi soạn: `content/chuong-02.bak-truoc-soan.md`. `tools/nd259/lib.py` có thêm tham số `law=` để ghi tên văn bản vào `source`.

## Chương 3 — Giáo dục, nhà giáo, Điều lệ trường (`src/data/chapters/chuong-03.md`)

Nguồn (`sources/chuong-03/`, bản .md trích từ PDF/Word): Luật Nhà giáo 73/2025/QH15, NĐ 93/2026/NĐ-CP (đã cắt bản lặp, còn 938 dòng), TT 15/2026/TT-BGDĐT (Điều lệ trường phổ thông + đính chính 1240/QĐ-BGDĐT), NQ 71-NQ/TW, NQ 248/2025/QH15, Luật 123/2025/QH15 sửa đổi Luật Giáo dục.

| Phần | Văn bản | Số câu | Phân bố A/B/C/D | Nhớ/Hiểu/VD | Số câu từng điều |
|---|---|---|---|---|---|
| Phần 1 | Luật Nhà giáo 73/2025/QH15 | 44 | A25 B25 C25 D25 (%) | 27/10/7 | Đ3:1 Đ4:2 Đ5:1 Đ6:1 Đ7:1 Đ8:2 Đ9:1 Đ10:1 Đ11:2 Đ13:2 Đ14:5 Đ16:1 Đ17:2 Đ19:4 Đ20:2 Đ21:1 Đ22:1 Đ23:1 Đ24:1 Đ26:1 Đ27:2 Đ28:1 Đ30:1 Đ32:1 Đ35:1 Đ36:2 Đ38:1 Đ41:1 Đ42:1 |
| Phần 2 | NĐ 93/2026/NĐ-CP | 29 | A28 B24 C24 D24 (%) | 14/8/7 | Đ3:1 Đ4:1 Đ6:2 Đ7:2 Đ8:1 Đ10:1 Đ11:3 Đ12:2 Đ13:3 Đ16:1 Đ17:2 Đ18:2 Đ20:1 Đ21:2 Đ23:1 Đ24:3 Đ25:1 |
| Phần 3 | Điều lệ trường phổ thông (TT 15/2026) | 41 | A27 B24 C24 D24 (%) | 22/9/10 | TT Đ2:1 Đ3:1 Đ4:1 Đ5:1 Đ6:1 Đ8:1 Đ10:2 Đ11:3 Đ13:2 Đ14:5 Đ16:3 Đ17:2 Đ21:2 Đ22:2 Đ26:1 Đ27:2 Đ31:1 Đ34:4 Đ35:1 Đ38:2 Đ41:1 Đ44:1 Đ45:1 |
| Phần 4 | NQ 71-NQ/TW | 18 | A28 B28 C22 D22 (%) | 11/5/2 | Thông tin chung:1 Mục I:5 Mục II:4 Mục III:8 |
| Phần 5 | NQ 248/2025/QH15 | 13 | A31 B23 C23 D23 (%) | 6/3/4 | Đ2:4 Đ3:2 Đ5:1 Đ6:2 Đ7:2 Đ9:2 |
| Phần 6 | Luật 123/2025/QH15 (sửa Luật Giáo dục) | 16 | A25 B25 C25 D25 (%) | 6/6/4 | Luật 123 Đ2:3 Đ12:1 Đ14:2 Đ28:1 Đ32:1 Đ34:3 Đ52:1 Đ66:1 Đ66a:1 Đ66b:1 Đ99:1 |

- Ưu tiên điều gắn với trường THPT và vị trí Quản trị công sở: tổ văn phòng (Đ14 TT 15, 5 câu), tuyển dụng (Đ14 Luật Nhà giáo, 5 câu), điều động/thuyên chuyển/liên trường, chuyển trường học sinh, hồ sơ quản lý, thẩm quyền Sở/xã/tỉnh.
- Ý trùng giữa các văn bản chỉ hỏi một lần hoặc hỏi góc khác: phụ cấp 70% (P4) / nhân viên 30% (P5); ngân sách 5% và 3% (P4) / 20% (P5); SGK năm học 2026–2027, 2030 (P5) / hình thức SGK (P6); hội đồng trường: không tổ chức (P4), 06 tháng + cấp phó 05 năm (P5), bàn giao cho hiệu trưởng (P6), chỉ có ở trường tư thục (P3). Tránh trùng Chương 1/1B (60 câu, 180 phút, 50%, điểm ưu tiên).
- Hỏi ít: NQ 71 phần đại học, khoa học (không gắn trường THPT); NQ 248 Đ4 (chuyển đổi số đại học), Đ8; Luật 123 chỉ có các điều sửa đổi, **chưa có toàn văn Luật Giáo dục 2019** nên không hỏi các điều không bị sửa. **NĐ 66/2026 chưa có nguồn** → chưa soạn (link trong studyLinks ghi "Chưa soạn câu hỏi").
- Sinh lại cả chương: đặt `questions=[]`, `keyPoints=[]`, bỏ `comparisons`, chạy `for i in 1 2 3 4 5 6; do python3 tools/ch3/part$i.py src/data/chapters/chuong-03.md; done` rồi `python3 tools/ch3/compare.py src/data/chapters/chuong-03.md`. Bảng so sánh gắn theo `(part, article)` hoặc `(part, article, từ khóa trong câu hỏi)` vì "Điều N" lặp giữa các văn bản.
- 11 bảng: điều động/thuyên chuyển/liên trường, thẩm quyền xã–Sở–tỉnh, nghỉ hè, nghỉ hưu sớm/cao hơn, bồi dưỡng, tổ chuyên môn/tổ văn phòng, chuyển trường/xin học lại, hội đồng trường, phụ cấp–ngân sách–SGK, mốc NQ 71, văn bằng.

## Chương 4 — Tài sản công & cơ sở vật chất trường THPT (`src/data/chapters/chuong-04.md`)

Nguồn (`sources/chuong-04/`, bản .md trích từ PDF): Luật Quản lý, sử dụng tài sản công (VBHN 97/VBHN-VPQH), NĐ 186/2025/NĐ-CP (**bản trích chỉ có Điều 1 – đầu Điều 64**), NĐ 286/2025/NĐ-CP (Điều 6 sửa NĐ 186), TT 13/2020/TT-BGDĐT + TT 23/2024/TT-BGDĐT (tiêu chuẩn CSVC, cùng một file), VBHN 04/VBHN-BGDĐT (= **Quy định phòng học bộ môn** TT 14/2020 + TT 14/2025; link "VBHN 04" trong kế hoạch ghi nhầm là tiêu chuẩn CSVC; Điều 11 trong bản chuyển đổi bị lẫn nội dung khác nên không hỏi), TT 16/2022/TT-BGDĐT (thư viện; có thể đã được TT 13/2025 sửa — chưa có văn bản).

| Phần | Văn bản | Số câu | Phân bố A/B/C/D | Nhớ/Hiểu/VD | Số câu từng điều |
|---|---|---|---|---|---|
| Phần 1 | Luật TSC: quy định chung, quyền – nghĩa vụ, tiêu chuẩn định mức | 25 | A28 B24 C24 D24 (%) | 13/8/4 | Đ3:3 Đ4:1 Đ6:2 Đ7:1 Đ8:1 Đ9:2 Đ10:2 Đ11:2 Đ19:1 Đ22:1 Đ23:1 Đ24:2 Đ25:1 Đ26:3 Đ27:1 Hiệu lực:1 |
| Phần 2 | Luật TSC: hình thành, sử dụng, xử lý tài sản tại cơ quan nhà nước / đơn vị sự nghiệp | 28 | A25 B25 C25 D25 (%) | 11/8/9 | Đ28:1 Đ31:1 Đ32:1 Đ33:1 Đ35:1 Đ37:1 Đ39:1 Đ40:1 Đ41:3 Đ42:2 Đ45:2 Đ47:1 Đ48:1 Đ52:2 Đ54:2 Đ55:2 Đ57:1 Đ59:2 Đ60:1 Đ62:1 |
| Phần 3 | NĐ 186/2025 (sửa bởi NĐ 286/2025) | 28 | A25 B25 C25 D25 (%) | 11/8/9 | Đ4:2 Đ5:1 Đ12:1 Đ13:1 Đ18:1 Đ24:2 Đ26:5 Đ29:3 Đ34:1 Đ41:1 Đ48:2 Đ51:1 Đ54:1 Đ57:1 Đ58:2 Đ59:1 Đ60:1 Hiệu lực NĐ 286:1 |
| Phần 4 | TT 13/2020 + TT 23/2024 (CSVC THPT) và VBHN 04 (phòng học bộ môn) | 29 | A24 B24 C24 D28 (%) | 18/8/3 | CSVC: Đ2:2 Đ3:1 Đ17:3 Đ18:8 Đ19:2 Đ20:2 Chuyển tiếp TT 23:1 · PHBM: Đ4:2 Đ5:4 Đ6:1 Đ15:1 Đ16:1 Đ17:1 |
| Phần 5 | TT 16/2022 (thư viện trường trung học) | 14 | A21 B29 C29 D21 (%) | 11/2/1 | Đ15:2 Đ16:5 Đ18:3 Đ19:3 Hiệu lực:1 |

- Trọng tâm đơn vị sự nghiệp công lập (trường THPT): mua sắm theo đấu thầu không trình Quyết định mua sắm, cấm cho mượn/thế chấp, kiểm kê cuối kỳ kế toán năm, thu hồi – điều chuyển – bán – thanh lý (ngưỡng 250/500 triệu, 30% nguyên giá, 20/30 ngày), phương thức bán (đấu giá / niêm yết 10–50 triệu / chỉ định < 10 triệu), phụ trợ (căng tin) vs cho thuê (đề án, < 30 ngày hoặc < 50 triệu thì cho thuê trực tiếp), miễn 2% doanh thu cho giáo dục.
- CSVC: dùng số liệu **sau khi TT 23/2024 sửa** (15–50 lớp, ≤ 05 tầng, kiên cố ≥ 50 năm, phòng học bộ môn 05/06–08/08); số cũ của TT 13/2020 (15–45 lớp, 04 tầng, 20 năm, "mỗi bộ môn 02 phòng") chỉ dùng làm phương án nhiễu. Không hỏi Điều 26–27 TT 13 (trách nhiệm Sở, Phòng) và Điều 25–26 TT 16, các nội dung "cấp huyện".
- Phần 4 có hai văn bản nên `part4.py` gọi `append_items` hai lần (law khác nhau, `counts` chọn để cả phần cân chữ). "Điều 17" lặp giữa hai văn bản: bảng so sánh gắn thêm từ khóa ("nhân viên thiết bị").
- Mức độ: lúc đầu P1–3 ghi `'vd'` (sai, phải là `'van-dung'`) — đã sửa script và dữ liệu.
- Sinh lại cả chương: đặt `questions=[]`, `keyPoints=[]`, bỏ `comparisons`, chạy `for i in 1 2 3 4 5; do python3 tools/ch4/part$i.py src/data/chapters/chuong-04.md; done` rồi `python3 tools/ch4/compare.py src/data/chapters/chuong-04.md`.
- 11 bảng: ai quy định định mức, các hình thức xử lý, thẩm quyền bán/thanh lý, phương thức bán, cơ quan nhà nước vs đơn vị sự nghiệp, phụ trợ vs kinh doanh/cho thuê, CSVC THPT tối thiểu/mức 1/mức 2, kiên cố vs bán kiên cố, quy cách phòng học bộ môn, trách nhiệm quản lý phòng học bộ môn – thư viện, thư viện Mức độ 1/2.

## Bước tiếp theo
- **Chương 5 — Đấu thầu, mua sắm.** Cần `sources/chuong-05/`: Luật Đấu thầu (VBHN 74/VBHN-VPQH), NĐ 214/2025/NĐ-CP, TT 79/2025/TT-BTC — link trong studyLinks của `chuong-05.md`. Nhớ nối với Chương 4 (mua sắm tài sản công tại đơn vị sự nghiệp theo pháp luật đấu thầu, mua sắm tập trung) nhưng không hỏi trùng.
- Chương 4 còn thiếu: phần cuối NĐ 186 (từ Điều 64), TT 13/2025 sửa TT 16/2022 — có file thì bổ sung bằng `append_items`.
- Chương 3 còn thiếu: NĐ 66/2026/NĐ-CP và toàn văn Luật Giáo dục 2019 — có file thì bổ sung Phần 7 bằng `append_items`.
