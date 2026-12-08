"""Bảng so sánh cho Chương 2 (Luật Viên chức 129/2025/QH15).

Chạy (từ gốc dự án): python tools/luatvc/compare.py src/data/chapters/chuong-02.md
 - Ghi khối "comparisons" vào chương (chạy lại thì thay mới, không nhân đôi).
 - Gắn "compare": [id…] vào mọi câu hỏi có "article" nằm trong danh sách `articles` của bảng.
Nguồn nội dung: sources/chuong-02/129_2025_QH15.md (chỉ ghi lại ý có trong văn bản).
"""
import json
import sys

C = []


def add(cid, title, articles, columns, rows, note=None):
    for r in rows:
        assert len(r) == len(columns), (cid, r)
    d = {'id': cid, 'title': title, 'columns': columns, 'rows': rows}
    if note:
        d['note'] = note
    C.append((d, articles))


add('tu-ngu', 'Các thuật ngữ dễ nhầm (Điều 4)',
    ['Điều 4', 'Điều 31'],
    ['Thuật ngữ', 'Ai quyết định / ai chủ động', 'Nội dung'],
    [
        ['Vị trí việc làm (khoản 5)', '—', 'Công việc gắn với chức vụ, chức danh viên chức trên cơ sở chức năng, nhiệm vụ của đơn vị sự nghiệp công lập'],
        ['Viên chức quản lý (khoản 2)', 'Được cấp có thẩm quyền bổ nhiệm', 'Giữ chức vụ quản lý có thời hạn, chịu trách nhiệm điều hành, tổ chức thực hiện một hoặc một số công việc trong đơn vị'],
        ['Điều động (khoản 6, Điều 31)', 'Cơ quan quản lý viên chức hoặc cơ quan được giao thẩm quyền quản lý viên chức',
         'Chuyển viên chức từ đơn vị sự nghiệp công lập này sang đơn vị sự nghiệp công lập khác trong phạm vi quản lý; chỉ trong trường hợp theo quy định của Đảng hoặc pháp luật về hoạt động nghề nghiệp'],
        ['Biệt phái (khoản 8)', 'Cơ quan quản lý viên chức hoặc cơ quan được giao thẩm quyền quản lý viên chức',
         'Cử viên chức đến làm việc tại cơ quan, tổ chức, đơn vị sự nghiệp khác (nơi nhận biệt phái) theo yêu cầu nhiệm vụ'],
        ['Bổ nhiệm (khoản 7)', 'Cấp có thẩm quyền', 'Giao viên chức giữ một chức vụ quản lý'],
        ['Từ chức (khoản 9)', 'Viên chức quản lý TỰ NGUYỆN xin', 'Thôi giữ chức vụ khi chưa hết thời hạn bổ nhiệm'],
        ['Miễn nhiệm (khoản 10)', 'CẤP CÓ THẨM QUYỀN quyết định', 'Cho viên chức quản lý thôi giữ chức vụ quản lý khi chưa hết thời hạn bổ nhiệm'],
        ['Tạm đình chỉ công tác (khoản 11)', 'Cấp có thẩm quyền', 'Viên chức dừng thực hiện chức trách, nhiệm vụ được giao trong thời hạn nhất định'],
    ],
    note='Chuyển sang vị trí việc làm khác trong cùng đơn vị là "thay đổi vị trí việc làm" (Điều 24), không phải điều động.')

