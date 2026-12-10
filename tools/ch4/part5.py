"""CHƯƠNG 4 — PHẦN 5: Tiêu chuẩn thư viện trường trung học (TT 16/2022/TT-BGDĐT), trọng tâm trường THPT.
Chạy (từ gốc dự án): python3 tools/ch4/part5.py src/data/chapters/chuong-04.md
Nguồn: sources/chuong-04/16_2022_TT-BGDDT_tieu-chuan-thu-vien.md (Chương IV, Điều 15–19; Điều 2 Thông tư: hiệu lực)
Không hỏi Điều 25–26 (thẩm quyền đánh giá, trách nhiệm) và nội dung "cấp huyện": TT 13/2025 đã sửa, chưa có văn bản.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'nd259'))
from lib import append_items  # noqa: E402

LAW = 'TT 16/2022/TT-BGDĐT (tiêu chuẩn thư viện)'


def T(s):
    return 'Theo tiêu chuẩn thư viện trường trung học (TT 16/2022), ' + s


Q = [
    # ── Tài nguyên thông tin (Điều 15) ──
    ('nho', 'Điều 15', 'Điều 15 khoản 1 điểm b',
     T('thư viện trường THPT đạt Mức độ 1 về tài nguyên thông tin phải bảo đảm số sách thế nào?'),
     'Mỗi HS ít nhất 05 bản sách; mỗi GV ít nhất 01 bộ sách theo bộ môn',
     ['Mỗi HS ít nhất 04 bản sách; mỗi GV ít nhất 01 bộ sách theo bộ môn',
      'Mỗi HS ít nhất 06 bản sách; mỗi GV ít nhất 01 bộ sách theo bộ môn',
      'Mỗi HS ít nhất 03 bản sách; mỗi GV ít nhất 01 bộ sách theo khối lớp',
      'Mỗi HS ít nhất 05 bản sách; mỗi GV ít nhất 03 bản sách tham khảo',
      'Mỗi HS ít nhất 10 bản sách; mỗi GV ít nhất 02 bộ sách theo bộ môn',
      'Mỗi HS ít nhất 05 bản sách; mỗi GV ít nhất 02 bộ sách theo bộ môn'],
     'Điều 15 khoản 1 điểm b: "Trường trung học phổ thông: Mỗi học sinh có ít nhất 05 bản sách, mỗi giáo viên có ít nhất 01 bộ sách theo bộ môn giảng dạy". 04 bản là trường THCS; 06 bản là Mức độ 2 của THPT; 03 bản/HS và 01 bộ theo khối lớp là trường tiểu học.'),
    ('nho', 'Điều 15', 'Điều 15 khoản 2 điểm b, điểm c',
     T('thư viện trường THPT đạt Mức độ 2 về tài nguyên thông tin phải có tỷ lệ học liệu điện tử bao nhiêu?'),
     '35% vốn tài nguyên thông tin của thư viện',
     ['15% vốn tài nguyên thông tin của thư viện', '25% vốn tài nguyên thông tin của thư viện',
      '30% vốn tài nguyên thông tin của thư viện', '40% vốn tài nguyên thông tin của thư viện',
      '50% vốn tài nguyên thông tin của thư viện', '20% vốn tài nguyên thông tin của thư viện'],
     'Điều 15 khoản 2 điểm c: kho tài nguyên thông tin "được thể hiện qua mục lục điện tử thay cho mục lục truyền thống. Bảo đảm 35% vốn tài nguyên thông tin của thư viện là học liệu điện tử"; điểm b: THPT mỗi học sinh ít nhất 06 bản sách, 06 tên báo, tạp chí, mỗi tên ít nhất 03 bản. 15% là trường mầm non, 25% là trường tiểu học.'),

    # ── Cơ sở vật chất (Điều 16) ──
    ('nho', 'Điều 16', 'Điều 16 khoản 1 điểm a',
     T('thư viện trường trung học được ưu tiên bố trí ở đâu?'),
     'Tầng một (tầng trệt), gần khối phòng học',
     ['Tầng cao nhất để yên tĩnh, tránh tiếng ồn', 'Gần khối hành chính, cạnh phòng Hiệu trưởng',
      'Tầng hai, liền kề các phòng học bộ môn', 'Khu riêng biệt ở cuối hướng gió của trường',
      'Gần cổng trường để phục vụ cả cộng đồng', 'Liền kề nhà đa năng và sân thể dục thể thao'],
     'Điều 16 khoản 1 điểm a: thư viện trường trung học "được bố trí tại khu vực thuận lợi cho việc tiếp cận và sử dụng của học sinh, đặc biệt đối với học sinh khuyết tật; ưu tiên bố trí tại tầng một (tầng trệt) gần khối phòng học".'),
    ('nho', 'Điều 16', 'Điều 16 khoản 1 điểm b',
     T('diện tích thư viện trường trung học đạt Mức độ 1 được xác định thế nào?'),
     'Cho 30–50% số HS, 0,60 m²/HS; tổng không nhỏ hơn 60 m²',
     ['Cho 30–50% số HS, 0,60 m²/HS; tổng không nhỏ hơn 54 m²',
      'Cho 30–50% số HS, 0,60 m²/HS; tổng không nhỏ hơn 48 m²',
      'Cho 20–40% số HS, 0,60 m²/HS; tổng không nhỏ hơn 60 m²',
      'Cho 30–50% số HS, 0,80 m²/HS; tổng không nhỏ hơn 60 m²',
      'Cho toàn bộ số HS, 0,60 m²/HS; tổng không nhỏ hơn 60 m²',
      'Cho 30–50% số HS, 0,60 m²/HS; tổng không nhỏ hơn 72 m²'],
     'Điều 16 khoản 1 điểm b: "Diện tích thư viện được xác định đối với 30% đến 50% tổng số học sinh toàn trường và bảo đảm định mức tối thiểu 0,60 m2/học sinh. Tổng diện tích thư viện không nhỏ hơn 60 m2 (không tính diện tích không gian mở)". 54 m² là trường tiểu học, 48 m² là trường mầm non.'),
    ('van-dung', 'Điều 16', 'Điều 16 khoản 1 điểm b',
     'Trường THPT có 1.000 học sinh. ' + T('diện tích thư viện Mức độ 1 tính theo định mức nằm trong khoảng nào (không tính không gian mở)?'),
     'Khoảng 180 m² đến 300 m²',
     ['Khoảng 60 m² đến 180 m²', 'Khoảng 300 m² đến 500 m²', 'Khoảng 150 m² đến 250 m²',
      'Khoảng 240 m² đến 400 m²', 'Khoảng 600 m² đến 1.000 m²', 'Khoảng 120 m² đến 200 m²'],
     'Điều 16 khoản 1 điểm b: diện tích xác định cho 30–50% tổng số học sinh, tối thiểu 0,60 m²/học sinh, tổng không nhỏ hơn 60 m². 30% × 1.000 = 300 HS × 0,60 = 180 m²; 50% × 1.000 = 500 HS × 0,60 = 300 m². 150–250 m² là tính với 0,5 m²/HS; 240–400 m² là tính với 0,8 m²/HS.'),
    ('nho', 'Điều 16', 'Điều 16 khoản 2 điểm a',
     T('thư viện trường trung học đạt Mức độ 2 về cơ sở vật chất phải có phòng đọc thế nào?'),
     'HS tối thiểu 45 chỗ, GV tối thiểu 20 chỗ; ≥ 2,4 m²/chỗ',
     ['HS tối thiểu 35 chỗ, GV tối thiểu 20 chỗ; ≥ 2,4 m²/chỗ',
      'HS tối thiểu 25 chỗ, GV tối thiểu 15 chỗ; ≥ 1,5 m²/chỗ',
      'HS tối thiểu 45 chỗ, GV tối thiểu 30 chỗ; ≥ 2,0 m²/chỗ',
      'HS tối thiểu 50 chỗ, GV tối thiểu 20 chỗ; ≥ 2,4 m²/chỗ',
      'HS tối thiểu 45 chỗ, GV tối thiểu 20 chỗ; ≥ 1,5 m²/chỗ',
      'HS tối thiểu 60 chỗ, GV tối thiểu 25 chỗ; ≥ 2,4 m²/chỗ'],
     'Điều 16 khoản 2 điểm a: "Có phòng đọc cho học sinh tối thiểu 45 chỗ, phòng đọc cho giáo viên tối thiểu 20 chỗ, bảo đảm diện tích một chỗ ngồi trong phòng đọc không nhỏ hơn 2,4 m2/chỗ". 35 chỗ là trường tiểu học; 25/15 chỗ và 1,5 m² là trường mầm non.'),
    ('nho', 'Điều 16', 'Điều 16 khoản 2 điểm b, điểm c',
     T('ở Mức độ 2, khu vực lưu trữ tài nguyên thông tin của thư viện phải bảo đảm diện tích nào?'),
     'Kho kín 2,5 m², kho mở 4,5 m² cho 1.000 đơn vị tài nguyên',
     ['Kho kín 4,5 m², kho mở 2,5 m² cho 1.000 đơn vị tài nguyên',
      'Kho kín 2,5 m², kho mở 4,5 m² cho 500 đơn vị tài nguyên',
      'Kho kín 3,0 m², kho mở 5,0 m² cho 1.000 đơn vị tài nguyên',
      'Kho kín 2,0 m², kho mở 3,5 m² cho 1.000 đơn vị tài nguyên',
      'Kho kín 2,5 m², kho mở 2,5 m² cho 1.000 đơn vị tài nguyên',
      'Kho kín 1,5 m², kho mở 2,4 m² cho 1.000 đơn vị tài nguyên'],
     'Điều 16 khoản 2 điểm b: "diện tích kho sách kín 2,5 m2/1000 đơn vị tài nguyên thông tin; kho sách mở 4,5 m2/1000 đơn vị tài nguyên thông tin"; điểm c: khu vực mượn trả và quản lý "không nhỏ hơn 06 m2/người làm công tác thư viện".'),

    # ── Hoạt động thư viện (Điều 18) ──
    ('hieu', 'Điều 18', 'Điều 18 khoản 1 điểm a, khoản 2 điểm a',
     T('ở Mức độ 2, hệ thống tra cứu và mượn trả tài nguyên thông tin được thực hiện qua đâu?'),
     'Hệ thống phần mềm quản lý thư viện',
     ['Phiếu mượn trả viết tay theo mẫu', 'Sổ mượn trả đặt tại phòng đọc', 'Cổng thông tin điện tử của Sở GD&ĐT',
      'Hộp mục lục và sổ mục lục giấy', 'Ứng dụng nhắn tin của từng lớp', 'Phiếu yêu cầu gửi giáo viên chủ nhiệm'],
     'Điều 18 khoản 2 điểm a (Mức độ 2): "Hệ thống tra cứu tài nguyên thông tin và hệ thống mượn trả được thực hiện qua hệ thống phần mềm quản lý thư viện". Ở Mức độ 1 (khoản 1 điểm a) mượn trả mới "theo hình thức dùng phiếu hoặc các hình thức phù hợp".'),
    ('nho', 'Điều 18', 'Điều 18 khoản 2 điểm b',
     T('ở Mức độ 2, thư viện trường trung học phải tổ chức tiết đọc và tiết học tại thư viện tối thiểu bao nhiêu?'),
     'Tiết đọc ≥ 03 tiết/học kỳ/lớp; tiết học ≥ 01 tiết/học kỳ/môn',
     ['Tiết đọc ≥ 02 tiết/học kỳ/lớp; tiết học ≥ 01 tiết/học kỳ/môn',
      'Tiết đọc ≥ 03 tiết/năm học/lớp; tiết học ≥ 01 tiết/năm học/môn',
      'Tiết đọc ≥ 01 tiết/tháng/lớp; tiết học ≥ 02 tiết/học kỳ/môn',
      'Tiết đọc ≥ 04 tiết/học kỳ/lớp; tiết học ≥ 02 tiết/học kỳ/môn',
      'Tiết đọc ≥ 03 tiết/học kỳ/lớp; tiết học ≥ 03 tiết/học kỳ/môn',
      'Tiết đọc ≥ 05 tiết/học kỳ/lớp; tiết học ≥ 01 tiết/học kỳ/môn'],
     'Điều 18 khoản 2 điểm b: "Hoạt động tiết đọc tại thư viện bảo đảm tối thiểu 03 tiết/học kỳ/lớp…"; "Hoạt động tiết học tại thư viện bảo đảm tối thiểu 01 tiết/học kỳ/môn học hoặc liên môn" (nội dung do Hiệu trưởng quy định). 02 tiết/học kỳ/lớp là trường tiểu học.'),
    ('nho', 'Điều 18', 'Điều 18 khoản 2 điểm b, điểm c',
     T('ở Mức độ 2, tỷ lệ người đọc sách tại thư viện và mượn sách về nhà hằng năm phải đạt bao nhiêu?'),
     '100% giáo viên và tối thiểu 80% học sinh',
     ['100% giáo viên và tối thiểu 70% học sinh', 'Tối thiểu 90% giáo viên và 80% học sinh',
      '100% giáo viên và tối thiểu 60% học sinh', 'Tối thiểu 80% giáo viên và 50% học sinh',
      'Tối thiểu 80% giáo viên và 80% học sinh', 'Tối thiểu 90% giáo viên và 70% học sinh'],
     'Điều 18 khoản 2 điểm b: "Bảo đảm tỷ lệ 100% giáo viên và tối thiểu 80% học sinh toàn trường đọc sách tại thư viện và mượn sách về nhà hằng năm"; điểm c: liên thông thư viện định kỳ "tối thiểu 01 lần/năm học".'),

    # ── Quản lý thư viện (Điều 19) ──
    ('hieu', 'Điều 19', 'Điều 19 khoản 1 điểm b',
     T('tổ trưởng chuyên môn trường trung học có trách nhiệm gì đối với thư viện?'),
     'Xây dựng kế hoạch hoạt động thư viện gắn với kế hoạch của tổ',
     ['Phê duyệt kế hoạch tài chính và kế hoạch hoạt động của thư viện',
      'Bố trí người làm công tác thư viện chuyên trách hoặc kiêm nhiệm',
      'Lập kế hoạch bảo quản, kiểm kê, thanh lọc tài nguyên thông tin',
      'Ban hành nội quy và hệ thống hồ sơ, sổ sách của thư viện',
      'Tiêu hủy thiết bị thư viện bị hỏng, hết hạn sử dụng',
      'Tổ chức kiểm tra, giám sát, đánh giá các hoạt động thư viện'],
     'Điều 19 khoản 1 điểm b: tổ trưởng chuyên môn "Xây dựng kế hoạch hoạt động thư viện gắn với kế hoạch hoạt động chung của tổ theo tuần, tháng, học kỳ và năm học". Ban hành nội quy, phê duyệt kế hoạch, bố trí người làm thư viện, kiểm tra giám sát là của Hiệu trưởng; lập kế hoạch kiểm kê, thanh lọc, tiêu hủy thiết bị hỏng là của người làm công tác thư viện.'),
    ('nho', 'Điều 19', 'Điều 19 khoản 1 điểm c',
     T('người làm công tác thư viện trường trung học phải có trình độ nào?'),
     'Trung cấp trở lên ngành thông tin - thư viện; ngành khác cần chứng chỉ bồi dưỡng',
     ['Cao đẳng trở lên ngành thông tin - thư viện, không chấp nhận người học ngành khác',
      'Đại học trở lên ngành thông tin - thư viện hoặc tốt nghiệp ngành sư phạm bất kỳ',
      'Trung cấp trở lên ngành bất kỳ, không cần có chứng chỉ bồi dưỡng nghiệp vụ thư viện',
      'Cao đẳng trở lên ngành thông tin - thư viện, hoặc ngành khác có chứng chỉ tin học',
      'Sơ cấp trở lên ngành thông tin - thư viện, hoặc ngành khác có chứng chỉ bồi dưỡng',
      'Đại học sư phạm trở lên, có chứng chỉ bồi dưỡng nghiệp vụ quản lý thiết bị'],
     'Điều 19 khoản 1 điểm c: người làm công tác thư viện "Có trình độ từ trung cấp trở lên chuyên ngành thông tin - thư viện hoặc chuyên ngành tương đương; chuyên ngành khác có chứng chỉ bồi dưỡng kiến thức, kỹ năng nghề nghiệp chuyên ngành thông tin - thư viện do cơ quan, tổ chức có thẩm quyền cấp".'),
    ('nho', 'Điều 19', 'Điều 19 khoản 2 điểm b',
     T('ở Mức độ 2, kinh phí chi hoạt động hằng năm của thư viện phải bảo đảm tối thiểu bao nhiêu?'),
     'Tối thiểu 03% tổng ngân sách chi thường xuyên hằng năm',
     ['Tối thiểu 05% tổng ngân sách chi thường xuyên hằng năm', 'Tối thiểu 02% tổng ngân sách chi thường xuyên hằng năm',
      'Tối thiểu 10% tổng ngân sách chi thường xuyên hằng năm', 'Tối thiểu 03% tổng nguồn thu sự nghiệp hằng năm',
      'Tối thiểu 01% tổng ngân sách chi thường xuyên hằng năm', 'Tối thiểu 05% tổng nguồn thu học phí hằng năm'],
     'Điều 19 khoản 2 điểm b: "Kinh phí chi hoạt động hàng năm của thư viện bảo đảm tối thiểu 03% tổng ngân sách chi thường xuyên hằng năm của nhà trường". Kinh phí bố trí từ chi thường xuyên, thu dịch vụ thư viện, tài trợ, viện trợ và nguồn hợp pháp khác (khoản 1 điểm d).'),
    ('nho', 'Hiệu lực', 'Điều 2 (Thông tư)',
     'Thông tư 16/2022/TT-BGDĐT ban hành Quy định tiêu chuẩn thư viện cơ sở giáo dục mầm non và phổ thông có hiệu lực thi hành từ ngày nào?',
     '07/01/2023',
     ['01/01/2023', '07/11/2022', '15/01/2023', '01/9/2022', '11/7/2020', '31/01/2025'],
     'Điều 2 của Thông tư: "Thông tư này có hiệu lực thi hành kể từ ngày 07 tháng 01 năm 2023". 11/7/2020 là ngày có hiệu lực của TT 13/2020 (tiêu chuẩn cơ sở vật chất) và TT 14/2020 (phòng học bộ môn); 31/01/2025 là của TT 23/2024.'),
]

KEYPOINTS = [
    'P5 · Thư viện THPT (TT 16/2022, hiệu lực 07/01/2023) – Mức độ 1: mỗi HS ≥ 05 bản sách, mỗi GV ≥ 01 bộ sách theo bộ môn; diện tích cho 30–50% HS × 0,60 m²/HS, tổng ≥ 60 m² (không tính không gian mở); ưu tiên tầng một, gần khối phòng học; mượn trả bằng phiếu hoặc hình thức phù hợp.',
    'P5 · Mức độ 2: ≥ 06 bản sách/HS; 06 tên báo, tạp chí × ≥ 03 bản; 35% học liệu điện tử, mục lục điện tử; phòng đọc HS ≥ 45 chỗ, GV ≥ 20 chỗ, ≥ 2,4 m²/chỗ; kho kín 2,5 m² – kho mở 4,5 m²/1.000 đơn vị; mượn trả ≥ 06 m²/người; phần mềm quản lý thư viện.',
    'P5 · Hoạt động Mức độ 2: tiết đọc ≥ 03 tiết/học kỳ/lớp, tiết học ≥ 01 tiết/học kỳ/môn; 100% GV và ≥ 80% HS đọc, mượn sách hằng năm; liên thông ≥ 01 lần/năm học. Quản lý: Hiệu trưởng phê duyệt kế hoạch, bố trí người làm thư viện; tổ trưởng CM xây dựng kế hoạch gắn với tổ; người làm thư viện có trình độ trung cấp thông tin - thư viện trở lên (hoặc chứng chỉ bồi dưỡng); Mức độ 2: kinh phí ≥ 03% chi thường xuyên.',
]

if __name__ == '__main__':
    append_items(sys.argv[1], 5, 'c04-p5', Q, seed=4501, counts={'A': 3, 'B': 4, 'C': 4, 'D': 3}, keypoints=KEYPOINTS, law=LAW)
