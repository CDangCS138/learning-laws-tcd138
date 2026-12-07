"""Bảng so sánh cho chương 1B (NĐ 259/2026/NĐ-CP).

Chạy (từ gốc dự án): python tools/nd259/compare.py src/data/chapters/chuong-01b-nd259.md
 - Ghi khối "comparisons" vào chương (chạy lại thì thay mới, không nhân đôi).
 - Gắn "compare": [id…] vào mọi câu hỏi có "article" nằm trong danh sách `articles` của bảng.
Nguồn nội dung: sources/chuong-01/259_2026_ND-CP.md (chỉ ghi lại ý có trong văn bản).
"""
import json
import sys

# (id, tiêu đề, các điều liên quan, cột, hàng, ghi chú)
C = []


def add(cid, title, articles, columns, rows, note=None):
    for r in rows:
        assert len(r) == len(columns), (cid, r)
    d = {'id': cid, 'title': title, 'columns': columns, 'rows': rows}
    if note:
        d['note'] = note
    C.append((d, articles))


add('thi-vs-xet', 'Thi tuyển và xét tuyển viên chức',
    ['Điều 7', 'Điều 11', 'Điều 12', 'Điều 13', 'Điều 14'],
    ['Tiêu chí', 'Thi tuyển (Điều 11–12)', 'Xét tuyển (Điều 13–14)'],
    [
        ['Đối tượng', 'Người dự tuyển nói chung',
         'Chỉ các nhóm ở Điều 7: cam kết tình nguyện từ đủ 03 năm ở vùng đặc biệt khó khăn; cử tuyển; sinh viên tốt nghiệp xuất sắc, người tài thu hút; trường hợp khác theo pháp luật ngành'],
        ['Số vòng', '02 vòng', '02 vòng'],
        ['Vòng 1', 'Kiến thức chung: 60 câu trắc nghiệm trên máy tính, 60 phút; ngoại ngữ: trắc nghiệm trên máy tính, tối đa 60 phút. Đúng từ 50% số câu của TỪNG phần mới được dự Vòng 2',
         'Kiểm tra điều kiện dự tuyển tại Phiếu đăng ký dự tuyển theo yêu cầu vị trí việc làm; đủ điều kiện thì dự Vòng 2'],
        ['Vòng 2', 'Thi môn nghiệp vụ chuyên ngành: thực hành; hoặc kết hợp viết và phỏng vấn', 'Vấn đáp hoặc thực hành'],
        ['Thời gian', 'Viết 180 phút; phỏng vấn tối đa 30 phút (chuẩn bị không quá 15 phút)',
         'Vấn đáp 30 phút (chuẩn bị không quá 15 phút); thực hành do người đứng đầu quyết định'],
        ['Thang điểm', '100 điểm mỗi bài; viết + phỏng vấn quy đổi về 100 theo tỷ lệ viết 70% – phỏng vấn 30%', '100 điểm'],
        ['Ngoại ngữ', 'Kiểm tra ở Vòng 1 (được miễn nếu có văn bằng, chứng chỉ đáp ứng yêu cầu)',
         'Không kiểm tra, trừ khi cơ quan, đơn vị có thẩm quyền tuyển dụng quyết định'],
        ['Điều kiện trúng tuyển', 'Điểm nghiệp vụ từ 50 điểm trở lên (thi kết hợp: dự đủ 02 bài, mỗi bài từ 50% điểm tối đa); điểm nghiệp vụ + điểm ưu tiên cao hơn trong chỉ tiêu',
         'Điểm vòng 2 từ 50 điểm trở lên; điểm vòng 2 + điểm ưu tiên cao hơn trong chỉ tiêu'],
        ['Bằng điểm ở chỉ tiêu cuối', '(1) điểm nghiệp vụ cao hơn; (2) điểm bài viết Vòng 2 cao hơn (nếu thi kết hợp); (3) người đứng đầu cơ quan, đơn vị có thẩm quyền tuyển dụng quyết định',
         'Điểm vòng 2 cao hơn; vẫn bằng thì người đứng đầu cơ quan, đơn vị có thẩm quyền tuyển dụng quyết định'],
        ['Bảo lưu kết quả', 'Không được bảo lưu cho kỳ thi lần sau', 'Không được bảo lưu cho kỳ xét tuyển lần sau'],
    ])

add('bai-thi-vong2', 'Các bài thi ở Vòng 2: viết, phỏng vấn, thực hành, vấn đáp',
    ['Điều 11', 'Điều 13'],
    ['Tiêu chí', 'Thi viết', 'Phỏng vấn', 'Thực hành', 'Vấn đáp'],
    [
        ['Dùng trong', 'Thi tuyển (hình thức kết hợp viết + phỏng vấn)', 'Thi tuyển (hình thức kết hợp viết + phỏng vấn)', 'Thi tuyển và xét tuyển', 'Xét tuyển'],
        ['Thời gian', '180 phút (không kể chép đề); thi trên máy tính: 90–180 phút', 'Tối đa 30 phút, chuẩn bị không quá 15 phút',
         'Do người đứng đầu cơ quan, đơn vị có thẩm quyền tuyển dụng quyết định theo tính chất vị trí việc làm', '30 phút, chuẩn bị không quá 15 phút'],
        ['Thang điểm', '100 điểm', '100 điểm', '100 điểm', '100 điểm'],
        ['Tỷ trọng khi thi kết hợp', '70%', '30%', '—', '—'],
        ['Ghi nhớ thêm', 'Thi trên máy tính: tối thiểu 60 câu, tối đa 120 câu trắc nghiệm', 'Đánh giá tư duy, giao tiếp, phán đoán tình huống, học hỏi, diễn đạt, thái độ, tính cách…',
         'Căn cứ nhiệm vụ, tiêu chuẩn năng lực của vị trí việc làm', 'Kiểm tra kiến thức, kỹ năng chuyên môn và các năng lực như phỏng vấn'],
    ])

add('diem-uu-tien', 'Bốn mức điểm ưu tiên',
    ['Điều 8'],
    ['Mức cộng vào kết quả vòng 2', 'Đối tượng tiêu biểu'],
    [
        ['7,5 điểm', 'Anh hùng Lực lượng vũ trang nhân dân, Anh hùng Lao động, thương binh, người hưởng chính sách như thương binh, thương binh loại B'],
        ['5 điểm', 'Người dân tộc thiểu số; sĩ quan quân đội, quân nhân chuyên nghiệp phục viên; sĩ quan, hạ sĩ quan Công an nhân dân xuất ngũ; người làm công tác cơ yếu chuyển ngành; con liệt sĩ, con thương binh, con bệnh binh, con của Anh hùng…'],
        ['2,5 điểm', 'Người hoàn thành nghĩa vụ quân sự, nghĩa vụ tham gia công an nhân dân; công nhân, viên chức quốc phòng thôi việc còn trong độ tuổi lao động; đội viên thanh niên xung phong, trí thức trẻ tình nguyện đến khu kinh tế quốc phòng'],
        ['1,5 điểm', 'Cán bộ công đoàn trưởng thành từ cơ sở, trong phong trào công nhân theo quy định của cấp có thẩm quyền'],
    ],
    note='Thuộc nhiều diện ưu tiên thì chỉ được cộng điểm ưu tiên CAO NHẤT, cộng vào kết quả vòng 2 (khoản 2 Điều 8).')

