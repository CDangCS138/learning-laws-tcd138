# -*- coding: utf-8 -*-
"""Bảng so sánh Chương 4. Chạy lại an toàn:
    python3 tools/ch4/compare.py src/data/chapters/chuong-04.md

Chương 4 gồm nhiều văn bản (Luật TSC, NĐ 186, TT 13/2020 + TT 23/2024, VBHN 04 phòng học bộ môn, TT 16/2022)
nên "Điều N" lặp giữa các phần: bảng gắn theo (part, article) hoặc (part, article, từ khóa) — từ khóa phải có trong câu hỏi.
Nội dung bảng chỉ lấy từ văn bản trong sources/chuong-04/. Ô "—": văn bản không quy định ở mức đó.
"""
import json, sys

C = []


def add(cid, title, keys, columns, rows, note=None):
    for r in rows:
        assert len(r) == len(columns), (cid, r)
    d = {'id': cid, 'title': title, 'columns': columns, 'rows': rows}
    if note:
        d['note'] = note
    C.append((d, keys))


add('ch4-tham-quyen-dinh-muc',
    'Ai quy định tiêu chuẩn, định mức sử dụng tài sản công (Luật TSC Điều 26)',
    [(1, 'Điều 26'), (1, 'Điều 24'), (1, 'Điều 25')],
    ['Cơ quan', 'Loại tài sản'],
    [
        ['Chính phủ', 'Trụ sở làm việc, cơ sở hoạt động sự nghiệp; xe ô tô; tài sản công của cơ quan Việt Nam ở nước ngoài'],
        ['Thủ tướng Chính phủ', 'Tài sản đặc biệt tại đơn vị lực lượng vũ trang nhân dân; nhà ở công vụ; máy móc, thiết bị và tài sản công được sử dụng phổ biến tại cơ quan, tổ chức, đơn vị'],
        ['Bộ, cơ quan ngang Bộ (lĩnh vực giáo dục: Bộ GD&ĐT)', 'Quy định chi tiết, hướng dẫn tiêu chuẩn, định mức sử dụng tài sản chuyên dùng thuộc lĩnh vực quản lý của Bộ'],
    ],
    'Kiểm tra việc tuân thủ tiêu chuẩn, định mức thực hiện trong toàn bộ quy trình: đầu tư xây dựng, mua sắm, giao, thuê, '
    'sử dụng, xử lý tài sản công (Điều 27). Với trường công lập, đất và công trình gắn liền với đất gọi là "cơ sở hoạt động sự nghiệp".')

add('ch4-hinh-thuc-xu-ly',
    'Các hình thức xử lý tài sản công (Luật TSC Điều 40–47; NĐ 186)',
    [(2, 'Điều 40'), (2, 'Điều 41'), (2, 'Điều 42'), (2, 'Điều 45'), (2, 'Điều 47'),
     (3, 'Điều 18'), (3, 'Điều 57'), (3, 'Điều 29'), (3, 'Điều 34')],
    ['Hình thức', 'Áp dụng khi (ví dụ)', 'Điểm cần nhớ'],
    [
        ['Thu hồi',
         'Trụ sở làm việc không sử dụng liên tục quá 12 tháng; tài sản dùng không đúng đối tượng, vượt tiêu chuẩn, định mức, sai mục đích, cho mượn…',
         'Nghiêm cấm tháo dỡ, thay đổi bộ phận của tài sản đã có quyết định thu hồi; bàn giao trong 30 ngày; chậm bàn giao thì bên chậm chịu chi phí, không dùng ngân sách (NĐ Điều 18)'],
        ['Điều chuyển',
         'Từ nơi thừa sang nơi thiếu theo tiêu chuẩn, định mức; không có nhu cầu sử dụng thường xuyên…',
         'Chỉ giữa cơ quan nhà nước, đơn vị lực lượng vũ trang, đơn vị sự nghiệp công lập, cơ quan Đảng, Mặt trận, tổ chức chính trị - xã hội; bên nhận trả chi phí hợp lý, không trả giá trị tài sản; không điều chuyển tài sản đang cho thuê, liên doanh, liên kết (NĐ Điều 57)'],
        ['Bán',
         'Tài sản bị thu hồi xử lý bằng bán; không còn hoặc giảm nhu cầu sử dụng; sắp xếp lại; thanh lý theo hình thức bán',
         'Không áp dụng với đất, tài sản gắn liền với đất; mặc định đấu giá, tài sản giá trị nhỏ được niêm yết giá hoặc chỉ định'],
        ['Thanh lý',
         'Hết hạn sử dụng; chưa hết hạn nhưng hư hỏng không sửa được hoặc sửa không hiệu quả (chi phí sửa dự kiến > 30% nguyên giá); nhà, tài sản gắn liền với đất phải phá dỡ theo quyết định',
         'Hình thức: phá dỡ, hủy bỏ hoặc bán. Cấp có thẩm quyền quyết định trong 20 ngày từ khi đủ hồ sơ; tổ chức thanh lý trong 30 ngày (tài sản khác) hoặc 60 ngày (nhà, tài sản gắn liền với đất)'],
        ['Tài sản bị mất, bị hủy hoại',
         'Thiên tai, hỏa hoạn, nguyên nhân khác',
         'Báo cáo cấp có thẩm quyền, ghi giảm theo quyết định; hủy hoại một phần còn sửa dùng được thì không làm thủ tục xử lý, chỉ điều chỉnh nguyên giá (NĐ Điều 34 khoản 5)'],
    ])

