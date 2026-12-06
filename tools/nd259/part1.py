"""Sinh PHẦN 1 (Điều 1–10) cho src/data/chapters/chuong-01b-nd259.md.

Mỗi câu: (level, điều, nguồn chi tiết, câu hỏi, đáp án đúng, [3 phương án nhiễu], giải thích).
Vị trí đáp án đúng được gán theo một chuỗi A/B/C/D cân bằng, không 3 câu liền cùng chữ.
"""
import json, os, random, sys

ND = 'NĐ 259/2026/NĐ-CP'

Q = [
    # ── Điều 1 (1)
    ('nho', 'Điều 1', 'Điều 1',
     'Theo Nghị định 259/2026/NĐ-CP, Nghị định điều chỉnh việc tuyển dụng, sử dụng, quản lý viên chức trong đơn vị sự nghiệp công lập thuộc thẩm quyền quản lý, thành lập của cơ quan có thẩm quyền ở những cấp nào?',
     'Trung ương, cấp tỉnh, cấp xã',
     ['Trung ương, cấp tỉnh, cấp huyện', 'Trung ương và cấp tỉnh', 'Cấp tỉnh, cấp huyện, cấp xã'],
     'Điều 1: Nghị định áp dụng với viên chức trong đơn vị sự nghiệp công lập thuộc thẩm quyền quản lý, thành lập của cơ quan có thẩm quyền của Đảng, Nhà nước, Mặt trận Tổ quốc Việt Nam, tổ chức chính trị - xã hội ở trung ương, cấp tỉnh, cấp xã. Nghị định không nêu cấp huyện.'),

    # ── Điều 2 (3)
    ('nho', 'Điều 2', 'Điều 2 khoản 1',
     'Theo Nghị định 259/2026/NĐ-CP, viên chức thuộc đối tượng áp dụng của Nghị định là viên chức được quy định tại điều nào của Luật Viên chức số 129/2025/QH15?',
     'Điều 1 Luật Viên chức số 129/2025/QH15',
     ['Điều 19 Luật Viên chức số 129/2025/QH15', 'Điều 16 Luật Viên chức số 129/2025/QH15', 'Điều 40 Luật Viên chức số 129/2025/QH15'],
     'Khoản 1 Điều 2: đối tượng áp dụng là viên chức quy định tại Điều 1 Luật Viên chức số 129/2025/QH15. Điều 19 là điều kiện dự tuyển, Điều 16 là nguyên tắc tuyển dụng, Điều 40 nói về tổ chức được giao quản lý viên chức.'),
    ('hieu', 'Điều 2', 'Điều 2 khoản 2, khoản 3 (điểm c)',
     'Theo khoản 2 Điều 2 Nghị định 259/2026/NĐ-CP, cơ quan nào sau đây KHÔNG được liệt kê là "cơ quan quản lý viên chức"?',
     'Ủy ban nhân dân cấp xã',
     ['Văn phòng Chủ tịch nước', 'Tòa án nhân dân tối cao', 'Bộ, cơ quan ngang bộ'],
     'Khoản 2 Điều 2 liệt kê cơ quan quản lý viên chức gồm: các cơ quan của Đảng, Mặt trận; Ban Thường vụ tỉnh ủy, thành ủy; Văn phòng Quốc hội, Văn phòng Chủ tịch nước, Kiểm toán nhà nước; Tòa án, Viện kiểm sát nhân dân tối cao; bộ, cơ quan ngang bộ; UBND tỉnh, thành phố. UBND cấp xã chỉ được nêu ở khoản 3 với tư cách cơ quan quản lý đơn vị sự nghiệp công lập.'),
    ('hieu', 'Điều 2', 'Điều 2 khoản 3 điểm c',
     'Ủy ban nhân dân cấp xã trực tiếp quản lý đơn vị sự nghiệp công lập trực thuộc mình. Theo Nghị định 259/2026/NĐ-CP, UBND cấp xã trong trường hợp này được xác định là gì?',
     'Cơ quan quản lý đơn vị sự nghiệp công lập',
     ['Cơ quan quản lý viên chức của địa phương', 'Cơ quan có thẩm quyền tuyển dụng viên chức', 'Đơn vị sự nghiệp sử dụng viên chức'],
     'Điểm c khoản 3 Điều 2: UBND cấp xã trực tiếp quản lý đơn vị sự nghiệp công lập trực thuộc thuộc nhóm "cơ quan quản lý đơn vị sự nghiệp công lập". "Cơ quan quản lý viên chức" (khoản 2) ở địa phương là UBND tỉnh, thành phố trực thuộc trung ương.'),

    # ── Điều 3 (3)
    ('nho', 'Điều 3', 'Điều 3 khoản 1 điểm b',
     'Theo Nghị định 259/2026/NĐ-CP, đơn vị sự nghiệp công lập tự bảo đảm chi thường xuyên được gọi là đơn vị nhóm mấy?',
     'Đơn vị nhóm 2',
     ['Đơn vị nhóm 1', 'Đơn vị nhóm 3', 'Đơn vị nhóm 4'],
     'Điều 3: nhóm 1 tự bảo đảm chi thường xuyên và chi đầu tư; nhóm 2 tự bảo đảm chi thường xuyên; nhóm 3 tự bảo đảm một phần chi thường xuyên; nhóm 4 do Nhà nước bảo đảm chi thường xuyên. Đơn vị nhóm 1, nhóm 2 có thẩm quyền tuyển dụng viên chức.'),
    ('van-dung', 'Điều 3', 'Điều 3 khoản 2',
     'Trường THPT X là đơn vị sự nghiệp công lập do Nhà nước bảo đảm chi thường xuyên, trực thuộc Sở Giáo dục và Đào tạo. Theo khoản 2 Điều 3 Nghị định 259/2026/NĐ-CP, việc tuyển dụng viên chức cho Trường X do ai thực hiện (theo phân cấp của cơ quan quản lý viên chức)?',
     'Sở Giáo dục và Đào tạo',
     ['Bộ Giáo dục và Đào tạo', 'Ủy ban nhân dân cấp xã', 'Hội đồng trường THPT X'],
     'Khoản 2 Điều 3: với đơn vị nhóm 3 và nhóm 4, cơ quan quản lý đơn vị sự nghiệp công lập thực hiện tuyển dụng theo phân cấp của cơ quan quản lý viên chức. Trường X trực thuộc Sở nên Sở GD&ĐT là cơ quan quản lý đơn vị — đúng như kỳ tuyển dụng 2026 do Sở tổ chức.'),
    ('hieu', 'Điều 3', 'Điều 3 khoản 4',
     'Theo Nghị định 259/2026/NĐ-CP, đơn vị sự nghiệp công lập có thẩm quyền tuyển dụng nhưng không tự mình thực hiện tuyển dụng được thì xử lý thế nào?',
     'Báo cáo cơ quan quản lý đơn vị thực hiện',
     ['Ủy quyền cho đơn vị sự nghiệp cùng cấp thực hiện', 'Đề nghị Bộ Nội vụ tổ chức tuyển dụng thay', 'Thuê tổ chức có chức năng tổ chức thi tuyển'],
     'Khoản 4 Điều 3: đơn vị thuộc, trực thuộc có thẩm quyền tuyển dụng nhưng không tự thực hiện được thì báo cáo cơ quan quản lý đơn vị sự nghiệp công lập thực hiện. Nghị định không quy định ủy quyền ngang cấp, đề nghị Bộ Nội vụ hay thuê tổ chức bên ngoài.'),

    # ── Điều 4 (2)
    ('nho', 'Điều 4', 'Điều 4 khoản 1',
     'Theo Điều 4 Nghị định 259/2026/NĐ-CP, nội dung nào sau đây KHÔNG thuộc căn cứ tuyển dụng viên chức?',
     'Số lượng người dự tuyển ở kỳ tuyển dụng trước',
     ['Nhu cầu thực tế của đơn vị sự nghiệp công lập', 'Yêu cầu của vị trí việc làm cần tuyển', 'Quỹ tiền lương và nguồn thu hợp pháp khác'],
     'Khoản 1 Điều 4: tuyển dụng căn cứ vào nhu cầu thực tế của đơn vị, yêu cầu của vị trí việc làm cần tuyển, quỹ tiền lương và nguồn thu hợp pháp khác, biên chế viên chức hưởng lương từ ngân sách được giao. Số người dự tuyển kỳ trước không phải căn cứ.'),
    ('nho', 'Điều 4', 'Điều 4 khoản 2',
     'Theo Nghị định 259/2026/NĐ-CP, cơ quan, đơn vị có thẩm quyền tuyển dụng phải xây dựng văn bản nào để làm căn cứ tổ chức tuyển dụng?',
     'Kế hoạch tuyển dụng',
     ['Thông báo tuyển dụng', 'Đề án vị trí việc làm', 'Quy chế tuyển dụng'],
     'Khoản 2 Điều 4: cơ quan, đơn vị có thẩm quyền tuyển dụng xây dựng kế hoạch tuyển dụng để làm căn cứ tổ chức tuyển dụng theo thẩm quyền. Thông báo tuyển dụng được ban hành sau, dựa trên kế hoạch (Điều 17).'),

    # ── Điều 5 (4)
    ('nho', 'Điều 5', 'Điều 5 khoản 1',
     'Theo Điều 5 Nghị định 259/2026/NĐ-CP, khi kế hoạch tuyển dụng chọn phương thức thi tuyển thì phải xác định cụ thể nội dung nào?',
     'Hình thức tổ chức thi môn nghiệp vụ chuyên ngành',
     ['Số câu hỏi trắc nghiệm của Vòng 1', 'Danh sách thành viên dự kiến của Hội đồng tuyển dụng', 'Địa điểm và lịch thi của từng vòng thi'],
     'Khoản 1 Điều 5: kế hoạch nêu phương thức (xét tuyển hoặc thi tuyển), trình tự thực hiện; trường hợp thi tuyển thì xác định cụ thể hình thức tổ chức thi môn nghiệp vụ chuyên ngành (Vòng 2). Số câu Vòng 1 đã do Nghị định quy định (60 câu).'),
    ('hieu', 'Điều 5', 'Điều 5 khoản 4',
     'Trường hợp có tuyển dụng riêng đối với người dân tộc thiểu số, kế hoạch tuyển dụng phải xác định cụ thể nội dung nào?',
     'Chỉ tiêu và cơ cấu dân tộc cần tuyển',
     ['Mức điểm ưu tiên được cộng ở Vòng 2', 'Số câu hỏi Vòng 1 được giảm bớt', 'Thời gian thi được kéo dài thêm'],
     'Khoản 4 Điều 5: kế hoạch nêu số lượng người cần tuyển, vị trí việc làm tuyển riêng đối với người dân tộc thiểu số (nếu có), trong đó xác định cụ thể chỉ tiêu, cơ cấu dân tộc cần tuyển. Mức điểm ưu tiên đã được quy định sẵn tại Điều 8.'),
    ('hieu', 'Điều 5', 'Điều 5 khoản 6',
     'Trường hợp vị trí việc làm có yêu cầu trình độ ngoại ngữ, kế hoạch tuyển dụng phải thông tin rõ nội dung nào?',
     'Loại văn bằng, chứng chỉ được xác định đáp ứng',
     ['Danh sách cơ sở được phép cấp chứng chỉ ngoại ngữ', 'Mức điểm cộng thêm cho người có chứng chỉ', 'Số lượng thí sinh được miễn thi ngoại ngữ'],
     'Khoản 6 Điều 5: phải thông tin rõ các loại văn bằng, chứng chỉ được xác định đáp ứng yêu cầu trình độ ngoại ngữ, và thông tin chi tiết về việc thi ngoại ngữ cho người không có văn bằng, chứng chỉ đó. Không có cơ chế cộng điểm cho chứng chỉ ngoại ngữ.'),
    ('van-dung', 'Điều 5', 'Điều 5 khoản 3',
     'Sở GD&ĐT dự kiến tuyển vị trí Quản trị công sở dùng chung cho Trường THPT Võ Văn Kiệt và một trường THPT khác. Theo Điều 5 Nghị định 259/2026/NĐ-CP, kế hoạch tuyển dụng phải thể hiện nội dung này thế nào?',
     'Xác định rõ vị trí tuyển dụng chung cho nhiều đơn vị',
     ['Lập hai kế hoạch tuyển dụng riêng cho từng trường', 'Chỉ ghi tên trường có nhu cầu tuyển nhiều hơn', 'Ghi vào Thông báo tuyển dụng, không cần kế hoạch'],
     'Khoản 3 Điều 5: kế hoạch nêu số lượng vị trí việc làm, số người cần tuyển ở từng vị trí, trong đó xác định vị trí việc làm được tuyển dụng chung cho nhiều đơn vị sử dụng viên chức khác nhau (nếu có). Khi đó người dự tuyển ghi thứ tự ưu tiên đơn vị trong Phiếu đăng ký.'),

    # ── Điều 6 (4)
    ('nho', 'Điều 6', 'Điều 6 khoản 1',
     'Theo Nghị định 259/2026/NĐ-CP, điều kiện đăng ký dự tuyển viên chức thực hiện theo quy định tại điều nào của Luật Viên chức số 129/2025/QH15?',
     'Điều 19 Luật Viên chức số 129/2025/QH15',
     ['Điều 1 Luật Viên chức số 129/2025/QH15', 'Điều 16 Luật Viên chức số 129/2025/QH15', 'Điều 40 Luật Viên chức số 129/2025/QH15'],
     'Khoản 1 Điều 6: điều kiện đăng ký dự tuyển thực hiện theo Điều 19 Luật Viên chức số 129/2025/QH15. Điều 16 của Luật là nguyên tắc tuyển dụng — điều kiện cụ thể không được trái với các nguyên tắc này.'),
    ('hieu', 'Điều 6', 'Điều 6 khoản 1',
     'Khi xác định cụ thể các điều kiện đăng ký dự tuyển theo điểm g và điểm h khoản 1 Điều 19 Luật Viên chức, cơ quan có thẩm quyền tuyển dụng phải bảo đảm yêu cầu nào?',
     'Không thấp hơn tiêu chuẩn chung, không trái nguyên tắc',
     ['Được Bộ Nội vụ phê duyệt trước khi thông báo', 'Không cao hơn tiêu chuẩn chung của chức danh nghề nghiệp', 'Được Hội đồng tuyển dụng biểu quyết thông qua'],
     'Khoản 1 Điều 6: cơ quan, đơn vị có thẩm quyền tuyển dụng xác định cụ thể điều kiện theo điểm g, h khoản 1 Điều 19 Luật Viên chức, nhưng không thấp hơn các tiêu chuẩn chung và không được trái nguyên tắc tuyển dụng tại Điều 16 Luật Viên chức. Nghị định không yêu cầu Bộ Nội vụ hay Hội đồng tuyển dụng phê duyệt.'),
    ('nho', 'Điều 6', 'Điều 6 khoản 2',
     'Người đăng ký dự tuyển vào đơn vị sự nghiệp công lập thuộc lĩnh vực văn hóa, nghệ thuật, thể dục, thể thao có thể thấp hơn 18 tuổi nhưng phải từ đủ bao nhiêu tuổi trở lên?',
     'Từ đủ 15 tuổi',
     ['Từ đủ 16 tuổi', 'Từ đủ 14 tuổi', 'Từ đủ 17 tuổi'],
     'Khoản 2 Điều 6: với lĩnh vực văn hóa, nghệ thuật, thể dục, thể thao, người dự tuyển có thể dưới 18 tuổi nhưng phải từ đủ 15 tuổi trở lên và có sự đồng ý bằng văn bản của người đại diện theo pháp luật.'),
    ('van-dung', 'Điều 6', 'Điều 6 khoản 2',
     'Một học sinh lớp 11 Trường THPT Võ Văn Kiệt, 16 tuổi, đạt giải thể thao cấp tỉnh, muốn dự tuyển viên chức vào một trung tâm huấn luyện thể thao công lập. Theo Điều 6 Nghị định 259/2026/NĐ-CP, em cần thêm điều kiện nào?',
     'Có văn bản đồng ý của người đại diện theo pháp luật',
     ['Có xác nhận của Ủy ban nhân dân cấp xã nơi cư trú', 'Có văn bản đồng ý của Hiệu trưởng nhà trường', 'Có cam kết làm việc từ đủ 03 năm tại đơn vị'],
     'Khoản 2 Điều 6: dự tuyển vào đơn vị lĩnh vực văn hóa, nghệ thuật, thể dục, thể thao có thể dưới 18 tuổi nhưng phải từ đủ 15 tuổi và được người đại diện theo pháp luật (thường là cha mẹ) đồng ý bằng văn bản. Cam kết 03 năm là điều kiện của diện xét tuyển ở vùng khó khăn (Điều 7).'),

    # ── Điều 7 (3)
    ('nho', 'Điều 7', 'Điều 7 khoản 1',
     'Người cam kết tình nguyện làm việc ở vùng có điều kiện kinh tế - xã hội đặc biệt khó khăn thuộc diện được xét tuyển viên chức khi cam kết làm việc từ đủ bao nhiêu năm trở lên?',
     '03 năm',
     ['02 năm', '05 năm', '10 năm'],
     'Khoản 1 Điều 7: xét tuyển áp dụng với người cam kết tình nguyện làm việc từ đủ 03 năm trở lên ở vùng có điều kiện kinh tế - xã hội đặc biệt khó khăn trong lĩnh vực y tế, giáo dục và các lĩnh vực cơ bản, thiết yếu khác.'),
    ('hieu', 'Điều 7', 'Điều 7 (đoạn mở đầu)',
     'Theo Nghị định 259/2026/NĐ-CP, việc tuyển dụng viên chức thông qua hình thức xét tuyển do ai quyết định?',
     'Cơ quan, đơn vị có thẩm quyền tuyển dụng',
     ['Hội đồng tuyển dụng viên chức', 'Bộ Nội vụ theo đề nghị của đơn vị', 'Người dự tuyển lựa chọn khi nộp Phiếu'],
     'Điều 7: việc tuyển dụng qua xét tuyển do cơ quan, đơn vị có thẩm quyền tuyển dụng quyết định và thực hiện riêng đối với từng nhóm đối tượng. Hội đồng tuyển dụng chỉ tổ chức thực hiện (Điều 9).'),
    ('van-dung', 'Điều 7', 'Điều 7 khoản 2',
     'Anh M học đại học theo chế độ cử tuyển, sau khi tốt nghiệp về công tác tại địa phương nơi cử đi học và muốn làm nhân viên tại một trường THPT công lập. Theo Điều 7 Nghị định 259/2026/NĐ-CP, anh M thuộc trường hợp nào?',
     'Có thể được tuyển dụng thông qua xét tuyển',
     ['Được tiếp nhận vào làm viên chức không qua thi', 'Được cộng 5 điểm ưu tiên vào kết quả Vòng 2', 'Được miễn Vòng 1, chỉ thi Vòng 2 bằng phỏng vấn'],
     'Khoản 2 Điều 7: người học theo chế độ cử tuyển theo Luật Giáo dục, sau khi tốt nghiệp về công tác tại địa phương nơi cử đi học thuộc nhóm có thể được tuyển dụng qua xét tuyển. Cử tuyển không phải diện ưu tiên cộng điểm (Điều 8) hay diện tiếp nhận (Điều 15).'),

    # ── Điều 8 (5)
    ('nho', 'Điều 8', 'Điều 8 khoản 1 điểm a',
     'Thương binh loại B dự tuyển viên chức được cộng bao nhiêu điểm ưu tiên vào kết quả Vòng 2?',
     '7,5 điểm',
     ['5,0 điểm', '2,5 điểm', '1,5 điểm'],
     'Điểm a khoản 1 Điều 8: Anh hùng LLVT nhân dân, Anh hùng Lao động, thương binh, người hưởng chính sách như thương binh, thương binh loại B được cộng 7,5 điểm. Con của thương binh loại B chỉ được cộng 5 điểm.'),
    ('nho', 'Điều 8', 'Điều 8 khoản 1 điểm d',
     'Cán bộ công đoàn trưởng thành từ cơ sở, trong phong trào công nhân dự tuyển viên chức được cộng bao nhiêu điểm ưu tiên vào kết quả Vòng 2?',
     '1,5 điểm',
     ['2,5 điểm', '5,0 điểm', '7,5 điểm'],
     'Điểm d khoản 1 Điều 8: cán bộ công đoàn trưởng thành từ cơ sở, trong phong trào công nhân theo quy định của cấp có thẩm quyền được cộng 1,5 điểm — mức thấp nhất trong bốn mức 7,5 / 5 / 2,5 / 1,5.'),
    ('hieu', 'Điều 8', 'Điều 8 khoản 1 điểm b, c',
     'Theo Điều 8 Nghị định 259/2026/NĐ-CP, đối tượng nào sau đây được cộng 5 điểm vào kết quả Vòng 2?',
     'Sĩ quan, hạ sĩ quan Công an nhân dân xuất ngũ',
     ['Người hoàn thành nghĩa vụ tham gia công an nhân dân', 'Người hưởng chính sách như thương binh', 'Cán bộ công đoàn trưởng thành từ cơ sở'],
     'Điểm b khoản 1 Điều 8: sĩ quan, hạ sĩ quan CAND xuất ngũ được cộng 5 điểm. Người hoàn thành nghĩa vụ tham gia CAND chỉ được 2,5 điểm (điểm c); người hưởng chính sách như thương binh được 7,5 điểm; cán bộ công đoàn trưởng thành từ cơ sở được 1,5 điểm.'),
    ('van-dung', 'Điều 8', 'Điều 8 khoản 1, khoản 2',
     'Chị N là người dân tộc thiểu số, là con của thương binh và từng là đội viên thanh niên xung phong. Chị dự tuyển vị trí Quản trị công sở tại một trường THPT. Chị N được cộng bao nhiêu điểm ưu tiên vào kết quả Vòng 2?',
     '5,0 điểm',
     ['12,5 điểm', '7,5 điểm', '10,0 điểm'],
     'Người dân tộc thiểu số và con thương binh đều thuộc mức 5 điểm (điểm b), đội viên thanh niên xung phong thuộc mức 2,5 điểm (điểm c). Khoản 2 Điều 8: thuộc nhiều diện ưu tiên thì chỉ được cộng điểm ưu tiên cao nhất → 5 điểm, không cộng dồn.'),
    ('hieu', 'Điều 8', 'Điều 8 khoản 1',
     'Theo Điều 8 Nghị định 259/2026/NĐ-CP, điểm ưu tiên trong tuyển dụng viên chức được áp dụng như thế nào?',
     'Cho cả thi tuyển và xét tuyển, cộng vào kết quả vòng 2',
     ['Chỉ cho thi tuyển, cộng vào kết quả vòng 2', 'Cho cả thi tuyển và xét tuyển, cộng vào kết quả vòng 1', 'Chỉ cho xét tuyển, cộng vào kết quả vòng 2'],
     'Khoản 1 Điều 8 quy định "đối tượng và điểm ưu tiên trong thi tuyển hoặc xét tuyển"; mọi mức ưu tiên đều được cộng vào kết quả vòng 2. Vòng 1 không cộng điểm ưu tiên.'),

    # ── Điều 9 (6)
    ('nho', 'Điều 9', 'Điều 9 khoản 1 điểm a',
     'Trường hợp đơn vị sự nghiệp công lập tự thực hiện việc tuyển dụng, Chủ tịch Hội đồng tuyển dụng là ai?',
     'Người đứng đầu hoặc cấp phó của người đứng đầu đơn vị',
     ['Người phụ trách công tác tổ chức cán bộ của đơn vị', 'Viên chức giúp việc về công tác tổ chức cán bộ', 'Người do cơ quan quản lý viên chức trực tiếp cử'],
     'Điểm a khoản 1 Điều 9: Chủ tịch là người đứng đầu hoặc cấp phó của người đứng đầu đơn vị. Người phụ trách tổ chức cán bộ là Phó Chủ tịch; viên chức giúp việc tổ chức cán bộ là Ủy viên kiêm Thư ký. Nếu không bố trí được Chủ tịch thì cơ quan quản lý đơn vị xem xét, quyết định.'),
    ('hieu', 'Điều 9', 'Điều 9 khoản 2 điểm b, c',
     'Khi cơ quan quản lý đơn vị sự nghiệp công lập (như Sở GD&ĐT) thực hiện tuyển dụng, Ủy viên kiêm Thư ký Hội đồng tuyển dụng là ai?',
     'Người đại diện bộ phận tham mưu về tổ chức cán bộ',
     ['Lãnh đạo bộ phận tham mưu về tổ chức cán bộ', 'Người đứng đầu cơ quan có thẩm quyền tuyển dụng', 'Viên chức tổ chức cán bộ của trường có chỉ tiêu'],
     'Khoản 2 Điều 9: Chủ tịch là người đứng đầu hoặc cấp phó của cơ quan có thẩm quyền tuyển dụng; Phó Chủ tịch là lãnh đạo bộ phận tham mưu về tổ chức cán bộ; Ủy viên kiêm Thư ký là người đại diện bộ phận tham mưu về tổ chức cán bộ của cơ quan đó.'),
    ('hieu', 'Điều 9', 'Điều 9 khoản 3',
     'Hội đồng tuyển dụng biểu quyết một nội dung và số phiếu ngang nhau. Theo Nghị định 259/2026/NĐ-CP, nội dung đó được quyết định thế nào?',
     'Theo ý kiến Chủ tịch Hội đồng đã biểu quyết',
     ['Thực hiện theo ý kiến của Phó Chủ tịch Hội đồng', 'Tổ chức biểu quyết lại thêm một lần nữa', 'Báo cáo người đứng đầu đơn vị quyết định'],
     'Khoản 3 Điều 9: Hội đồng làm việc theo nguyên tắc tập thể, quyết định theo đa số; trường hợp biểu quyết ngang nhau thì thực hiện theo ý kiến mà Chủ tịch Hội đồng tuyển dụng đã biểu quyết.'),
    ('nho', 'Điều 9', 'Điều 9 khoản 3',
     'Theo Nghị định 259/2026/NĐ-CP, Hội đồng tuyển dụng viên chức kết thúc hoạt động khi nào?',
     'Tự giải thể sau khi hoàn thành nhiệm vụ',
     ['Hoạt động thường xuyên theo nhiệm kỳ 05 năm', 'Giải thể khi có quyết định phê duyệt kế hoạch', 'Giải thể sau 30 ngày kể từ ngày công bố kết quả'],
     'Khoản 3 Điều 9 (đoạn cuối): Hội đồng tuyển dụng tự giải thể sau khi hoàn thành nhiệm vụ. Hội đồng do người đứng đầu cơ quan có thẩm quyền tuyển dụng thành lập cho từng kỳ tuyển dụng, không có nhiệm kỳ.'),
    ('van-dung', 'Điều 9', 'Điều 9 khoản 4',
     'Thầy P, Phó Hiệu trưởng một trường THPT, đang trong thời hạn xử lý kỷ luật. Sở GD&ĐT dự kiến cử thầy P làm thành viên Ban chấm thi của kỳ tuyển dụng viên chức. Theo Nghị định 259/2026/NĐ-CP, việc này thế nào?',
     'Không được bố trí làm thành viên Ban chấm thi',
     ['Được bố trí nếu hình thức kỷ luật là khiển trách', 'Được bố trí nhưng không chấm bài thi viết Vòng 2', 'Được bố trí nếu Chủ tịch Hội đồng tuyển dụng đồng ý'],
     'Khoản 4 Điều 9: không bố trí người đang trong thời hạn xử lý kỷ luật hoặc đang thi hành quyết định kỷ luật (cùng người thân của thí sinh, người từng bị xử lý về tham nhũng, tiêu cực trong công tác cán bộ) làm thành viên Hội đồng hoặc các bộ phận giúp việc như Ban chấm thi. Không có ngoại lệ theo hình thức kỷ luật hay sự đồng ý của Chủ tịch.'),
    ('hieu', 'Điều 9', 'Điều 9 khoản 3 điểm b–đ',
     'Theo Nghị định 259/2026/NĐ-CP, nhiệm vụ nào sau đây thuộc Hội đồng tuyển dụng viên chức?',
     'Giải quyết khiếu nại, tố cáo trong kỳ tuyển dụng',
     ['Quyết định công nhận kết quả thi tuyển, xét tuyển', 'Ký hợp đồng làm việc với người trúng tuyển', 'Phê duyệt kế hoạch tuyển dụng viên chức'],
     'Khoản 3 Điều 9: Hội đồng thu và sử dụng phí dự tuyển, kiểm tra Phiếu, tổ chức thi, chấm thi, phúc khảo, giải quyết khiếu nại, tố cáo trong quá trình thi tuyển, xét tuyển. Hội đồng chỉ báo cáo để người đứng đầu cơ quan có thẩm quyền tuyển dụng quyết định công nhận kết quả.'),

    # ── Điều 10 (3)
    ('nho', 'Điều 10', 'Điều 10 khoản 1',
     'Theo Nghị định 259/2026/NĐ-CP, người được tuyển dụng vào vị trí việc làm ở bậc nghề nghiệp nào thì được xếp lương ra sao?',
     'Mức lương khởi điểm của bậc nghề nghiệp đó',
     ['Mức lương bậc 2 của bậc nghề nghiệp đó', '85% mức lương khởi điểm trong thời gian tập sự', 'Mức lương do Hội đồng tuyển dụng đề xuất'],
     'Khoản 1 Điều 10: người được tuyển dụng, tiếp nhận vào vị trí việc làm ở bậc nghề nghiệp nào thì được xếp hưởng mức lương khởi điểm của bậc nghề nghiệp đó. Nghị định mới không còn chế độ tập sự hưởng 85% lương như quy định cũ.'),
    ('van-dung', 'Điều 10', 'Điều 10 khoản 2',
     'Chị Q có 05 năm làm kỹ thuật viên CNTT theo đúng quy định, có đóng bảo hiểm xã hội bắt buộc, nay trúng tuyển vị trí Quản trị công sở tại một trường THPT và được bố trí đúng chuyên môn trước đây. Theo Điều 10 Nghị định 259/2026/NĐ-CP, việc xếp lương của chị Q thế nào?',
     'Được xem xét xếp bậc lương phù hợp thời gian công tác',
     ['Bắt buộc xếp mức lương khởi điểm như người mới tuyển', 'Được giữ nguyên mức lương đang hưởng ở nơi làm cũ', 'Được xếp lương cao hơn một bậc so với khởi điểm'],
     'Khoản 2 Điều 10: người đã có thời gian công tác phù hợp yêu cầu chuyên môn của vị trí, có đóng BHXH bắt buộc, được bố trí đúng chuyên môn trước đây thì người đứng đầu cơ quan có thẩm quyền tuyển dụng căn cứ thời gian công tác đó để xem xét, quyết định xếp bậc lương phù hợp. Không giữ nguyên lương cũ, cũng không cố định "cao hơn một bậc".'),
    ('nho', 'Điều 10', 'Điều 10 khoản 4',
     'Theo Điều 10 Nghị định 259/2026/NĐ-CP, cơ quan nào hướng dẫn việc xếp lương đối với người được tuyển dụng, tiếp nhận vào làm viên chức?',
     'Bộ Nội vụ',
     ['Bộ Tài chính', 'Chính phủ', 'Bộ Tư pháp'],
     'Khoản 4 Điều 10: Bộ Nội vụ hướng dẫn việc xếp lương đối với các trường hợp quy định tại Điều 10 (khởi điểm, xếp theo thời gian công tác, tiếp nhận).'),
]