add('hoi-dong-tuyen-dung', 'Hội đồng tuyển dụng: đơn vị sự nghiệp tự tuyển và cơ quan quản lý tuyển',
    ['Điều 9'],
    ['Chức danh', 'Đơn vị sự nghiệp công lập tuyển dụng (khoản 1)', 'Cơ quan quản lý đơn vị sự nghiệp công lập tuyển dụng (khoản 2)'],
    [
        ['Số thành viên', '05 hoặc 07', '05 hoặc 07'],
        ['Chủ tịch', 'Người đứng đầu hoặc cấp phó của người đứng đầu đơn vị sự nghiệp công lập', 'Người đứng đầu hoặc cấp phó của người đứng đầu cơ quan, đơn vị có thẩm quyền tuyển dụng'],
        ['Phó Chủ tịch', 'Người phụ trách công tác tổ chức cán bộ của đơn vị sự nghiệp công lập', 'Lãnh đạo bộ phận tham mưu về tổ chức cán bộ của cơ quan, đơn vị có thẩm quyền tuyển dụng'],
        ['Ủy viên kiêm Thư ký', 'Viên chức giúp việc về công tác tổ chức cán bộ của đơn vị', 'Người đại diện bộ phận tham mưu về tổ chức cán bộ của cơ quan, đơn vị có thẩm quyền tuyển dụng'],
        ['Các ủy viên khác', 'Người có chuyên môn, nghiệp vụ liên quan; do người đứng đầu đơn vị sự nghiệp công lập quyết định', 'Người có chuyên môn, nghiệp vụ liên quan; do người đứng đầu cơ quan, đơn vị có thẩm quyền tuyển dụng quyết định'],
        ['Không bố trí được Chủ tịch', 'Cơ quan quản lý đơn vị sự nghiệp công lập xem xét, quyết định', 'Người đứng đầu cơ quan quản lý viên chức xem xét, quyết định'],
    ],
    note='Cả hai trường hợp: làm việc tập thể, quyết định theo đa số; biểu quyết ngang nhau thì theo ý kiến Chủ tịch đã biểu quyết; tự giải thể sau khi hoàn thành nhiệm vụ.')

add('doi-tuong-tiep-nhan', 'Năm nhóm đối tượng tiếp nhận vào làm viên chức và điều kiện riêng',
    ['Điều 15', 'Điều 16'],
    ['Đối tượng (khoản 1 Điều 15)', 'Điều kiện riêng (khoản 2 Điều 15)'],
    [
        ['Chuyên gia, nhà khoa học, luật gia, luật sư giỏi, doanh nhân tiêu biểu, xuất sắc đang công tác ngoài khu vực công lập',
         'Có kết quả, sản phẩm, công trình, sáng kiến hoặc giải pháp khoa học được ứng dụng thực tế, hiệu quả rõ rệt, phù hợp vị trí dự kiến; là người có uy tín được cộng đồng khoa học, cơ quan quản lý chuyên ngành công nhận'],
        ['Người đang làm công việc chuyên môn, nghiệp vụ tại cơ quan, tổ chức, đơn vị được thành lập theo quy định, phù hợp với vị trí việc làm dự kiến',
         'Có thời gian công tác từ đủ 05 năm trở lên làm công việc yêu cầu trình độ chuyên môn phù hợp'],
        ['Người đã từng là cán bộ, công chức, viên chức, sau đó chuyển công tác đến cơ quan, tổ chức, đơn vị khác',
         'Có quyết định bằng văn bản của cấp có thẩm quyền cho đến làm việc ở nơi khác theo yêu cầu nhiệm vụ, vẫn làm công việc phù hợp với vị trí dự kiến'],
        ['Người có tài năng, năng khiếu đặc biệt trong văn hóa, nghệ thuật, thể dục thể thao, nghề truyền thống',
         'Chỉ cần đáp ứng điều kiện chung (điểm a, b, c khoản 2)'],
        ['Người đang ký hợp đồng làm công việc ở vị trí việc làm viên chức tại đơn vị sự nghiệp công lập',
         'Có thời gian công tác từ đủ 05 năm trở lên làm công việc yêu cầu trình độ chuyên môn phù hợp'],
    ],
    note='Điều kiện chung: đáp ứng Điều 19 Luật Viên chức; không đang trong thời hạn xử lý kỷ luật, thi hành quyết định kỷ luật; đúng trình độ, chuyên ngành đào tạo của vị trí dự kiến.')

add('thoi-chuc-tu-chuc-mien-nhiem', 'Cho thôi giữ chức vụ – Từ chức – Miễn nhiệm',
    ['Điều 41', 'Điều 42', 'Điều 43'],
    ['Tiêu chí', 'Cho thôi giữ chức vụ (khoản 1 Điều 42)', 'Từ chức (khoản 2 Điều 42)', 'Miễn nhiệm (Điều 43)'],
    [
        ['Bản chất', 'Cơ quan có thẩm quyền xem xét khi có căn cứ', 'Viên chức quản lý tự nguyện xin và được xem xét cho từ chức', 'Cơ quan có thẩm quyền xem xét khi có căn cứ, kể cả người không tự nguyện từ chức'],
        ['Căn cứ tiêu biểu', 'Đơn vị không đạt chỉ tiêu, kế hoạch (trừ bất khả kháng); không kịp thời giải quyết khiếu nại, tố cáo gây bức xúc; người đứng đầu thiếu trách nhiệm khi cấp dưới vi phạm nghiêm trọng',
         'Tự thấy hạn chế về năng lực, không còn đủ uy tín; để người thân vi phạm pháp luật; để người khác lợi dụng chức vụ trục lợi; vi phạm phẩm chất, đạo đức, lối sống gây bức xúc…',
         'Kỷ luật cảnh cáo và bị đánh giá năng lực hạn chế, uy tín giảm sút; vi phạm tiêu chuẩn chính trị; tham nhũng, lãng phí gây hậu quả rất nghiêm trọng; mất đoàn kết nghiêm trọng…'],
        ['Phiếu tín nhiệm thấp', 'Trên 50% mà không có đơn từ chức: cơ quan có thẩm quyền VẪN xem xét cho thôi giữ chức vụ', 'Trên 50% số phiếu tín nhiệm thấp', 'Trên 2/3 số phiếu tín nhiệm thấp'],
        ['Không hoàn thành nhiệm vụ', '—', '02 năm KHÔNG liên tiếp trong thời hạn giữ chức vụ', '02 năm LIÊN TIẾP'],
        ['Kỷ luật khiển trách', '—', '—', 'Liên quan đến chức trách, nhiệm vụ từ 02 lần trở lên trong một thời hạn bổ nhiệm'],
        ['Nếu không tự nguyện', '—', 'Các điểm d, đ, e, g, h, i mà không tự nguyện từ chức thì xem xét miễn nhiệm', '—'],
        ['Thời hạn xử lý', 'Trong 10 ngày làm việc (kể từ khi có căn cứ hoặc nhận đơn) trao đổi và đề xuất; sau đó cơ quan có thẩm quyền quyết định trong 10 ngày làm việc kể từ nhận đề xuất, cần thiết kéo dài không quá 15 ngày làm việc',
         'Như cột cho thôi giữ chức vụ (cùng quy trình khoản 5 Điều 42)', 'Đề xuất trong 10 ngày làm việc; cơ quan có thẩm quyền quyết định trong 10 ngày làm việc, cần thiết kéo dài không quá 15 ngày làm việc'],
        ['Biểu quyết', 'Điều 42 không nêu tỷ lệ biểu quyết', 'Điều 42 không nêu tỷ lệ biểu quyết', 'Trên 50% tập thể lãnh đạo, thường vụ cấp ủy cùng cấp đồng ý; 50% trở xuống thì người đứng đầu quyết định hoặc trình cấp có thẩm quyền'],
        ['Chưa được chấp thuận', '—', 'Có đơn nhưng chưa được đồng ý thì vẫn phải tiếp tục thực hiện chức trách, nhiệm vụ', '—'],
        ['Không xem xét khi', 'Đang chịu thanh tra, kiểm tra, kiểm toán, điều tra; đang đảm nhiệm nhiệm vụ quốc phòng, an ninh, trọng yếu, cơ mật…; đã đủ căn cứ miễn nhiệm', 'Như cột cho thôi giữ chức vụ (khoản 4 Điều 42)', '—'],
    ])

