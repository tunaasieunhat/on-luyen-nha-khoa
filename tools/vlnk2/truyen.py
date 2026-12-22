# Lời truyện 4 khung cho bản học theo môn, 21 mẩu, khác 17 mẩu của bản ôn thi.  python3 -I truyen.py [bài...] -> out/tr/N.jpg
import os, sys, subprocess
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(D + '/../vlnk-cchn'))
import ve
from ve import trang, NV, khoi, hat, giot, chai, khay, nguoi, rang, ong, chu, S, K
def cuon(x, b, c, t, z=14): return f'<circle cx="{x}" cy="{b-56}" r="54" fill="{c}" {S}/>' + ''.join(f'<circle cx="{x}" cy="{b-56}" r="{r}" fill="none" stroke="{K}" stroke-width="1.6" opacity=".35"/>' for r in (48, 43)) + chu(x, b-18, t, z=z), b-66, 110, 54
def cuonchi(x, b, c, t, z=16): return f'<rect x="{x-38}" y="{b-104}" width="76" height="92" fill="{c}" {S}/>' + ''.join(f'<path d="M{x-37} {y} H{x+37}" stroke="{K}" stroke-width="1.6" opacity=".28"/>' for y in range(b-96, b-14, 9)) + ''.join(f'<rect x="{x-50}" y="{y}" width="100" height="14" rx="6" fill="#d9a873" {S}/>' for y in (b-116, b-14)) + f'<path d="M{x+38} {b-30} q26 4 22 28" fill="none" stroke="{K}" stroke-width="3"/>' + chu(x, b-22, t, z=z), b-70, 116, 42
NV.update({'mon': (hat, '#ffd0dc', 'monome', 14), 'oxy': (giot, '#bfe6ff', 'O₂', 19), 'goc': (hat, '#ffb347', 'gốc tự do', 13), 'gly': (giot, '#e6f7e1', 'glycerin', 14), 'dau': (giot, '#e9c46a', 'dầu', 18), 'nitr': (khoi, '#a9c8f5', 'găng nitrile', 13),
 'teg': (giot, '#f7d9a0', 'TEGDMA', 13), 'bis': (khoi, '#f0c987', 'bis-GMA', 16), 'don': (hat, '#cfd8e3', 'hạt độn', 15), 'sn': (hat, '#cdd3da', 'thiếc', 17), 'cu': (hat, '#e8a27c', 'đồng', 17), 'ag': (hat, '#e8edf3', 'bạc', 17), 'g2': (khoi, '#d8c9b0', 'γ₂', 21),
 'tt': (nguoi, '#8a6fc4', 'trợ thủ', 15), 'kinh': (khoi, '#cdeefa', 'kính mát', 15), 'cui': (rang, '#b9b3ab', 'cùi xám', 14), 'silk': (cuonchi, '#b3b8c4', 'silk'), 'ptfe': (cuonchi, '#ffffff', 'PTFE'), 'slr': (ong, '#d7ecd9', 'sealer', 14), 'ghep': (hat, '#f1e6cf', 'hạt ghép', 14), 'mlk': (khoi, '#f5a9a0', 'mô mềm', 16),
 'nb': (giot, '#a9dcf7', 'nước bọt', 13), 'vay': (khoi, '#ffcf8a', 'vảy hàn', 16), 'tuc': (khoi, '#ffc4cf', 'tự cứng', 16), 'nau': (khoi, '#f48ba1', 'nhựa nấu', 15), 'oxi': (khoi, '#a7b59a', 'oxit', 18), 'thep': (cuon, '#c3ccd6', 'thép', 16), 'niti': (cuon, '#bfe3c8', 'Ni-Ti', 16),
 'stn': (khay, '#f2b6a0', 'trùng ngưng', 13), 'etoh': (giot, '#e9f3ff', 'cồn', 18), 'bot': (khoi, '#dcd3c4', 'bột đúc', 16), 'may': (khoi, '#9fc3d9', 'máy rung', 15), 'gel': (giot, '#a6e3b5', 'gel fluor', 13), 'vec': (chai, '#ffe08a', 'vecni F'), 'be': (nguoi, '#ff9f68', 'bé 3 tuổi', 14)})