LEVEL_ORDER = None  # giữ thứ tự theo điều


def balanced_sequence(n, seed):
    base = (['A', 'B', 'C', 'D'] * ((n + 3) // 4))[:n]
    # n = 34 → A9 B9 C8 D8
    rnd = random.Random(seed)
    while True:
        seq = base[:]
        rnd.shuffle(seq)
        if all(not (seq[i] == seq[i - 1] == seq[i - 2]) for i in range(2, n)):
            return seq


def build(part, prefix, items, seed):
    seq = balanced_sequence(len(items), seed)
    out = []
    for i, ((level, article, src, question, correct, distractors, expl), letter) in enumerate(zip(items, seq), 1):
        texts = list(distractors)
        texts.insert('ABCD'.index(letter), correct)
        out.append({
            'id': f'{prefix}-q{i:03d}',
            'question': question,
            'options': [{'id': k, 'text': t} for k, t in zip('ABCD', texts)],
            'correctAnswer': letter,
            'explanation': expl,
            'source': f'{ND}, {src}',
            'level': level,
            'part': part,
            'article': article,
        })
    return out


PARTS = [
    (1, 'Phần 1 — Điều 1–10: Phạm vi, đối tượng, quy định chung về tuyển dụng'),
    (2, 'Phần 2 — Điều 11–16: Thi tuyển, xét tuyển, tiếp nhận vào làm viên chức'),
    (3, 'Phần 3 — Điều 17–23: Trình tự tuyển dụng, hồ sơ, hợp đồng làm việc'),
    (4, 'Phần 4 — Điều 24–34: Bố trí, thay đổi vị trí, biệt phái, bổ nhiệm'),
    (5, 'Phần 5 — Điều 35–46: Bổ nhiệm lại, thôi giữ chức vụ, miễn nhiệm, tạm đình chỉ'),
    (6, 'Phần 6 — Điều 47–54: Đào tạo, bồi dưỡng, thôi việc, nghỉ hưu'),
    (7, 'Phần 7 — Điều 55–63 và Phụ lục: Quản lý viên chức, hiệu lực, chuyển tiếp, mẫu hợp đồng'),
]

KEYPOINTS_P1 = [
    'P1 · Đơn vị nhóm 1 (tự bảo đảm chi thường xuyên và chi đầu tư), nhóm 2 (tự bảo đảm chi thường xuyên) tự tuyển dụng; nhóm 3, nhóm 4 do cơ quan quản lý đơn vị tuyển dụng theo phân cấp (Điều 3).',
    'P1 · Điều kiện dự tuyển theo Điều 19 Luật Viên chức 129/2025; riêng văn hóa, nghệ thuật, thể dục, thể thao: từ đủ 15 tuổi + văn bản đồng ý của người đại diện theo pháp luật (Điều 6).',
    'P1 · Xét tuyển riêng cho: cam kết làm việc từ đủ 03 năm ở vùng đặc biệt khó khăn; cử tuyển; sinh viên xuất sắc, người có tài năng (Điều 7).',
    'P1 · Ưu tiên cộng vào vòng 2: 7,5 (anh hùng, thương binh) – 5 (dân tộc thiểu số, con thương binh, sĩ quan xuất ngũ…) – 2,5 (nghĩa vụ quân sự, công an, thanh niên xung phong) – 1,5 (cán bộ công đoàn); nhiều diện chỉ lấy mức cao nhất (Điều 8).',
    'P1 · Hội đồng tuyển dụng 05 hoặc 07 người, quyết định theo đa số (ngang phiếu theo ý Chủ tịch), tự giải thể khi xong việc; người tuyển dụng xếp lương khởi điểm của bậc nghề nghiệp (Điều 9, 10).',
]

path = sys.argv[1]
if os.path.exists(path):
    c = json.load(open(path, encoding='utf-8'))
    assert not any(q.get('part') == 1 for q in c['questions']), 'Phần 1 đã có'
else:
    c = {
        'id': 'c01b', 'order': 1.5, 'status': 'dang-soan',
        'round': 'Vòng 1', 'day': 'Ngày 1–2',
        'title': 'Nghị định 259/2026 — đầy đủ theo từng điều',
        'summary': 'Bộ câu hỏi phủ toàn bộ NĐ 259/2026, học lần lượt 7 phần theo thứ tự điều. Mỗi câu có trích ý luật trong phần giải thích, đủ để học mà không cần đọc văn bản gốc.',
        'studyLinks': [{
            'title': 'NĐ 259/2026/NĐ-CP (thuvienphapluat)',
            'url': 'https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Nghi-dinh-259-2026-ND-CP-tuyen-dung-su-dung-va-quan-ly-vien-chuc-713417.aspx',
            'note': 'Chỉ mở khi muốn xem nguyên văn; giải thích trong từng câu đã đủ để học.',
        }],
        'parts': [{'part': p, 'title': t} for p, t in PARTS],
        'keyPoints': [],
        'questions': [],
        'essays': [],
    }

c['questions'].extend(build(1, 'c01b-p1', Q, seed=259))
c['keyPoints'].extend(KEYPOINTS_P1)
open(path, 'w', encoding='utf-8', newline='\n').write(json.dumps(c, ensure_ascii=False, indent=2) + '\n')
print('Phần 1:', len(Q), 'câu; tổng', len(c['questions']))