add('bo-tri-sau-thoi-chuc', 'Bố trí công tác và phụ cấp sau khi thôi giữ chức vụ, từ chức, miễn nhiệm',
    ['Điều 45'],
    ['Tiêu chí', 'Cho thôi giữ chức vụ', 'Từ chức (còn dưới 05 năm công tác)', 'Từ chức (còn từ 05 năm trở lên)', 'Miễn nhiệm'],
    [
        ['Bố trí', 'Chức vụ thấp hơn một cấp hoặc chức vụ phù hợp, không quan trọng hơn', 'Làm công tác chuyên môn, không làm công tác quản lý',
         'Chức vụ thấp hơn một cấp hoặc chức vụ phù hợp (trừ từ chức theo nguyện vọng cá nhân)', 'Làm công tác chuyên môn, không làm công tác quản lý'],
        ['Sau ít nhất bao lâu được xét quy hoạch, bổ nhiệm lại', '12 tháng', 'Điều 45 không nêu mốc riêng', '24 tháng', '36 tháng'],
        ['Điều kiện được xét lại', 'Hoàn thành tốt nhiệm vụ trở lên; bảo đảm tiêu chuẩn, điều kiện', 'Điều 45 không nêu', 'Khắc phục tốt vi phạm, khuyết điểm; hoàn thành tốt nhiệm vụ trở lên; bảo đảm tiêu chuẩn, điều kiện',
         'Khắc phục tốt sai phạm, khuyết điểm; hoàn thành tốt nhiệm vụ trở lên; bảo đảm tiêu chuẩn, điều kiện'],
        ['Phụ cấp chức vụ', 'Tiếp tục công tác thì được bảo lưu phụ cấp chức vụ', 'Điều 45 không nêu', 'Điều 45 không nêu', 'KHÔNG được hưởng kể từ ngày có quyết định miễn nhiệm'],
    ],
    note='Miễn nhiệm thuộc điểm a, b, c, d khoản 1 Điều 43 mà viên chức tự nguyện xin từ chức: được bố trí chức vụ thấp hơn một cấp hoặc phù hợp; sau ít nhất 24 tháng, đủ điều kiện thì được xem xét quy hoạch, bổ nhiệm.')

add('bo-nhiem-lai-keo-dai', 'Bổ nhiệm lại và kéo dài thời gian giữ chức vụ quản lý',
    ['Điều 35', 'Điều 36', 'Điều 37', 'Điều 38', 'Điều 39', 'Điều 40'],
    ['Tiêu chí', 'Bổ nhiệm lại', 'Kéo dài thời gian giữ chức vụ'],
    [
        ['Khi nào áp dụng', 'Đến tuổi nghỉ hưu còn từ đủ 24 tháng (nhiệm kỳ 05 năm) hoặc từ đủ 18 tháng (nhiệm kỳ 03 năm) công tác trở lên', 'Đến tuổi nghỉ hưu còn dưới 24 tháng (nhiệm kỳ 05 năm) hoặc dưới 18 tháng (nhiệm kỳ 03 năm)'],
        ['Quy trình', 'Phải thực hiện quy trình bổ nhiệm lại (Điều 38)', 'Không phải thực hiện quy trình bổ nhiệm lại; làm thủ tục riêng (Điều 39)'],
        ['Thời hạn sau quyết định', 'Nếu được bổ nhiệm lại thì thời hạn tính đến thời điểm đủ tuổi nghỉ hưu', 'Kéo dài cho đến khi đủ tuổi nghỉ hưu'],
        ['Báo cáo tự nhận xét', 'Viên chức làm báo cáo tự nhận xét, đánh giá (Điều 38 không nêu thời hạn)', 'Gửi cấp có thẩm quyền trong 15 ngày kể từ ngày nhận thông báo'],
        ['Thời hạn của cấp có thẩm quyền', '—', 'Chậm nhất 45 ngày kể từ ngày nhận báo cáo tự nhận xét'],
        ['Cách biểu quyết', 'Hội nghị cán bộ chủ chốt rồi tập thể lãnh đạo đơn vị (trên 50% tổng số người được triệu tập)', 'Tập thể lãnh đạo bỏ phiếu kín: trên 50% tổng số thành viên; đạt 50% thì người đứng đầu quyết định và báo cáo đầy đủ các ý kiến khác nhau'],
        ['Lấy ý kiến cấp trên', 'Lấy ý kiến bằng văn bản của cấp ủy cùng cấp', 'Lấy ý kiến bằng văn bản của cấp có thẩm quyền'],
        ['Điểm chung', 'Thẩm quyền: cấp có thẩm quyền bổ nhiệm; thông báo chậm nhất 90 ngày trước ngày hết hạn; quyết định ban hành trước ngày hết hạn ít nhất 01 ngày làm việc; hồ sơ theo Điều 34', 'Giống bổ nhiệm lại'],
    ])

