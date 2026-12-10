"""CHƯƠNG 3 — PHẦN 6: Luật 123/2025/QH15 sửa đổi, bổ sung một số điều của Luật Giáo dục — kho phương án sai (v2).
Chạy (từ gốc dự án): python3 tools/ch3/part6.py src/data/chapters/chuong-03.md
Nguồn duy nhất: sources/chuong-03/123_2025_QH15_Luat-sua-doi-Luat-Giao-duc.md
"Điều N" là điều của Luật Giáo dục được sửa (theo khoản tương ứng của Điều 1 Luật 123); "Luật 123 – Điều 2" là điều khoản thi hành.
Phổ cập mầm non: Luật viết "từ 03 tuổi đến 06 tuổi" (NQ 71 viết "từ 3 đến 5 tuổi") → không dùng "03–05" làm nhiễu.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'nd259'))
from lib import append_items  # noqa: E402

LAW = 'Luật 123/2025/QH15 (sửa đổi Luật Giáo dục)'


def T(s):
    return 'Theo Luật Giáo dục (sửa đổi bởi Luật 123/2025/QH15), ' + s


Q = [
    ('nho', 'Luật 123 – Điều 2', 'Điều 2 khoản 1, 2',
     'Luật 123/2025/QH15 sửa đổi, bổ sung một số điều của Luật Giáo dục có hiệu lực thi hành từ ngày nào (trừ một số khoản có hiệu lực sau)?',
     '01/01/2026',
     ['01/7/2026', '10/12/2025', '01/9/2026', '10/5/2026', '01/3/2026', '15/02/2026'],
     'Điều 2 khoản 1: "Luật này có hiệu lực thi hành từ ngày 01 tháng 01 năm 2026", trừ một số khoản có hiệu lực từ 01/7/2026 (khoản 2) như thẩm quyền thành lập trường, việc miễn phí sách giáo khoa. Luật được thông qua ngày 10/12/2025.'),
    ('nho', 'Điều 14', 'Điều 1 khoản 4 (Điều 14 khoản 1)',
     T('giáo dục bắt buộc gồm những cấp học nào?'),
     'Tiểu học và trung học cơ sở',
     ['Mầm non 5 tuổi và cấp tiểu học', 'Tiểu học, THCS và cấp THPT', 'Chỉ riêng giáo dục tiểu học', 'Mầm non, tiểu học và THCS',
      'Trung học cơ sở và THPT', 'Tiểu học và cấp trung học nghề'],
     'Điều 14 khoản 1 (sửa đổi): "Giáo dục tiểu học và giáo dục trung học cơ sở là giáo dục bắt buộc. Nhà nước thực hiện phổ cập giáo dục mầm non cho trẻ em từ 03 tuổi đến 06 tuổi." Điều lệ trường (TT 15/2026) cũng giao trường tổ chức giáo dục bắt buộc cấp tiểu học và THCS.'),
    ('hieu', 'Điều 14', 'Điều 1 khoản 4 (Điều 14 khoản 1)',
     T('Nhà nước thực hiện phổ cập giáo dục mầm non cho trẻ em ở độ tuổi nào?'),
     'Từ 03 tuổi đến 06 tuổi',
     ['Từ 04 tuổi đến 06 tuổi', 'Từ 05 tuổi đến 06 tuổi', 'Từ 02 tuổi đến 06 tuổi', 'Từ 03 tuổi đến 04 tuổi',
      'Từ 24 tháng đến 06 tuổi', 'Từ 01 tuổi đến 06 tuổi'],
     'Điều 14 khoản 1 (sửa đổi): "Nhà nước thực hiện phổ cập giáo dục mầm non cho trẻ em từ 03 tuổi đến 06 tuổi" (trước đây chỉ phổ cập cho trẻ 5 tuổi). NQ 71-NQ/TW diễn đạt mục tiêu là "phổ cập giáo dục mầm non cho trẻ em từ 3 đến 5 tuổi".'),
    ('hieu', 'Điều 12', 'Điều 1 khoản 3 (Điều 12 khoản 1, 2)',
     T('văn bằng của hệ thống giáo dục quốc dân được thể hiện dưới dạng nào?'),
     'Giấy hoặc số',
     ['Chỉ bản giấy', 'Chỉ bản số', 'Giấy có dấu nổi', 'Số, có mã QR', 'Bản in màu', 'Giấy, ép nhựa'],
     'Điều 12 khoản 1 (sửa đổi): "Văn bằng của hệ thống giáo dục quốc dân là văn bản thể hiện dưới dạng giấy hoặc số…". Văn bằng gồm bằng tốt nghiệp THPT, bằng trung học nghề, trung cấp, cao đẳng, cử nhân, thạc sĩ, tiến sĩ… — không còn bằng tốt nghiệp THCS.'),
    ('van-dung', 'Điều 34', 'Điều 1 khoản 9 (Điều 34 khoản 1)',
     T('em Minh học hết lớp 9 năm học 2025 – 2026 và đủ điều kiện hoàn thành chương trình THCS. Em được công nhận bằng hình thức nào?'),
     'Hiệu trưởng xác nhận học bạ hoàn thành THCS',
     ['Bằng tốt nghiệp THCS do Sở GD&ĐT cấp', 'Bằng tốt nghiệp THCS do hiệu trưởng cấp',
      'Giấy chứng nhận tốt nghiệp THCS tạm thời', 'Bằng tốt nghiệp THCS do Chủ tịch UBND xã cấp',
      'Giấy chứng nhận hoàn thành chương trình GDPT', 'Bằng THCS kèm học bạ có xác nhận của Sở'],
     'Điều 34 khoản 1 (sửa đổi): học sinh học hết chương trình tiểu học, THCS đủ điều kiện "thì được hiệu trưởng nhà trường xác nhận học bạ việc hoàn thành chương trình giáo dục tiểu học, chương trình giáo dục trung học cơ sở". Danh mục văn bằng (Điều 12) không còn bằng tốt nghiệp THCS; giấy chứng nhận hoàn thành chương trình GDPT dành cho cấp THPT.'),
    ('van-dung', 'Luật 123 – Điều 2', 'Điều 2 khoản 3 điểm đ',
     T('chị Hoa có bằng tốt nghiệp THCS cấp năm 2010, nay dùng trong hồ sơ dự tuyển. Bằng này còn giá trị không?'),
     'Vẫn có giá trị pháp lý để sử dụng',
     ['Hết giá trị từ ngày 01/01/2026', 'Phải đổi sang xác nhận học bạ', 'Chỉ có giá trị đến hết 31/12/2026',
      'Chỉ dùng học tập, không dùng tuyển dụng', 'Phải được Sở GD&ĐT xác nhận lại', 'Hết giá trị từ ngày 01/7/2026'],
     'Điều 2 khoản 3 điểm đ: "Bằng tốt nghiệp trung học cơ sở được cấp trước ngày 01 tháng 01 năm 2026 tiếp tục có giá trị pháp lý để sử dụng trong học tập, tuyển dụng và các giao dịch dân sự khác theo quy định của pháp luật".'),
    ('nho', 'Điều 34', 'Điều 1 khoản 9 (Điều 34 khoản 2)',
     T('giấy chứng nhận hoàn thành chương trình giáo dục phổ thông được sử dụng để làm gì?'),
     'Đăng ký dự thi lấy bằng hoặc học GDNN',
     ['Thay bằng tốt nghiệp THPT khi xét tuyển đại học', 'Đăng ký học thẳng lên trình độ đại học',
      'Dự tuyển viên chức thay cho bằng THPT', 'Tự động đổi thành bằng sau 12 tháng',
      'Thay bằng THPT khi học trình độ cao đẳng', 'Xét tuyển thẳng vào trình độ trung cấp'],
     'Điều 34 khoản 2 (sửa đổi): học sinh không dự thi hoặc thi không đạt được hiệu trưởng cấp giấy chứng nhận hoàn thành chương trình GDPT; giấy này "được sử dụng để đăng ký dự thi lấy bằng tốt nghiệp trung học phổ thông khi người học có nhu cầu hoặc để theo học giáo dục nghề nghiệp". Đại học, cao đẳng, trung cấp dành cho người đã tốt nghiệp THPT, trung học nghề hoặc tương đương (Điều 35, 38).'),
    ('hieu', 'Điều 34', 'Điều 1 khoản 9 (Điều 34 khoản 2)',
     T('học sinh học hết chương trình THPT, đủ điều kiện dự thi và thi đạt yêu cầu thì được ai cấp bằng tốt nghiệp THPT?'),
     'Hiệu trưởng nhà trường',
     ['Giám đốc Sở GD&ĐT', 'Bộ trưởng Bộ GD&ĐT', 'Chủ tịch UBND tỉnh', 'Hội đồng thi tốt nghiệp', 'Trưởng phòng Khảo thí',
      'Cục Quản lý chất lượng'],
     'Điều 34 khoản 2 (sửa đổi): học sinh đủ điều kiện "được dự thi, đạt yêu cầu được hiệu trưởng nhà trường cấp bằng tốt nghiệp trung học phổ thông". Điều lệ trường (TT 15/2026, Điều 10, 22) cũng giao hiệu trưởng trường THPT cấp bằng.'),
    ('nho', 'Điều 28', 'Điều 1 khoản 7 (Điều 28 khoản 1 điểm c)',
     T('tuổi của học sinh vào học lớp mười được xác định thế nào?'),
     '15 tuổi, tính theo năm',
     ['15 tuổi, tính theo ngày sinh', '16 tuổi, tính theo năm', '14 tuổi, tính theo năm', '15 tuổi, tính theo tháng',
      '16 tuổi, tính theo ngày sinh', '14 tuổi, tính theo tháng'],
     'Điều 28 khoản 1 điểm c (sửa đổi): giáo dục THPT thực hiện trong 03 năm học, từ lớp mười đến hết lớp mười hai; học sinh vào lớp mười phải hoàn thành chương trình THCS hoặc tương đương; "Tuổi của học sinh vào học lớp mười là 15 tuổi và được tính theo năm."'),
    ('nho', 'Điều 32', 'Điều 1 khoản 8 (Điều 32 khoản 1 điểm a)',
     T('sách giáo khoa giáo dục phổ thông được thể hiện dưới những dạng nào?'),
     'Sách in, sách chữ nổi Braille, sách điện tử',
     ['Sách in, sách nói và sách điện tử có minh họa', 'Sách in, sách điện tử và video bài giảng số',
      'Chỉ sách in theo một mẫu thống nhất toàn quốc', 'Sách in, sách chữ nổi Braille và sách nói',
      'Sách điện tử, học liệu số và sách nói audio', 'Sách in, sách tranh và sách điện tử'],
     'Điều 32 khoản 1 điểm a (sửa đổi): "sách giáo khoa thể hiện dưới dạng sách in, sách chữ nổi Braille, sách điện tử". Bộ trưởng Bộ GD&ĐT quyết định một bộ sách giáo khoa sử dụng thống nhất toàn quốc; Chính phủ quy định việc miễn phí sách giáo khoa (điểm b).'),
    ('hieu', 'Điều 52', 'Điều 1 khoản 15 (Điều 52 khoản 2 điểm b)',
     T('ai có thẩm quyền quyết định thành lập trường trung học phổ thông công lập?'),
     'Chủ tịch Ủy ban nhân dân cấp tỉnh',
     ['Giám đốc Sở Giáo dục và Đào tạo', 'Chủ tịch Ủy ban nhân dân cấp xã', 'Bộ trưởng Bộ Giáo dục và Đào tạo',
      'Chủ tịch Hội đồng nhân dân cấp tỉnh', 'Giám đốc Sở Nội vụ của tỉnh', 'Thủ tướng Chính phủ theo đề nghị tỉnh'],
     'Điều 52 khoản 2 điểm b (sửa đổi): "Chủ tịch Ủy ban nhân dân cấp tỉnh quyết định đối với trường trung học phổ thông; trường phổ thông có nhiều cấp học… trong đó có cấp học cao nhất là trung học phổ thông; trường trung cấp, trường trung học nghề". Chủ tịch UBND cấp xã: mầm non, tiểu học, THCS; Bộ trưởng: dự bị đại học, cao đẳng, đại học.'),
    ('van-dung', 'Điều 66b', 'Điều 1 khoản 22 (Điều 66b khoản 1)',
     T('viên chức Quản trị công sở làm việc tại trường THPT công lập thuộc nhóm nhân sự nào?'),
     'Nhân sự hỗ trợ giáo dục',
     ['Nhà giáo cơ hữu của trường', 'Cán bộ quản lý giáo dục', 'Cán bộ quản lý cơ sở giáo dục', 'Nhân sự khác ngoài hỗ trợ',
      'Công chức ngành giáo dục', 'Nhân viên hợp đồng dịch vụ'],
     'Điều 66b khoản 1 (bổ sung): nhân sự hỗ trợ giáo dục gồm "người làm việc ở vị trí việc làm chuyên môn, nghiệp vụ nhưng không phải là nhà giáo, vị trí việc làm hỗ trợ và vị trí việc làm khác…"; ở cơ sở công lập được hưởng phụ cấp ưu đãi nghề và các chế độ khác theo quy định của Chính phủ. Cán bộ quản lý giáo dục là công chức (Điều 66a).'),
    ('hieu', 'Điều 66a', 'Điều 1 khoản 22 (Điều 66a khoản 1, 2)',
     T('hiệu trưởng trường THPT công lập (cán bộ quản lý cơ sở giáo dục công lập) có tư cách nào?'),
     'Viên chức quản lý',
     ['Công chức quản lý', 'Công chức lãnh đạo', 'Cán bộ chuyên trách', 'Người lao động', 'Cán bộ do bầu cử',
      'Người làm hợp đồng'],
     'Điều 66a khoản 2 điểm a (bổ sung): "Cán bộ quản lý cơ sở giáo dục công lập là viên chức quản lý, làm việc ở vị trí việc làm quản lý trong cơ sở giáo dục". Còn cán bộ quản lý giáo dục (ở cơ quan quản lý giáo dục) "là công chức" (khoản 1 điểm a).'),
    ('nho', 'Điều 66', 'Điều 1 khoản 21 (Điều 66 khoản 1 điểm a)',
     T('nhà giáo được tuyển dụng và thực hiện chế độ làm việc toàn thời gian tại duy nhất một cơ sở giáo dục được gọi là gì?'),
     'Nhà giáo cơ hữu',
     ['Nhà giáo đồng cơ hữu', 'Nhà giáo thỉnh giảng', 'Nhà giáo biên chế', 'Nhà giáo hợp đồng', 'Nhà giáo chuyên trách',
      'Nhà giáo chính thức'],
     'Điều 66 khoản 1 (sửa đổi): nhà giáo gồm nhà giáo cơ hữu ("được tuyển dụng và thực hiện chế độ làm việc toàn thời gian tại duy nhất một cơ sở giáo dục"), nhà giáo đồng cơ hữu (GDNN, GDĐH công lập), nhà giáo hợp đồng toàn thời gian sau khi nghỉ hưu, nhà giáo thỉnh giảng.'),
    ('van-dung', 'Điều 99', 'Điều 1 khoản 24 (Điều 99 khoản 3, 4)',
     T('em Tú học lớp 11 tại một trường THPT tư thục ở Cà Mau. Học phí của em được xử lý thế nào?'),
     'Được hỗ trợ, mức do HĐND tỉnh quyết định',
     ['Được miễn hoàn toàn như trường công lập', 'Tự đóng toàn bộ, không được hỗ trợ',
      'Được hỗ trợ 50% theo mức Chính phủ ấn định', 'Được hỗ trợ, mức do hiệu trưởng quyết định',
      'Được hỗ trợ, mức do UBND xã quyết định', 'Được miễn nếu học lực đạt loại tốt'],
     'Điều 99 khoản 3 (sửa đổi): học sinh phổ thông trong cơ sở giáo dục công lập được miễn học phí; học sinh trong cơ sở dân lập, tư thục "được Nhà nước hỗ trợ tiền đóng học phí; mức hỗ trợ do Hội đồng nhân dân cấp tỉnh quyết định", theo khung học phí của Chính phủ và không vượt mức thu của trường.'),
    ('hieu', 'Luật 123 – Điều 2', 'Điều 2 khoản 3 điểm b',
     T('kể từ ngày 01/01/2026, hội đồng trường của cơ sở giáo dục phổ thông công lập kết thúc hoạt động và phải bàn giao toàn bộ hồ sơ, tài liệu liên quan cho ai?'),
     'Hiệu trưởng nhà trường',
     ['Sở Giáo dục và Đào tạo', 'Bí thư chi bộ nhà trường', 'Chủ tịch công đoàn cơ sở', 'Tổ trưởng tổ văn phòng',
      'Văn thư của nhà trường', 'Lưu trữ lịch sử tỉnh'],
     'Điều 2 khoản 3 điểm b: "Kể từ ngày 01 tháng 01 năm 2026, hội đồng trường của nhà trẻ, trường mẫu giáo, trường mầm non và cơ sở giáo dục phổ thông công lập kết thúc hoạt động, có trách nhiệm bàn giao toàn bộ hồ sơ, tài liệu liên quan cho hiệu trưởng; hiệu trưởng có trách nhiệm thông báo cho cơ quan quản lý trực tiếp trong thời gian 06 tháng".'),
]

KEYPOINTS = [
    'P6 · Luật 123/2025/QH15 sửa đổi Luật Giáo dục (thông qua 10/12/2025, hiệu lực 01/01/2026; một số khoản từ 01/7/2026). Giáo dục bắt buộc: tiểu học + THCS; phổ cập mầm non từ 03 đến 06 tuổi. Văn bằng dạng giấy hoặc số; không còn bằng tốt nghiệp THCS (hiệu trưởng xác nhận học bạ), bằng THCS cấp trước 01/01/2026 vẫn có giá trị. Hiệu trưởng cấp bằng tốt nghiệp THPT; không dự thi/thi không đạt → giấy chứng nhận hoàn thành chương trình GDPT (dùng để thi lấy bằng hoặc học GDNN). Vào lớp 10: 15 tuổi, tính theo năm.',
    'P6 · SGK: sách in, chữ nổi Braille, điện tử; Bộ trưởng quyết định một bộ SGK thống nhất. Thành lập trường THPT: Chủ tịch UBND cấp tỉnh (TH, THCS: cấp xã). Nhà giáo cơ hữu = toàn thời gian tại một cơ sở. CBQL cơ sở giáo dục công lập = viên chức quản lý; CBQL giáo dục = công chức. Quản trị công sở, kế toán, văn thư… = nhân sự hỗ trợ giáo dục (công lập hưởng phụ cấp ưu đãi nghề). Học phí: công lập miễn; tư thục được hỗ trợ, mức do HĐND tỉnh quyết định. Hội đồng trường phổ thông công lập kết thúc từ 01/01/2026, bàn giao hồ sơ cho hiệu trưởng.',
]

if __name__ == '__main__':
    append_items(sys.argv[1], 6, 'c03-p6', Q, seed=3606, keypoints=KEYPOINTS, law=LAW)