add('ch4-tham-quyen-ban-thanh-ly',
    'Thẩm quyền quyết định bán, thanh lý tài sản tại đơn vị sự nghiệp công lập thuộc địa phương (NĐ 186 Điều 58–59, sửa bởi NĐ 286)',
    [(3, 'Điều 58'), (3, 'Điều 59')],
    ['Người quyết định', 'Bán (Điều 58)', 'Thanh lý (Điều 59)'],
    [
        ['Chủ tịch UBND cấp tỉnh (quyết định hoặc phân cấp)',
         'Nguyên giá từ 250 triệu đồng trở lên/01 đơn vị tài sản',
         'Nguyên giá từ 500 triệu đồng trở lên/01 đơn vị tài sản'],
        ['Đơn vị có tài sản (trường không tự bảo đảm chi thường xuyên và chi đầu tư)',
         'Nguyên giá dưới 250 triệu đồng/01 đơn vị tài sản; và tài sản từ 250 triệu trở lên nếu được phân cấp',
         'Nguyên giá dưới 500 triệu đồng/01 đơn vị tài sản; và tài sản từ 500 triệu trở lên nếu được phân cấp'],
        ['Đơn vị tự bảo đảm chi thường xuyên và chi đầu tư', 'Tự quyết định bán tài sản tại đơn vị mình', 'Tự quyết định thanh lý tài sản tại đơn vị mình'],
    ],
    'Tài sản chưa được theo dõi trên sổ kế toán: tính theo giá trị đánh giá lại từ 50 triệu đồng trở lên (NĐ 286 sửa điểm a, b). '
    'Đơn vị trực thuộc Bộ, cơ quan trung ương: Bộ trưởng, Thủ trưởng cơ quan trung ương thay cho Chủ tịch UBND tỉnh.')

add('ch4-phuong-thuc-ban',
    'Phương thức bán tài sản công (Luật TSC Điều 43; NĐ 186 Điều 13, 26, 27)',
    [(3, 'Điều 26'), (3, 'Điều 13'), (3, 'Điều 24'), (1, 'Điều 3', 'bán trực tiếp')],
    ['Tiêu chí', 'Đấu giá', 'Niêm yết giá', 'Chỉ định'],
    [
        ['Áp dụng',
         'Mặc định khi bán tài sản công; luôn áp dụng khi bán xe ô tô',
         'Nguyên giá dưới 250 triệu đồng/01 đơn vị tài sản và giá trị đánh giá lại từ 10 đến dưới 50 triệu đồng',
         'Nguyên giá dưới 250 triệu đồng và giá trị đánh giá lại dưới 10 triệu đồng; tài sản không đủ tiêu chuẩn tài sản cố định'],
        ['Vật tư, vật liệu thu hồi (bảo dưỡng, sửa chữa)', 'Từ 50 triệu đồng trở lên', 'Từ 10 triệu đến dưới 50 triệu đồng', 'Dưới 10 triệu đồng'],
        ['Giá', 'Người đứng đầu đơn vị tổ chức bán quyết định giá khởi điểm (không gồm VAT)', 'Bán đúng giá niêm yết',
         '—'],
        ['Thủ tục chính', 'Thuê tổ chức đấu giá tổ chức phiên đấu',
         'Niêm yết, thông báo 05 ngày làm việc; nhiều người đăng ký thì bốc thăm công khai; không ai mua thì giảm giá, mỗi lần không quá 10%',
         'Thông báo công khai 05 ngày làm việc; giảm giá theo nguyên tắc như niêm yết giá'],
    ],
    'Không được mua theo phương thức niêm yết giá: người có thẩm quyền quyết định bán, người trực tiếp giám định, đánh giá lại giá trị tài sản '
    'và cha, mẹ, vợ, chồng, con, anh, chị, em ruột của họ (NĐ Điều 26 khoản 3). Luật gọi niêm yết giá và chỉ định là "bán trực tiếp".')