add('hoi-nghi-bo-nhiem-lai', 'Hội nghị cán bộ chủ chốt và hội nghị tập thể lãnh đạo trong thủ tục bổ nhiệm lại',
    ['Điều 38'],
    ['Tiêu chí', 'Hội nghị cán bộ chủ chốt', 'Hội nghị tập thể lãnh đạo đơn vị'],
    [
        ['Thành phần', 'Như điểm c khoản 2 Điều 31', 'Như điểm d khoản 2 Điều 31'],
        ['Tỷ lệ phiếu tính trên', 'Tổng số người có mặt', 'Tổng số người được triệu tập'],
        ['Trên 50%', 'Đạt', 'Đạt'],
        ['Đạt đúng 50%', 'Người đứng đầu xem xét, quyết định', 'Người đứng đầu quyết định theo thẩm quyền hoặc trình cấp có thẩm quyền'],
        ['Dưới 50%', 'Báo cáo cấp có thẩm quyền xem xét việc tiếp tục thực hiện quy trình', 'Báo cáo đầy đủ các ý kiến khác nhau để cấp có thẩm quyền xem xét, quyết định'],
        ['Kết quả kiểm phiếu', 'KHÔNG công bố tại hội nghị', 'Công bố tại hội nghị'],
        ['Việc khác', 'Viên chức báo cáo tự nhận xét; hội nghị góp ý; biên bản gửi cấp có thẩm quyền', 'Phân tích kết quả hội nghị cán bộ chủ chốt; xác minh vấn đề mới; lấy ý kiến bằng văn bản của cấp ủy cùng cấp'],
    ])

add('tam-dinh-chi-2-nhom', 'Tạm đình chỉ công tác: trường hợp cần thiết và dấu hiệu vi phạm nghiêm trọng',
    ['Điều 46'],
    ['Tiêu chí', 'Trường hợp cần thiết (khoản 1)', 'Có dấu hiệu vi phạm nghiêm trọng (khoản 2)'],
    [
        ['Căn cứ', 'Vi phạm phẩm chất đạo đức, lối sống; cố tình trì hoãn, đùn đẩy, né tránh trách nhiệm; nhũng nhiễu, tiêu cực, gây phiền hà; đang bị xử lý kỷ luật mà cố ý trì hoãn, trốn tránh hoặc tác động; bị kỷ luật đảng cảnh cáo hoặc cách chức, chờ xử lý chức vụ chính quyền',
         'Bị khởi tố bị can để phục vụ công tác điều tra; có cơ sở xác định phải xử lý kỷ luật từ cảnh cáo trở lên hoặc xử lý hình sự và cơ quan thanh tra, kiểm tra, kiểm toán, điều tra, truy tố, xét xử, thi hành án có văn bản đề nghị'],
        ['Thời hạn', 'Không quá 30 ngày làm việc; gia hạn tối đa không quá 30 ngày làm việc (tổng tối đa 60 ngày làm việc)', 'Theo văn bản đề nghị của cơ quan tiến hành tố tụng, thanh tra, kiểm tra, kiểm toán, thi hành án'],
        ['Chế độ, chính sách', 'Điều 46 không nêu việc dừng chế độ, chính sách',
         'Trường hợp khởi tố bị can hoặc theo quyết định của cơ quan tiến hành tố tụng: không tiếp tục thực hiện chế độ, chính sách từ khi có văn bản đề nghị; được khôi phục nếu có văn bản xác định tạm đình chỉ không có căn cứ'],
        ['Khôi phục quyền lợi', 'Được khôi phục quyền, lợi ích hợp pháp khi cơ quan chức năng kết luận không vi phạm, không bị xử lý kỷ luật hoặc hình sự', 'Như trường hợp cần thiết, và được khôi phục chế độ nếu cơ quan tiến hành tố tụng xác định không có căn cứ'],
    ])

add('tam-dinh-chi-tham-quyen', 'Tạm đình chỉ công tác: thẩm quyền và các mốc thời gian',
    ['Điều 46'],
    ['Nội dung', 'Quy định'],
    [
        ['Viên chức quản lý', 'Do người đứng đầu cơ quan có thẩm quyền bổ nhiệm quyết định'],
        ['Viên chức không giữ chức vụ quản lý', 'Do người đứng đầu đơn vị sử dụng viên chức quyết định'],
        ['Tham mưu', 'Chậm nhất 02 ngày làm việc sau khi xác định có căn cứ, bộ phận tham mưu tổ chức cán bộ tham mưu người đứng đầu'],
        ['Ra quyết định', 'Chậm nhất 01 ngày làm việc kể từ ngày nhận đề xuất; không cần thảo luận, biểu quyết trong tập thể lãnh đạo'],
        ['Hủy bỏ quyết định', 'Trong 03 ngày làm việc kể từ ngày có đủ cơ sở hủy bỏ; đồng thời báo cáo cấp có thẩm quyền quản lý'],
        ['Hết thời hạn', 'Quyết định đương nhiên hết hiệu lực; muốn gia hạn thì báo cáo cấp có thẩm quyền quản lý trước khi gia hạn'],
        ['Viên chức quản lý bị đình chỉ', 'Đương nhiên bị tạm đình chỉ chức vụ và không được hưởng phụ cấp chức vụ trong thời gian tạm đình chỉ'],
    ])

add('bac-vitri-biet-phai', 'Thay đổi bậc nghề nghiệp – Thay đổi vị trí việc làm – Biệt phái',
    ['Điều 25', 'Điều 26', 'Điều 27'],
    ['Tiêu chí', 'Thay đổi bậc nghề nghiệp (Điều 25)', 'Thay đổi vị trí việc làm (Điều 26)', 'Biệt phái (Điều 27)'],
    [
        ['Bản chất', 'Xếp vào bậc nghề nghiệp khác trong CÙNG vị trí việc làm; xếp lương theo bậc mới',
         'Bố trí từ vị trí việc làm này sang vị trí việc làm khác trong danh mục của đơn vị', 'Cử viên chức làm việc tạm thời ở cơ quan, tổ chức, đơn vị khác'],
        ['Trường hợp', 'Từ thấp lên cao; từ cao xuống thấp (không đáp ứng yêu cầu nhiệm vụ hoặc theo nguyện vọng được đồng ý)',
         'Bổ nhiệm vào vị trí quản lý; không bổ nhiệm lại, thôi giữ chức vụ; sang vị trí chuyên môn hoặc hỗ trợ khác; sắp xếp tổ chức bộ máy', 'Nhiệm vụ đột xuất, cấp bách; công việc cần giải quyết trong một thời gian nhất định'],
        ['Thẩm quyền', 'Người đứng đầu đơn vị sự nghiệp công lập quyết định hoặc trình cấp có thẩm quyền theo phân cấp', 'Người đứng đầu đơn vị sự nghiệp công lập quyết định hoặc trình cấp có thẩm quyền theo phân cấp',
         'Không giữ chức vụ quản lý: người đứng đầu cơ quan, đơn vị có thẩm quyền tuyển dụng; viên chức quản lý: người đứng đầu cơ quan có thẩm quyền bổ nhiệm'],
        ['Điều kiện nổi bật', 'Lên bậc: đơn vị có nhu cầu; còn số lượng theo tỷ lệ được phê duyệt; hoàn thành tốt nhiệm vụ trở lên năm liền kề; không đang bị kỷ luật, khởi tố…',
         'Thực hiện công việc ở vị trí nào thì được bố trí vào vị trí đó; phù hợp năng lực, trình độ; nếu đổi bậc thì theo nguyên tắc Điều 25', 'Không biệt phái: đang bị xử lý kỷ luật, khởi tố; nữ mang thai, nuôi con dưới 36 tháng tuổi (trừ khi có nguyện vọng)…'],
        ['Thời hạn', '—', '—', 'Không quá 03 năm (trừ pháp luật ngành, lĩnh vực); chỉ gia hạn với nhiệm vụ đột xuất, cấp bách chưa kết thúc vì lý do khách quan'],
        ['Lương', 'Theo bậc nghề nghiệp mới', '—', 'Nơi cử trả lương; nơi nhận trả thêm phụ cấp, hỗ trợ đặc thù (nếu có)'],
    ])

