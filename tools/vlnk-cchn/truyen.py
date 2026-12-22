# Lời truyện 4 khung, mỗi bài một mẩu.  python3 -I truyen.py [bài...] -> out/tr/N.jpg
import os, sys, json, subprocess
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from ve import trang
L, R = 140, 420; A, B, C = 96, 280, 464
T = {
1: ('Cứng chưa chắc đã bền', [
 ('Sứ feldspar có <b>độ cứng bề mặt</b> cao hơn men.', 'phong', [('fel', L, 'happy', 'laugh'), ('hk', R, 'flat', 'flat')], [(0, 'Tôi cứng hơn cả men. Tôi vô địch!'), (1, 'Cứng là một chuyện, bền là chuyện khác.')]),
 ('Chịu <b>lực nén</b>: vật liệu giòn chịu rất tốt.', 'phong', [('fel', 280, 'happy', 'smile')], [(0, 'Cứ ép đi, tôi không sao đâu!')], [('chu', 110, 200, 'NÉN →'), ('chu', 450, 200, '← NÉN')]),
 ('Chịu <b>lực căng</b> tại một vết trầy: ứng suất tập trung ở đáy vết, vết nứt lan nhanh.', 'nong', [('fel', 280, 'big', 'o')], [(0, 'Ối! Vết trầy bé xíu mà nứt cả người tôi!')], [('chu', 110, 200, '← CĂNG'), ('chu', 450, 200, 'CĂNG →'), ('nut', 306, 262, '')]),
 ('Kim loại <b>biến dạng dẻo</b> nên báo trước khi gãy. Sứ thì không.', 'phong', [('hk', L, 'open', 'smile'), ('bs', R, 'happy', 'smile')], [(0, 'Quá tải thì tôi cong trước, chưa gãy ngay.'), (1, 'Còn sứ thì phải đánh bóng thật kỹ!')])]),
2: ('Vị khách mang tên niken', [
 ('Bệnh nhân vừa gắn mão hợp kim <b>Ni-Cr</b>.', 'phong', [('bn', L, 'happy', 'laugh'), ('hk', R, 'happy', 'smile')], [(0, 'Răng mới chắc ghê!'), (1, 'Tôi vừa bền vừa rẻ mà.')]),
 ('Trong nước bọt, hợp kim bị ăn mòn nhẹ và <b>phóng thích ion</b>.', 'mieng', [('hk', L, 'flat', 'flat'), ('ni', R, 'happy', 'laugh')], [(0, 'Này, đi đâu đó?'), (1, 'Tôi ra niêm mạc dạo chút thôi.')]),
 ('Vài ngày sau, niêm mạc quanh mão đỏ và ngứa.', 'phong', [('bn', L, 'big', 'sad'), ('bs', R, 'open', 'flat')], [(0, 'Nướu tôi đỏ với ngứa quá bác sĩ ơi!'), (1, 'Trước đây đeo bông tai rẻ có nổi mẩn không?')]),
 ('Đây là <b>quá mẫn muộn (típ IV)</b>. Cách xử trí: ngừng tiếp xúc, đổi hợp kim không niken.', 'phong', [('ni', L, 'flat', 'sad'), ('bs', R, 'happy', 'smile')], [(0, 'Hỏi tiền sử sớm thì tôi đâu có được vào…'), (1, 'Lần sau tôi hỏi trước khi chọn hợp kim.')])]),
3: ('Collagen sợ hạn hán', [
 ('Axit phosphoric xoi mòn ngà, làm lộ <b>lưới sợi collagen</b>.', 'xoang', [('axit', L, 'happy', 'smile'), ('col', R, 'big', 'o')], [(0, '15 giây là đủ. Tôi đi đây!'), (1, 'Khoáng đi hết, còn mỗi mình tôi!')]),
 ('Thổi khô quá mức: mất nước nâng đỡ, lưới collagen <b>xẹp xuống</b>.', 'nong', [('colx', L, 'sleep', 'sad'), ('primer', R, 'big', 'o')], [(0, 'Khô quá… tôi xẹp rồi…'), (1, 'Hết khe hở, tôi vào kiểu gì?')]),
 ('Làm ẩm lại: lưới collagen <b>phồng lên</b>, khe giữa các sợi mở ra.', 'xoang', [('nuoc', L, 'happy', 'laugh'), ('col', R, 'happy', 'laugh')], [(0, 'Có tôi đây, ẩm vừa đủ thôi nhé.'), (1, 'Thở được rồi! Mời vào!')]),
 ('Primer và keo thấm vào lưới, trùng hợp thành <b>lớp lai</b>.', 'xoang', [('col', L, 'happy', 'smile'), ('keo', R, 'happy', 'laugh')], [(0, 'Giờ mình là một đội.'), (1, 'Tên đội là lớp lai!')], [('sao', 280, 250)])]),
4: ('Đừng trám một cục cho nhanh', [
 ('Xoang sâu 5 mm. Composite thường chỉ trùng hợp tốt ở độ sâu khoảng <b>2 mm</b>.', 'xoang', [('com', L, 'happy', 'laugh'), ('den', 400, 'flat', 'flat')], [(0, 'Đặt một cục 5 mm cho lẹ!'), (1, 'Tôi chiếu không tới đáy đâu…')]),
 ('Mặt trên cứng, đáy còn mềm vì <b>thiếu ánh sáng</b>.', 'toi', [('com', L, 'happy', 'smile'), ('com', R, 'sleep', 'sad')], [(0, 'Phần trên cứng rồi, xong!'), (1, 'Phần đáy tụi tôi còn mềm nhũn…')]),
 ('Khối composite <b>co ngót</b>, tách khỏi thành xoang và tạo khe.', 'xoang', [('com', L, 'big', 'o'), ('vk', R, 'happy', 'laugh')], [(0, 'Tôi co lại, hở mất rồi!'), (1, 'Có khe hở, vào ở thôi!')]),
 ('Đắp <b>từng lớp ≤ 2 mm</b>, chiếu đủ năng lượng mỗi lớp.', 'xoang', [('bs', A, 'happy', 'smile'), ('com', B, 'happy', 'smile'), ('vk', C, 'open', 'sad')], [(0, 'Từng lớp mỏng, chiếu đủ từng lớp.'), (2, 'Kín mít, hết chỗ ở.')])]),
5: ('Khó chiều như GIC', [
 ('GIC <b>dính hóa học</b> với răng nhờ nhóm carboxyl bắt ion canxi.', 'phong', [('gic', L, 'happy', 'laugh'), ('rang', R, 'happy', 'smile')], [(0, 'Tôi tự dính với răng, khỏi cần keo!'), (1, 'Dễ thương ghê.')]),
 ('Mới trám mà gặp nước bọt: ion chưa kịp liên kết bị <b>hòa tan</b>, bề mặt đục và yếu.', 'mieng', [('nuoc', L, 'happy', 'smile'), ('gic', R, 'big', 'o')], [(0, 'Chào bạn mới!'), (1, 'Khoan, tôi chưa đông xong!')]),
 ('Để khô quá: GIC <b>mất nước</b> và nứt.', 'nong', [('gic', 280, 'sleep', 'sad')], [(0, 'Khát quá… tôi nứt mất rồi…')], [('nut', 312, 270, ''), ('lua', 90, 270, ''), ('lua', 480, 270, '')]),
 ('Phủ vecni hoặc keo lên bề mặt ngay sau khi tháo khuôn.', 'phong', [('bs', A, 'happy', 'smile'), ('gic', B, 'happy', 'smile'), ('f', C, 'happy', 'laugh')], [(0, 'Phủ một lớp là không ướt, không khô.'), (2, 'Tôi sẽ được phóng thích từ từ!')])]),
6: ('Ngày amalgam nghỉ hưu', [
 ('Amalgam đã được dùng trong nha khoa hơn <b>150 năm</b>.', 'phong', [('ama', L, 'open', 'smile'), ('com', R, 'happy', 'laugh')], [(0, 'Tôi trám răng từ thời ông cố bạn.'), (1, 'Cụ nghỉ đi, để con lo ạ!')]),
 ('Thủy ngân chiếm khoảng <b>một nửa</b> khối lượng amalgam.', 'phong', [('hg', L, 'happy', 'laugh'), ('bs', R, 'flat', 'flat')], [(0, 'Không có tôi thì ông ấy chỉ là bột!'), (1, 'Vì bạn mà cả thế giới phải họp đó.')]),
 ('Tháo miếng trám cũ: <b>đê cao su, phun nước, hút mạnh</b>, cắt thành mảnh lớn.', 'phong', [('hg', L, 'big', 'sad'), ('bs', R, 'happy', 'smile')], [(0, 'Nước với hút vầy sao tôi bay hơi được?'), (1, 'Đúng ý tôi rồi đó.')], [('giot', 280, 250)]),
 ('Miếng trám cũ còn kín và không có triệu chứng thì <b>không cần tháo</b>.', 'phong', [('ama', L, 'big', 'o'), ('bs', R, 'happy', 'smile')], [(0, 'Vậy tôi bị đuổi khỏi răng 46 à?'), (1, 'Còn tốt thì cứ ở lại, tôi theo dõi.')])]),
7: ('Ai được ngồi cạnh tủy?', [
 ('Lộ tủy điểm nhỏ khi sửa soạn xoang, tủy còn sống.', 'xoang', [('tuy', L, 'big', 'o'), ('bs', R, 'open', 'smile')], [(0, 'Cứu! Mái nhà tôi thủng rồi!'), (1, 'Bình tĩnh, cầm máu trước đã.')]),
 ('<b>ZOE</b> làm dịu tủy khi còn lớp ngà ngăn cách. Chạm trực tiếp thì gây độc.', 'xoang', [('zoe', L, 'happy', 'laugh'), ('tuy', R, 'big', 'sad')], [(0, 'Để tôi, tôi dịu dàng lắm.'), (1, 'Dịu qua lớp ngà thôi, đừng chạm vào tôi!')]),
 ('<b>Ca(OH)₂</b> kích thích tạo cầu ngà nhưng tan dần. <b>MTA</b> ít tan và kín hơn.', 'xoang', [('ch', L, 'open', 'smile'), ('mta', R, 'happy', 'smile')], [(0, 'Tôi tạo được cầu ngà, chỉ tội hay tan.'), (1, 'Tôi cũng tạo cầu ngà, mà ngồi lâu hơn.')]),
 ('Che tủy xong phải <b>phục hồi kín</b> bên trên để chặn vi khuẩn.', 'xoang', [('tuy', A, 'happy', 'smile'), ('mta', B, 'happy', 'smile'), ('com', C, 'happy', 'laugh')], [(0, 'Yên tâm sửa nhà rồi.'), (2, 'Tôi lợp mái kín cho!')])]),
8: ('HF gõ nhầm cửa', [
 ('<b>Sứ thủy tinh</b> (lithium disilicate) có pha thủy tinh nên xoi mòn được bằng HF.', 'labo', [('hf', L, 'happy', 'laugh'), ('ls2', R, 'happy', 'smile')], [(0, 'Tôi tạo nhám cho bạn nhé!'), (1, 'Mời! 20 giây thôi nha.')]),
 ('<b>Zirconia</b> gần như không có pha thủy tinh.', 'labo', [('hf', L, 'big', 'sad'), ('zir', R, 'flat', 'flat')], [(0, 'Sao làm mãi không thấy nhám?'), (1, 'Tôi có thủy tinh đâu mà xoi.')]),
 ('Với zirconia: thổi cát nhẹ, rồi dùng primer hoặc xi măng có <b>MDP</b>.', 'labo', [('mdp', L, 'happy', 'laugh'), ('zir', R, 'happy', 'smile')], [(0, 'Nhóm phosphate của tôi bám được oxit!'), (1, 'Cuối cùng cũng có người hiểu tôi.')]),
 ('Tùy loại sứ mà chọn cách xử lý bề mặt.', 'phong', [('ls2', A, 'happy', 'smile'), ('bs', B, 'happy', 'smile'), ('zir', C, 'happy', 'smile')], [(0, 'Tôi: HF rồi silane.'), (2, 'Tôi: thổi cát rồi MDP.')])]),
9: ('Cây cầu bị võng', [
 ('Labo cần chọn hợp kim làm sườn cho cầu răng dài.', 'labo', [('vang', L, 'happy', 'laugh'), ('kt', R, 'open', 'flat')], [(0, 'Tôi quý nhất, để tôi làm!'), (1, 'Nhịp cầu dài lắm đó nha.')]),
 ('<b>Mô đun đàn hồi</b> thấp: cầu dài võng nhiều khi nhai, sứ phủ dễ nứt.', 'mieng', [('vang', L, 'big', 'sad'), ('fel', R, 'big', 'o')], [(0, 'Nặng quá, tôi võng xuống rồi!'), (1, 'Bạn võng là tôi nứt theo đó!')], [('nut', 446, 262, '')]),
 ('Hợp kim Co-Cr có mô đun <b>gấp khoảng hai lần</b> hợp kim vàng.', 'mieng', [('hk', L, 'happy', 'smile'), ('fel', R, 'happy', 'smile')], [(0, 'Cùng độ dày, tôi võng ít hơn hẳn.'), (1, 'Đứng trên bạn yên tâm ghê.')]),
 ('Chọn hợp kim phải xét cả độ võng lẫn <b>tiền sử dị ứng</b>.', 'phong', [('ni', L, 'happy', 'smile'), ('bs', R, 'flat', 'flat')], [(0, 'Cho tôi vô hợp kim với được không?'), (1, 'Người này dị ứng bạn. Tôi chọn Co-Cr.')])]),
10: ('Zirconia tự kẹp vết nứt', [
 ('Ở sứ feldspar, vết nứt <b>chạy thẳng</b> vì không có gì cản.', 'nong', [('fel', 280, 'big', 'o')], [(0, 'Nứt rồi! Nó chạy thẳng tới gót chân tôi!')], [('nut', 306, 262, '')]),
 ('Ở zirconia, ứng suất tại đầu vết nứt làm tinh thể <b>tứ giác</b> đổi sang <b>đơn nghiêng</b>.', 'labo', [('zir', 280, 'open', 'smile')], [(0, 'Tới tôi thì khác. Tinh thể, đổi dạng!')], [('nut', 316, 262, ''), ('set', 400, 250, ''), ('set', 160, 250, '')]),
 ('Tinh thể nở thể tích khoảng 3–5%, tạo <b>ứng suất nén</b> kẹp đầu vết nứt lại.', 'labo', [('zir', 280, 'happy', 'laugh')], [(0, 'Nở ra, kẹp lại. Hết đường chạy!')], [('chu', 110, 230, 'NÉN →'), ('chu', 450, 230, '← NÉN')]),
 ('Mài chỉnh khớp xong phải <b>đánh bóng</b>, vì bề mặt nhám làm mòn răng đối diện.', 'phong', [('men', L, 'big', 'sad'), ('zir', R, 'open', 'smile')], [(0, 'Bạn nhám vậy là tôi mòn hết đó!'), (1, 'Bác sĩ ơi, đánh bóng tôi với!')])]),
11: ('Vội nấu, hàm rỗ', [
 ('Nhựa nền hàm PMMA cần <b>nấu theo chu trình nhiệt</b>.', 'labo', [('kt', L, 'happy', 'laugh'), ('nhua', R, 'big', 'o')], [(0, 'Cho vào nước sôi luôn, về sớm!'), (1, 'Khoan, từ từ đã anh ơi!')], [('lua', 280, 280, '')]),
 ('Phản ứng tỏa nhiệt cộng nước sôi: nhiệt trong khối nhựa vượt <b>100,8°C</b>, monome sôi.', 'nong', [('nhua', 280, 'big', 'sad')], [(0, 'Monome trong bụng tôi sôi sùng sục!')], [('khi', 170, 240, ''), ('khi', 396, 230, ''), ('lua', 80, 285, ''), ('lua', 490, 285, '')]),
 ('Rỗ do nhiệt nằm ở <b>phần dày</b>, trung tâm nền hàm.', 'phong', [('bs', L, 'flat', 'flat'), ('nhua', R, 'sleep', 'sad')], [(0, 'Sao chỗ dày lại rỗ thế này?'), (1, 'Anh labo muốn về sớm đó…')], [('khi', 280, 262, '')]),
 ('Nấu chậm: <b>74°C trong 8 giờ</b>, rồi 100°C trong 1 giờ.', 'labo', [('kt', L, 'open', 'smile'), ('nhua', R, 'happy', 'laugh')], [(0, 'Lần này nấu qua đêm cho chắc.'), (1, 'Đặc, bền, ít monome dư!')], [('dh', 280, 236, '8 giờ')])]),
12: ('Kẻ phá đám mang tên lưu huỳnh', [
 ('Silicone cộng (PVS) chính xác và ổn định kích thước rất tốt.', 'phong', [('sil', L, 'happy', 'laugh'), ('bs', R, 'happy', 'smile')], [(0, 'Để tôi lo, tôi co ít nhất nhóm!'), (1, 'Vậy trộn putty bằng tay nào.')]),
 ('Lưu huỳnh trong <b>găng latex</b> làm mất tác dụng xúc tác platin.', 'phong', [('gg', L, 'happy', 'laugh'), ('sil', R, 'big', 'o')], [(0, 'Có chút lưu huỳnh tặng bạn nè.'), (1, 'Đừng! Xúc tác của tôi hỏng mất!')]),
 ('Vật liệu <b>không đông</b> hoặc bề mặt dính nhão.', 'phong', [('bn', L, 'flat', 'sad'), ('sil', R, 'sleep', 'sad')], [(0, 'Ưm… 10 phút rồi bác sĩ…'), (1, 'Tôi vẫn còn nhão…')], [('dh', 290, 236, '10 phút')]),
 ('Trộn bằng <b>găng không chứa lưu huỳnh</b> hoặc súng trộn. Rửa sạch chất cầm máu.', 'phong', [('sil', L, 'happy', 'laugh'), ('bs', R, 'happy', 'smile')], [(0, 'Đông đúng giờ, sắc từng đường!'), (1, 'Rút kinh nghiệm rồi.')], [('sao', 280, 250)])]),
13: ('Alginate không chờ ai', [
 ('Vừa lấy xong dấu alginate.', 'phong', [('alg', L, 'open', 'smile'), ('bs', R, 'happy', 'laugh')], [(0, 'Đổ mẫu liền đi bác sĩ!'), (1, 'Để tôi ăn trưa cái đã.')]),
 ('Để ngoài không khí: gel <b>mất nước và co lại</b>.', 'nong', [('alg', 280, 'sleep', 'sad')], [(0, 'Một tiếng rồi… tôi teo cả người…')], [('dh', 90, 236, '1 giờ')]),
 ('Ngâm vào nước thì gel <b>hút nước và nở ra</b>. Vẫn sai kích thước.', 'phong', [('nuoc', L, 'happy', 'smile'), ('alg', R, 'big', 'o')], [(0, 'Tôi tới cứu bạn đây!'), (1, 'Giờ tôi phồng lên, cũng sai luôn!')]),
 ('Khử khuẩn nhanh, bọc khăn giấy ẩm và <b>đổ thạch cao sớm</b>.', 'labo', [('tc', L, 'happy', 'laugh'), ('alg', R, 'happy', 'smile')], [(0, 'Đổ tôi vào ngay, khỏi co khỏi nở!'), (1, 'Có vậy chứ!')])]),
14: ('Hai chai không nên gặp nhau', [
 ('<b>NaOCl</b> hòa tan mô hữu cơ. <b>EDTA</b> lấy phần vô cơ của lớp mùn.', 'ong', [('na', L, 'happy', 'laugh'), ('edta', R, 'happy', 'smile')], [(0, 'Tủy hoại tử, vi khuẩn: để tôi!'), (1, 'Mùn khoáng: để tôi!')]),
 ('Sau NaOCl, bác sĩ định bơm ngay <b>chlorhexidine</b>.', 'ong', [('chx', L, 'happy', 'laugh'), ('na', R, 'big', 'o')], [(0, 'Hai đứa mình diệt khuẩn chung nhé!'), (1, 'Khoan! Đừng lại gần!')]),
 ('Hai chất phản ứng, tạo <b>kết tủa nâu cam</b> bám vào thành ống tủy.', 'ong', [('chx', L, 'big', 'sad'), ('na', R, 'flat', 'sad')], [(0, 'Kết tủa gì nâu nâu vậy?'), (1, 'Đã nói rồi mà…')], [('chu', 280, 250, 'kết tủa'), ('khi', 280, 285, '')]),
 ('Giữa hai chất phải <b>rửa trung gian</b> bằng nước muối hoặc nước cất, rồi thấm khô.', 'ong', [('na', A, 'happy', 'smile'), ('nuoc', B, 'happy', 'laugh'), ('chx', C, 'happy', 'smile')], [(0, 'Tôi xong phần tôi.'), (1, 'Tôi rửa sạch rồi mới tới bạn CHX!')])]),
15: ('Ai chạy nhanh, ai tới sau', [
 ('Khuyết hổng xương: <b>biểu mô</b> tăng sinh nhanh hơn xương rất nhiều.', 'mieng', [('bm', L, 'happy', 'laugh'), ('xuong', R, 'big', 'sad')], [(0, 'Tôi nhanh nhất, tôi vào trước!'), (1, 'Chờ tôi với, tôi chậm lắm…')]),
 ('<b>Màng ngăn</b> chặn biểu mô và mô liên kết, giữ khoảng trống cho xương.', 'mieng', [('bm', A, 'big', 'o'), ('mang', B, 'flat', 'flat'), ('xuong', C, 'open', 'smile')], [(1, 'Dừng lại. Chỗ này dành cho xương.')]),
 ('Được giữ chỗ, nguyên bào xương có thời gian tạo <b>xương mới</b>.', 'mieng', [('xuong', L, 'happy', 'laugh'), ('mang', R, 'happy', 'smile')], [(0, 'Tôi mọc đầy rồi nè!'), (1, 'Vài tháng canh cửa cũng đáng.')], [('dh', 285, 236, 'vài tháng')]),
 ('Đủ xương, implant đạt được <b>ổn định sơ khởi</b> và tích hợp xương.', 'mieng', [('imp', L, 'happy', 'laugh'), ('xuong', R, 'happy', 'smile')], [(0, 'Đứng vững rồi, cảm ơn nha!'), (1, 'Bám chặt vào tôi nhé.')])]),
16: ('Sealant ghét nước bọt', [
 ('Răng cối lớn mới mọc, hố rãnh sâu và hẹp.', 'mieng', [('rang', L, 'big', 'sad'), ('seal', R, 'happy', 'laugh')], [(0, 'Rãnh của tôi sâu, chải không tới.'), (1, 'Tôi lỏng, tôi chảy vào lấp kín!')]),
 ('Nước bọt dính lên men đã xoi mòn làm <b>giảm lưu giữ</b>.', 'mieng', [('nuoc', L, 'happy', 'laugh'), ('seal', R, 'big', 'o')], [(0, 'Cho tôi chen vô một chút nha!'), (1, 'Có bạn là tôi bong mất!')]),
 ('Răng mọc chưa hết, không cách ly được: dùng <b>GIC</b> hoặc vecni fluor tạm thời.', 'phong', [('bs', L, 'open', 'smile'), ('gic', R, 'happy', 'laugh')], [(0, 'Chưa cách ly được thì mời bạn trước.'), (1, 'Có tôi, tôi ít nhạy ẩm hơn!')]),
 ('Sealant còn nguyên thì vi khuẩn bị <b>cắt nguồn thức ăn</b>.', 'mieng', [('vk', A, 'sleep', 'sad'), ('seal', B, 'happy', 'smile'), ('bs', C, 'happy', 'smile')], [(0, 'Kín quá… đói quá…'), (2, 'Nhớ tái khám để tôi kiểm tra nha.')])]),
17: ('Buổi tuyển vật liệu cho răng 46', [
 ('Răng 46 vỡ lớn, bệnh nhân <b>nghiến răng</b>.', 'phong', [('bs', L, 'open', 'flat'), ('fel', R, 'happy', 'laugh')], [(0, 'Răng 46, chịu lực lớn. Ai nhận?'), (1, 'Tôi! Tôi đẹp nhất hội!')]),
 ('Sứ feldspar chỉ bền uốn khoảng <b>70–90 MPa</b>.', 'phong', [('fel', L, 'open', 'sad'), ('bs', R, 'flat', 'flat')], [(0, 'Vậy tôi về làm mặt dán răng cửa…'), (1, 'Đẹp, nhưng ở đây bạn vỡ mất.')]),
 ('Hai ứng viên chịu lực tốt.', 'phong', [('hk', L, 'happy', 'smile'), ('zir', R, 'happy', 'laugh')], [(0, 'Tôi mỏng, bền, hiền với răng đối diện.'), (1, 'Tôi cũng bền, lại có màu răng.')]),
 ('Quyết định cuối: theo <b>lực nhai, thẩm mỹ, chi phí và ý bệnh nhân</b>.', 'phong', [('bn', L, 'happy', 'laugh'), ('bs', R, 'happy', 'smile')], [(0, 'Tôi thích màu răng, giá vừa thôi.'), (1, 'Vậy zirconia, đánh bóng kỹ, thêm máng nhai.')])]),
}
if __name__ == '__main__':
    O = D + '/out/tr'; os.makedirs(O, exist_ok=True); ns = [int(a) for a in sys.argv[1:]] or list(T)
    for n in ns: open(f'{O}/{n}.html', 'w', encoding='utf8').write(trang(*T[n]))
    JS = '''const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1160,height:900},deviceScaleFactor:1.5});const[,,o,...ns]=process.argv;
for(const n of ns){await p.goto('file://'+o+'/'+n+'.html');await p.waitForSelector('body[data-ok]');console.log(n,await p.evaluate(()=>document.body.dataset.ok));await(await p.$('#t')).screenshot({path:o+'/'+n+'.jpg',type:'jpeg',quality:88})}await b.close()})()'''
    open('/home/claude/work261/tr4.js', 'w').write(JS)
    subprocess.run(['node', '/home/claude/work261/tr4.js', O] + [str(n) for n in ns], check=True, cwd='/home/claude/work261')