add('nghia-vu', 'Nghĩa vụ của viên chức và những việc không được làm (Điều 7–10)',
    ['Điều 7', 'Điều 8', 'Điều 9', 'Điều 10'],
    ['Nhóm', 'Nội dung chính'],
    [
        ['Nghĩa vụ chung (Điều 7)', 'Trung thành với Đảng, Nhà nước; đạo đức trong sáng, mẫu mực; chấp hành đường lối, pháp luật; bảo vệ bí mật nhà nước, giữ gìn và sử dụng tiết kiệm tài sản công; tu dưỡng đạo đức nghề nghiệp, thực hiện quy tắc ứng xử'],
        ['Trong hoạt động nghề nghiệp (Điều 8)', 'Làm đúng, đủ, chịu trách nhiệm về kết quả; chủ động nâng cao năng lực, ứng dụng chuyển đổi số; chấp hành nội quy, báo cáo người có thẩm quyền khi phát hiện vi phạm; phối hợp, giữ đoàn kết; phục vụ Nhân dân lịch sự, khiêm tốn, không hách dịch; chỉ ký hợp đồng làm việc với 01 đơn vị'],
        ['Riêng viên chức quản lý (Điều 9)', 'Làm cả Điều 7, 8 và: lãnh đạo, chỉ đạo, chịu trách nhiệm kết quả của đơn vị; kiểm tra, đôn đốc, hướng dẫn viên chức; chịu trách nhiệm khi để xảy ra quan liêu, tham nhũng, tiêu cực, lãng phí; xử lý kịp thời vi phạm; cắt giảm thủ tục hành chính; giải quyết khiếu nại, tố cáo, kiến nghị; phát triển nguồn nhân lực, quản lý cơ sở vật chất, tài chính'],
        ['Không được làm (Điều 10)', 'Trốn tránh, đùn đẩy; gây bè phái; tự ý nghỉ, bỏ việc; đình công; phát tán thông tin sai lệch; lợi dụng nghề nghiệp để chống phá; tham ô, tham nhũng, lãng phí, nhũng nhiễu; dùng tài sản công trái pháp luật; phân biệt đối xử; xúc phạm danh dự người khác; việc bị cấm theo pháp luật phòng, chống tham nhũng, tiết kiệm, doanh nghiệp, bảo vệ bí mật nhà nước'],
    ])

add('quyen', 'Bốn nhóm quyền của viên chức (Điều 11–14)',
    ['Điều 11', 'Điều 12', 'Điều 13', 'Điều 14'],
    ['Nhóm quyền', 'Nội dung chính'],
    [
        ['Hoạt động nghề nghiệp (Điều 11)', 'Được pháp luật bảo vệ, đối xử bình đẳng; đào tạo, bồi dưỡng; bảo đảm trang bị, điều kiện làm việc; được cung cấp thông tin; quyết định vấn đề chuyên môn; từ chối nhiệm vụ trái pháp luật; đơn phương chấm dứt hợp đồng theo pháp luật; được xem xét loại trừ, miễn, giảm trách nhiệm'],
        ['Tiền lương (Điều 12)', 'Lương, thưởng, thu nhập theo kết quả, hiệu quả công việc của vị trí việc làm; làm thêm giờ, làm đêm, công tác phí theo pháp luật và quy chế chi tiêu nội bộ; ưu đãi khi làm ở vùng khó khăn, nghề nặng nhọc, độc hại, nguy hiểm, lĩnh vực đặc thù'],
        ['Hoạt động nghề nghiệp ngoài đơn vị, kinh doanh (Điều 13)', 'Ký hợp đồng lao động, dịch vụ với nơi khác nếu pháp luật ngành không cấm, không xung đột lợi ích, không trái hợp đồng làm việc, không vi phạm đạo đức nghề nghiệp (chưa thỏa thuận: người đứng đầu đồng ý bằng văn bản; với người đứng đầu: cấp trên quản lý trực tiếp đồng ý); hành nghề cá nhân nếu pháp luật ngành không cấm, không xung đột lợi ích, không vi phạm đạo đức nghề nghiệp; góp vốn, quản lý doanh nghiệp, hợp tác xã, bệnh viện, cơ sở giáo dục, tổ chức nghiên cứu ngoài công lập (trừ khi pháp luật phòng, chống tham nhũng, doanh nghiệp, ngành có quy định khác)'],
        ['Nghỉ ngơi và quyền khác (Điều 14)', 'Nghỉ hằng năm, lễ, tết, việc riêng, không lương theo pháp luật lao động; ngày phép không nghỉ hết do yêu cầu công việc được thanh toán theo quy chế chi tiêu nội bộ; học tập, nghiên cứu trong, ngoài nước; bị thương, hy sinh khi làm nhiệm vụ được xem xét như thương binh, liệt sĩ'],
    ])

