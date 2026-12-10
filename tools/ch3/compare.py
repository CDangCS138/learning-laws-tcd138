# -*- coding: utf-8 -*-
"""Bảng so sánh Chương 3. Chạy lại an toàn:
    python3 tools/ch3/compare.py src/data/chapters/chuong-03.md

Chương 3 gồm nhiều văn bản nên "Điều N" lặp lại giữa các phần: mỗi bảng gắn theo
(part, article) hoặc (part, article, từ khóa) — từ khóa phải có trong câu hỏi.
Nội dung bảng chỉ lấy từ văn bản trong sources/chuong-03/. Ô "—": văn bản không quy định.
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


add('ch3-dieu-dong-thuyen-chuyen',
    'Điều động, thuyên chuyển, dạy liên trường – liên cấp (Luật Nhà giáo + NĐ 93)',
    [(1, 'Điều 4'), (1, 'Điều 17'), (1, 'Điều 19'), (1, 'Điều 20'),
     (2, 'Điều 11'), (2, 'Điều 12'), (2, 'Điều 13')],
    ['Tiêu chí', 'Điều động', 'Thuyên chuyển', 'Dạy liên trường, liên cấp'],
    [
        ['Khái niệm',
         'Chuyển nhà giáo sang cơ sở giáo dục công lập khác hoặc sang cơ quan quản lý giáo dục theo yêu cầu của cấp có thẩm quyền',
         'Nhà giáo chuyển sang cơ sở giáo dục công lập khác hoặc cơ quan, đơn vị khác theo nguyện vọng cá nhân',
         'Cơ quan quản lý giáo dục phân công dạy đồng thời từ 02 cơ sở giáo dục, 02 cấp học hoặc 02 trình độ đào tạo trở lên'],
        ['Điều kiện',
         'Nhà giáo phải đáp ứng yêu cầu vị trí việc làm sẽ đảm nhận; thực hiện công khai, minh bạch',
         'Nơi chuyển đi và nơi chuyển đến đều đồng ý',
         'Căn cứ địa bàn, chuyên môn, nghiệp vụ, chế độ làm việc; các trường thống nhất bố trí'],
        ['Không thực hiện',
         'Nữ mang thai hoặc nuôi con dưới 36 tháng tuổi; hoàn cảnh đặc biệt khó khăn; vợ/chồng đang được điều động, biệt phái, cử đến vùng đặc biệt khó khăn (3 trường hợp này vẫn điều động nếu nhà giáo có nguyện vọng); chưa chuyển đổi vị trí công tác theo luật phòng, chống tham nhũng',
         'Đang bị xem xét kỷ luật, kiểm tra, thanh tra, điều tra…; chưa đủ 03 năm công tác từ ngày tuyển dụng (trừ khi tự nguyện đến vùng đặc biệt khó khăn)',
         '—'],
        ['Thẩm quyền (NĐ 93)',
         'Chủ tịch UBND cấp xã (trong phạm vi xã quản lý); Giám đốc Sở GD&ĐT (trường thuộc Sở, giữa 02 xã khác nhau, lên cơ quan quản lý giáo dục cấp tỉnh)',
         'Chủ tịch UBND cấp xã; Giám đốc Sở GD&ĐT (giữa 02 xã, giữa trường của Sở và trường của xã, sang cơ quan thuộc UBND tỉnh hoặc tỉnh khác)',
         'UBND cấp xã hoặc Sở GD&ĐT quyết định phân công theo kế hoạch hai trường đã thống nhất'],
        ['Hồ sơ',
         'Cơ sở giáo dục hoặc cơ quan quản lý giáo dục có nhu cầu lập hồ sơ đề xuất',
         'Nhà giáo nộp 01 bộ (Cổng Dịch vụ công quốc gia, bưu chính hoặc Trung tâm Phục vụ hành chính công); đơn có xác nhận của người đứng đầu cơ sở',
         'Quyết định ghi rõ thời gian, khối lượng giảng dạy, trách nhiệm phối hợp'],
        ['Thời hạn giải quyết',
         '30 ngày làm việc từ khi nhận đủ hồ sơ hợp lệ',
         '30 ngày làm việc từ khi nhận đủ hồ sơ hợp lệ',
         '—'],
        ['Chế độ',
         'Theo nơi được điều động đến; chế độ đang hưởng cao hơn thì được bảo lưu',
         'Nơi chuyển đi chấm dứt hợp đồng; nơi chuyển đến nhận nhà giáo',
         'Số tiết = tổng số tiết ở các nơi; nơi quản lý nhà giáo đánh giá (có nhận xét của nơi đến dạy) và trả lương'],
    ],
    'Biệt phái nhà giáo thực hiện theo quy định về biệt phái viên chức (Luật Nhà giáo Điều 18). '
    'Nguồn: Luật Nhà giáo Điều 4, 17–20; NĐ 93 Điều 11–13.')

add('ch3-tham-quyen',
    'Ai quyết định? Cấp xã – Sở GD&ĐT – cấp tỉnh',
    [(3, 'Điều 6'), (6, 'Điều 52'), (5, 'Điều 2', 'tuyển'), (5, 'Điều 2', 'điều động')],
    ['Việc', 'Cấp xã', 'Sở GD&ĐT', 'Cấp tỉnh'],
    [
        ['Quản lý trường (Điều lệ trường, Điều 6)',
         'UBND cấp xã quản lý trường tiểu học, THCS, trường nhiều cấp học có cấp cao nhất là THCS',
         'Sở GD&ĐT quản lý trường THPT, trường nhiều cấp học có cấp cao nhất là THPT',
         '—'],
        ['Thành lập trường (Luật Giáo dục, Điều 52)',
         'Chủ tịch UBND cấp xã: trường mầm non, tiểu học, THCS; trường nhiều cấp có cấp cao nhất là THCS',
         '—',
         'Chủ tịch UBND cấp tỉnh: trường THPT; trường nhiều cấp có cấp cao nhất là THPT; trường trung cấp, trung học nghề'],
        ['Tuyển dụng, tiếp nhận nhà giáo, cán bộ quản lý, nhân viên (NQ 248 Điều 2)',
         '—',
         'Giám đốc Sở: cơ sở giáo dục công lập mầm non, phổ thông, thường xuyên, chuyên biệt, trung học nghề trên địa bàn tỉnh',
         '—'],
        ['Điều động, thuyên chuyển, biệt phái, bổ nhiệm (NQ 248 Điều 2)',
         'Chủ tịch UBND cấp xã: cơ sở giáo dục công lập thuộc thẩm quyền quản lý',
         'Giám đốc Sở: cơ sở thuộc thẩm quyền quản lý và trường hợp liên quan từ 02 xã trở lên trong tỉnh',
         '—'],
        ['Thời điểm nghỉ hè (NĐ 93 Điều 17)',
         '—',
         '—',
         'Chủ tịch UBND cấp tỉnh: nhà giáo mầm non, phổ thông, thường xuyên, trường chuyên biệt'],
    ])

add('ch3-nghi-he',
    'Thời gian nghỉ hè của nhà giáo (NĐ 93 Điều 17)',
    [(1, 'Điều 16'), (2, 'Điều 17')],
    ['Nhà giáo ở', 'Nghỉ hè hằng năm (gồm cả nghỉ phép năm)'],
    [
        ['Mầm non, phổ thông, trường chuyên biệt', '08 tuần'],
        ['Giáo dục thường xuyên', 'Tối thiểu 04 tuần, tối đa 08 tuần'],
        ['Trường dự bị đại học', '08 tuần'],
        ['Trung học nghề, trung cấp, cao đẳng', '06 tuần'],
        ['Trình độ sơ cấp', '04 tuần'],
        ['Đại học, trường chính trị, cơ sở đào tạo, bồi dưỡng', 'Theo quy chế tổ chức và hoạt động của cơ sở'],
    ],
    'Chủ tịch UBND cấp tỉnh quyết định thời điểm nghỉ hè (mầm non, phổ thông, thường xuyên, chuyên biệt); '
    'khi đột xuất, khẩn cấp, thời gian nghỉ hè của các nhóm này do Bộ trưởng Bộ GD&ĐT quyết định. Trong thời gian nghỉ hè được hưởng nguyên lương và phụ cấp; '
    'ngoài ra được nghỉ lễ, tết theo Bộ luật Lao động.')

add('ch3-nghi-huu',
    'Nghỉ hưu sớm hơn / cao hơn của nhà giáo (Luật Nhà giáo Điều 26–27, NĐ 93 Điều 18–19)',
    [(1, 'Điều 26'), (1, 'Điều 27'), (2, 'Điều 18')],
    ['Trường hợp', 'Mức tối đa'],
    [
        ['Nhà giáo mầm non có nguyện vọng nghỉ hưu sớm', 'Thấp hơn không quá 05 tuổi (đủ 15 năm đóng BHXH thì không giảm tỷ lệ lương hưu)'],
        ['Nhà giáo có trình độ tiến sĩ – nghỉ hưu ở tuổi cao hơn', 'Không quá 05 tuổi'],
        ['Nhà giáo có chức danh phó giáo sư', 'Không quá 07 tuổi'],
        ['Nhà giáo có chức danh giáo sư', 'Không quá 10 tuổi'],
        ['Ngành chuyên sâu đặc thù (y tế, văn hóa, nghệ thuật, thể dục, thể thao), chưa có GS, PGS, TS', 'Không quá 05 tuổi'],
    ],
    'Điều kiện: cơ sở giáo dục có nhu cầu; nhà giáo đủ sức khỏe, tự nguyện, đáp ứng tiêu chuẩn; trong thời gian kéo dài '
    'không giữ chức vụ quản lý. Thủ tục: nộp hồ sơ trước thời điểm nghỉ hưu ít nhất 06 tháng; cơ sở xem xét trong 30 ngày '
    'làm việc; quyết định gửi trước thời điểm nghỉ hưu ít nhất 03 tháng.')

add('ch3-boi-duong',
    'Các chương trình bồi dưỡng nhà giáo (NĐ 93 Điều 21, 24)',
    [(2, 'Điều 21'), (2, 'Điều 24', 'bổ nhiệm')],
    ['Chương trình', 'Áp dụng cho', 'Thời gian tối đa'],
    [
        ['Bồi dưỡng thường xuyên', 'Nhà giáo, thực hiện hằng năm', '03 tuần mỗi năm học'],
        ['Bồi dưỡng theo chuẩn nghề nghiệp', 'Xây dựng tương ứng từng chức danh nhà giáo', '06 tuần mỗi chương trình'],
        ['Bồi dưỡng nghiệp vụ quản lý giáo dục', 'Nhà giáo được quy hoạch, bổ nhiệm chức vụ lãnh đạo, quản lý', '01 tuần'],
    ],
    'Người được bổ nhiệm giữ chức vụ lãnh đạo, quản lý phải hoàn thành bồi dưỡng trong vòng 24 tháng kể từ ngày có quyết định bổ nhiệm.')

add('ch3-to-chuyen-mon-van-phong',
    'Tổ chuyên môn và tổ văn phòng (Điều lệ trường, Điều 13–14)',
    [(3, 'Điều 13'), (3, 'Điều 14')],
    ['Tiêu chí', 'Tổ chuyên môn', 'Tổ văn phòng'],
    [
        ['Thành viên',
         'Hiệu trưởng, phó hiệu trưởng, giáo viên, nhân sự thư viện, thiết bị giáo dục, tư vấn cho học sinh',
         'Nhân sự văn thư, kế toán, thủ quỹ, y tế trường học, công nghệ thông tin, giáo vụ, bảo vệ và công tác khác'],
        ['Tổ phó', 'Có khi tổ từ 07 thành viên trở lên', 'Có khi tổ từ 07 thành viên trở lên'],
        ['Bổ nhiệm tổ trưởng, tổ phó', 'Hiệu trưởng', 'Hiệu trưởng'],
        ['Sinh hoạt định kỳ', 'Ít nhất 01 lần trong 02 tuần', 'Ít nhất 01 lần trong 01 tháng'],
        ['Kế hoạch',
         'Thực hiện kế hoạch giáo dục của tổ theo kế hoạch nhà trường đã phê duyệt',
         'Xây dựng kế hoạch hoạt động theo tuần, tháng, học kỳ, năm học'],
        ['Nhiệm vụ riêng',
         'Tham gia xây dựng kế hoạch giáo dục; đề xuất chọn tài liệu, học liệu; đề xuất phân công giáo viên dạy, chủ nhiệm',
         'Giúp hiệu trưởng về văn thư, tài chính, tài sản, thống kê, bảo vệ; quản lý, lưu trữ hồ sơ của trường'],
        ['Tham gia đánh giá', 'Giáo viên theo chuẩn nghề nghiệp', 'Nhân sự hỗ trợ giáo dục thuộc thẩm quyền'],
    ])

add('ch3-chuyen-truong',
    'Chuyển trường và xin học lại (Điều lệ trường, Điều 34–35)',
    [(3, 'Điều 34'), (3, 'Điều 35')],
    ['Bước', 'Chuyển trường', 'Xin học lại'],
    [
        ['Nộp đơn',
         'Nộp cho trường nơi chuyển đến trên Cổng dịch vụ công (sự cố thì nộp trực tiếp, trực tuyến hoặc qua bưu điện)',
         'Nộp đơn, khai báo trên Cổng dịch vụ công (sự cố thì nộp trực tiếp, trực tuyến hoặc qua bưu điện)'],
        ['Hồ sơ',
         'Đơn; bảng tổng hợp kết quả đánh giá rèn luyện, học tập; kế hoạch giáo dục cá nhân (học sinh khuyết tật, nếu có)',
         'Đơn xin học lại'],
        ['Hiệu trưởng nơi nhận cho ý kiến',
         'Không quá 05 ngày làm việc (trong tỉnh); 08 ngày làm việc (từ tỉnh khác)',
         'Không quá 05 ngày làm việc từ ngày tiếp nhận hồ sơ'],
        ['Trường nơi đi trả hồ sơ', 'Không quá 03 ngày làm việc từ ngày nhận đơn', '—'],
        ['Xếp học sinh vào lớp',
         'Không quá 05 ngày làm việc từ ngày nhận đủ hồ sơ',
         'Không quá 05 ngày làm việc từ ngày đồng ý tiếp nhận'],
        ['Không đồng ý', 'Ghi rõ lý do vào đơn, trả lại đơn', 'Ghi rõ lý do vào đơn, trả lại đơn'],
        ['Thời điểm', '—', 'Trong thời gian nghỉ hè, trước khi khai giảng năm học mới'],
    ],
    'Xin học lại tại trường khác: hồ sơ bổ sung và thủ tục như học sinh chuyển trường.')

add('ch3-hoi-dong-truong',
    'Hội đồng trường sau Nghị quyết 71',
    [(3, 'Điều 8'), (4, 'Mục III – Nhiệm vụ', 'hội đồng trường'), (5, 'Điều 7'),
     (6, 'Luật 123 – Điều 2', 'hội đồng trường')],
    ['Văn bản', 'Quy định'],
    [
        ['Nghị quyết 71-NQ/TW', 'Không tổ chức hội đồng trường trong các cơ sở giáo dục công lập (trừ trường công lập có thỏa thuận quốc tế)'],
        ['Luật 123/2025/QH15 (chuyển tiếp)', 'Từ 01/01/2026 hội đồng trường của trường mầm non, phổ thông công lập kết thúc hoạt động, bàn giao toàn bộ hồ sơ, tài liệu cho hiệu trưởng; hiệu trưởng thông báo cơ quan quản lý trực tiếp trong 06 tháng'],
        ['NQ 248/2025/QH15 Điều 7', 'Trong không quá 06 tháng, cơ quan quản lý trực tiếp quyết định nhiệm vụ về tổ chức, nhân sự trước đây do hội đồng trường đảm nhiệm; số cấp phó được nhiều hơn mức tối đa trong 05 năm, kèm phương án giảm dần'],
        ['Điều lệ trường (TT 15 Điều 8–9)', 'Hội đồng trường chỉ có ở trường phổ thông tư thục: tổ chức quản trị nhà trường, đại diện nhà đầu tư; thành viên do hội nghị nhà đầu tư bầu theo tỷ lệ vốn góp'],
    ])

add('ch3-phu-cap-ngan-sach',
    'Phụ cấp, ngân sách, sách giáo khoa: NQ 71 và NQ 248',
    [(4, 'Mục III – Nhiệm vụ', 'phụ cấp'), (4, 'Mục III – Nhiệm vụ', 'ngân sách'),
     (5, 'Điều 2', 'phụ cấp'), (5, 'Điều 3'), (5, 'Điều 6', 'tổng chi')],
    ['Nội dung', 'Nghị quyết 71-NQ/TW', 'Nghị quyết 248/2025/QH15'],
    [
        ['Phụ cấp ưu đãi nghề – giáo viên mầm non, phổ thông', 'Tối thiểu 70%', 'Tối thiểu 70% (cơ sở công lập, theo lộ trình Chính phủ quy định)'],
        ['Phụ cấp ưu đãi nghề – nhân viên', 'Tối thiểu 30%', 'Tối thiểu 30%'],
        ['Phụ cấp – giáo viên vùng khó khăn',
         '100% (khu vực đặc biệt khó khăn, biên giới, hải đảo, vùng đồng bào dân tộc thiểu số)',
         '100% (biên giới, hải đảo, vùng đồng bào dân tộc thiểu số và miền núi, vùng đặc biệt khó khăn)'],
        ['Chi ngân sách cho giáo dục và đào tạo',
         'Tối thiểu 20% tổng chi NSNN; chi đầu tư ít nhất 5%; giáo dục đại học ít nhất 3%',
         'Bảo đảm chi đủ tối thiểu 20% tổng chi NSNN'],
        ['Sách giáo khoa',
         'Một bộ thống nhất toàn quốc; phấn đấu tới năm 2030 miễn phí cho tất cả học sinh',
         'Bộ trưởng Bộ GD&ĐT quyết định một bộ, thực hiện từ năm học 2026 – 2027; đến năm 2030 hoàn thành miễn phí'],
    ])

add('ch3-nq71-muc-tieu',
    'Các mốc mục tiêu của Nghị quyết 71-NQ/TW (giáo dục phổ thông)',
    [(4, 'Mục II – Mục tiêu'), (4, 'Mục III – Nhiệm vụ', 'nội trú')],
    ['Mốc', 'Một số chỉ tiêu'],
    [
        ['Đến năm 2030',
         'Ít nhất 80% trường phổ thông đạt chuẩn quốc gia; ít nhất 85% người trong độ tuổi hoàn thành THPT và tương đương, '
         'không tỉnh, thành phố nào dưới 60%; hoàn thành mạng lưới trường phổ thông nội trú ở vùng đồng bào dân tộc thiểu số, '
         'vùng khó khăn, biên giới (trước năm 2030)'],
        ['Đến năm 2035', 'Hoàn thành phổ cập trung học phổ thông và tương đương; chỉ số giáo dục đóng góp vào HDI trên 0,85'],
        ['Tầm nhìn 2045', 'Hệ thống giáo dục quốc dân hiện đại, công bằng, chất lượng, thuộc nhóm 20 quốc gia hàng đầu thế giới'],
    ])

add('ch3-van-bang',
    'Hoàn thành chương trình và văn bằng phổ thông (Luật Giáo dục Điều 34, Điều lệ trường Điều 22)',
    [(6, 'Điều 34'), (3, 'Điều 22')],
    ['Trường hợp', 'Kết quả', 'Người thực hiện'],
    [
        ['Học hết chương trình tiểu học, đủ điều kiện', 'Xác nhận vào học bạ việc hoàn thành chương trình tiểu học', 'Hiệu trưởng'],
        ['Học hết chương trình THCS, đủ điều kiện', 'Xác nhận vào học bạ việc hoàn thành chương trình THCS', 'Hiệu trưởng trường THCS'],
        ['Học hết THPT, dự thi tốt nghiệp đạt yêu cầu', 'Cấp bằng tốt nghiệp THPT', 'Hiệu trưởng trường THPT'],
        ['Học hết THPT, không dự thi hoặc thi không đạt', 'Cấp giấy chứng nhận hoàn thành chương trình GDPT (dùng để đăng ký dự thi lấy bằng THPT, học giáo dục nghề nghiệp…)', 'Hiệu trưởng'],
    ])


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