add('bo-nhiem-nguon', 'Bổ nhiệm viên chức quản lý: nguồn tại chỗ và nguồn từ nơi khác',
    ['Điều 31', 'Điều 32'],
    ['Tiêu chí', 'Nguồn nhân sự tại chỗ (Điều 31)', 'Nguồn nhân sự từ nơi khác (Điều 32)'],
    [
        ['Số bước', '04 bước', '03 bước'],
        ['Nội dung các bước',
         '(1) Hội nghị tập thể lãnh đạo; (2) Hội nghị tập thể lãnh đạo mở rộng; (3) Hội nghị cán bộ chủ chốt; (4) Hội nghị tập thể lãnh đạo',
         '(1) Lấy ý kiến tập thể lãnh đạo đơn vị dự kiến bổ nhiệm về chủ trương; (2) Lấy ý kiến bằng văn bản nơi nhân sự đang công tác, gặp nhân sự; (3) Thẩm định nhân sự, lập tờ trình cấp có thẩm quyền'],
        ['Ai thực hiện', 'Ban tổ chức hội nghị phát phiếu; đại diện cơ quan tham mưu về tổ chức, cán bộ tham dự nhưng không bỏ phiếu (trừ khi thuộc thành phần bỏ phiếu)', 'Cơ quan, bộ phận tham mưu về tổ chức cán bộ của cấp có thẩm quyền bổ nhiệm'],
        ['Điều kiện tiến hành hội nghị', 'Có ít nhất 2/3 số người được triệu tập có mặt', '—'],
        ['Nếu ý kiến chưa thống nhất', 'Bước 4: hai người ngang phiếu đạt 50% thì người đứng đầu lựa chọn để trình, báo cáo đầy đủ các ý kiến khác nhau', 'Cơ quan tham mưu báo cáo đầy đủ các ý kiến và trình cấp có thẩm quyền xem xét, quyết định'],
        ['Người ra quyết định', 'Người đứng đầu đơn vị sự nghiệp ra quyết định theo thẩm quyền hoặc trình cấp có thẩm quyền', 'Người đứng đầu đơn vị sự nghiệp ra quyết định theo thẩm quyền hoặc trình cấp có thẩm quyền'],
    ])

add('4-buoc-nguon-tai-cho', 'Bốn bước bổ nhiệm nguồn tại chỗ: thành phần, ngưỡng phiếu, công bố kết quả',
    ['Điều 31'],
    ['Bước', 'Hội nghị và thành phần', 'Ngưỡng chọn người', 'Công bố kết quả kiểm phiếu'],
    [
        ['Bước 1', 'Tập thể lãnh đạo: người đứng đầu, cấp phó của người đứng đầu đơn vị', 'Cao nhất, trên 50% tổng số người triệu tập; không ai đạt thì chọn người từ 30% trở lên; không ai đạt 30% thì dừng, báo cáo cấp có thẩm quyền', 'Có'],
        ['Bước 2', 'Tập thể lãnh đạo mở rộng: thêm ủy viên ban thường vụ cấp ủy hoặc cấp ủy cùng cấp; người đứng đầu các tổ chức, đơn vị thuộc, trực thuộc', 'Như bước 1 (trên 50% tổng số triệu tập; hoặc từ 30% trở lên)', 'Có'],
        ['Bước 3', 'Hội nghị cán bộ chủ chốt: thêm người đứng đầu các tổ chức chính trị - xã hội, cấp phó các tổ chức, đơn vị thuộc, trực thuộc', 'Cao nhất, trên 50% tổng số người triệu tập CÓ MẶT; không ai đạt thì dừng, báo cáo (không có mức 30%)', 'KHÔNG'],
        ['Bước 4', 'Tập thể lãnh đạo: như thành phần bước 1', 'Cao nhất, trên 50% tổng số người triệu tập; hai người ngang phiếu đạt 50% thì người đứng đầu xem xét, lựa chọn để trình', 'Có'],
    ],
    note='Bước 1, 2, 4 tính tỷ lệ trên tổng số người triệu tập; bước 3 tính trên số người triệu tập có mặt.')


# ───────────── Phần 6 (Điều 47–54)

add('boi-duong-chuong-trinh', 'Bồi dưỡng viên chức: ai xây dựng chương trình, ai quy định chứng chỉ',
    ['Điều 47', 'Điều 49', 'Điều 50'],
    ['Loại chương trình bồi dưỡng', 'Chương trình, tài liệu (khoản 3, 4 Điều 49)', 'Chứng chỉ (khoản 5 Điều 49)'],
    [
        ['Lý luận chính trị; kiến thức quốc phòng và an ninh', 'Theo quy định của cơ quan có thẩm quyền', '—'],
        ['Theo yêu cầu của chuẩn nghề nghiệp (nếu có)', 'Bộ quản lý ngành, lĩnh vực xây dựng, ban hành và quản lý',
         'Bộ quản lý ngành, lĩnh vực quy định việc in, cấp, quản lý, sử dụng'],
        ['Theo yêu cầu vị trí việc làm', 'Cơ quan quản lý viên chức xây dựng, ban hành và quản lý (đối với viên chức thuộc thẩm quyền quản lý); thời gian thực hiện tối đa 02 tuần',
         'Cơ sở đào tạo, bồi dưỡng quy định và theo các quy định pháp luật có liên quan'],
    ],
    note='Nội dung bồi dưỡng (khoản 1 Điều 49): lý luận chính trị; quốc phòng và an ninh; chuẩn nghề nghiệp; vị trí việc làm; khoa học công nghệ, đổi mới sáng tạo, chuyển đổi số. Hình thức: tập trung; trực tuyến; kết hợp trực tiếp và trực tuyến. '
         'Đơn vị sự nghiệp lập Kế hoạch đào tạo, bồi dưỡng hằng năm (Điều 47). Kinh phí: nguồn tài chính của đơn vị, của cơ quan quản lý viên chức hoặc nguồn khác; hỗ trợ viên chức nữ (ưu tiên nữ mang theo con dưới 36 tháng tuổi) và viên chức người dân tộc thiểu số (Điều 50).')