add('con-duong-vao-vien-chuc', 'Các con đường trở thành viên chức (Điều 17)',
    ['Điều 17'],
    ['Con đường', 'Đối tượng', 'Ghi chú'],
    [
        ['Thi tuyển (khoản 1 điểm a)', 'Người dự tuyển nói chung', 'Phương thức tuyển dụng'],
        ['Xét tuyển (khoản 1 điểm b)', 'Từng nhóm đối tượng theo quy định của Chính phủ', 'Phương thức tuyển dụng; Chính phủ quy định chi tiết'],
        ['Tiếp nhận (khoản 2)', 'Chuyên gia, nhà khoa học, người có tài năng, năng khiếu đặc biệt, người có kinh nghiệm phù hợp; người đang ký hợp đồng làm công việc tại đơn vị sự nghiệp công lập; đối tượng khác theo pháp luật ngành', 'Phải đáp ứng ngay yêu cầu của vị trí việc làm'],
        ['Chuyển sang (khoản 3)', 'Cán bộ, công chức, viên chức, người hưởng lương trong Quân đội, Công an, tổ chức cơ yếu', 'Đủ tiêu chuẩn của vị trí việc làm và được cơ quan có thẩm quyền đồng ý bằng văn bản thì KHÔNG phải thi tuyển, xét tuyển hay tiếp nhận'],
    ])

add('hop-dong', 'Hợp đồng làm việc và hợp đồng lao động, dịch vụ (Điều 20–22)',
    ['Điều 20', 'Điều 21', 'Điều 22'],
    ['Tiêu chí', 'Hợp đồng làm việc (Điều 20)', 'Hợp đồng lao động, hợp đồng dịch vụ (Điều 21)'],
    [
        ['Ký với ai', 'Viên chức hoặc người được tuyển dụng vào làm viên chức; người đứng đầu đơn vị ký và bố trí vào vị trí việc làm',
         'Chuyên gia, nhà khoa học, luật gia, luật sư giỏi, doanh nhân tiêu biểu, người có trình độ chuyên môn cao (vị trí quản lý hoặc chuyên môn); người làm công việc của vị trí việc làm hỗ trợ'],
        ['Loại / căn cứ', 'Xác định thời hạn; không xác định thời hạn', 'Theo pháp luật lao động, dân sự; lĩnh vực văn hóa, nghệ thuật, thể dục, thể thao cần tuổi nghề dưới 18 tuổi thì theo Bộ luật Lao động'],
        ['Giới hạn', 'Viên chức chỉ ký hợp đồng làm việc với 01 đơn vị sự nghiệp công lập (khoản 5 Điều 8)', 'Không ký cho công việc liên quan đến an ninh quốc gia, bí mật nhà nước'],
        ['Nguồn chi trả', 'Quỹ tiền lương của đơn vị và nguồn thu hợp pháp khác (Điều 1)', 'Nguồn tài chính hợp pháp của đơn vị; đơn vị cung cấp dịch vụ công cơ bản, thiết yếu chưa tự chủ tài chính thì ngân sách nhà nước chi trả'],
        ['Đơn phương chấm dứt', 'Viên chức có quyền; đơn vị chỉ được chấm dứt trong các trường hợp tương ứng theo pháp luật lao động, dân sự', 'Như hợp đồng làm việc (khoản 2, khoản 3 Điều 22)'],
        ['Trường hợp chấm dứt riêng', 'Bị kỷ luật buộc thôi việc; xếp loại không hoàn thành nhiệm vụ vì lý do chuyên môn, nghiệp vụ hoặc không đáp ứng yêu cầu vị trí việc làm; trường hợp khác theo pháp luật ngành hoặc thỏa thuận (khoản 4 Điều 22)', '—'],
    ])

add('danh-gia', 'Đánh giá, xếp loại chất lượng và kiến nghị (Điều 25–27)',
    ['Điều 25', 'Điều 26', 'Điều 27'],
    ['Nội dung', 'Quy định'],
    [
        ['Ai đánh giá viên chức', 'Người đứng đầu đơn vị sự nghiệp công lập hoặc người đứng đầu đơn vị trực thuộc, theo quy chế đánh giá của đơn vị'],
        ['Ai đánh giá người đứng đầu đơn vị', 'Người đứng đầu cơ quan, tổ chức cấp trên quản lý trực tiếp'],
        ['Quy chế đánh giá', 'Chính phủ hướng dẫn khung tiêu chí; đơn vị sự nghiệp công lập xây dựng quy chế'],
        ['Nguyên tắc', 'Dân chủ, công khai, công bằng, minh bạch, khách quan, xuyên suốt, liên tục, đa chiều; nội dung định lượng theo tiêu chí gắn với kết quả nhiệm vụ của vị trí việc làm; ứng dụng chuyển đổi số'],
        ['Mức xếp loại (hằng năm)', 'Hoàn thành xuất sắc / hoàn thành tốt / hoàn thành / không hoàn thành nhiệm vụ; thông báo cá nhân, công khai trong đơn vị, lưu hồ sơ viên chức'],
        ['Dùng kết quả', 'Đào tạo, quy hoạch, điều động, bổ nhiệm, bổ nhiệm lại; tiền lương, khen thưởng, thu nhập tăng thêm; không hoàn thành nhiệm vụ → bố trí vị trí thấp hơn hoặc cho thôi việc'],
        ['Kiến nghị', 'Bằng văn bản đến cấp có thẩm quyền xếp loại hoặc cấp trên trực tiếp của cấp đó; trong 05 ngày kể từ ngày công khai kết quả'],
        ['Giải quyết kiến nghị', 'Đối thoại hoặc văn bản, trong 10 ngày làm việc kể từ ngày nhận kiến nghị; không xem xét lại kết quả giải quyết'],
    ])

