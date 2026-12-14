# Quyết định kiểm định theo "Giáo trình Triết học Mác – Lênin" (tái bản lần thứ ba). Trang = trang của tệp PDF.
# Câu không có trong REMOVE / CONFIRM / FIX = ĐẠT. Câu nào còn giữ cũng phải có căn cứ trong BASIS.

CONFIRM = {
 'Q122': 'Câu hỏi nêu 4 tính chất của sự phát triển (có tính kế thừa). Giáo trình tr.98 chỉ nêu 3 tính chất: khách quan, phổ biến, đa dạng phong phú. Khác phiên bản giáo trình.',
 'Q265': 'Câu hỏi nêu 5 đặc trưng của dân tộc. Giáo trình tr.165–166 nêu 4 đặc trưng: lãnh thổ, kinh tế, ngôn ngữ, văn hóa – tâm lý. Khác phiên bản giáo trình.',
 'Q277': 'Câu hỏi nêu 3 dấu hiệu của tình thế cách mạng. Giáo trình tr.183 định nghĩa tình thế cách mạng là sự chín muồi của các mâu thuẫn kinh tế – giai cấp; tr.118 dẫn Lênin với 4 điều kiện. Hai cách trình bày không khớp với câu hỏi.',
 'M029': 'Dựa trên "các dấu hiệu của tình thế cách mạng": giáo trình tr.183 không liệt kê dấu hiệu, còn tr.118 nêu 4 điều kiện. Cần xác nhận phiên bản đang học.',
}

NF = 'Không tìm thấy căn cứ trong giáo trình: '
REMOVE = {
 'Q115': NF+'cách chia "biện chứng khách quan và biện chứng chủ quan" (tr.10 chỉ nói "biện chứng khách quan").',
 'Q119': NF+'khái niệm "chủ nghĩa chiết trung" và sự phân biệt với thuật ngụy biện.',
 'Q148': NF+'tính tuyệt đối và tương đối của tiêu chuẩn thực tiễn.',
 'Q162': NF+'thuật ngữ "giả tượng" (tr.116 chỉ nói hiện tượng nhiều khi xuyên tạc bản chất).',
 'Q168': NF+'việc trích luận điểm này từ tác phẩm Chống Đuyrinh.',
 'Q170': NF+'câu trích về "bàn tay" là khí quan và sản phẩm của lao động.',
 'Q179': NF+'thuật ngữ "chủ nghĩa chiết trung" (là đáp án đúng của câu).',
 'Q193': NF+'quan hệ "3 quy luật cụ thể hóa nguyên lý phát triển, 6 cặp phạm trù cụ thể hóa mối liên hệ".',
 'Q195': NF+'nội dung về trí tuệ nhân tạo.',
 'Q232': NF+'câu trích "cối xay quay bằng tay… cối xay chạy bằng hơi nước".',
 'Q236': NF+'câu trích "thời đại kinh tế khác nhau… sản xuất bằng cách nào" và nguồn từ bộ Tư bản.',
 'Q251': NF+'công thức "phát triển đồng bộ sản xuất, kinh tế thị trường và thể chế" như một chủ trương vận dụng hai quy luật.',
 'Q263': NF+'xếp hạng đấu tranh chính trị là hình thức cao nhất (tr.170 chỉ liệt kê ba hình thức).',
 'Q293': NF+'đặc trưng của Nhà nước pháp quyền XHCN Việt Nam (tr.162 chỉ nêu tên).',
 'Q298': NF+'đánh giá nguyên nhân thất bại của phong trào Đông Du, Duy Tân.',
 'Q320': NF+'phân tích thực chất của "tha hóa con người" (tr.56 chỉ nêu thuật ngữ "lao động bị tha hóa").',
 'Q321': NF+'nguồn gốc của tha hóa con người.',
 'Q328': NF+'câu trích trong Tuyên ngôn về "sự phát triển tự do của mỗi người".',
 'Q337': NF+'mô tả nội dung hiện tượng tha hóa lao động (tr.56 chỉ nêu thuật ngữ).',
 'Q347': 'Phần quan hệ với Đảng chính trị không đủ căn cứ ở tr.211–213; phần còn lại trùng Q325.',
 'Q349': NF+'nhận định "phát kiến vĩ đại thứ nhất cùng học thuyết giá trị thặng dư".',
 'Q350': NF+'công thức "bài học bao quát nhất… lấy con người làm trung tâm".',
 'Q157': 'Trùng lặp với Q101 (cùng kiểm tra cụm "thực tại khách quan" trong định nghĩa vật chất).',
 'Q160': 'Trùng lặp với Q111 (ý thức là hình ảnh chủ quan của thế giới khách quan).',
 'Q332': 'Câu trích không có trong giáo trình; nội dung trùng Q308.',
 'M024': 'Trùng lặp với Q220 (quan hệ sản xuất thống trị quy định cơ sở hạ tầng).',
}

