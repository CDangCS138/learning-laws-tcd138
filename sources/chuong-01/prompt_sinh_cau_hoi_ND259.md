# PROMPT — Sinh bộ câu hỏi trắc nghiệm Nghị định 259/2026/NĐ-CP (theo thứ tự điều)

## Chuẩn bị (làm 1 lần)

1. Chép file `259_2026_ND-CP.md` (bản văn bản đã chuyển sang Markdown) vào `sources/nd259/259_2026_ND-CP.md`.
2. Chép file prompt này vào gốc dự án.
3. Trong VS Code, gửi cho AI: **"Đọc file prompt_sinh_cau_hoi_ND259.md và chạy PHẦN 1."**
4. Làm xong phần nào trong app thì nhắn: **"next 259"** → AI soạn phần tiếp theo.

Tổng cộng **7 phần, khoảng 430 câu** (bảng mức độ cần thiết ở cuối file), đi đúng thứ tự Điều 1 → Điều 63 + Phụ lục.

---

## PROMPT (giao nguyên khối này cho AI)

```text
Bạn là người ra đề thi tuyển viên chức, cẩn thận và chính xác tuyệt đối với văn bản pháp luật.
Nhiệm vụ: soạn bộ câu hỏi trắc nghiệm bao phủ TOÀN BỘ Nghị định 259/2026/NĐ-CP, đi tuần tự
theo thứ tự điều, chia thành 7 PHẦN. Mỗi lần chỉ soạn MỘT phần.

NGUỒN DUY NHẤT: nd259/259_2026_ND-CP.md
- Chỉ ra câu hỏi từ nội dung có trong file này. Không dùng trí nhớ, không dùng NĐ 115/2020
  hay NĐ 85/2023 (đã hết hiệu lực từ 01/7/2026 theo Điều 61).
- Đọc kỹ đúng các điều của phần đang soạn TRƯỚC khi viết câu hỏi.

PHONG CÁCH: theo samples/STYLE_GUIDE.md (nếu có) và toàn bộ quy tắc chống đoán đáp án
ở SECTION 6 của file bàn giao (đáp án chia đều A/B/C/D, 4 phương án cùng loại và cùng độ dài,
phương án nhiễu lấy từ con số/thời hạn/chủ thể có thật ở điều khác, không gợi ý ngữ pháp,
hạn chế "Tất cả đều đúng", câu phủ định viết HOA chữ KHÔNG).

CÁCH PHỦ NỘI DUNG (để học kiểu "làm trước – đọc sau"):
1. Đi lần lượt từng khoản, từng điểm của mỗi điều. Ưu tiên hỏi: con số, thời hạn, tỷ lệ,
   thẩm quyền (ai quyết định), điều kiện, trường hợp được/không được, hồ sơ gồm gì,
   trình tự trước – sau.
2. Không bỏ sót ý quan trọng: mỗi khoản có nội dung thực chất phải có ít nhất 1 câu
   (trừ phần ưu tiên thấp – xem bảng phân bổ).
3. Mỗi câu có "explanation" gồm 2 phần: (a) trích ngắn ý chính của khoản luật (tối đa
   2 câu, sát văn bản); (b) 1 câu giải thích vì sao các phương án nhiễu sai nếu cần.
   Người học sẽ KHÔNG đọc văn bản gốc, nên explanation phải đủ để học từ đó.
4. "source": ghi chính xác "NĐ 259/2026/NĐ-CP, Điều X khoản Y (điểm z)".
5. Mức độ trong mỗi phần: ~50% "nho", ~30% "hieu", ~20% "van-dung"
   (câu vận dụng đặt trong bối cảnh trường THPT công lập, ví dụ người dự tuyển vị trí
   Quản trị công sở tại Trường THPT Võ Văn Kiệt).
6. Không trùng với câu đã có trong src/data/chapters/chuong-01.md (kiểm tra trước khi viết).

NƠI GHI DỮ LIỆU: src/data/chapters/chuong-01b-nd259.md (raw JSON, cùng schema chương):
{
  "id": "c01b", "order": 1.5, "status": "dang-soan" | "da-soan",
  "round": "Vòng 1", "day": "Ngày 1–2",
  "title": "Nghị định 259/2026 — đầy đủ theo từng điều",
  "summary": "Bộ câu hỏi phủ toàn bộ NĐ 259/2026, học lần lượt 7 phần theo thứ tự điều.",
  "studyLinks": [ { "title": "NĐ 259/2026/NĐ-CP (thuvienphapluat)",
    "url": "https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Nghi-dinh-259-2026-ND-CP-tuyen-dung-su-dung-va-quan-ly-vien-chuc-713417.aspx",
    "note": "Chỉ mở khi muốn xem nguyên văn; giải thích trong từng câu đã đủ để học." } ],
  "parts": [ { "part": 1, "title": "Phần 1 — Điều 1–10: Phạm vi, đối tượng, quy định chung về tuyển dụng" }, ... ],
  "keyPoints": [ ... ],
  "questions": [ { ...như schema cũ..., "part": 1, "article": "Điều 8" } ],
  "essays": []
}
- Thêm câu của phần mới vào CUỐI mảng "questions", giữ nguyên các phần trước.
- id dạng "c01b-p1-q001".
- Mỗi phần bổ sung 3–5 "keyPoints" (ý phải nhớ nhất của phần đó).

THAY ĐỔI NHỎ CHO APP (chỉ làm ở PHẦN 1, nếu app chưa có):
- Cho phép "order" là số thập phân; hiển thị chương 1.5 là "1B".
- Nếu chương có mảng "parts": trang chương hiển thị danh sách phần (tên, số câu,
  điểm cao nhất) và cho học/thi riêng từng phần hoặc "Tất cả các phần".
- Đề "Thi thử Vòng 1" lấy câu từ chương 1, 1B, 2, 3.

QUY TRÌNH MỖI LẦN:
1. Đọc content/STEP_LOG.md, xác định phần kế tiếp (bắt đầu từ PHẦN 1).
2. Đọc lại đúng các điều của phần đó trong file nguồn.
3. Soạn đúng số câu trong bảng (±10%), ghi vào file JSON.
4. Chạy `npm run check-data`, sửa hết lỗi (kể cả phân bố đáp án và độ dài phương án
   tính RIÊNG cho phần vừa soạn).
5. Tự rà soát: với từng câu, mở lại khoản luật được trích và xác nhận đáp án đúng.
   Câu nào không chắc → bỏ.
6. Ghi STEP_LOG: "ND259 – Phần N – xong – số câu – phân bố A/B/C/D – ngày".
7. Báo cáo ngắn bằng tiếng Việt: số câu, các điều đã phủ, điều nào cố ý hỏi ít và vì sao.
   Kết thúc bằng: "Làm xong Phần N trong app thì nhắn: next 259".
Khi đã xong PHẦN 7: đặt "status": "da-soan" và báo tổng số câu.

BẢNG PHÂN BỔ: dùng bảng "ĐÁNH GIÁ MỨC ĐỘ CẦN THIẾT" ở cuối file này (phiên bản 2, thay thế bảng
phân bổ ban đầu ~210 câu). Số câu mỗi điều ghi trong cột "Số câu"; soạn đúng ±10%. Điều ★★★ phải
phủ từng khoản, từng điểm; điều ★★ phủ các ý chính; điều ★ (viên chức quản lý) chỉ hỏi mốc, tỷ lệ,
thẩm quyền, điều kiện chính. Khi một điều có nhiều ý hơn số câu thì ưu tiên con số, thời hạn,
thẩm quyền, điều kiện, trường hợp loại trừ.
Phần 1 đã soạn 34 câu ở lượt đầu; cần BỔ SUNG thêm cho đủ 64 (xem cột "Số câu").

BẮT ĐẦU: chạy PHẦN 1.
```