add('ky-luat-he-qua', 'Kỷ luật và các trường hợp “đương nhiên” (Điều 35, 37, 42)',
    ['Điều 35', 'Điều 37', 'Điều 42'],
    ['Trường hợp', 'Hệ quả'],
    [
        ['Viên chức vi phạm (khoản 1, 2 Điều 35)', 'Khiển trách; cảnh cáo; cách chức (chỉ viên chức quản lý); buộc thôi việc — còn bị hạn chế hoạt động nghề nghiệp theo pháp luật liên quan'],
        ['Bị kết án phạt tù KHÔNG được hưởng án treo', 'Đương nhiên bị buộc thôi việc kể từ ngày bản án có hiệu lực'],
        ['Bị kết án về tội phạm tham nhũng', 'Đương nhiên bị buộc thôi việc kể từ ngày bản án có hiệu lực'],
        ['Viên chức quản lý phạm tội, bản án đã có hiệu lực', 'Đương nhiên thôi giữ chức vụ được bổ nhiệm'],
        ['Bị kỷ luật cách chức do tham nhũng (khoản 3 Điều 37)', 'Không được bổ nhiệm vào vị trí viên chức quản lý'],
        ['Đang trong thời hạn xử lý kỷ luật, đang bị điều tra, truy tố, xét xử (khoản 2 Điều 37)', 'Không được ứng cử, đề cử, bổ nhiệm, điều động, biệt phái, đào tạo, bồi dưỡng'],
        ['Bị cấm hành nghề hoặc hạn chế hoạt động nghề nghiệp (khoản 4 Điều 37)', 'Bố trí vị trí việc làm khác không liên quan; không có vị trí phù hợp thì chấm dứt hợp đồng làm việc'],
        ['Đã nghỉ việc, nghỉ hưu mới phát hiện vi phạm (Điều 42)', 'Khiển trách, cảnh cáo, xóa tư cách chức vụ đã đảm nhiệm; tùy mức độ có thể bị xử lý hình sự, hành chính'],
    ])

add('thoi-hieu-thoi-han', 'Thời hiệu và thời hạn xử lý kỷ luật (Điều 36)',
    ['Điều 36'],
    ['Tiêu chí', 'Thời hiệu', 'Thời hạn'],
    [
        ['Khái niệm', 'Hết thời hạn này thì viên chức vi phạm không bị xử lý kỷ luật', 'Khoảng thời gian từ khi phát hiện vi phạm đến khi có quyết định xử lý kỷ luật'],
        ['Mốc bắt đầu tính', 'Thời điểm CÓ hành vi vi phạm', 'Thời điểm PHÁT HIỆN hành vi vi phạm'],
        ['Độ dài', '05 năm (vi phạm đến mức khiển trách); 10 năm (các vi phạm khác)', 'Không quá 90 ngày; vụ việc phức tạp kéo dài không quá 150 ngày'],
        ['Ngoại lệ', 'Không áp dụng thời hiệu: đảng viên vi phạm đến mức khai trừ; vi phạm bảo vệ chính trị nội bộ; xâm hại lợi ích quốc gia về quốc phòng, an ninh, đối ngoại; dùng văn bằng, chứng chỉ, giấy chứng nhận, xác nhận giả hoặc không hợp pháp', '—'],
        ['Tố tụng hình sự bị đình chỉ', 'Thời gian điều tra, truy tố, xét xử không tính vào thời hiệu; có dấu hiệu vi phạm kỷ luật thì bị xem xét xử lý kỷ luật', '—'],
    ])