add('ch4-cqnn-dvsn',
    'Cơ quan nhà nước và đơn vị sự nghiệp công lập: khác nhau về kinh phí, số tiền thu được',
    [(2, 'Điều 60'), (2, 'Điều 39'), (2, 'Điều 62'), (3, 'Điều 60'), (3, 'Điều 41')],
    ['Nội dung', 'Cơ quan nhà nước', 'Đơn vị sự nghiệp công lập (trường THPT)'],
    [
        ['Kinh phí bảo dưỡng, sửa chữa tài sản', 'Nhà nước bảo đảm (Luật Điều 39)', 'Đơn vị tự bảo đảm bằng nguồn kinh phí được phép sử dụng (Luật Điều 60)'],
        ['Kinh phí tiêu hủy tài sản', 'Ngân sách nhà nước bảo đảm (NĐ Điều 33 khoản 5)', 'Nguồn kinh phí được phép sử dụng của đơn vị (NĐ Điều 60 khoản 2)'],
        ['Mua sắm trong dự toán được giao', '—', 'Theo pháp luật đấu thầu, không phải trình ban hành Quyết định mua sắm (NĐ Điều 41)'],
        ['Số tiền còn lại sau xử lý tài sản', '—',
         'Bổ sung quỹ phát triển hoạt động sự nghiệp; đơn vị do Nhà nước bảo đảm toàn bộ chi thường xuyên thì nộp ngân sách (Luật Điều 62)'],
    ])

add('ch4-phu-tro-kinh-doanh',
    'Hoạt động phụ trợ và kinh doanh, cho thuê tài sản công tại trường công lập',
    [(2, 'Điều 55'), (2, 'Điều 57'), (3, 'Điều 48'), (3, 'Điều 51'), (3, 'Điều 54'), (2, 'Điều 52', 'không được bố trí')],
    ['Tiêu chí', 'Hoạt động phụ trợ', 'Kinh doanh, cho thuê, liên doanh, liên kết'],
    [
        ['Ví dụ ở trường học', 'Dịch vụ ăn uống (căng tin), cửa hàng tiện ích, trông giữ xe cho cán bộ, viên chức, người lao động, học sinh',
         'Cung cấp dịch vụ cho đối tượng khác không phải đối tượng được cung cấp dịch vụ sự nghiệp công của trường (vd. cho câu lạc bộ ngoài thuê nhà thi đấu)'],
        ['Thủ tục', 'Lập hồ sơ đề nghị, cấp có thẩm quyền quyết định khai thác; không phải lập Đề án',
         'Lập Đề án sử dụng tài sản công vào mục đích đó, báo cáo cấp có thẩm quyền quyết định'],
        ['Cách cho thuê', '—', 'Đấu giá; cho thuê trực tiếp nếu dưới 30 ngày/01 lần thuê hoặc gói thuê dưới 50 triệu đồng/01 lần'],
        ['Nghĩa vụ tài chính', '—', 'Đơn vị thuộc lĩnh vực giáo dục và đào tạo không phải nộp khoản tối thiểu 2% doanh thu; vẫn nộp thuế, phí, lệ phí'],
        ['Kinh phí', '—', 'Không bố trí ngân sách mua sắm tài sản chỉ để kinh doanh, cho thuê; Nhà nước không cấp kinh phí bảo dưỡng tài sản chỉ dùng vào mục đích này (dùng nguồn thu)'],
    ],
    'Chỉ được cho thuê tài sản chưa sử dụng hết công suất hoặc tài sản đầu tư theo dự án để cho thuê không do ngân sách đầu tư (Luật Điều 57).')