---

## ĐÁNH GIÁ MỨC ĐỘ CẦN THIẾT CỦA TỪNG ĐIỀU VÀ SỐ CÂU PHÂN BỔ (phiên bản 2)

**Tiêu chí đánh giá** (đánh giá cho người dự tuyển vị trí Quản trị công sở, không phải viên chức quản lý):
1. Điều đó có áp dụng trực tiếp cho người mới được tuyển / viên chức thường hay chỉ cho viên chức quản lý?
2. Mật độ số liệu, mốc thời gian, thẩm quyền, trường hợp loại trừ (dễ ra trắc nghiệm).
3. Độ dài và số ý của điều (điều dài, nhiều ý thì cần nhiều câu hơn để phủ hết).

**Mức:** ★★★ Cao ≈ 1 câu / 200 ký tự · ★★ Trung bình ≈ 1 câu / 330 ký tự · ★ Thấp ≈ 1 câu / 520 ký tự (có điều chỉnh tay).
Đây là đánh giá của người soạn, dựa trên tiêu chí trên; người học có thể sửa cột "Mức" và "Số câu" rồi nhắn AI soạn theo bảng đã sửa.

**Tổng: 429 câu** (P1 64 · P2 58 · P3 60 · P4 66 · P5 63 · P6 63 · P7 55).

**Phần 1** — 64 câu

