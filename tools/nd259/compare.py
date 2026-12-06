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