add('ch4-csvc-thpt-muc-do',
    'Tiêu chuẩn cơ sở vật chất trường THPT: tối thiểu – mức độ 1 – mức độ 2 (TT 13/2020, sửa bởi TT 23/2024)',
    [(4, 'Điều 17'), (4, 'Điều 18'), (4, 'Điều 19'), (4, 'Điều 20'), (4, 'Chuyển tiếp')],
    ['Tiêu chí', 'Tối thiểu (Điều 18)', 'Mức độ 1 (Điều 19)', 'Mức độ 2 (Điều 20)'],
    [
        ['Phòng học bộ môn', 'Tối thiểu 05 phòng', 'Tối thiểu 06 phòng; trên 30 lớp tối thiểu 08 phòng', 'Tối thiểu 08 phòng'],
        ['Thư viện (theo TT 16/2022)', 'Đạt CSVC thư viện Mức độ 1', 'Đạt CSVC thư viện Mức độ 2', 'Như mức độ 1'],
        ['Phòng các tổ chuyên môn', 'Tối thiểu 01 phòng dùng chung; trên 30 lớp tối thiểu 02 phòng', 'Như tối thiểu', 'Đủ số phòng tương ứng số tổ chuyên môn'],
        ['Phòng nghỉ, phòng giáo viên', '—', '—', 'Phòng nghỉ GV tối thiểu 01, liền kề khối phòng học, 10 lớp có 01 phòng; có phòng giáo viên'],
        ['Phòng truyền thống, phòng Đoàn', 'Mỗi loại 01 phòng; phòng Đoàn có thể kết hợp với phòng truyền thống', 'Như tối thiểu', 'Bố trí riêng biệt'],
        ['Phòng HT, PHT; khu vệ sinh', 'Có phòng HT, PHT; vệ sinh bố trí theo khối phòng chức năng', 'Phòng riêng cho HT và từng PHT; khu vệ sinh GV và HS riêng cho mỗi tầng nhà, mỗi dãy phòng học', 'Như mức độ 1'],
        ['Sân thể dục thể thao', 'Sân chung toàn trường; sân TDTT an toàn, có dụng cụ', 'Ngăn cách khối phòng bằng dải cây xanh; có khu tập có mái che', 'Sân tập riêng cho từng môn; nhà đa năng'],
        ['Tỷ lệ công trình kiên cố', 'Không dưới 60%', 'Không dưới 80%', 'Tất cả kiên cố, cấp IV trở lên'],
        ['Mật độ sử dụng đất', '—', 'Xây dựng ≤ 45%; sân vườn ≥ 30%; giao thông nội bộ ≥ 25%', 'Như mức độ 1'],
    ],
    'Chung cho mọi mức: quy mô 15–50 lớp; đất ≥ 10 m²/HS (đô thị loại III trở lên ≥ 6 m²); công trình dạy học ≤ 05 tầng; phòng học ≥ 0,6 phòng/lớp. '
    'Mức độ 1 bao gồm tiêu chuẩn tối thiểu, mức độ 2 bao gồm mức độ 1. TT 23/2024 có hiệu lực 31/01/2025, chuyển tiếp 05 năm cho trường đã được công nhận.')

add('ch4-kien-co',
    'Công trình kiên cố và bán kiên cố (TT 13/2020 Điều 2, sửa bởi TT 23/2024)',
    [(4, 'Điều 2'), (4, 'Điều 18', 'kiên cố')],
    ['Tiêu chí', 'Kiên cố', 'Bán kiên cố'],
    [
        ['Niên hạn sử dụng', 'Không nhỏ hơn 50 năm', 'Nhỏ hơn 50 năm'],
        ['Kết cấu chính (chịu lực; mái; tường bao che)', 'Cả ba kết cấu bằng vật liệu bền chắc', 'Hai trong ba kết cấu đạt, bắt buộc có kết cấu chịu lực chính'],
        ['Vật liệu bền chắc', 'Chịu lực: bê tông cốt thép, gạch/đá, sắt/thép/gỗ bền chắc; mái: bê tông cốt thép, tôn, ngói; tường bao: bê tông cốt thép, gạch/đá, gỗ/kim loại', '—'],
    ],
    'TT 13/2020 ban đầu lấy mốc 20 năm; TT 23/2024 nâng lên 50 năm.')