| Điều | Nội dung | Độ dài (ký tự) | Mức cần thiết | Số câu | Lý do |
|---|---|---|---|---|---|
| Đ1 | Phạm vi điều chỉnh | 387 | ★★ Trung bình | 2 | Phạm vi điều chỉnh; ngắn |
| Đ2 | Đối tượng áp dụng | 1628 | ★★ Trung bình | 5 | Đối tượng áp dụng, phân biệt cơ quan quản lý / đơn vị sự nghiệp |
| Đ3 | Cơ quan, đơn vị có thẩm quyền tuyển dụng | 1148 | ★★★ Cao | 6 | Ai có thẩm quyền tuyển dụng (nhóm 1–4); liên quan trực tiếp trường THPT |
| Đ4 | Căn cứ tuyển dụng viên chức | 455 | ★★ Trung bình | 3 | Căn cứ tuyển dụng; ngắn |
| Đ5 | Kế hoạch tuyển dụng | 1601 | ★★★ Cao | 8 | Kế hoạch tuyển dụng: nội dung, thẩm quyền phê duyệt |
| Đ6 | Điều kiện đăng ký dự tuyển viên chức | 738 | ★★★ Cao | 6 | Điều kiện dự tuyển – rất dễ ra thi |
| Đ7 | Các trường hợp thực hiện xét tuyển viên chức | 849 | ★★★ Cao | 5 | Các trường hợp xét tuyển – dễ nhầm với thi tuyển |
| Đ8 | Ưu tiên trong tuyển dụng viên chức | 1755 | ★★★ Cao | 10 | Điểm ưu tiên – nhiều mức điểm, dễ ra số liệu |
| Đ9 | Hội đồng tuyển dụng viên chức | 3276 | ★★★ Cao | 12 | Hội đồng tuyển dụng: thành phần, nhiệm vụ, nguyên tắc làm việc |
| Đ10 | Xếp lương đối với người được tuyển dụng, tiếp nhận vào làm viên chức | 1453 | ★★★ Cao | 7 | Xếp lương người mới tuyển – liên quan trực tiếp |

**Phần 2** — 58 câu

| Điều | Nội dung | Độ dài (ký tự) | Mức cần thiết | Số câu | Lý do |
|---|---|---|---|---|---|
| Đ11 | Hình thức, nội dung và thời gian thi | 3720 | ★★★ Cao | 18 | Hình thức, nội dung, thời gian thi – nhiều số liệu nhất Mục 2 |
| Đ12 | Xác định người trúng tuyển trong kỳ thi tuyển viên chức | 2003 | ★★★ Cao | 10 | Cách xác định trúng tuyển, ngang điểm, tuyển chung |
| Đ13 | Hình thức, nội dung xét tuyển viên chức | 1113 | ★★★ Cao | 6 | Xét tuyển: hình thức, nội dung |
| Đ14 | Xác định người trúng tuyển trong kỳ xét tuyển viên chức | 1502 | ★★★ Cao | 7 | Xét tuyển: xác định trúng tuyển |
| Đ15 | Đối tượng, tiêu chuẩn, điều kiện, hồ sơ tiếp nhận vào làm viên chức | 4364 | ★★ Trung bình | 13 | Tiếp nhận: đối tượng, tiêu chuẩn, hồ sơ; nhiều điều kiện |
| Đ16 | Thủ tục tiếp nhận vào làm viên chức | 1015 | ★★ Trung bình | 4 | Thủ tục tiếp nhận; ngắn |

**Phần 3** — 60 câu

| Điều | Nội dung | Độ dài (ký tự) | Mức cần thiết | Số câu | Lý do |
|---|---|---|---|---|---|
| Đ17 | Thông báo tuyển dụng và tiếp nhận Phiếu đăng ký dự tuyển | 2192 | ★★★ Cao | 10 | Thông báo tuyển dụng, Phiếu đăng ký – quy trình đầu tiên thí sinh gặp |
| Đ18 | Trình tự tổ chức tuyển dụng | 3778 | ★★★ Cao | 18 | Trình tự tổ chức tuyển dụng – nhiều mốc thời gian |
| Đ19 | Thông báo kết quả tuyển dụng viên chức | 896 | ★★★ Cao | 4 | Thông báo kết quả; phúc khảo |
| Đ20 | Hoàn thiện hồ sơ tuyển dụng | 2936 | ★★★ Cao | 14 | Hoàn thiện hồ sơ trúng tuyển – nhiều thành phần, thời hạn |
| Đ21 | Ký kết hợp đồng làm việc và nhận việc | 1115 | ★★★ Cao | 5 | Ký hợp đồng, nhận việc – liên quan trực tiếp |
| Đ22 | Mẫu các loại hợp đồng làm việc | 467 | ★★ Trung bình | 2 | Mẫu hợp đồng; ngắn |
| Đ23 | Các nội dung liên quan đến hợp đồng làm việc | 1454 | ★★★ Cao | 7 | Nội dung liên quan hợp đồng làm việc |