add('qlnn-vs-quan-ly', 'Quản lý nhà nước về viên chức và quản lý viên chức (Điều 39–41)',
    ['Điều 39', 'Điều 40', 'Điều 41'],
    ['Tiêu chí', 'Quản lý nhà nước về viên chức (Điều 39)', 'Quản lý viên chức (Điều 40)'],
    [
        ['Nội dung', 'Ban hành văn bản quy phạm pháp luật; quy hoạch, kế hoạch phát triển đơn vị sự nghiệp và đội ngũ; ban hành danh mục, mô tả công việc, khung năng lực vị trí việc làm, quy tắc ứng xử ngành; thống kê, hướng dẫn hồ sơ, xây dựng cơ sở dữ liệu quốc gia; thanh tra, kiểm tra',
         'Xây dựng vị trí việc làm, quản lý số người làm việc; tuyển dụng, ký hợp đồng, bố trí, thay đổi vị trí; quy hoạch, bổ nhiệm, điều động, biệt phái, tạm đình chỉ, miễn nhiệm…; đánh giá, khen thưởng, kỷ luật; đào tạo, tiền lương; thôi việc, nghỉ hưu; lập, quản lý hồ sơ, báo cáo; giải quyết khiếu nại, tố cáo, kiến nghị'],
        ['Chủ thể', 'Chính phủ thống nhất quản lý; Bộ, cơ quan ngang Bộ, UBND cấp tỉnh thực hiện theo Luật và phân công, phân cấp của Chính phủ',
         'Bộ, cơ quan ngang Bộ, cơ quan thuộc Chính phủ, UBND cấp tỉnh (theo Luật và phân công, phân cấp của Chính phủ); đơn vị sự nghiệp công lập (theo Luật và phân cấp, ủy quyền)'],
        ['Hồ sơ viên chức (Điều 41)', 'Hướng dẫn lập, quản lý hồ sơ; xây dựng cơ sở dữ liệu quốc gia về viên chức',
         'Hồ sơ giấy và điện tử; viên chức tự bổ sung thông tin khi thay đổi, cơ quan, đơn vị có thẩm quyền phê duyệt, cập nhật, đồng bộ với cơ sở dữ liệu quốc gia'],
    ])

add('hieu-luc-chuyen-tiep', 'Hiệu lực và chuyển tiếp (Điều 43)',
    ['Điều 43'],
    ['Nội dung', 'Quy định'],
    [
        ['Hiệu lực', '01/7/2026 (Quốc hội khóa XV thông qua ngày 10/12/2025, Kỳ họp thứ 10)'],
        ['Văn bản hết hiệu lực', 'Luật Viên chức số 58/2010/QH12, đã được sửa đổi, bổ sung theo Luật số 52/2019/QH14'],
        ['Bố trí vị trí việc làm, xếp lương cho viên chức tuyển trước 01/7/2026', 'Hoàn thành chậm nhất 01/7/2027'],
        ['Người đang tập sự theo Luật cũ', 'Từ ngày Luật có hiệu lực được xếp lương tương ứng với vị trí việc làm tuyển dụng'],
        ['Tuyển dụng trước 01/7/2003', 'Quyền, nghĩa vụ, quản lý như viên chức theo hợp đồng làm việc không xác định thời hạn'],
        ['Tuyển dụng từ 01/7/2003 đến trước 01/7/2026', 'Tiếp tục thực hiện hợp đồng làm việc đã ký; quyền, nghĩa vụ, quản lý theo Luật này'],
    ])


def main(path):
    c = json.load(open(path, encoding='utf-8'))
    c['comparisons'] = [d for d, _ in C]
    arts = {d['id']: set(a) for d, a in C}
    n = 0
    for q in c['questions']:
        ids = [cid for cid in arts if q.get('article') in arts[cid]]
        if ids:
            q['compare'] = ids
            n += 1
        else:
            q.pop('compare', None)
    open(path, 'w', encoding='utf-8', newline='\n').write(json.dumps(c, ensure_ascii=False, indent=2) + '\n')
    sys.stdout.buffer.write(f'{len(C)} bảng so sánh; gắn vào {n}/{len(c["questions"])} câu\n'.encode('utf-8'))


if __name__ == '__main__':
    main(sys.argv[1])