add('ch4-phong-hoc-bo-mon',
    'Quy cách phòng học bộ môn trường THPT (VBHN 04: TT 14/2020, sửa bởi TT 14/2025)',
    [(4, 'Điều 4'), (4, 'Điều 5'), (4, 'Điều 6')],
    ['Hạng mục', 'Quy định'],
    [
        ['Các phòng của trường THPT', 'Vật lí, Hóa học, Sinh học, Công nghệ, Tin học, Ngoại ngữ, Âm nhạc, Mĩ thuật, Khoa học xã hội (dùng chung cho Lịch sử, Địa lí, GDKT&PL); bỏ phòng "Đa chức năng"'],
        ['Vật lí, Hóa học, Sinh học, Tin học, Ngoại ngữ', '2,00 m²/học sinh; mỗi phòng không nhỏ hơn 60 m²'],
        ['Công nghệ, Âm nhạc, Mĩ thuật', '2,45 m²/học sinh; mỗi phòng không nhỏ hơn 60 m²'],
        ['Khoa học xã hội', '1,50 m²/học sinh; mỗi phòng không nhỏ hơn 60 m²'],
        ['Phòng dùng chung nhiều môn', 'Diện tích tính theo môn có định mức lớn nhất'],
        ['Kích thước (THCS, THPT)', 'Rộng ≥ 7,20 m (tiểu học 5,70 m); dài ≤ 2 lần rộng; cao ≥ 3,30 m (có sàn giả: ≥ 2,80 m)'],
        ['Phòng chuẩn bị', 'Liền kề, có cửa liên thông với phòng học bộ môn; 12–27 m²'],
        ['Phòng thiết bị giáo dục', 'Tối thiểu 01 phòng, cho các môn không có phòng học bộ môn; không nhỏ hơn 48 m²'],
    ],
    'Định mức THCS khác THPT: Khoa học tự nhiên, Tin học, Ngoại ngữ 1,85 m²/HS; Công nghệ, Âm nhạc, Mĩ thuật 2,25 m²/HS.')

add('ch4-vai-tro-phbm-thu-vien',
    'Trách nhiệm quản lý phòng học bộ môn (VBHN 04) và thư viện (TT 16/2022)',
    [(4, 'Điều 15'), (4, 'Điều 16'), (4, 'Điều 17', 'nhân viên thiết bị'), (5, 'Điều 19', 'tổ trưởng')],
    ['Người', 'Phòng học bộ môn', 'Thư viện'],
    [
        ['Hiệu trưởng', 'Ban hành văn bản quản lý, hồ sơ sổ sách, nội quy; xếp thời khóa biểu, bố trí GV và nhân viên thiết bị; định kỳ kiểm tra, thanh tra',
         'Ban hành văn bản quản lý, hồ sơ, nội quy; phê duyệt kế hoạch thư viện; bố trí người làm thư viện chuyên trách hoặc kiêm nhiệm; kiểm tra, giám sát, đánh giá'],
        ['Tổ trưởng chuyên môn', 'Tổ chức thực hiện kế hoạch và thời khóa biểu theo tuần, tháng, học kì, năm học; giám sát',
         'Xây dựng kế hoạch hoạt động thư viện gắn với kế hoạch chung của tổ theo tuần, tháng, học kỳ, năm học'],
        ['Nhân viên thiết bị / người làm thư viện', 'Quản lý, sắp xếp thiết bị; lập kế hoạch mua sắm bổ sung, sửa chữa thiết bị đơn giản, thanh lý, tiêu hủy; chuẩn bị thí nghiệm, an toàn; sổ sách; báo cáo',
         'Lập kế hoạch bảo quản, kiểm kê, thanh lọc, phát triển tài nguyên; sửa chữa thiết bị đơn giản, tiêu hủy thiết bị hỏng; sổ sách; tổ chức tiết đọc; báo cáo'],
        ['Giáo viên', 'Xây dựng nội dung tiết học có thí nghiệm, thực hành; phối hợp nhân viên thiết bị',
         'Phối hợp xây dựng kế hoạch; xây dựng nội dung và tổ chức tiết học tại thư viện'],
    ],
    'Thiết bị dạy học phòng học bộ môn được kiểm kê, thanh lý hằng năm theo quy định của Nhà nước; hóa chất hết hạn được xử lý, tiêu hủy (VBHN 04 Điều 16).')