add('dao-tao-sau-dai-hoc', 'Cử viên chức đi đào tạo sau đại học và đền bù chi phí đào tạo',
    ['Điều 48'],
    ['Nội dung', 'Quy định'],
    [
        ['Mục đích', 'Nâng cao trình độ chuyên môn, nghiệp vụ, phát triển nguồn nhân lực chất lượng cao theo ngành, lĩnh vực hoạt động của đơn vị'],
        ['Căn cứ thực hiện đào tạo', 'Pháp luật về giáo dục và đào tạo'],
        ['Điều kiện cử đi', 'Theo quy định chung của cơ quan quản lý viên chức hoặc đơn vị sự nghiệp công lập quy định cụ thể'],
        ['Cam kết của viên chức', 'Thực hiện nhiệm vụ theo cơ chế thỏa thuận với cơ quan, đơn vị; đi theo chương trình, đề án được phê duyệt thì theo yêu cầu của chương trình, đề án đó'],
        ['Thỏa thuận về đền bù', 'TRƯỚC khi quyết định cử đi: các trường hợp phải đền bù, mức đền bù, chi phí phải đền bù, biện pháp thu hồi chi phí đền bù'],
        ['Khi phải đền bù', 'Thực hiện theo thỏa thuận và các yêu cầu khác của cơ quan, đơn vị (nếu có), trừ trường hợp cấp có thẩm quyền quy định khác'],
        ['Không đền bù hoặc không thống nhất', 'Các bên liên quan có quyền khởi kiện tại Tòa án có thẩm quyền'],
    ],
    note='Viên chức chưa phục vụ đủ thời gian theo cam kết mà thôi việc thì không được hưởng trợ cấp thôi việc (điểm b khoản 3 Điều 53).')

add('thoi-viec-thu-tuc', 'Các trường hợp thôi việc và thủ tục giải quyết',
    ['Điều 51', 'Điều 52'],
    ['Trường hợp thôi việc (khoản 1 Điều 51)', 'Thủ tục, thời hạn (khoản 2 Điều 52)'],
    [
        ['a) Chấm dứt, đơn phương chấm dứt hợp đồng theo pháp luật lao động', 'Theo pháp luật lao động'],
        ['b) Bị kỷ luật buộc thôi việc', 'Quyết định xử lý kỷ luật đồng thời là Quyết định cho thôi việc'],
        ['b) Đương nhiên bị buộc thôi việc (khoản 3 Điều 35 Luật Viên chức)', 'Ban hành Quyết định cho thôi việc ngay sau khi bản án, quyết định của Tòa án có hiệu lực'],
        ['c) Không đáp ứng yêu cầu nhiệm vụ mà không có vị trí việc làm thấp hơn; xếp loại không hoàn thành nhiệm vụ vì lý do chuyên môn, nghiệp vụ',
         'Trong 10 ngày kể từ ngày có kết quả đánh giá, xếp loại: người đứng đầu đơn vị (người đứng đầu cơ quan quản lý nếu là người đứng đầu đơn vị) lập Hội đồng xem xét kết quả, rà soát vị trí việc làm, trao đổi với viên chức, báo cáo người có thẩm quyền quyết định'],
        ['d) Sắp xếp, tổ chức lại không còn vị trí việc làm phù hợp; đơn vị bị giải thể',
         'Trong 15 ngày kể từ ngày giải thể hoặc sắp xếp, tổ chức lại: người đứng đầu cơ quan có thẩm quyền ra Quyết định cho thôi việc'],
    ],
    note='Thẩm quyền (khoản 1 Điều 52): người đứng đầu đơn vị quyết định với cấp phó của mình, người đứng đầu và cấp phó đơn vị thuộc, trực thuộc, viên chức không giữ chức vụ; người đứng đầu cơ quan quản lý đơn vị sự nghiệp quyết định với người đứng đầu đơn vị. '
         'Chưa giải quyết thôi việc (khoản 2 Điều 51): đang xem xét kỷ luật, bị truy cứu trách nhiệm hình sự; đang giải quyết khiếu nại, tố cáo (đã có quyết định thành lập Tổ xác minh), bị kiến nghị xử lý theo kết luận thanh tra, kiểm toán (trừ khi được cấp có thẩm quyền cho phép); do yêu cầu công tác, chưa có người thay thế. '
         'Chưa thanh toán xong tiền, tài sản: vẫn cho thôi việc nhưng không giải quyết chế độ thôi việc, trợ cấp mất việc làm, trợ cấp thất nghiệp (khoản 3 Điều 52).')

add('tro-cap-thoi-viec', 'Trợ cấp thôi việc: nguồn chi trả theo nhóm đơn vị',
    ['Điều 53'],
    ['Nhóm đơn vị sự nghiệp công lập', 'Nguồn kinh phí chi trả trợ cấp thôi việc (khoản 4 Điều 53)'],
    [
        ['Nhóm 1 và nhóm 2', 'Nguồn kinh phí tự bảo đảm của đơn vị'],
        ['Nhóm 3', 'Nguồn thu hoạt động sự nghiệp, nguồn ngân sách nhà nước cấp hỗ trợ thực hiện cơ chế tự chủ tài chính (nếu có)'],
        ['Nhóm 4', 'Nguồn kinh phí chi thường xuyên theo pháp luật về cơ chế tự chủ tài chính'],
    ],
    note='Mức, cách tính trợ cấp thôi việc, trợ cấp thất nghiệp theo pháp luật lao động, pháp luật về bảo hiểm xã hội. KHÔNG được hưởng trợ cấp thôi việc: bị kỷ luật buộc thôi việc; chưa phục vụ đủ thời gian theo cam kết; theo thỏa thuận trong hợp đồng; '
         'trường hợp khác theo pháp luật lao động và pháp luật về ngành, lĩnh vực. Viên chức thôi việc được xác nhận thời gian có đóng bảo hiểm xã hội.')

add('nghi-huu-moc', 'Thủ tục nghỉ hưu: các mốc thời gian',
    ['Điều 54'],
    ['Mốc', 'Việc phải làm', 'Ai thực hiện'],
    [
        ['Trước 06 tháng', 'Thông báo bằng văn bản về thời điểm nghỉ hưu để viên chức biết và chuẩn bị người thay thế', 'Đơn vị sự nghiệp công lập'],
        ['Trước 03 tháng', 'Ra quyết định nghỉ hưu', 'Cơ quan có thẩm quyền'],
        ['Sau khi có quyết định', 'Làm thủ tục để viên chức hưởng chế độ bảo hiểm xã hội khi nghỉ hưu', 'Cơ quan, đơn vị phối hợp với tổ chức bảo hiểm xã hội'],
        ['Ít nhất trước 03 ngày làm việc', 'Bàn giao hồ sơ, tài liệu, công việc đang làm cho người được phân công tiếp nhận', 'Viên chức nghỉ hưu'],
        ['Thời điểm nghỉ hưu', 'Ngày 01 của tháng liền kề sau tháng đủ tuổi nghỉ hưu (hoặc thời điểm đã được lùi); từ đây được nghỉ hưu và hưởng chế độ bảo hiểm xã hội', '—'],
    ],
    note='Tuổi nghỉ hưu của viên chức theo tuổi nghỉ hưu của người lao động theo pháp luật lao động (khoản 1 Điều 54).')