L, R = 140, 420; A, B, C = 96, 280, 464
T = {
1: ('Cuộc thi vật liệu hoàn hảo', [
 ('Phòng khám tổ chức cuộc thi <b>vật liệu hoàn hảo</b>.', 'phong', [('fel', L, 'happy', 'laugh'), ('hk', R, 'happy', 'laugh')], [(0, 'Tôi đẹp nhất!'), (1, 'Tôi bền nhất!')]),
 ('Tiêu chí: <b>bền, đẹp, tương hợp, dễ dùng, giá hợp lý</b>.', 'phong', [('bs', L, 'open', 'smile'), ('vang', R, 'flat', 'sad')], [(0, 'Ai đạt đủ cả năm tiêu chí?'), (1, 'Tôi rớt mục màu răng với mục giá…')]),
 ('Men răng là <b>mẫu để so sánh</b>, nhưng men không tự mọc lại.', 'mieng', [('men', 280, 'open', 'smile')], [(0, 'Tôi gần đủ điểm. Chỉ tội mất rồi là không mọc lại.')]),
 ('Kết quả: chọn theo <b>vị trí, lực nhai và quy trình</b>.', 'phong', [('bs', L, 'happy', 'smile'), ('com', R, 'happy', 'laugh')], [(0, 'Không ai nhất cả. Mỗi bạn một vị trí.'), (1, 'Vậy tôi xin về răng cửa!')])]),
2: ('Đôi găng gây rắc rối', [
 ('Dị ứng latex có thể <b>phản ứng chéo</b> với chuối, bơ, kiwi.', 'phong', [('bn', L, 'open', 'flat'), ('bs', R, 'happy', 'smile')], [(0, 'Tôi ăn chuối hay ngứa miệng lắm.'), (1, 'Dạ, để tôi đeo găng khám nhé.')]),
 ('Quá mẫn <b>típ I</b>: triệu chứng xuất hiện trong vài phút.', 'phong', [('gg', L, 'happy', 'laugh'), ('bn', R, 'big', 'o')], [(0, 'Chào bạn mới!'), (1, 'Ngứa quá… khó thở nữa!')], [('dh', 285, 236, 'vài phút')]),
 ('Ngừng tiếp xúc ngay, xử trí <b>phản vệ</b> theo phác đồ.', 'phong', [('bs', L, 'big', 'o'), ('gg', R, 'flat', 'sad')], [(0, 'Tháo găng! Lấy hộp cấp cứu!'), (1, 'Tôi đâu có cố ý…')]),
 ('Hỏi tiền sử trước. Dùng <b>găng nitrile</b>, đê không latex.', 'phong', [('bs', L, 'happy', 'smile'), ('nitr', R, 'happy', 'laugh')], [(0, 'Từ nay câu đầu tiên là hỏi dị ứng.'), (1, 'Nitrile xin nhận việc!')])]),
3: ('Giọt keo và vết dầu', [
 ('Men sạch, vừa xoi mòn: <b>năng lượng bề mặt cao</b>.', 'mieng', [('keo', L, 'happy', 'smile'), ('men', R, 'happy', 'smile')], [(0, 'Bề mặt này dễ chịu ghê!'), (1, 'Mời bạn lan ra thoải mái.')]),
 ('Góc tiếp xúc nhỏ: keo <b>chảy lan</b> vào mọi chỗ gồ ghề.', 'mieng', [('keo', 280, 'happy', 'laugh')], [(0, 'Tôi vào tới từng khe nhỏ luôn!')], [('sao', 400, 250)]),
 ('Bề mặt dính <b>dầu hoặc nước bọt</b>: năng lượng bề mặt giảm.', 'mieng', [('dau', L, 'happy', 'laugh'), ('keo', R, 'big', 'o')], [(0, 'Chỗ này có tôi đứng rồi nha.'), (1, 'Trơn quá, tôi co lại thành giọt!')]),
 ('Làm sạch, xoi mòn lại, <b>cách ly</b> rồi mới dán.', 'phong', [('bs', L, 'open', 'smile'), ('keo', R, 'happy', 'laugh')], [(0, 'Rửa sạch, xoi mòn lại, đặt đê.'), (1, 'Giờ thì tôi bám chắc!')])]),
4: ('Oxy giành chỗ', [
 ('Ánh sáng xanh giúp chất khơi mào tạo ra <b>gốc tự do</b>.', 'phong', [('den', L, 'happy', 'smile'), ('goc', R, 'happy', 'laugh')], [(0, 'Bật đèn, bắt đầu!'), (1, 'Tôi đi tìm monome đây!')]),
 ('Gốc tự do mở liên kết đôi, monome <b>nối thành chuỗi</b>.', 'phong', [('mon', A, 'happy', 'laugh'), ('goc', B, 'happy', 'smile'), ('mon', C, 'happy', 'laugh')], [(0, 'Nối tay tôi vào!'), (2, 'Rồi nối tiếp tôi nữa!')]),
 ('Ở bề mặt, <b>oxy bắt gốc tự do trước</b> monome.', 'phong', [('oxy', L, 'happy', 'laugh'), ('mon', R, 'flat', 'sad')], [(0, 'Gốc tự do, đi với tôi!'), (1, 'Ơ… tôi còn đang đứng chờ mà.')]),
 ('Ở lớp cuối: phủ <b>gel glycerin</b> rồi chiếu đèn thêm.', 'phong', [('gly', A, 'happy', 'smile'), ('mon', B, 'happy', 'laugh'), ('oxy', C, 'flat', 'sad')], [(0, 'Tôi che lại, oxy khỏi vào.'), (1, 'Đông tới tận bề mặt!')])]),
5: ('Loãng thì dễ, co thì nhiều', [
 ('<b>TEGDMA</b> làm loãng nhựa nhưng co nhiều khi trùng hợp.', 'labo', [('teg', L, 'happy', 'laugh'), ('bis', R, 'flat', 'flat')], [(0, 'Thêm tôi vào cho dễ trộn!'), (1, 'Vừa thôi, bạn co dữ lắm.')]),
 ('<b>Hạt độn</b> thay chỗ một phần nhựa nên giảm co ngót.', 'labo', [('don', L, 'happy', 'smile'), ('teg', R, 'open', 'smile')], [(0, 'Tôi không trùng hợp nên tôi không co.'), (1, 'Có bạn, phần tôi ít lại.')]),
 ('Xoang I: năm mặt dán, một mặt tự do. <b>C-factor 5 : 1</b>.', 'xoang', [('com', 280, 'big', 'o')], [(0, 'Dính năm phía, tôi co là kéo căng cả thành xoang!')], [('chu', 110, 230, '← KÉO'), ('chu', 450, 230, 'KÉO →')]),
 ('Đắp <b>từng lớp chéo</b>: ít mặt dán, nhiều mặt tự do.', 'xoang', [('bs', L, 'open', 'smile'), ('com', R, 'happy', 'laugh')], [(0, 'Lớp chéo, mỗi lớp 2 mm.'), (1, 'Có chỗ co rồi, dễ thở hẳn!')])]),
6: ('Đồng giành thiếc', [
 ('Trộn amalgam ít đồng: <b>thiếc</b> gặp thủy ngân.', 'labo', [('sn', L, 'happy', 'laugh'), ('hg', R, 'happy', 'smile')], [(0, 'Thủy ngân ơi, đi với tôi!'), (1, 'Ừ, đi thôi!')]),
 ('Kết quả là pha <b>γ₂</b>: yếu nhất, dễ ăn mòn, dễ rão.', 'mieng', [('g2', 280, 'sleep', 'sad')], [(0, 'Nhai mạnh là tôi chịu không nổi đâu…')], [('nut', 316, 266, '')]),
 ('Có đủ đồng: thiếc <b>ưu tiên</b> kết hợp với đồng.', 'labo', [('cu', L, 'happy', 'laugh'), ('sn', R, 'open', 'smile')], [(0, 'Thiếc, về với tôi!'), (1, 'Ái lực của bạn mạnh hơn thật.')]),
 ('Amalgam <b>nhiều đồng</b> gần như không còn γ₂.', 'mieng', [('ama', L, 'happy', 'laugh'), ('bs', R, 'happy', 'smile')], [(0, 'Không có γ₂, tôi bền hẳn!'), (1, 'Nên bạn mới thành chuẩn.')])]),
7: ('Tấm kính mát', [
 ('Kẽm phosphate đông bằng phản ứng <b>tỏa nhiệt</b>.', 'labo', [('tt', L, 'happy', 'laugh'), ('znp', R, 'big', 'o')], [(0, 'Đổ hết bột một lần cho nhanh!'), (1, 'Khoan, tôi nóng lên đó!')]),
 ('Nóng thì đông nhanh, <b>không kịp cho đủ bột</b>.', 'nong', [('znp', 280, 'big', 'sad')], [(0, 'Chưa kịp gắn mão mà tôi cứng rồi!')], [('lua', 120, 280, ''), ('lua', 440, 280, '')]),
 ('Dùng <b>kính mát</b>, cho bột từng phần nhỏ, miết rộng.', 'labo', [('kinh', L, 'happy', 'smile'), ('znp', R, 'happy', 'smile')], [(0, 'Để tôi hạ nhiệt cho.'), (1, 'Mát rồi, thêm bột đi!')]),
 ('Nhiều bột hơn: xi măng <b>bền, ít tan, bớt axit</b>.', 'phong', [('znp', L, 'happy', 'laugh'), ('bs', R, 'happy', 'smile')], [(0, 'Đủ bột, tôi bền hẳn!'), (1, 'Mão này yên tâm rồi.')])]),
8: ('Trong quá cũng khổ', [
 ('Sứ nhiều pha thủy tinh thì <b>trong và đẹp</b>.', 'phong', [('bn', L, 'happy', 'laugh'), ('fel', R, 'happy', 'laugh')], [(0, 'Bác sĩ, cho tôi loại này nha!'), (1, 'Tôi trong như răng thật!')]),
 ('Ánh sáng đi qua lớp sứ trong, gặp <b>cùi sậm màu</b>.', 'mieng', [('cui', L, 'flat', 'flat'), ('fel', R, 'big', 'o')], [(0, 'Tôi chết tủy, xám lâu rồi.'), (1, 'Ánh sáng xuyên qua tôi, thấy bạn hết!')]),
 ('Mão trông <b>xám</b>, dù màu sứ đúng như đã chọn.', 'phong', [('bn', L, 'big', 'sad'), ('bs', R, 'flat', 'flat')], [(0, 'Sao răng tôi xám xịt vậy?'), (1, 'Tôi quên báo labo màu cùi răng.')]),
 ('Cùi sậm: tẩy trắng bên trong trước, hoặc dùng <b>lớp che</b>.', 'labo', [('zir', L, 'happy', 'smile'), ('fel', R, 'happy', 'laugh')], [(0, 'Tôi đứng trong, lo che màu.'), (1, 'Tôi đứng ngoài, lo làm đẹp!')])]),
9: ('Sợi chỉ có lối đi', [
 ('<b>Silk</b> là chỉ đa sợi, giữa các sợi nhỏ có khe.', 'mieng', [('silk', L, 'happy', 'laugh'), ('bs', R, 'open', 'flat')], [(0, 'Tôi mềm, dễ buộc, nút chắc!'), (1, 'Nhưng đây là vùng ghép xương.')]),
 ('<b>Mao dẫn</b>: dịch và vi khuẩn đi dọc theo sợi chỉ.', 'mieng', [('vk', L, 'happy', 'laugh'), ('silk', R, 'big', 'o')], [(0, 'Có lối vào vết thương nè!'), (1, 'Ơ, đừng đi nhờ tôi!')]),
 ('Chỉ <b>đơn sợi</b> không có khe bên trong.', 'mieng', [('ptfe', L, 'happy', 'smile'), ('vk', R, 'flat', 'sad')], [(0, 'Tôi trơn láng, không có lối đi.'), (1, 'Trượt hoài, vào không được…')]),
 ('Ghép xương, đặt màng: <b>PTFE</b>, cắt sau khoảng 10–14 ngày.', 'mieng', [('xuong', L, 'happy', 'smile'), ('ptfe', R, 'happy', 'laugh')], [(0, 'Yên tĩnh để tôi mọc nhé.'), (1, 'Tôi canh cho đủ ngày!')], [('dh', 285, 236, '2 tuần')])]),
10: ('Côn GP cần bạn đồng hành', [
 ('Gutta-percha <b>không dính vào ngà</b>.', 'ong', [('gp', L, 'happy', 'laugh'), ('vk', R, 'happy', 'laugh')], [(0, 'Tôi lấp đầy ống tủy rồi!'), (1, 'Còn khe kìa, tôi ở vừa luôn.')]),
 ('<b>Sealer</b> lấp khe giữa côn và thành ống tủy.', 'ong', [('slr', L, 'happy', 'smile'), ('gp', R, 'happy', 'smile')], [(0, 'Khe hở để tôi lo.'), (1, 'Chỗ đó tôi chịu thua thật.')]),
 ('Miếng trám tạm vỡ: vi khuẩn đi xuống <b>từ phía thân răng</b>.', 'ong', [('vk', L, 'happy', 'laugh'), ('gp', R, 'big', 'o')], [(0, 'Phía trên mở rồi, xuống thôi!'), (1, 'Bác sĩ ơi, hở nắp rồi!')]),
 ('Phục hồi thân răng <b>kín và sớm</b> sau khi trám bít.', 'ong', [('com', A, 'happy', 'laugh'), ('gp', B, 'happy', 'smile'), ('vk', C, 'sleep', 'sad')], [(0, 'Tôi đậy kín phía trên!'), (2, 'Lại hết cửa…')])]),
11: ('Khung đã dựng, ai vào trước?', [
 ('Vật liệu ghép làm <b>khung</b> và giữ khoảng cho xương mọc.', 'mieng', [('ghep', L, 'happy', 'laugh'), ('xuong', R, 'happy', 'smile')], [(0, 'Khung dựng xong, mời bạn!'), (1, 'Chờ tôi vài tháng nha.')]),
 ('Không có màng: <b>mô mềm</b> len vào giữa các hạt trước.', 'mieng', [('mlk', L, 'happy', 'laugh'), ('ghep', R, 'big', 'o')], [(0, 'Có chỗ trống hả? Tôi vào đây!'), (1, 'Không phải mời bạn!')]),
 ('<b>Màng</b> chặn mô mềm trong những tuần đầu.', 'mieng', [('mang', L, 'flat', 'flat'), ('mlk', R, 'open', 'sad')], [(0, 'Mô mềm vui lòng dừng ở đây.'), (1, 'Vậy tôi lành ở phía ngoài.')]),
 ('Khung, màng và <b>tế bào tạo xương</b> cùng làm việc.', 'mieng', [('ghep', A, 'happy', 'smile'), ('xuong', B, 'happy', 'laugh'), ('mang', C, 'happy', 'smile')], [(1, 'Tới lượt tôi mọc rồi!')])]),
12: ('Cục pin trong miệng', [
 ('Mão <b>vàng</b> vừa gắn, đối diện miếng trám <b>amalgam</b>.', 'mieng', [('vang', L, 'happy', 'laugh'), ('ama', R, 'open', 'flat')], [(0, 'Chào bạn đối diện!'), (1, 'Chào. Sao tôi thấy tê tê?')]),
 ('Nước bọt là <b>chất điện phân</b>. Ba thứ hợp thành một pin.', 'mieng', [('vang', A, 'happy', 'smile'), ('nb', B, 'happy', 'laugh'), ('ama', C, 'big', 'sad')], [(1, 'Tôi dẫn điện cho hai bạn!')], [('set', 188, 250, ''), ('set', 372, 250, '')]),
 ('<b>Sốc galvanic</b>: đau nhói khi hai kim loại chạm nhau.', 'phong', [('bn', L, 'big', 'o'), ('bs', R, 'open', 'flat')], [(0, 'Nhói một cái, có vị kim loại nữa!'), (1, 'Vàng gặp amalgam rồi.')]),
 ('Không đặt vàng đối diện amalgam. Có thể <b>thay một bên</b>.', 'mieng', [('com', L, 'happy', 'laugh'), ('vang', R, 'happy', 'smile')], [(0, 'Tôi không dẫn điện, để tôi thay!'), (1, 'Hết nhói luôn.')])]),
13: ('Đứng chung thì dễ chảy', [
 ('Bạc chảy ở khoảng <b>961°C</b>, đồng ở khoảng <b>1.085°C</b>.', 'labo', [('ag', L, 'happy', 'smile'), ('cu', R, 'happy', 'laugh')], [(0, 'Tôi 961 độ mới chảy.'), (1, 'Tôi tận 1.085 độ!')]),
 ('Trộn 72% bạc với 28% đồng: chảy ngay ở <b>779°C</b>.', 'nong', [('ag', L, 'big', 'o'), ('cu', R, 'big', 'o')], [(0, 'Đứng chung với bạn thì…'), (1, 'Mới 779 độ mà chảy rồi!')], [('lua', 280, 284, '')]),
 ('Vảy hàn phải chảy <b>trước</b>, khi phục hình còn rắn.', 'labo', [('hk', L, 'big', 'sad'), ('vay', R, 'happy', 'smile')], [(0, 'Hàn nóng vậy, tôi có chảy không?'), (1, 'Tôi chảy trước, bạn còn nguyên.')]),
 ('<b>Eutectic</b>: nhiệt độ nóng chảy thấp nhất trong hệ hợp kim.', 'labo', [('kt', L, 'happy', 'laugh'), ('vay', R, 'happy', 'laugh')], [(0, 'Nối xong mà sườn không méo!'), (1, 'Nghề của tôi mà.')])]),
14: ('Lọ keo quên đậy nắp', [
 ('Dung môi <b>acetone</b> kéo nước ra khỏi ngà rất tốt.', 'xoang', [('keo', L, 'happy', 'laugh'), ('nga', R, 'happy', 'smile')], [(0, 'Tôi vào tới đâu, nước ra tới đó!'), (1, 'Mời bạn vào.')]),
 ('Để <b>mở nắp</b> cả buổi: acetone bay hơi hết.', 'nong', [('keo', 280, 'flat', 'sad')], [(0, 'Có ai đậy nắp giùm tôi không…')], [('khi', 390, 240, ''), ('dh', 110, 236, 'cả buổi')]),
 ('Keo đặc lại, <b>khó thấm</b> vào lưới collagen.', 'xoang', [('keo', L, 'sleep', 'sad'), ('col', R, 'big', 'o')], [(0, 'Tôi đặc quánh, vào không lọt…'), (1, 'Khe tôi vẫn mở mà!')]),
 ('Nhỏ keo <b>ngay trước khi dùng</b>, đậy nắp liền.', 'phong', [('tt', L, 'happy', 'smile'), ('keo', R, 'happy', 'laugh')], [(0, 'Nhỏ một giọt, đậy nắp ngay.'), (1, 'Giữ được phong độ rồi!')])]),
15: ('Nhanh hay chậm?', [
 ('Hai loại nhựa chỉ khác <b>cách kích hoạt</b> chất khơi mào.', 'labo', [('tuc', L, 'happy', 'laugh'), ('nau', R, 'open', 'smile')], [(0, 'Tôi trộn xong là đông, khỏi nấu!'), (1, 'Tôi cần 8 giờ trong nước nóng.')]),
 ('Nhựa tự cứng còn <b>3–5% monome dư</b>.', 'mieng', [('mon', L, 'happy', 'laugh'), ('tuc', R, 'flat', 'sad')], [(0, 'Tôi chưa phản ứng, tôi ra ngoài đây!'), (1, 'Này, quay lại!')]),
 ('Monome dư có thể <b>kích thích niêm mạc</b>.', 'phong', [('bn', L, 'big', 'sad'), ('bs', R, 'open', 'flat')], [(0, 'Rát cả vòm miệng, bác sĩ ơi!'), (1, 'Tháo ra, để tôi đệm cách khác.')]),
 ('Nền chính thức: <b>nhựa nấu</b>. Sửa hàm, hàm tạm: tự cứng.', 'labo', [('nau', L, 'happy', 'smile'), ('tuc', R, 'happy', 'laugh')], [(0, 'Monome dư của tôi rất ít.'), (1, 'Hàm gãy thì nhớ gọi tôi!')])]),
16: ('Người đứng giữa', [
 ('Vàng gần như <b>không tạo oxit</b> nên sứ không có chỗ bám.', 'labo', [('fel', L, 'big', 'sad'), ('vang', R, 'happy', 'smile')], [(0, 'Trơn quá, tôi bám vào đâu?'), (1, 'Tôi quý nên không gỉ, thông cảm.')]),
 ('Thêm <b>sắt, thiếc, indium</b> để có lớp oxit mỏng.', 'labo', [('vang', A, 'happy', 'smile'), ('oxi', B, 'happy', 'laugh'), ('fel', C, 'happy', 'smile')], [(1, 'Tôi đứng giữa, nối hai bên!')]),
 ('Nung quá lâu: lớp oxit <b>quá dày</b> thì giòn và gãy.', 'nong', [('oxi', L, 'big', 'o'), ('fel', R, 'big', 'o')], [(0, 'Tôi dày lên, sắp gãy rồi!'), (1, 'Bạn gãy là tôi bong theo!')], [('nut', 182, 262, '')]),
 ('Nung đúng thời gian, xử lý bề mặt <b>theo hướng dẫn</b>.', 'labo', [('kt', L, 'happy', 'smile'), ('pfm', R, 'happy', 'laugh')], [(0, 'Oxit mỏng vừa đủ là đẹp.'), (1, 'Sứ với kim loại về một nhà!')])]),
17: ('Kéo mạnh hay kéo đều?', [
 ('Răng nanh lệch nhiều, cần <b>làm đều răng</b>.', 'mieng', [('rang', L, 'open', 'sad'), ('thep', R, 'happy', 'laugh')], [(0, 'Tôi đứng xa hàng quá…'), (1, 'Để tôi kéo mạnh một cái!')]),
 ('Dây thép cứng: lực <b>lớn</b>, tầm hoạt động ngắn.', 'mieng', [('rang', L, 'big', 'o'), ('thep', R, 'flat', 'sad')], [(0, 'Đau! Mạnh quá!'), (1, 'Uốn thêm là tôi cong luôn…')]),
 ('Dây Ni-Ti siêu đàn hồi: lực <b>nhẹ và gần như không đổi</b>.', 'mieng', [('niti', L, 'happy', 'smile'), ('rang', R, 'happy', 'smile')], [(0, 'Tôi kéo nhẹ, đều, suốt nhiều tuần.'), (1, 'Dễ chịu hơn hẳn.')]),
 ('Răng đều rồi, đóng khoảng cần dây cứng: tới lượt <b>thép</b>.', 'mieng', [('niti', L, 'happy', 'smile'), ('thep', R, 'happy', 'laugh')], [(0, 'Thẳng hàng rồi, nhường bạn đó.'), (1, 'Răng cứ trượt theo tôi!')])]),
18: ('Cồn bay, dấu co', [
 ('Silicone trùng ngưng đông và sinh ra <b>cồn ethylic</b>.', 'phong', [('stn', L, 'happy', 'laugh'), ('etoh', R, 'happy', 'smile')], [(0, 'Đông rồi, nét từng đường!'), (1, 'Tôi là cồn, mới có mặt.')]),
 ('Cồn <b>bay hơi</b> dần khỏi khối dấu.', 'nong', [('etoh', L, 'happy', 'laugh'), ('stn', R, 'big', 'o')], [(0, 'Nóng ghê, tôi bay đây!'), (1, 'Đừng đi, tôi co lại mất!')], [('khi', 262, 250, '')]),
 ('Hôm sau mới đổ mẫu: đai <b>nhỏ hơn</b> cùi thật, mão bị chật.', 'labo', [('kt', L, 'flat', 'flat'), ('stn', R, 'sleep', 'sad')], [(0, 'Sao mão đặt không xuống?'), (1, 'Tôi teo từ hôm qua rồi…')]),
 ('<b>Silicone cộng</b> không có sản phẩm phụ nên ổn định nhất.', 'phong', [('sil', L, 'happy', 'laugh'), ('bs', R, 'happy', 'smile')], [(0, 'Tôi không có gì để bay hơi cả.'), (1, 'Lấy dấu mão thì chọn bạn.')])]),
19: ('Đừng để sáp qua đêm', [
 ('Mẫu sáp vừa hoàn tất, bờ rất khít.', 'labo', [('kt', L, 'happy', 'laugh'), ('sap', R, 'big', 'o')], [(0, 'Đẹp quá! Mai vô khuôn.'), (1, 'Đừng để tôi qua đêm!')]),
 ('Lớp ngoài cứng trước, lõi còn co: sinh ra <b>ứng suất dư</b>.', 'labo', [('sap', 280, 'big', 'sad')], [(0, 'Ngoài cứng mà trong vẫn bị kéo…')], [('chu', 110, 230, 'CO →'), ('chu', 450, 230, '← CO')]),
 ('Qua đêm, ứng suất được giải phóng, mẫu <b>biến dạng</b>.', 'toi', [('sap', 280, 'sleep', 'sad')], [(0, 'Duỗi người một cái… ơ, hở bờ rồi.')], [('zz', 380, 220)]),
 ('<b>Vô khuôn sớm</b>, trong khoảng 30 phút sau khi hoàn tất.', 'labo', [('bot', L, 'happy', 'smile'), ('sap', R, 'happy', 'laugh')], [(0, 'Vào đây tôi giữ dáng cho!'), (1, 'Kịp giờ rồi!')], [('dh', 280, 236, '30 phút')])]),
20: ('Thêm nước cho dễ đổ', [
 ('Loại IV chỉ cần khoảng <b>19–24 ml nước</b> cho 100 g bột.', 'labo', [('tt', L, 'happy', 'laugh'), ('tc', R, 'big', 'o')], [(0, 'Đặc quá, thêm nước cho dễ đổ!'), (1, 'Tôi đủ nước rồi mà!')]),
 ('Nước <b>dư</b> không tham gia phản ứng đông.', 'labo', [('nuoc', L, 'happy', 'laugh'), ('tc', R, 'flat', 'sad')], [(0, 'Hết việc rồi, tôi đứng chơi!'), (1, 'Bạn chiếm chỗ của tinh thể đó.')]),
 ('Nước dư bay hơi, để lại <b>lỗ rỗ</b> trong mẫu.', 'nong', [('tc', 280, 'big', 'sad')], [(0, 'Người tôi toàn lỗ, chạm nhẹ là mẻ!')], [('khi', 170, 240, ''), ('khi', 400, 236, ''), ('nut', 316, 266, '')]),
 ('Đúng tỷ lệ, đổ từng ít một trên <b>máy rung</b>.', 'labo', [('may', L, 'happy', 'laugh'), ('tc', R, 'happy', 'laugh')], [(0, 'Để tôi rung cho chảy!'), (1, 'Đặc mà vẫn chảy đều!')])]),
21: ('Một lớp mỏng là đủ', [
 ('Bé 3 tuổi có nguy cơ sâu răng, cần <b>fluor tại chỗ</b>.', 'phong', [('gel', L, 'happy', 'laugh'), ('be', R, 'big', 'o')], [(0, 'Một máng đầy, ngậm 4 phút nhé!'), (1, 'Con lỡ nuốt thì sao?')]),
 ('Gel dùng lượng nhiều, trẻ nhỏ <b>dễ nuốt</b>.', 'phong', [('bs', L, 'open', 'flat'), ('gel', R, 'flat', 'sad')], [(0, 'Dưới 6 tuổi thì không dùng gel.'), (1, 'Vậy hẹn bé vài năm nữa.')]),
 ('Vecni: lượng rất ít và <b>dính vào răng</b>.', 'mieng', [('vec', L, 'happy', 'smile'), ('rang', R, 'happy', 'laugh')], [(0, 'Tôi đậm đặc, nhưng chỉ quét một lớp mỏng.'), (1, 'Dính chặt vào tôi rồi!')]),
 ('Bôi lại mỗi <b>3–6 tháng</b>, tùy nguy cơ sâu răng.', 'phong', [('be', L, 'happy', 'laugh'), ('bs', R, 'happy', 'smile')], [(0, 'Xong rồi hả? Nhanh ghê!'), (1, 'Tối nay khoan chải răng nha.')])]),
}
if __name__ == '__main__':
    O = D + '/out/tr'; os.makedirs(O, exist_ok=True); ns = [int(a) for a in sys.argv[1:]] or list(T)
    for n in ns: open(f'{O}/{n}.html', 'w', encoding='utf8').write(trang(*T[n]).replace('#1f5f8b', '#0F6E66'))
    subprocess.run(['node', '/home/claude/work261/tr4.js', O] + [str(n) for n in ns], check=True, cwd='/home/claude/work261')