add('ch4-thu-vien-muc-do',
    'Thư viện trường THPT: Mức độ 1 và Mức độ 2 (TT 16/2022 Điều 15–19)',
    [(5, 'Điều 15'), (5, 'Điều 16'), (5, 'Điều 17'), (5, 'Điều 18'), (5, 'Điều 19'), (4, 'Điều 18', 'thư viện')],
    ['Tiêu chí', 'Mức độ 1', 'Mức độ 2 (thêm vào Mức độ 1)'],
    [
        ['Sách', 'Mỗi HS ít nhất 05 bản; mỗi GV ít nhất 01 bộ sách theo bộ môn', 'Mỗi HS ít nhất 06 bản; 06 tên báo, tạp chí, mỗi tên ít nhất 03 bản'],
        ['Học liệu điện tử', '—', '35% vốn tài nguyên; mục lục điện tử thay mục lục truyền thống'],
        ['Diện tích', 'Cho 30–50% số HS × 0,60 m²/HS; tổng không nhỏ hơn 60 m² (không tính không gian mở); ưu tiên tầng một, gần khối phòng học',
         'Phòng đọc HS ≥ 45 chỗ, GV ≥ 20 chỗ, ≥ 2,4 m²/chỗ; kho kín 2,5 m², kho mở 4,5 m²/1.000 đơn vị; mượn trả ≥ 06 m²/người'],
        ['Thiết bị', 'Tủ, kệ, giá sách, bàn ghế, tủ hoặc hộp mục lục, bảng giới thiệu sách…', 'Máy tính kết nối internet, máy in, nghe nhìn, thiết bị số hóa; phần mềm quản lý thư viện'],
        ['Tra cứu, mượn trả', 'Tra cứu trực tiếp; mượn trả bằng phiếu hoặc hình thức phù hợp', 'Qua phần mềm quản lý thư viện'],
        ['Hoạt động', 'Giới thiệu, khuyến đọc, hỗ trợ học tập, phát triển nghiệp vụ GV; liên thông thư viện',
         'Tiết đọc ≥ 03 tiết/học kỳ/lớp; tiết học ≥ 01 tiết/học kỳ/môn; 100% GV và ≥ 80% HS đọc, mượn sách hằng năm; liên thông ≥ 01 lần/năm học'],
        ['Người làm thư viện', 'Trung cấp trở lên ngành thông tin - thư viện (hoặc tương đương); ngành khác có chứng chỉ bồi dưỡng', 'Chuyên trách hoặc kiêm nhiệm; kiêm nhiệm phải bảo đảm thời gian dành cho thư viện'],
        ['Kinh phí', 'Từ chi thường xuyên, thu dịch vụ thư viện, tài trợ, viện trợ, nguồn hợp pháp khác', 'Tối thiểu 03% tổng ngân sách chi thường xuyên hằng năm'],
    ],
    'TT 16/2022 có hiệu lực 07/01/2023. Theo TT 13/2020 (sửa bởi TT 23/2024): trường đạt CSVC tối thiểu cần thư viện Mức độ 1, đạt CSVC mức độ 1 cần thư viện Mức độ 2.')


def match(q, key):
    if (q.get('part'), q.get('article')) != key[:2]:
        return False
    return len(key) < 3 or key[2].lower() in q['question'].lower()


def main(path):
    c = json.load(open(path, encoding='utf-8'))
    c['comparisons'] = [d for d, _ in C]
    n = 0
    used = {d['id']: 0 for d, _ in C}
    for q in c['questions']:
        ids = [d['id'] for d, keys in C if any(match(q, k) for k in keys)]
        if ids:
            q['compare'] = ids
            n += 1
            for i in ids:
                used[i] += 1
        else:
            q.pop('compare', None)
    open(path, 'w', encoding='utf-8', newline='\n').write(json.dumps(c, ensure_ascii=False, indent=2) + '\n')
    out = f'{len(C)} bảng so sánh; gắn vào {n}/{len(c["questions"])} câu\n'
    out += ''.join(f'  {k}: {v} câu\n' for k, v in used.items())
    sys.stdout.buffer.write(out.encode('utf-8'))


if __name__ == '__main__':
    main(sys.argv[1])