**Phần 4** — 66 câu

| Điều | Nội dung | Độ dài (ký tự) | Mức cần thiết | Số câu | Lý do |
|---|---|---|---|---|---|
| Đ24 | Bố trí vào vị trí việc làm | 802 | ★★★ Cao | 4 | Bố trí vào vị trí việc làm – người mới tuyển |
| Đ25 | Thay đổi bậc nghề nghiệp của vị trí việc làm | 4919 | ★★ Trung bình | 14 | Thay đổi bậc nghề nghiệp – dài, nhiều trường hợp |
| Đ26 | Thay đổi vị trí việc làm | 1731 | ★★ Trung bình | 5 | Thay đổi vị trí việc làm |
| Đ27 | Biệt phái viên chức | 3941 | ★★ Trung bình | 12 | Biệt phái – nhiều quy định về thời hạn, quyền lợi |
| Đ28 | Thời hạn giữ chức vụ | 599 | ★ Thấp | 2 | Thời hạn giữ chức vụ (viên chức quản lý) |
| Đ29 | Tiêu chuẩn, điều kiện bổ nhiệm | 3779 | ★ Thấp | 6 | Tiêu chuẩn, điều kiện bổ nhiệm (quản lý) |
| Đ30 | Thẩm quyền bổ nhiệm và chủ trương bổ nhiệm | 1218 | ★ Thấp | 3 | Thẩm quyền bổ nhiệm (quản lý) |
| Đ31 | Trình tự, thủ tục bổ nhiệm đối với nguồn tại chỗ | 7304 | ★ Thấp | 9 | Trình tự bổ nhiệm nguồn tại chỗ – rất dài, nhiều số liệu; chỉ hỏi mốc chính |
| Đ32 | Trình tự, thủ tục thực hiện bổ nhiệm đối với nguồn nhân sự từ nơi khác | 1483 | ★ Thấp | 3 | Bổ nhiệm nguồn từ nơi khác |
| Đ33 | Bổ nhiệm trong trường hợp khác | 3217 | ★ Thấp | 5 | Bổ nhiệm trường hợp khác |
| Đ34 | Hồ sơ bổ nhiệm | 2462 | ★ Thấp | 3 | Hồ sơ bổ nhiệm |

**Phần 5** — 63 câu

| Điều | Nội dung | Độ dài (ký tự) | Mức cần thiết | Số câu | Lý do |
|---|---|---|---|---|---|
| Đ35 | Bổ nhiệm lại hoặc kéo dài thời gian giữ chức vụ quản lý | 3667 | ★ Thấp | 7 | Bổ nhiệm lại / kéo dài – nhiều số liệu nhưng chỉ cho quản lý |
| Đ36 | Thẩm quyền quyết định bổ nhiệm lại, kéo dài thời gian giữ chức vụ quản lý | 246 | ★ Thấp | 1 | Thẩm quyền bổ nhiệm lại; rất ngắn |
| Đ37 | Tiêu chuẩn, điều kiện bổ nhiệm lại | 1416 | ★ Thấp | 3 | Tiêu chuẩn bổ nhiệm lại |
| Đ38 | Thủ tục bổ nhiệm lại | 2041 | ★ Thấp | 4 | Thủ tục bổ nhiệm lại |
| Đ39 | Thủ tục kéo dài thời gian giữ chức vụ quản lý | 1200 | ★ Thấp | 3 | Thủ tục kéo dài thời gian giữ chức vụ |
| Đ40 | Hồ sơ bổ nhiệm lại, kéo dài thời gian giữ chức vụ quản lý | 438 | ★ Thấp | 1 | Hồ sơ bổ nhiệm lại; rất ngắn |
| Đ41 | Nguyên tắc cho thôi giữ chức vụ, từ chức, miễn nhiệm | 547 | ★ Thấp | 2 | Nguyên tắc cho thôi giữ chức vụ |
| Đ42 | Cho thôi giữ chức vụ, từ chức, đối với viên chức quản lý | 4374 | ★ Thấp | 8 | Cho thôi giữ chức vụ, từ chức |
| Đ43 | Miễn nhiệm đối với viên chức quản lý | 2755 | ★ Thấp | 5 | Miễn nhiệm |
| Đ44 | Hồ sơ xem xét cho thôi giữ chức vụ, từ chức, miễn nhiệm | 442 | ★ Thấp | 1 | Hồ sơ cho thôi/miễn nhiệm; ngắn |
| Đ45 | Bố trí công tác và chế độ, chính sách đối với viên chức sau khi cho thôi giữ chức vụ, từ chức, miễn nhiệm | 3013 | ★★ Trung bình | 6 | Chế độ, chính sách sau khi thôi chức/miễn nhiệm – liên quan quyền lợi |
| Đ46 | Tạm đình chỉ công tác đối với viên chức | 6503 | ★★★ Cao | 22 | Tạm đình chỉ công tác – áp dụng mọi viên chức, dài, nhiều trường hợp & thời hạn |