D = 'Phương án nhiễu quá lộ hoặc khác hệ quy chiếu'
T = 'Chỉnh theo đúng thuật ngữ giáo trình'
L = 'Câu dẫn tiết lộ đáp án hoặc tên chương'
A = 'Bỏ chi tiết gán tác giả/tác phẩm không có trong giáo trình'
M = 'Câu dẫn hoặc phương án mơ hồ'

FIX = {
 'Q004': dict(r=D, d=['Tri thức về giới tự nhiên','Sự suy ngẫm để đến lẽ phải','Sự truy tìm bản chất của đối tượng']),
 'Q032': dict(r=D, d=['Hệ thống các phương pháp cụ thể của một ngành khoa học','Lý luận về thế giới và vị trí của con người trong thế giới','Quy trình thao tác để thực hiện một công việc nhất định']),
 'Q055': dict(r=M, d=['Cuộc đấu tranh này gắn với cuộc đấu tranh giữa các lực lượng xã hội','Nhị nguyên luận thường không triệt để và rốt cuộc ngả về chủ nghĩa duy tâm','Lịch sử triết học là lịch sử đấu tranh giữa chủ nghĩa duy vật và chủ nghĩa duy tâm']),
 'Q061': dict(r=D, d=['Quy luật đặc thù','Thuộc tính cụ thể','Mối liên hệ riêng lẻ']),
 'Q064': dict(r=D, d=['Kết luận duy tâm','Nguyên tắc siêu hình','Quan điểm nhân bản']),
 'Q065': dict(r=D, d=['Chủ nghĩa duy vật','Phương pháp biện chứng','Quan điểm thực tiễn']),
 'Q077': dict(r=T, q='Theo giáo trình, trong Bút ký triết học, V.I. Lênin đặc biệt làm phong phú lý luận nào của phép biện chứng duy vật?', c='Lý luận về sự thống nhất của các mặt đối lập', d=['Lý luận về hình thái kinh tế – xã hội','Lý luận về giá trị thặng dư','Lý luận về các hình thức vận động của vật chất'], e='Lênin khai thác "hạt nhân hợp lý" trong triết học Hêghen, đặc biệt là lý luận về sự thống nhất của các mặt đối lập.'),
 'Q086': dict(r=M, c='Tư tưởng duy vật mộc mạc, phê phán mê tín phong thủy', d=['Niềm tin rằng mồ mả, phong thủy quyết định họa phúc','Quan điểm cho rằng con người không thể nhận thức được thế giới','Lối xem xét cô lập, tĩnh tại của phương pháp siêu hình'], e='Câu tục ngữ chế giễu thuật xem đất bằng một lập luận từ thực tế.'),
 'Q088': dict(r=D, c='Xem xét phiến diện, tách khỏi các mối liên hệ rộng hơn', d=['Tuyệt đối hóa sự biến đổi, phủ nhận mọi sự ổn định','Cào bằng mọi mối liên hệ, không phân biệt chính, phụ','Phủ nhận khả năng nhận thức được thế giới của con người']),
 'Q090': dict(r=D, d=['Phương pháp biện chứng','Thuật ngụy biện','Thuyết hoài nghi']),
 'Q093': dict(r=A, q='Yêu cầu đánh giá đúng thực trạng, không lấy ý muốn chủ quan thay cho hiện thực khi hoạch định đường lối là sự vận dụng nguyên tắc nào?', d=['Nguyên tắc kế thừa trong phủ định biện chứng','Nguyên tắc phát huy vai trò của quần chúng nhân dân','Nguyên tắc thống nhất giữa cái chung và cái riêng'], e='Xuất phát từ thực tế khách quan và tôn trọng quy luật khách quan.'),
 'Q094': dict(r=M, q='Một người cho rằng con người vĩnh viễn không thể hiểu được bản chất của bộ não và vũ trụ. Quan điểm này thuộc lập trường nào?', d=['Khả tri luận','Chủ nghĩa duy vật biện chứng','Chủ nghĩa duy vật siêu hình']),
 'Q112': dict(r=T, q='Xét theo các yếu tố hợp thành, ý thức gồm những yếu tố cơ bản nào?', c='Tri thức, tình cảm, ý chí…, trong đó tri thức là cốt lõi', d=['Tự ý thức, tiềm thức, vô thức, trong đó tự ý thức là cốt lõi','Khái niệm, phán đoán, suy lý, trong đó khái niệm là cốt lõi','Cảm giác, tri giác, biểu tượng, trong đó cảm giác là cốt lõi']),
 'Q113': dict(r=T, q='Xét theo chiều sâu của nội tâm, kết cấu của ý thức gồm những yếu tố nào?'),
 'Q124': dict(r=T, c='Nguyên nhân sinh ra kết quả; nguyên cớ không sinh ra kết quả', d=['Nguyên nhân và nguyên cớ đều sinh ra kết quả ở mức độ khác nhau','Nguyên nhân xuất hiện sau kết quả; nguyên cớ xuất hiện trước kết quả','Nguyên cớ sinh ra kết quả; nguyên nhân chỉ tạo điều kiện'], e='Nguyên cớ (và điều kiện) không sinh ra kết quả, dù xuất hiện cùng nguyên nhân.'),
 'Q126': dict(r=L, q='Phạm trù "chất" dùng để chỉ điều gì?'),
 'Q127': dict(r=L, q='Khoảng giới hạn mà trong đó sự thay đổi về lượng chưa làm thay đổi căn bản về chất được gọi là gì?'),
 'Q129': dict(r=L, q='Trong một mâu thuẫn biện chứng, sự thống nhất và sự đấu tranh của các mặt đối lập có tính chất gì?'),
 'Q153': dict(r=T, d=['Điểm nút là mốc mà tại đó sự thay đổi về lượng đủ làm thay đổi căn bản về chất','Thực hiện bước nhảy khi chưa tích lũy đủ về lượng là biểu hiện của tư tưởng nôn nóng','Độ là khoảng giới hạn mà sự thay đổi về lượng chưa làm thay đổi căn bản về chất']),
 'Q159': dict(r=T, q='Theo giáo trình, ngôn ngữ được hiểu là gì?', c='Hệ thống tín hiệu vật chất mang nội dung ý thức', d=['Hệ thống tín hiệu bẩm sinh mang nội dung bản năng','Hình ảnh chủ quan của thế giới khách quan','Công cụ lao động trực tiếp cải biến giới tự nhiên'], e='Ngôn ngữ là hệ thống tín hiệu vật chất mang nội dung ý thức, vừa là phương tiện giao tiếp vừa là công cụ của tư duy.'),
 'Q158': dict(r=A, q='Theo chủ nghĩa duy vật biện chứng, thế giới thống nhất ở điều gì?', e='Bản chất của thế giới là vật chất; thế giới thống nhất ở tính vật chất.'),
 'Q164': dict(r=D, d=['Tính kế thừa của ý thức','Kinh nghiệm cảm tính','Tính độc lập của tư duy']),
 'Q166': dict(r=A, q='Ai đã phân chia vận động thành 5 hình thức cơ bản: cơ học, vật lý, hóa học, sinh học, xã hội?', e='Ph. Ăngghen phân chia vận động thành năm hình thức cơ bản.'),
 'Q167': dict(r=A, q='V.I. Lênin định nghĩa vắn tắt phép biện chứng là học thuyết về điều gì?', c='Sự thống nhất của các mặt đối lập', d=['Sự chuyển hóa từ lượng thành chất','Sự phủ định của phủ định','Mối liên hệ nhân quả phổ biến'], e='"Có thể định nghĩa vắn tắt phép biện chứng là học thuyết về sự thống nhất của các mặt đối lập."'),
 'Q171': dict(r=T, q='Một sinh viên mới học triết học một tuần đã muốn viết ngay công trình đạt giải quốc gia mà không chịu tích lũy kiến thức. Đây là biểu hiện của tư tưởng nào?', c='Nôn nóng, "đốt cháy giai đoạn"', d=['Bảo thủ, trì trệ, hữu khuynh','Giáo điều, máy móc','Hoài nghi, không tin vào khả năng nhận thức'], e='Muốn thực hiện bước nhảy khi chưa tích lũy đủ về lượng là nôn nóng, đốt cháy giai đoạn.'),
 'Q172': dict(r=T, q='Một doanh nghiệp đã hội đủ vốn, nhân lực, công nghệ và thị trường cho chuyển đổi số nhưng lãnh đạo vẫn chần chừ không triển khai. Đây là biểu hiện của tư tưởng nào?', c='Bảo thủ, trì trệ, "hữu khuynh"', d=['Nôn nóng, "đốt cháy giai đoạn"','Phủ định sạch trơn quá khứ','Chủ quan, duy ý chí'], e='Lượng đã đủ mà không dám thực hiện bước nhảy là bảo thủ, hữu khuynh.'),
 'Q173': dict(r=L, q='Khi cải cách giáo dục đại học, người ta giữ lại các học phần khoa học cơ bản, loại bỏ nội dung lạc hậu và bổ sung môn học mới. Cách làm này thể hiện đặc trưng nào?', d=['Tính bảo toàn nguyên vẹn cái cũ','Tính phủ định sạch trơn cái cũ','Tính lặp lại theo vòng tròn khép kín']),
 'Q176': dict(r=T, c='Thực tiễn là tiêu chuẩn để kiểm tra chân lý', d=['Sự đồng thuận của giới chuyên môn là tiêu chuẩn của chân lý','Tính chặt chẽ của suy luận là tiêu chuẩn của chân lý','Lợi ích mà sản phẩm đem lại là tiêu chuẩn của chân lý'], e='Thực tiễn là tiêu chuẩn để kiểm tra chân lý.'),
 'Q177': dict(r=T, q='Đũa thẳng nhúng vào cốc nước trông như bị gãy. Hiện tượng này cho thấy điều gì về quan hệ giữa bản chất và hiện tượng?', c='Hiện tượng có thể biểu hiện bản chất một cách xuyên tạc', d=['Hiện tượng luôn trùng khớp hoàn toàn với bản chất','Hiện tượng chỉ là cảm giác chủ quan, không tồn tại khách quan','Bản chất thay đổi theo mỗi lần con người quan sát'], e='Hiện tượng biểu hiện bản chất dưới hình thức đã biến đổi, nhiều khi xuyên tạc bản chất.'),
 'Q181': dict(r=L, q='Ở áp suất thường, nước từ 0°C đến dưới 100°C vẫn ở thể lỏng; đến 100°C thì bắt đầu chuyển thành hơi. Mốc 100°C được gọi là gì?'),
 'Q182': dict(r=L, q='Trước khi nhân rộng toàn quốc, một thương hiệu cà phê thử mô hình mới tại 2 cửa hàng để rút ra quy trình chuẩn. Cách làm này vận dụng quan hệ giữa cặp phạm trù nào?'),
 'Q190': dict(r=T, d=['Sự đứng im tuyệt đối của sự vật','Sự nôn nóng, đốt cháy giai đoạn','Quan hệ giữa bản chất và hiện tượng']),
 'Q191': dict(r=L, q='Thành ngữ "Tốt gỗ hơn tốt nước sơn" nhấn mạnh điều gì?', c='Nội dung giữ vai trò quyết định so với hình thức', d=['Hình thức giữ vai trò quyết định so với nội dung','Hiện tượng luôn xuyên tạc bản chất','Nội dung và hình thức tồn tại tách rời nhau']),
 'Q197': dict(r=L, q='Mâu thuẫn giữa công nghệ cũ và yêu cầu năng suất buộc doanh nghiệp tích lũy vốn, đào tạo nhân lực; khi đủ điều kiện thì chuyển sang dây chuyền mới, đồng thời giữ lại cách quản trị tốt. Ví dụ này cho thấy điều gì?', d=['Chỉ một quy luật chi phối toàn bộ quá trình đổi mới','Phát triển diễn ra theo đường thẳng, không có mâu thuẫn','Cái mới chỉ ra đời khi xóa bỏ toàn bộ cái cũ']),
 'Q199': dict(r=T, d=['Thuật ngụy biện và chủ nghĩa tương đối','Nhị nguyên luận và đa nguyên luận','Chủ nghĩa chủ quan và thuyết hoài nghi'], c='Chủ nghĩa kinh nghiệm và chủ nghĩa giáo điều'),
 'Q201': dict(r=D, d=['Hoạt động tinh thần','Hoạt động giao tiếp','Hoạt động tiêu dùng']),
 'Q237': dict(r=A, q='Theo giáo trình, hoạt động nào "sáng tạo ra cả bản thân con người" và nhờ đó con người tách khỏi giới động vật?', c='Lao động', d=['Giao tiếp bằng ngôn ngữ','Thích nghi thụ động với tự nhiên','Hoạt động tín ngưỡng'], e='Lao động là điều kiện đầu tiên, chủ yếu để con người tồn tại và sáng tạo ra bản thân con người.'),
 'Q241': dict(r=L, q='Một doanh nghiệp lắp dây chuyền robot hiện đại nhưng công nhân không được đào tạo và vẫn trả lương cào bằng nên năng suất không tăng. Tình huống này cho thấy điều gì?'),
 'Q242': dict(r=L, q='Khi kinh tế số và thương mại điện tử phát triển, Nhà nước ban hành Luật Giao dịch điện tử, Luật An ninh mạng và xây dựng chính phủ điện tử. Điều này phản ánh nội dung nào?'),
 'Q248': dict(r=D, q='Sự khác biệt giữa đối tượng lao động và tư liệu lao động là gì?', c='Đối tượng là cái bị tác động; tư liệu là cái truyền sự tác động', d=['Đối tượng là cái truyền sự tác động; tư liệu là cái bị tác động','Đối tượng chỉ gồm vật có sẵn trong tự nhiên; tư liệu chỉ gồm máy móc','Đối tượng thuộc quan hệ sản xuất; tư liệu thuộc lực lượng sản xuất']),
 'Q249': dict(r=D, d=['Vì nó là tài sản có giá trị lớn nhất trong mỗi thời đại','Vì nó trực tiếp quy định hệ tư tưởng của mỗi thời đại','Vì nó là yếu tố ổn định, ít thay đổi nhất trong sản xuất']),
 'Q252': dict(r=D, d=['Tư liệu lao động','Công cụ lao động','Phương tiện lao động']),
 'Q266': dict(r=T, q='Theo giáo trình, trường hợp nào là ví dụ về dân tộc hình thành không gắn với sự ra đời của chủ nghĩa tư bản?', c='Việt Nam và Triều Tiên', d=['Anh và Pháp','Đức và Italia','Hà Lan và Mỹ'], e='Có những dân tộc hình thành không gắn với chủ nghĩa tư bản, như Việt Nam và Triều Tiên.'),
 'Q270': dict(r=D, d=['Ngôn ngữ chung, văn hóa chung, tâm lý chung','Quan hệ huyết thống, uy tín tộc trưởng, đóng góp tự nguyện','Đảng phái, hệ tư tưởng, tổ chức đoàn thể']),
 'Q272': dict(r=T, q='Vì sao nhà nước vô sản được gọi là "nhà nước không còn nguyên nghĩa", "nửa nhà nước"?', d=['Vì nhà nước vô sản không cần pháp luật và bộ máy quản lý','Vì nhà nước vô sản chia quyền lực với giai cấp tư sản','Vì nhà nước vô sản chỉ thực hiện chức năng xã hội, không có tính giai cấp']),
 'Q273': dict(r=D, d=['Vấn đề xóa bỏ hệ tư tưởng cũ','Vấn đề phát triển lực lượng sản xuất','Vấn đề lựa chọn hình thức đấu tranh']),
 'Q278': dict(r=D, d=['Nguồn gốc','Mục đích','Kết quả']),
 'Q286': dict(r=L, q='Cách mạng Tháng Tám 1945 thắng lợi nhanh chóng khi lực lượng đã được chuẩn bị lâu dài và Đảng chớp đúng thời cơ Nhật đầu hàng. Sự kiện này minh chứng điều gì?', d=['Chỉ cần thời cơ khách quan thuận lợi là cách mạng tự thắng lợi','Chỉ cần quyết tâm chủ quan là có thể thắng lợi ở bất cứ thời điểm nào','Cải cách từng phần trong chế độ cũ có thể thay cho giành chính quyền']),
 'Q300': dict(r=A, q='Đường lối "độc lập dân tộc gắn liền với chủ nghĩa xã hội" là sự giải quyết mối quan hệ nào?', c='Quan hệ giữa vấn đề dân tộc và vấn đề giai cấp', d=['Quan hệ giữa điều kiện tự nhiên và dân số','Quan hệ giữa tâm lý xã hội và hệ tư tưởng','Quan hệ giữa cá nhân kiệt xuất và quần chúng'], e='Độc lập dân tộc và chủ nghĩa xã hội không tách rời nhau.'),
 'Q305': dict(r=M, q='Theo trình độ phản ánh, ý thức xã hội được phân thành hai loại nào?', c='Ý thức xã hội thông thường và ý thức lý luận', d=['Ý thức cá nhân và ý thức xã hội','Ý thức chính trị và ý thức pháp quyền','Nhận thức cảm tính và nhận thức lý tính'], e='Theo trình độ phản ánh có ý thức xã hội thông thường và ý thức lý luận. Tâm lý xã hội và hệ tư tưởng là cặp được trình bày riêng.'),
 'Q313': dict(r=D, d=['Ý thức đạo đức','Ý thức thẩm mỹ','Ý thức khoa học']),
 'Q323': dict(r=D, d=['Các vĩ nhân, lãnh tụ kiệt xuất','Giai cấp thống trị trong xã hội','Đội ngũ trí thức, nhà tư tưởng']),
 'Q324': dict(r=D, d=['Là người ban hành pháp luật; chỉ huy quân đội; quản lý kinh tế','Là người sáng lập học thuyết; đề ra đường lối; lãnh đạo phong trào','Là lực lượng kế thừa truyền thống; giữ gìn tập quán; duy trì trật tự']),
 'Q336': dict(r=L, q='Trong chuyển đổi số, bên cạnh đầu tư hạ tầng viễn thông và kinh tế số, Việt Nam chú trọng xây dựng văn hóa số, nâng cao dân trí và đạo đức trên không gian mạng. Việc này vận dụng nguyên lý nào?'),
 'Q340': dict(r=D, d=['Con người hoàn toàn thụ động trước hoàn cảnh, không thể cải tạo hoàn cảnh','Bản chất con người do đặc điểm sinh học bẩm sinh quyết định','Ý thức cá nhân hình thành độc lập với các quan hệ xã hội']),
 'Q150': dict(r=T, d=['Ý thức là hình ảnh chủ quan của thế giới khách quan','Lao động và ngôn ngữ giữ vai trò quyết định trực tiếp sự ra đời của ý thức','Tri thức là yếu tố cốt lõi, phương thức tồn tại của ý thức'], c='Ý thức là một dạng vật chất do bộ óc người tiết ra', e='Ý thức không phải là một dạng vật chất; đó là thuộc tính, sự phản ánh của một dạng vật chất có tổ chức cao.'),
}

