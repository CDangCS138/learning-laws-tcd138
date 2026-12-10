"""CHƯƠNG 3 — PHẦN 5: Nghị quyết 248/2025/QH15 về cơ chế, chính sách đặc thù, vượt trội để đột phá phát triển GD&ĐT — kho phương án sai (v2).
Chạy (từ gốc dự án): python3 tools/ch3/part5.py src/data/chapters/chuong-03.md
Nguồn duy nhất: sources/chuong-03/248_2025_QH15_NQ-dot-pha-giao-duc.md
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'nd259'))
from lib import append_items  # noqa: E402

LAW = 'NQ 248/2025/QH15'


def T(s):
    return 'Theo Nghị quyết 248/2025/QH15, ' + s


Q = [
    ('nho', 'Điều 9', 'Điều 9 khoản 1; phần cuối',
     'Nghị quyết 248/2025/QH15 về một số cơ chế, chính sách đặc thù, vượt trội để đột phá phát triển giáo dục và đào tạo có hiệu lực thi hành từ ngày nào?',
     '01/01/2026',
     ['10/12/2025', '01/7/2026', '01/3/2026', '15/02/2026', '01/9/2026', '22/8/2025'],
     'Điều 9 khoản 1: "Nghị quyết này có hiệu lực thi hành từ ngày 01 tháng 01 năm 2026." Nghị quyết được Quốc hội khóa XV, kỳ họp thứ 10 thông qua ngày 10/12/2025 (cùng ngày với Luật 123/2025 sửa đổi Luật Giáo dục).'),
    ('hieu', 'Điều 9', 'Điều 9 khoản 2, 3',
     T('trường hợp có quy định khác nhau về cùng một vấn đề giữa Nghị quyết này với một luật đã ban hành trước đó của Quốc hội (không phải văn bản sau có chính sách thuận lợi hơn) thì áp dụng thế nào?'),
     'Áp dụng quy định của Nghị quyết 248',
     ['Áp dụng quy định của luật chuyên ngành', 'Áp dụng quy định của Luật Giáo dục', 'Áp dụng văn bản được ban hành trước',
      'Do Chính phủ quyết định áp dụng', 'Do Ủy ban Thường vụ Quốc hội giải thích', 'Áp dụng đồng thời cả hai văn bản'],
     'Điều 9 khoản 2: "Trường hợp có quy định khác nhau về cùng một vấn đề giữa Nghị quyết này với luật, nghị quyết khác của Quốc hội thì áp dụng quy định của Nghị quyết này", trừ khoản 3: văn bản của Quốc hội ban hành sau có chính sách ưu đãi, thuận lợi hơn thì áp dụng văn bản đó.'),

    # ── Điều 2: nhân lực ngành giáo dục ──
    ('van-dung', 'Điều 2', 'Điều 2 khoản 1 điểm a',
     T('trường THPT Võ Văn Kiệt (công lập, tỉnh Cà Mau) cần tuyển 01 viên chức Quản trị công sở. Ai có thẩm quyền tuyển dụng?'),
     'Giám đốc Sở Giáo dục và Đào tạo',
     ['Hiệu trưởng trường THPT Võ Văn Kiệt', 'Chủ tịch Ủy ban nhân dân tỉnh', 'Giám đốc Sở Nội vụ tỉnh Cà Mau',
      'Chủ tịch UBND cấp xã nơi có trường', 'Bộ trưởng Bộ Giáo dục và Đào tạo', 'Hội đồng tuyển dụng của nhà trường'],
     'Điều 2 khoản 1 điểm a: "Giám đốc Sở Giáo dục và Đào tạo có thẩm quyền tuyển dụng, tiếp nhận đối với nhà giáo, cán bộ quản lý cơ sở giáo dục và nhân viên trong cơ sở giáo dục mầm non, giáo dục phổ thông, giáo dục thường xuyên, trường chuyên biệt và trường trung học nghề công lập… trên địa bàn tỉnh".'),
    ('van-dung', 'Điều 2', 'Điều 2 khoản 1 điểm b',
     T('trường THCS A và trường THCS B đều do Ủy ban nhân dân xã X quản lý. Việc điều động một giáo viên từ trường A sang trường B thuộc thẩm quyền của ai?'),
     'Chủ tịch Ủy ban nhân dân xã X',
     ['Giám đốc Sở Giáo dục và Đào tạo', 'Hiệu trưởng trường THCS A', 'Hiệu trưởng trường THCS B',
      'Chủ tịch Ủy ban nhân dân tỉnh', 'Trưởng phòng Văn hóa - Xã hội', 'Giám đốc Sở Nội vụ của tỉnh'],
     'Điều 2 khoản 1 điểm b: "Chủ tịch Ủy ban nhân dân cấp xã có thẩm quyền điều động, thuyên chuyển, biệt phái, bổ nhiệm, miễn nhiệm, thay đổi vị trí việc làm đối với nhà giáo… trong cơ sở giáo dục công lập thuộc thẩm quyền quản lý". Giám đốc Sở chỉ thực hiện khi liên quan từ 02 đơn vị hành chính cấp xã trở lên (điểm a).'),
    ('hieu', 'Điều 2', 'Điều 2 khoản 1 điểm a',
     T('điều động một giáo viên giữa hai trường THCS công lập thuộc hai xã khác nhau trong tỉnh do ai thực hiện?'),
     'Giám đốc Sở Giáo dục và Đào tạo',
     ['Chủ tịch UBND xã nơi giáo viên đi', 'Chủ tịch UBND xã nơi giáo viên đến', 'Chủ tịch Ủy ban nhân dân tỉnh',
      'Hai Chủ tịch UBND xã cùng quyết định', 'Hiệu trưởng trường nơi giáo viên đi', 'Giám đốc Sở Nội vụ của tỉnh'],
     'Điều 2 khoản 1 điểm a: Giám đốc Sở GD&ĐT thực hiện thẩm quyền điều động, thuyên chuyển, biệt phái… "đối với cơ sở giáo dục công lập liên quan đến phạm vi từ 02 đơn vị hành chính cấp xã trở lên trên địa bàn tỉnh". Trong phạm vi một xã thì Chủ tịch UBND cấp xã quyết định (điểm b).'),
    ('van-dung', 'Điều 2', 'Điều 2 khoản 2 điểm a',
     T('chị Lan là viên chức Quản trị công sở (nhân viên) của một trường THPT công lập ở vùng thuận lợi. Phụ cấp ưu đãi nghề của chị được thực hiện theo lộ trình với mức tối thiểu bao nhiêu?'),
     'Tối thiểu 30%',
     ['Tối thiểu 70%', 'Tối thiểu 50%', 'Tối thiểu 25%', 'Tối thiểu 20%', 'Tối thiểu 100%', 'Tối thiểu 40%'],
     'Điều 2 khoản 2 điểm a: phụ cấp ưu đãi nghề ở cơ sở giáo dục mầm non, phổ thông công lập theo lộ trình của Chính phủ "với mức tối thiểu 70% đối với giáo viên, tối thiểu 30% đối với nhân viên và 100% đối với giáo viên công tác tại khu vực biên giới, hải đảo, vùng đồng bào dân tộc thiểu số và miền núi, vùng có điều kiện kinh tế - xã hội đặc biệt khó khăn".'),

    # ── Điều 3, 5, 6: chương trình, người học, đầu tư ──
    ('nho', 'Điều 3', 'Điều 3 khoản 1',
     T('một bộ sách giáo khoa giáo dục phổ thông sử dụng thống nhất toàn quốc được thực hiện từ năm học nào?'),
     'Năm học 2026 – 2027',
     ['Năm học 2025 – 2026', 'Năm học 2027 – 2028', 'Năm học 2028 – 2029', 'Năm học 2029 – 2030', 'Năm học 2030 – 2031'],
     'Điều 3 khoản 1: "Bộ trưởng Bộ Giáo dục và Đào tạo quyết định một bộ sách giáo khoa giáo dục phổ thông sử dụng thống nhất toàn quốc, thực hiện từ năm học 2026 - 2027; đến năm 2030 hoàn thành việc cung cấp miễn phí sách giáo khoa cho học sinh".'),
    ('nho', 'Điều 3', 'Điều 3 khoản 1',
     T('đến năm nào phải hoàn thành việc cung cấp miễn phí sách giáo khoa cho học sinh?'),
     'Năm 2030',
     ['Năm 2027', 'Năm 2028', 'Năm 2035', 'Năm 2026', 'Năm 2045'],
     'Điều 3 khoản 1: "đến năm 2030 hoàn thành việc cung cấp miễn phí sách giáo khoa cho học sinh; ưu tiên khu vực biên giới, hải đảo, vùng đồng bào dân tộc thiểu số và miền núi và vùng có điều kiện kinh tế - xã hội đặc biệt khó khăn". Bộ sách thống nhất thực hiện từ năm học 2026 – 2027.'),
    ('nho', 'Điều 5', 'Điều 5 khoản 1',
     T('người học được tiếp cận nguồn tín dụng ưu đãi để trang trải chi phí học tập, sinh hoạt từ đâu?'),
     'Ngân hàng Chính sách xã hội',
     ['Ngân hàng Nhà nước Việt Nam', 'Ngân hàng Phát triển Việt Nam', 'Ngân hàng Nông nghiệp và PTNT',
      'Quỹ học bổng quốc gia', 'Quỹ khuyến học Việt Nam', 'Kho bạc Nhà nước cấp tỉnh'],
     'Điều 5 khoản 1: "Người học được tiếp cận nguồn tín dụng ưu đãi từ Ngân hàng chính sách xã hội để trang trải chi phí học tập, sinh hoạt"; Chính phủ ưu tiên cơ chế bổ sung nguồn vốn cho Ngân hàng chính sách xã hội. Quỹ học bổng quốc gia (Luật 123/2025) cấp học bổng, không phải tín dụng.'),
    ('nho', 'Điều 6', 'Điều 6 khoản 4',
     T('Nhà nước bảo đảm chi cho giáo dục và đào tạo tối thiểu bao nhiêu phần trăm tổng chi ngân sách nhà nước?'),
     'Tối thiểu 20%',
     ['Tối thiểu 15%', 'Tối thiểu 25%', 'Tối thiểu 18%', 'Tối thiểu 30%', 'Tối thiểu 10%', 'Tối thiểu 22%'],
     'Điều 6 khoản 4: "Nhà nước bảo đảm chi đủ tối thiểu 20% tổng chi ngân sách nhà nước cho giáo dục và đào tạo; bố trí ngân sách từ nguồn tăng thu cho phát triển giáo dục và đào tạo", ưu tiên vùng biên giới, hải đảo, đồng bào dân tộc thiểu số, đặc biệt khó khăn.'),
    ('hieu', 'Điều 6', 'Điều 6 khoản 1',
     T('cơ quan nào quyết định bổ sung các dự án đầu tư trung hạn trong lĩnh vực giáo dục và đào tạo mà không phải chờ đến kỳ điều chỉnh tiếp theo?'),
     'Hội đồng nhân dân cấp tỉnh',
     ['Ủy ban nhân dân cấp tỉnh', 'Chủ tịch Ủy ban nhân dân tỉnh', 'Giám đốc Sở Tài chính của tỉnh',
      'Sở Giáo dục và Đào tạo', 'Hội đồng nhân dân cấp xã', 'Ủy ban Thường vụ Quốc hội'],
     'Điều 6 khoản 1: "Hội đồng nhân dân cấp tỉnh quyết định bổ sung các dự án đầu tư trung hạn trong lĩnh vực giáo dục và đào tạo và bổ sung kế hoạch sử dụng đất đã được phê duyệt mà không phải chờ đến kỳ điều chỉnh tiếp theo." UBND cấp tỉnh có trách nhiệm ưu tiên bố trí quỹ đất (khoản 2).'),

    # ── Điều 7: chuyển tiếp khi kết thúc hội đồng trường ──
    ('nho', 'Điều 7', 'Điều 7 khoản 1',
     T('kể từ khi hội đồng trường của cơ sở giáo dục công lập kết thúc hoạt động, cơ quan quản lý trực tiếp quyết định nhiệm vụ quản lý điều hành do hội đồng trường đảm nhiệm (về tổ chức, nhân sự) trong thời hạn bao lâu?'),
     'Không quá 06 tháng',
     ['Không quá 03 tháng', 'Không quá 12 tháng', 'Không quá 05 năm', 'Không quá 30 ngày', 'Không quá 09 tháng',
      'Không quá 24 tháng'],
     'Điều 7 khoản 1: "Trong thời hạn không quá 06 tháng kể từ khi hội đồng trường kết thúc hoạt động, cơ quan quản lý trực tiếp… quyết định nhiệm vụ quản lý điều hành do hội đồng trường đảm nhiệm liên quan đến công tác tổ chức, nhân sự" và quyết định nhân sự người đứng đầu. Mốc 05 năm là thời hạn được vượt số cấp phó (khoản 2).'),
    ('van-dung', 'Điều 7', 'Điều 7 khoản 2',
     T('sau khi hội đồng trường kết thúc hoạt động, trường THPT công lập A có số phó hiệu trưởng nhiều hơn số tối đa theo quy định. Việc này được xử lý thế nào?'),
     'Được vượt trong 05 năm, có phương án giảm dần',
     ['Phải miễn nhiệm ngay số phó hiệu trưởng vượt', 'Được vượt tối đa 06 tháng, sau đó phải giảm ngay',
      'Được giữ nguyên đến hết nhiệm kỳ hiệu trưởng', 'Được vượt tối đa 12 tháng, sau đó phải giảm ngay',
      'Chuyển số vượt sang làm tổ trưởng chuyên môn', 'Được giữ nguyên lâu dài vì là chuyển tiếp'],
     'Điều 7 khoản 2: cơ quan quản lý trực tiếp quyết định số lượng cấp phó trong giai đoạn sắp xếp; "cho phép số lượng cấp phó nhiều hơn số lượng tối đa theo quy định của pháp luật trong thời hạn 05 năm kể từ ngày kết thúc hoạt động của hội đồng trường và xây dựng phương án giảm dần".'),
]

KEYPOINTS = [
    'P5 · NQ 248/2025/QH15 (QH thông qua 10/12/2025, hiệu lực 01/01/2026; khác luật thì áp dụng NQ 248, trừ văn bản QH ban hành sau có chính sách thuận lợi hơn). Nhân lực: Giám đốc Sở GD&ĐT tuyển dụng, tiếp nhận nhà giáo, CBQL, nhân viên ở mầm non, phổ thông, GDTX, chuyên biệt, trung học nghề công lập trong tỉnh; điều động, thuyên chuyển khi liên quan từ 02 xã trở lên. Chủ tịch UBND cấp xã: điều động, thuyên chuyển, biệt phái, bổ nhiệm… trong trường do xã quản lý.',
    'P5 · Đãi ngộ, chương trình, đầu tư: phụ cấp ưu đãi nghề mầm non, phổ thông công lập ≥ 70% giáo viên, ≥ 30% nhân viên, 100% giáo viên vùng biên giới, hải đảo, DTTS, đặc biệt khó khăn. Một bộ SGK thống nhất từ năm học 2026 – 2027; miễn phí SGK xong trước 2030. Tín dụng ưu đãi cho người học qua Ngân hàng Chính sách xã hội. Chi ≥ 20% tổng chi NSNN; HĐND cấp tỉnh bổ sung dự án đầu tư trung hạn GD không chờ kỳ điều chỉnh.',
    'P5 · Hội đồng trường công lập kết thúc: trong ≤ 06 tháng cơ quan quản lý trực tiếp quyết định nhiệm vụ, nhân sự người đứng đầu; được vượt số cấp phó tối đa trong 05 năm và có phương án giảm dần.',
]

if __name__ == '__main__':
    append_items(sys.argv[1], 5, 'c03-p5', Q, seed=3505, keypoints=KEYPOINTS, law=LAW)