**Phần 6** — 63 câu

| Điều | Nội dung | Độ dài (ký tự) | Mức cần thiết | Số câu | Lý do |
|---|---|---|---|---|---|
| Đ47 | Nguyên tắc thực hiện đào tạo, bồi dưỡng | 1134 | ★★ Trung bình | 4 | Nguyên tắc đào tạo, bồi dưỡng |
| Đ48 | Đào tạo và đền bù chi phí đào tạo | 1827 | ★★★ Cao | 9 | Đào tạo và đền bù chi phí – dễ ra thi, tình huống thực tế |
| Đ49 | Bồi dưỡng đối với viên chức | 1995 | ★★ Trung bình | 6 | Bồi dưỡng |
| Đ50 | Kinh phí đào tạo, bồi dưỡng viên chức | 1205 | ★★ Trung bình | 4 | Kinh phí đào tạo, bồi dưỡng |
| Đ51 | Các trường hợp thôi việc | 1999 | ★★★ Cao | 10 | Các trường hợp thôi việc – áp dụng mọi viên chức |
| Đ52 | Thẩm quyền, trình tự, thủ tục giải quyết thôi việc | 2393 | ★★★ Cao | 11 | Thẩm quyền, trình tự, thủ tục thôi việc – nhiều thời hạn |
| Đ53 | Chế độ, chính sách đối với viên chức thôi việc | 1892 | ★★★ Cao | 9 | Chế độ khi thôi việc – quyền lợi trực tiếp |
| Đ54 | Thủ tục nghỉ hưu | 2179 | ★★★ Cao | 10 | Thủ tục nghỉ hưu – nhiều mốc thời gian |

**Phần 7** — 55 câu

| Điều | Nội dung | Độ dài (ký tự) | Mức cần thiết | Số câu | Lý do |
|---|---|---|---|---|---|
| Đ55 | Nội dung, trách nhiệm quản lý viên chức | 2719 | ★★ Trung bình | 8 | Nội dung, trách nhiệm quản lý viên chức |
| Đ56 | Nhiệm vụ và quyền hạn của Bộ Nội vụ | 1170 | ★ Thấp | 2 | Nhiệm vụ Bộ Nội vụ |
| Đ57 | Nhiệm vụ và quyền hạn của bộ, cơ quan ngang bộ, cơ quan quản lý viên chức khác | 902 | ★ Thấp | 2 | Nhiệm vụ bộ, cơ quan ngang bộ |
| Đ58 | Nhiệm vụ và quyền hạn của Ủy ban nhân dân, Chủ tịch Ủy ban nhân dân tỉnh, thành phố trực thuộc trung ương | 2026 | ★ Thấp | 4 | Nhiệm vụ UBND, Chủ tịch UBND tỉnh |
| Đ59 | Nhiệm vụ, quyền hạn của cơ quan quản lý đơn vị sự nghiệp công lập | 736 | ★ Thấp | 2 | Nhiệm vụ cơ quan quản lý đơn vị sự nghiệp |
| Đ60 | Nhiệm vụ và quyền hạn của đơn vị sự nghiệp công lập | 1320 | ★★ Trung bình | 4 | Nhiệm vụ đơn vị sự nghiệp công lập – liên quan trường |
| Đ61 | Hiệu lực thi hành | 877 | ★★★ Cao | 5 | Hiệu lực, văn bản hết hiệu lực – nhiều mốc ngày |
| Đ62 | Điều khoản chuyển tiếp và áp dụng | 6270 | ★★★ Cao | 20 | Chuyển tiếp & áp dụng – rất nhiều số liệu, mốc ngày, trường hợp cụ thể |
| Đ63 | Điều khoản thi hành | 995 | ★★ Trung bình | 2 | Điều khoản thi hành |
| Phụ lục | Mẫu hợp đồng làm việc (3 mẫu) | ~ | ★★ Trung bình | 6 | Nội dung/nghĩa vụ trong từng mẫu hợp đồng |
