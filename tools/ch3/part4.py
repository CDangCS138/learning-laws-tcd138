"""CHƯƠNG 3 — PHẦN 4: Nghị quyết 71-NQ/TW (22/8/2025) của Bộ Chính trị về đột phá phát triển GD&ĐT — kho phương án sai (v2).
Chạy (từ gốc dự án): python3 tools/ch3/part4.py src/data/chapters/chuong-03.md
Nguồn duy nhất: sources/chuong-03/71-NQ-TW_dot-pha-giao-duc.md
Nhãn `article` KHÔNG chứa chữ số (ChapterPage rút số từ nhãn điều): "Mục I – Quan điểm"…
Lưu ý: NQ 71 viết "phổ cập giáo dục mầm non cho trẻ em từ 3 đến 5 tuổi" còn Luật 123 viết "từ 03 tuổi đến 06 tuổi" → không hỏi ý này ở đây.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'nd259'))
from lib import append_items  # noqa: E402

LAW = 'Nghị quyết 71-NQ/TW'
A0 = 'Thông tin chung'
A1 = 'Mục I – Quan điểm'
A2 = 'Mục II – Mục tiêu'
A3 = 'Mục III – Nhiệm vụ'
A4 = 'Mục IV – Tổ chức thực hiện'


def T(s):
    return 'Theo Nghị quyết 71-NQ/TW, ' + s


Q = [
    ('nho', A0, 'phần mở đầu',
     'Nghị quyết 71-NQ/TW về đột phá phát triển giáo dục và đào tạo do cơ quan nào ban hành, vào ngày nào?',
     'Bộ Chính trị, ngày 22/8/2025',
     ['Ban Chấp hành Trung ương, 22/8/2025', 'Quốc hội, ngày 10/12/2025', 'Bộ Chính trị, ngày 16/6/2025',
      'Ban Bí thư, ngày 22/8/2025', 'Chính phủ, ngày 31/3/2026', 'Bộ Chính trị, ngày 20/11/2025'],
     'Nghị quyết 71-NQ/TW được Bộ Chính trị ban hành ngày 22/8/2025. Ngày 10/12/2025 là ngày Quốc hội thông qua NQ 248/2025/QH15 (thể chế hóa NQ 71); 16/6/2025 là ngày thông qua Luật Nhà giáo; 31/3/2026 là ngày ký NĐ 93/2026.'),

    # ── Mục I: quan điểm ──
    ('nho', A1, 'Mục I điểm 1',
     T('giáo dục và đào tạo là quốc sách hàng đầu, quyết định điều gì?'),
     'Tương lai dân tộc',
     ['Vận mệnh quốc gia', 'Vị thế quốc gia', 'Sức mạnh dân tộc', 'Nguồn lực con người', 'Năng lực cạnh tranh',
      'Thịnh vượng đất nước'],
     'Mục I điểm 1: "Nhận thức sâu sắc, đầy đủ và thực hiện nhất quán quan điểm giáo dục và đào tạo là quốc sách hàng đầu, quyết định tương lai dân tộc." Phát triển giáo dục là sự nghiệp của Đảng, Nhà nước và của toàn dân.'),
    ('hieu', A1, 'Mục I điểm 3',
     T('người học là trung tâm, là chủ thể của quá trình giáo dục; nhà trường là nền tảng; còn nhà giáo được xác định là gì?'),
     'Động lực, quyết định chất lượng',
     ['Trung tâm, quyết định chất lượng', 'Nền tảng, quyết định chất lượng', 'Chủ thể của quá trình giáo dục',
      'Hạt nhân của hệ thống giáo dục', 'Người dẫn dắt mọi hoạt động', 'Trụ cột của nền giáo dục'],
     'Mục I điểm 3: "Người học là trung tâm, là chủ thể của quá trình giáo dục và đào tạo; nhà trường là nền tảng, nhà giáo là động lực, quyết định chất lượng giáo dục, đào tạo." "Trụ cột" là vai trò của giáo dục công lập (điểm 6).'),
    ('nho', A1, 'Mục I điểm 3',
     T('phương châm nào được yêu cầu thực hiện trên các mặt đạo đức, nhân cách, tri thức?'),
     '"Thầy ra thầy, trò ra trò"',
     ['"Tiên học lễ, hậu học văn"', '"Dạy chữ, dạy người, dạy nghề"', '"Thầy giỏi, trò chăm ngoan"', '"Dạy thật, học thật, thi thật"',
      '"Kỷ cương, tình thương"', '"Lấy học sinh làm gốc"'],
     'Mục I điểm 3: "Thực hiện phương châm \'thầy ra thầy, trò ra trò\' trên các mặt đạo đức, nhân cách, tri thức; kiên quyết chấn chỉnh tiêu cực trong giáo dục, coi trọng danh dự người thầy, tôn vinh người thầy trong xã hội."'),
    ('hieu', A1, 'Mục I điểm 6',
     T('giáo dục công lập giữ vai trò gì trong hệ thống giáo dục quốc dân?'),
     'Trụ cột',
     ['Nền tảng', 'Động lực', 'Nòng cốt', 'Then chốt', 'Trung tâm', 'Chủ thể'],
     'Mục I điểm 6: "Giáo dục công lập là trụ cột, giáo dục ngoài công lập là thành phần quan trọng cấu thành hệ thống giáo dục quốc dân". Nhà trường là nền tảng, nhà giáo là động lực (điểm 3); giáo dục nghề nghiệp giữ vai trò then chốt, giáo dục đại học là nòng cốt (điểm 4).'),
    ('hieu', A1, 'Mục I điểm 5',
     T('đột phá phát triển giáo dục và đào tạo phải bắt đầu từ đâu?'),
     'Đổi mới tư duy, nhận thức và thể chế',
     ['Tăng ngân sách đầu tư cho giáo dục', 'Đổi mới chương trình, sách giáo khoa', 'Nâng lương cho toàn bộ đội ngũ nhà giáo',
      'Xây dựng cơ sở vật chất hiện đại', 'Đổi mới thi cử và tuyển sinh', 'Mở rộng hợp tác quốc tế về giáo dục'],
     'Mục I điểm 5: "Đột phá phát triển giáo dục và đào tạo phải bắt đầu từ đổi mới tư duy, nhận thức và thể chế." Từ đó tạo đột phá về nguồn lực, động lực và không gian mới; Nhà nước giữ vai trò chủ đạo, lấy đầu tư công dẫn dắt.'),

    # ── Mục II: mục tiêu ──
    ('nho', A2, 'Mục II điểm 1',
     T('đến năm 2030, tỷ lệ trường phổ thông đạt chuẩn quốc gia phải đạt mức nào?'),
     'Ít nhất 80%',
     ['Ít nhất 70%', 'Ít nhất 90%', 'Ít nhất 85%', 'Ít nhất 75%', 'Ít nhất 60%', 'Ít nhất 95%'],
     'Mục II điểm 1 (mục tiêu 2030): "có ít nhất 80% trường phổ thông đạt chuẩn quốc gia"; ít nhất 85% người trong độ tuổi hoàn thành cấp THPT và tương đương, không có tỉnh, thành phố đạt dưới 60%.'),
    ('van-dung', A2, 'Mục II điểm 1',
     T('năm 2030, tỷ lệ người trong độ tuổi hoàn thành cấp THPT và tương đương của cả nước đạt 88%, riêng tỉnh X chỉ đạt 58%. Đối chiếu mục tiêu đến năm 2030, kết quả của tỉnh X được đánh giá thế nào?'),
     'Chưa đạt, vì không tỉnh nào được dưới 60%',
     ['Đạt, vì tỷ lệ cả nước đã vượt mức 85%', 'Đạt, vì mục tiêu tối thiểu của từng tỉnh là 50%', 'Đạt, vì mốc 60% chỉ áp dụng từ năm 2035 trở đi',
      'Chưa đạt, vì mỗi tỉnh phải đạt 85%', 'Chưa đạt, vì mỗi tỉnh phải đạt 70%', 'Đạt, vì mỗi tỉnh chỉ cần đạt trên 55%'],
     'Mục II điểm 1: "ít nhất 85% người trong độ tuổi hoàn thành cấp trung học phổ thông và tương đương, không có tỉnh, thành phố đạt dưới 60%". Mức 85% là mục tiêu chung; mỗi tỉnh không được dưới 60%. Tỉnh X đạt 58% nên chưa đạt dù cả nước vượt 85%.'),
    ('nho', A2, 'Mục II điểm 2',
     T('mục tiêu hoàn thành phổ cập trung học phổ thông và tương đương được đặt vào năm nào?'),
     'Năm 2035',
     ['Năm 2030', 'Năm 2045', 'Năm 2040', 'Năm 2028', 'Năm 2050'],
     'Mục II điểm 2 (mục tiêu đến năm 2035): "Hoàn thành phổ cập trung học phổ thông và tương đương; chỉ số giáo dục đóng góp vào chỉ số HDI đạt trên 0,85". Đến 2030 mới là hoàn thành giáo dục bắt buộc hết THCS.'),
    ('nho', A2, 'Mục II điểm 3',
     T('tầm nhìn đến năm 2045, hệ thống giáo dục quốc dân Việt Nam đứng vào nhóm nào?'),
     'Nhóm 20 quốc gia hàng đầu thế giới',
     ['Nhóm 10 quốc gia hàng đầu thế giới', 'Nhóm 30 quốc gia hàng đầu thế giới', 'Nhóm 50 quốc gia hàng đầu thế giới',
      'Nhóm 20 quốc gia hàng đầu châu Á', 'Nhóm 10 quốc gia hàng đầu châu Á', 'Nhóm 40 quốc gia hàng đầu thế giới'],
     'Mục II điểm 3: "Việt Nam có hệ thống giáo dục quốc dân hiện đại, công bằng và chất lượng, đứng vào nhóm 20 quốc gia hàng đầu thế giới." Đến 2030, giáo dục mầm non, phổ thông đạt trình độ tiên tiến trong khu vực châu Á.'),

    # ── Mục III: nhiệm vụ, giải pháp ──
    ('van-dung', A3, 'Mục III điểm 1',
     T('một trường THPT công lập (không có thỏa thuận quốc tế) đang có hội đồng trường. Theo chủ trương của Nghị quyết, hội đồng trường này được xử lý thế nào?'),
     'Không tổ chức hội đồng trường nữa',
     ['Duy trì, hiệu trưởng làm chủ tịch', 'Duy trì, bí thư làm chủ tịch', 'Chỉ duy trì nếu trường tự chủ tài chính',
      'Chuyển thành hội đồng tư vấn', 'Duy trì đến hết nhiệm kỳ 05 năm', 'Do Sở GD&ĐT quyết định có duy trì'],
     'Mục III điểm 1: "Không tổ chức hội đồng trường trong các cơ sở giáo dục công lập (trừ các trường công lập có thoả thuận quốc tế). Thực hiện bí thư cấp ủy kiêm người đứng đầu cơ sở giáo dục." Luật 123/2025 thể chế hóa: hội đồng trường của cơ sở giáo dục phổ thông công lập kết thúc hoạt động từ 01/01/2026.'),
    ('hieu', A3, 'Mục III điểm 1',
     T('nhằm tăng cường vai trò lãnh đạo của tổ chức đảng trong cơ sở giáo dục, Nghị quyết chủ trương bí thư cấp ủy được bố trí thế nào?'),
     'Kiêm người đứng đầu cơ sở giáo dục',
     ['Kiêm chủ tịch hội đồng trường', 'Kiêm chủ tịch công đoàn cơ sở trường', 'Kiêm phó hiệu trưởng thường trực',
      'Kiêm trưởng ban thanh tra nhân dân', 'Kiêm tổ trưởng tổ văn phòng', 'Kiêm trưởng Ban đại diện cha mẹ'],
     'Mục III điểm 1: tăng cường vai trò lãnh đạo toàn diện, trực tiếp của tổ chức đảng, nhất là người đứng đầu cấp ủy; "Thực hiện bí thư cấp ủy kiêm người đứng đầu cơ sở giáo dục." Hội đồng trường không còn tổ chức ở cơ sở công lập nên không có chức chủ tịch hội đồng trường.'),
    ('nho', A3, 'Mục III điểm 2',
     T('phụ cấp ưu đãi nghề đối với giáo viên trong cơ sở giáo dục mầm non và phổ thông (ngoài khu vực đặc biệt khó khăn) được nâng lên tối thiểu bao nhiêu?'),
     'Tối thiểu 70%',
     ['Tối thiểu 30%', 'Tối thiểu 50%', 'Tối thiểu 100%', 'Tối thiểu 60%', 'Tối thiểu 80%', 'Tối thiểu 45%'],
     'Mục III điểm 2: "nâng phụ cấp ưu đãi nghề đối với cơ sở giáo dục mầm non và phổ thông lên tối thiểu 70% cho giáo viên, tối thiểu 30% cho nhân viên, 100% cho giáo viên ở khu vực đặc biệt khó khăn, biên giới, hải đảo, vùng đồng bào dân tộc thiểu số". NQ 248 (Điều 2) thể chế hóa đúng các mức này.'),
    ('hieu', A3, 'Mục III điểm 2',
     T('chi ngân sách nhà nước cho giáo dục và đào tạo đạt tối thiểu 20% tổng chi ngân sách nhà nước; trong đó chi đầu tư và chi cho giáo dục đại học lần lượt đạt ít nhất bao nhiêu % tổng chi ngân sách nhà nước?'),
     '5% và 3%',
     ['3% và 5%', '5% và 2%', '10% và 3%', '4% và 3%', '5% và 4%', '6% và 3%'],
     'Mục III điểm 2: "Chi ngân sách nhà nước cho giáo dục và đào tạo đạt tối thiểu 20% tổng chi ngân sách nhà nước, trong đó phân bổ chi đầu tư đạt ít nhất 5% tổng chi ngân sách nhà nước và chi cho giáo dục đại học đạt ít nhất 3% tổng chi ngân sách nhà nước." Luật 123/2025 bổ sung đúng cụm này vào Điều 96 Luật Giáo dục.'),
    ('nho', A3, 'Mục III điểm 2',
     T('Chương trình mục tiêu quốc gia mới về hiện đại hóa, nâng cao chất lượng giáo dục và đào tạo được xây dựng cho giai đoạn nào?'),
     'Giai đoạn 2026 – 2035',
     ['Giai đoạn 2025 – 2030', 'Giai đoạn 2026 – 2030', 'Giai đoạn 2026 – 2045', 'Giai đoạn 2025 – 2035',
      'Giai đoạn 2030 – 2045', 'Giai đoạn 2021 – 2030'],
     'Mục III điểm 2: "Thống nhất chủ trương xây dựng và triển khai Chương trình mục tiêu quốc gia mới về hiện đại hóa, nâng cao chất lượng giáo dục và đào tạo giai đoạn 2026-2035; ưu tiên đầu tư cho giáo dục đại học." Mục IV: đưa vào triển khai ngay từ năm 2026.'),
    ('nho', A3, 'Mục III điểm 4',
     T('nhiệm vụ thứ tư là "Chuyển đổi số toàn diện, phổ cập và ứng dụng mạnh mẽ công nghệ số, …(?)… trong giáo dục và đào tạo". Chỗ trống là gì?'),
     'Trí tuệ nhân tạo',
     ['Điện toán đám mây', 'Internet vạn vật', 'Công nghệ chuỗi khối', 'Công nghệ thực tế ảo', 'Công nghệ sinh học',
      'Tự động hóa robot'],
     'Mục III điểm 4: "Chuyển đổi số toàn diện, phổ cập và ứng dụng mạnh mẽ công nghệ số, trí tuệ nhân tạo trong giáo dục và đào tạo" — xây dựng nền tảng giáo dục quốc gia ứng dụng trí tuệ nhân tạo có kiểm soát, nâng chuẩn năng lực số và AI cho người học, nhà giáo.'),
    ('nho', A3, 'Mục III điểm 5',
     T('mạng lưới trường phổ thông nội trú tại vùng đồng bào dân tộc thiểu số, vùng khó khăn và biên giới phải hoàn thành xây dựng trước năm nào?'),
     'Trước năm 2030',
     ['Trước năm 2035', 'Trước năm 2028', 'Trước năm 2045', 'Trước năm 2027', 'Trước năm 2040'],
     'Mục III điểm 5: "Hoàn thành xây dựng mạng lưới trường phổ thông nội trú tại vùng đồng bào dân tộc thiểu số, vùng khó khăn và biên giới trước năm 2030"; bảo đảm mỗi tỉnh, thành phố có ít nhất một cơ sở giáo dục chuyên biệt tới cấp THPT.'),
    ('nho', A3, 'Mục III điểm 6',
     T('Nghị quyết chủ trương bổ sung cấp học nào trong giáo dục nghề nghiệp, tương đương cấp trung học phổ thông?'),
     'Trung học nghề',
     ['Trung cấp nghề', 'Sơ cấp nghề', 'Cao đẳng nghề', 'Phổ thông nghề', 'Kỹ thuật viên', 'Nghề phổ thông'],
     'Mục III điểm 6: "Cải cách mô hình giáo dục nghề nghiệp, bổ sung cấp trung học nghề tương đương cấp trung học phổ thông". Luật 123/2025 đã bổ sung: giáo dục trung học nghề cùng cấp học với giáo dục THPT, dành cho người đã hoàn thành THCS.'),
]

KEYPOINTS = [
    'P4 · NQ 71-NQ/TW (Bộ Chính trị, 22/8/2025) — Quan điểm: GD&ĐT là quốc sách hàng đầu, quyết định tương lai dân tộc; người học là trung tâm, nhà trường là nền tảng, nhà giáo là động lực; phương châm "thầy ra thầy, trò ra trò"; giáo dục công lập là trụ cột; đột phá bắt đầu từ đổi mới tư duy, nhận thức và thể chế.',
    'P4 · Mục tiêu: 2030 — ≥ 80% trường phổ thông đạt chuẩn quốc gia; ≥ 85% người trong độ tuổi hoàn thành THPT và tương đương, không tỉnh nào dưới 60%; hoàn thành giáo dục bắt buộc hết THCS. 2035 — hoàn thành phổ cập THPT. 2045 — nhóm 20 quốc gia hàng đầu thế giới.',
    'P4 · Nhiệm vụ: không tổ chức hội đồng trường ở cơ sở công lập (trừ có thỏa thuận quốc tế), bí thư cấp ủy kiêm người đứng đầu; phụ cấp ưu đãi nghề mầm non, phổ thông ≥ 70% giáo viên, ≥ 30% nhân viên, 100% giáo viên vùng đặc biệt khó khăn; ngân sách ≥ 20% (đầu tư ≥ 5%, đại học ≥ 3%); Chương trình MTQG 2026–2035; chuyển đổi số + trí tuệ nhân tạo; trường nội trú vùng khó khăn xong trước 2030; bổ sung cấp trung học nghề tương đương THPT.',
]

if __name__ == '__main__':
    append_items(sys.argv[1], 4, 'c03-p4', Q, seed=3404, keypoints=KEYPOINTS, law=LAW)