add('lui-nghi-huu', 'Lùi thời điểm nghỉ hưu',
    ['Điều 54'],
    ['Thời gian lùi tối đa', 'Trường hợp (khoản 2 Điều 54)'],
    [
        ['Không quá 01 tháng', 'Thời điểm nghỉ hưu trùng ngày nghỉ Tết Nguyên đán; vợ hoặc chồng, bố, mẹ (vợ hoặc chồng), con từ trần, bị Tòa án tuyên bố mất tích; bản thân và gia đình bị thiệt hại do thiên tai, địch họa, hỏa hoạn'],
        ['Không quá 03 tháng', 'Bị bệnh nặng hoặc bị tai nạn có giấy xác nhận của bệnh viện'],
        ['Không quá 06 tháng', 'Đang điều trị bệnh thuộc danh mục bệnh cần chữa trị dài ngày do Bộ Y tế ban hành, có giấy xác nhận của bệnh viện'],
    ],
    note='Thuộc nhiều trường hợp: chỉ áp dụng một trường hợp có thời gian lùi nhiều nhất (không cộng dồn). Người đứng đầu cơ quan, đơn vị có thẩm quyền quản lý viên chức quyết định, trừ khi viên chức không có nguyện vọng lùi (khoản 3 Điều 54).')


# ───────────── Phần 7 (Điều 55–63 + Phụ lục)

add('noi-dung-quan-ly', 'Nội dung quản lý nhà nước về viên chức (khoản 1 Điều 55): điểm a–h',
    ['Điều 55', 'Điều 57', 'Điều 58', 'Điều 60'],
    ['Điểm', 'Nội dung'],
    [
        ['a', 'Ban hành, trình ban hành và tổ chức thực hiện văn bản quy phạm pháp luật về viên chức'],
        ['b', 'Xây dựng, quản lý vị trí việc làm'],
        ['c', 'Quản lý, sử dụng biên chế viên chức; phê duyệt, điều chỉnh vị trí việc làm và tỷ lệ viên chức bố trí theo bậc nghề nghiệp'],
        ['d', 'Tuyển dụng, tiếp nhận; quy hoạch, bổ nhiệm, bổ nhiệm lại, kéo dài thời gian giữ chức vụ; điều động, luân chuyển, biệt phái; tạm đình chỉ, cho thôi giữ chức vụ; từ chức, miễn nhiệm, kỷ luật; thay đổi vị trí việc làm, thay đổi hoặc xếp vào bậc nghề nghiệp'],
        ['đ', 'Sử dụng, phân công, bố trí, kiểm tra, đánh giá; đào tạo, bồi dưỡng, thi đua, khen thưởng; tạm đình chỉ công tác, chức vụ; chế độ tiền lương, cho thôi việc, nghỉ hưu và chế độ, chính sách khác'],
        ['e', 'Thanh tra, kiểm tra việc thực hiện hoạt động nghề nghiệp; giải quyết khiếu nại, tố cáo'],
        ['g', 'Ứng dụng khoa học, công nghệ, chuyển đổi số; xây dựng, cập nhật hệ thống thông tin quản lý viên chức'],
        ['h', 'Nội dung quản lý khác trong công tác cán bộ theo thẩm quyền và theo quy định của Đảng'],
    ],
    note='Mẹo nhớ: điểm d là nhóm "nhân sự" (tuyển, bổ nhiệm, điều động, kỷ luật) — bộ và UBND cấp tỉnh được PHÂN CẤP nhóm này. Điểm đ là nhóm "sử dụng hằng ngày" (phân công, đánh giá, đào tạo, khen thưởng, lương, thôi việc, nghỉ hưu) — đơn vị nhóm 3, nhóm 4 trực tiếp làm.')

add('chu-the-quan-ly', 'Ai làm gì trong quản lý viên chức (Điều 55–60)',
    ['Điều 55', 'Điều 56', 'Điều 57', 'Điều 58', 'Điều 59', 'Điều 60'],
    ['Chủ thể', 'Nhiệm vụ nổi bật', 'Phân cấp, ủy quyền'],
    [
        ['Bộ Nội vụ (Điều 56)', 'Chịu trách nhiệm trước Chính phủ; xây dựng luật, văn bản quy phạm pháp luật về viên chức; hướng dẫn, kiểm tra về vị trí việc làm; ban hành quy chế, nội quy thi tuyển, xét tuyển; chủ trì dữ liệu hồ sơ điện tử, đồng bộ vào Cơ sở dữ liệu quốc gia về CBCCVC; kiểm tra, giám sát; giải quyết khiếu nại, tố cáo', '—'],
        ['Bộ, cơ quan ngang bộ (Điều 55, 57)', 'Ban hành quy hoạch, kế hoạch phát triển đội ngũ; quy tắc ứng xử của viên chức ngành (nếu có); thực hiện điểm c, d, e, g, h', 'Phân cấp nội dung điểm d'],
        ['UBND cấp tỉnh (Điều 55, 58)', 'Ban hành văn bản quy phạm pháp luật về viên chức theo thẩm quyền; quy hoạch, kế hoạch phát triển đội ngũ; thực hiện điểm c, d, e, g, h; hướng dẫn, kiểm tra', 'Phân cấp nội dung điểm d'],
        ['Chủ tịch UBND cấp tỉnh (Điều 58)', 'Thực hiện điểm a; làm theo ủy quyền của UBND cấp tỉnh; tổ chức thực hiện điểm b, c, e, g, h; tổ chức thực hiện điểm d khi UBND cấp tỉnh KHÔNG phân cấp, ủy quyền', 'Phân cấp nội dung thuộc thẩm quyền'],
        ['Cơ quan quản lý đơn vị sự nghiệp (Điều 59)', 'Quản lý người đứng đầu đơn vị sự nghiệp thuộc thẩm quyền; làm thay nội dung của đơn vị khi đơn vị không triển khai được vì lý do khách quan', 'Phân cấp, ủy quyền cho người đứng đầu đơn vị'],
        ['Đơn vị nhóm 1, nhóm 2 (khoản 1 Điều 60)', 'Thực hiện điểm c, d, đ, g, h (trừ đối với người đứng đầu); báo cáo trước 31/12 hằng năm (trừ khi đã quản lý hồ sơ trên môi trường điện tử); hồ sơ điện tử, lưu giữ hồ sơ; giải quyết khiếu nại, tố cáo theo thẩm quyền', 'Thẩm quyền khác theo phân cấp, ủy quyền'],
        ['Đơn vị nhóm 3, nhóm 4 (khoản 2 Điều 60)', 'Thực hiện điểm đ; hồ sơ điện tử, lưu giữ hồ sơ; giải quyết khiếu nại, tố cáo theo thẩm quyền', 'Công tác cán bộ khác: theo phân cấp, ủy quyền của cơ quan có thẩm quyền'],
    ],
    note='Cơ quan có thẩm quyền quản lý viên chức ban hành văn bản quản lý đội ngũ theo thẩm quyền (điểm c khoản 2 Điều 55). Ai được giao hoặc được phân cấp thẩm quyền đều được ủy quyền tiếp cho người khác, trừ nội dung pháp luật không cho phép ủy quyền (khoản 3 Điều 55).')