# Trang căn cứ: "id:trang". Danh sách này được script dò từ khóa để đối chiếu lại.
FIX['Q201'] = dict(r=T, q='Hoạt động nào được giáo trình xác định là hoạt động đặc trưng của con người và xã hội loài người?', d=['Tiêu dùng','Giao tiếp','Phân phối'], e='Sản xuất là hoạt động đặc trưng của con người và xã hội loài người.')
FIX['Q325'] = dict(r=T, q='Sự khác nhau về vai trò lịch sử giữa quần chúng nhân dân và lãnh tụ là gì?', c='Quần chúng là chủ thể sáng tạo lịch sử; lãnh tụ định hướng, tổ chức, giáo dục và thống nhất hành động của quần chúng', d=['Vai trò của lãnh tụ và quần chúng hoàn toàn ngang bằng nhau','Quần chúng không cần lãnh tụ tổ chức vẫn luôn giành được thắng lợi','Lãnh tụ là chủ thể sáng tạo lịch sử; quần chúng chỉ thực hiện ý chí lãnh tụ'], e='Quần chúng là chủ thể sáng tạo chân chính ra lịch sử; lãnh tụ có nhiệm vụ nắm xu thế, định hướng, tổ chức, giáo dục và thống nhất hành động.')
REMOVE['Q333'] = NF+'câu "Dễ mười lần không dân cũng chịu, khó trăm lần dân liệu cũng xong".'
REMOVE['M034'] = NF+'ý "lãnh tụ thúc đẩy hoặc kìm hãm tiến trình lịch sử" là trọng tâm của đáp án; phần còn lại trùng Q325.'
FIX['Q261'] = dict(r=T, q='Theo giáo trình, đấu tranh giai cấp có vai trò gì đối với sự phát triển của xã hội có giai cấp?', c='Là một trong những động lực phát triển của xã hội', d=['Là nguyên nhân làm xã hội thụt lùi về thời kỳ nguyên thủy','Là hiện tượng ngẫu nhiên do một vài cá nhân gây ra','Là động lực duy nhất trong mọi hình thái kinh tế – xã hội'], e='Đấu tranh giai cấp là một trong những động lực phát triển của xã hội có giai cấp, không phải động lực duy nhất.')
FIX['M027'] = dict(r=T, q='Vì sao đấu tranh giai cấp là một động lực phát triển nhưng không phải nguồn gốc sâu xa nhất của sự phát triển xã hội có giai cấp?')
REMOVE['Q322'] = NF+'"mục tiêu cao nhất" là phát triển tự do và toàn diện của mỗi cá nhân.'