add('chuyen-tiep-moc', 'Điều khoản chuyển tiếp: trường hợp và mốc thời gian',
    ['Điều 61', 'Điều 62'],
    ['Trường hợp', 'Xử lý', 'Thời hạn, mốc'],
    [
        ['Đề án, kế hoạch tuyển dụng đã duyệt trước 01/7/2026 (khoản 1a)', 'Tiếp tục thực hiện; hết hạn mà chưa xong thì làm theo Nghị định 259', '06 tháng kể từ 01/7/2026'],
        ['Xong quy trình tuyển dụng trước 01/7/2026, chưa có quyết định (khoản 1b)', 'Quyết định tuyển dụng, bổ nhiệm, xếp lương theo hạng chức danh nghề nghiệp; KHÔNG tập sự', 'Hiệu lực 30/6/2026; hưởng lương từ 01/7/2026'],
        ['Tuyển dụng từ 01/7/2026, đơn vị chưa được duyệt vị trí việc làm theo NĐ 232/2026 (khoản 1c)', 'Quyết định tuyển dụng, xếp lương theo hạng chức danh nghề nghiệp của vị trí tuyển dụng', '—'],
        ['Quyết định bổ nhiệm, xếp lương chức danh nghề nghiệp ban hành trước 01/7/2026 (khoản 2a)', 'Tiếp tục áp dụng; khi chuyển sang bậc vị trí việc làm: 01 quyết định chung hoặc quyết định từng người', 'Đến khi chuyển xếp theo NĐ 232/2026'],
        ['Đạt kết quả xét thăng hạng trước 01/7/2026, chưa có quyết định (khoản 2b)', 'Quyết định bổ nhiệm chức danh nghề nghiệp và xếp lương', 'Hiệu lực 30/6/2026; lương mới từ 01/7/2026'],
        ['Đề án xét thăng hạng đã duyệt trước 01/7/2026 (khoản 2c)', 'Tiếp tục theo Đề án; người đạt được xếp lương theo hạng dự xét, sau đó chuyển sang bậc vị trí việc làm', '03 tháng; xếp lương từ ngày ban hành quyết định'],
        ['Khóa bồi dưỡng theo tiêu chuẩn chức danh nghề nghiệp chuyên ngành (NĐ 101/2017) (khoản 3a)', 'Phải hoàn thành', 'Trước 30/9/2026'],
        ['Đã được cử đi đào tạo sau đại học trước 01/7/2026 (khoản 3b)', 'Theo quyết định cử đi đào tạo, thỏa thuận đã ký; thỏa thuận đền bù theo Nghị định 259 nhưng KHÔNG cao hơn mức của NĐ 101/2017', '—'],
        ['Đang đào tạo sau đại học, được hưởng chính sách tinh giản biên chế theo NĐ 154/2025 (khoản 3c)', 'KHÔNG phải đền bù chi phí đào tạo', '—'],
        ['Đã giao quyền trước 01/7/2026 và đến 01/7/2026 đã quá 12 tháng (khoản 4)', 'Cấp có thẩm quyền bố trí nhân sự theo Nghị định 259', 'Trong 03 tháng kể từ 01/7/2026'],
        ['Đã giao phụ trách trước 01/7/2026 (khoản 4)', 'Cấp có thẩm quyền bố trí nhân sự theo Nghị định 259 (không cần điều kiện quá 12 tháng)', 'Trong 03 tháng kể từ 01/7/2026'],
        ['Đang tập sự theo Luật Viên chức 58/2010 (khoản 5)', 'Xếp lương vào bậc nghề nghiệp tương ứng hạng chức danh nghề nghiệp của vị trí tuyển dụng', 'Từ 01/7/2026'],
    ],
    note='Hiệu lực từ 01/7/2026; hết hiệu lực NĐ 115/2020, NĐ 85/2023 (tuyển dụng, sử dụng, quản lý viên chức) và NĐ 101/2017, NĐ 89/2021 (đào tạo, bồi dưỡng) (Điều 61). '
         'Áp dụng (khoản 6–10 Điều 62): Bộ Quốc phòng, Bộ Công an do Bộ trưởng quyết định; cơ quan được giao biên chế viên chức mà không phải đơn vị sự nghiệp tự quyết định áp dụng; đơn vị sự nghiệp thuộc tổ chức chính trị xã hội - nghề nghiệp, tổ chức xã hội, thuộc đơn vị sự nghiệp công lập, thuộc doanh nghiệp nhà nước được áp dụng; '
         'nhà giáo: pháp luật về nhà giáo có quy định khác thì theo pháp luật về nhà giáo và hướng dẫn của Bộ Giáo dục và Đào tạo; văn bản thí điểm của cấp có thẩm quyền: theo quy định mới.')

add('mau-bieu-phu-luc', 'Các mẫu trong Phụ lục',
    ['Phụ lục'],
    ['Mẫu', 'Dùng cho', 'Điểm cần nhớ'],
    [
        ['Mẫu số 01', 'Phiếu đăng ký dự tuyển', 'Dán ảnh 4 x 6; văn bằng, chứng chỉ do cơ quan có thẩm quyền cấp, còn giá trị khi nộp Phiếu; mục V (Thứ tự ưu tiên) chỉ dùng cho vị trí tuyển dụng chung: đăng ký ít nhất 01 đơn vị, đơn vị không chọn thì coi như không đăng ký, ô đơn vị dự tuyển ghi đơn vị có thứ tự ưu tiên cao nhất; không xác nhận hình thức nhận thông báo thì nêu lý do, đề xuất 01 hình thức, được Ban kiểm tra Phiếu xác nhận bằng văn bản'],
        ['Mẫu số 02', 'Hợp đồng làm việc xác định thời hạn', 'Đơn vị còn nhu cầu thì ký tiếp trước khi hết hạn hợp đồng 60 ngày; làm thành 03 bản (đơn vị giữ 02, viên chức giữ 01)'],
        ['Mẫu số 03', 'Hợp đồng làm việc xác định thời hạn (dành cho người dưới 18 tuổi)', 'Có thêm người đại diện theo pháp luật; thời hạn từ khi ký đến khi đủ 18 tuổi; làm thành 04 bản'],
        ['Mẫu số 04', 'Hợp đồng làm việc không xác định thời hạn', 'Làm thành 03 bản (đơn vị giữ 02, viên chức giữ 01)'],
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
