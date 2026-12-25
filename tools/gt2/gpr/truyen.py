# Truyện 4 khung của giáo trình Giải phẫu răng (tái bản lần 2)
MAU = '#3B4A9E'
N = lambda t, x, y, s, mat='cuoi', mieng='noi', tay='xuoi', **k: (t, x, y - .055, s * .93, dict(mat=mat, mieng=mieng, tay=tay, **k))
L = lambda t, x, y, s, mat='cuoi', mieng='noi', tay=None, **k: (t, x, min(y, .6) if t in ('lcau', 'nanh') else y, s * .94, dict(mat=mat, mieng=mieng, tay=tay, **k))
o = lambda x, y, n=2: dict(o=(x, y), n=n)
A, B = .25, .77
def NN(a, b): return [N(a[0], A, .8, .64, *a[1:]), N(b[0], B, .8, .64, *b[1:])]
def LL(a, b): return [L(a[0], .27, *a[1:-1], nhan=a[-1]) if a[-1] else L(a[0], .27, *a[1:-1]), L(b[0], .74, *b[1:-1], nhan=b[-1]) if b[-1] else L(b[0], .74, *b[1:-1])]
def D2(x, y): return [(0, x), (1, y)]
def GT(boi, ai, nghe, loi, tay='chi'): return dict(boi=boi, nv=NN((ai, 'cuoi', 'noi', tay), (nghe, 'to', 'o')), noi=[(0, loi, o(.42, .15))])
TR = {
 1: ('Bên phải của ai?', [
  dict(boi='pk1', nv=NN(('men', 'nham', 'noi', 'cam2'), ('ship', 'lolang', 'o', 'omma')), noi=D2('Phiếu ghi nhổ răng 46. Đây rồi, bên phải nè!', 'Ủa, bên đó đâu có đau em?')),
  dict(boi='cung', nv=LL(('rang', .58, .64, 'soc', 'o', 'len', 'răng 36'), ('rang', .58, .64, 'xiet', 'meo', None, 'răng 46')), noi=D2('Khoan khoan! Tui lành mà!', 'Tui ở bên này nè, đau quá trời.')),
  GT(LAMN, 'tuy', 'men', 'Phải, trái là tính theo người bệnh. Em ngồi đối diện thì ngược lại đó.'),
  dict(boi='pk2', nv=NN(('men', 'cuoi', 'noi', 'omdau'), ('ship', 'cuoi', 'cuoito')), noi=D2('Em xin lỗi! Từ giờ em đọc số, chỉ răng, coi phim đủ ba bước.', 'Ừa, em giao hàng mà sai nhà là anh la đó!'))]),
 2: ('Phòng nào làm việc nấy', [
  dict(boi='pk1', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('tuy', 'thuong', 'mim', 'khoanh')), noi=D2('Em trám xong rồi cô, mặt nhai láng o luôn!', 'Láng quá, múi với rãnh đâu em?')),
  dict(boi='cung', nv=LL(('mui', .6, .78, 'gian', 'noi', 'chong', 'múi răng'), ('rang', .58, .62, 'lolang', 'meo', None, 'răng đối diện')), noi=D2('Hết múi thì lấy gì nghiền?', 'Đồ ăn kẹt lại, tui đè hoài hổng nát.')),
  GT(XANHN, 'tuy', 'men', 'Múi để nghiền, rãnh cho đồ ăn thoát, gờ bên chặn không cho rớt vô kẽ.'),
  dict(boi='pk2', nv=NN(('men', 'liec', 'noi', 'suynghi'), ('nga', 'cuoi', 'cuoito')), noi=D2('Vậy mặt nhai giống cái nhà, phòng nào việc nấy.', 'Còn ông vừa đập hết vách nhà người ta!'))]),
 3: ('Đoán răng', [
  dict(boi='lop', nv=NN(('nga', 'cuoi', 'noi', 'chi'), ('men', 'nham', 'noi', 'khoanh')), noi=D2('Đố Men, răng này là răng số mấy?', 'Răng 24. Tui nhìn là biết!')),
  dict(boi='ban', nv=[L('cnho', .5, .58, .8, 'liec', 'noi', 'chong')], noi=[(0, 'Nhìn chưa tới một giây mà dám phán.', o(.5, .14))]),
  GT(KEM, 'nga', 'men', 'Hai múi cân nhau, mặt gần lõm: cối nhỏ 1 trên. Mặt gần quay bên này nên là 14.'),
  dict(boi='lop', nv=NN(('men', 'cuoi', 'noi', 'omdau'), ('nga', 'nham', 'cuoito')), noi=D2('Thì tui cũng đúng được số 4 rồi.', 'Đúng số nhà mà sai đường, coi như lạc.'))]),
 4: ('Đứng giữa hai bên', [
  dict(boi='cung', nv=[L('co', .24, .56, .62, 'gian', 'noi', 'day', mau='#F0B08F', nhan='môi má'), L('cua', .5, .6, .62, 'lolang', 'mim', nhan='răng'), L('co', .76, .56, .62, 'gian', 'noi', 'day', mau='#E98A94', nhan='lưỡi')], noi=[(0, 'Vô trong!', o(.2, .14)), (2, 'Ra ngoài!', o(.8, .14))]),
  dict(boi='cung', nv=[L('cua', .5, .6, .74, 'lim', 'cuoi', nhan='răng')], noi=[(0, 'Hai bên cứ đẩy đều đều vậy là tui đứng yên.', o(.5, .14))]),
  GT(LAMN, 'tuy', 'nga', 'Chỗ đó gọi là khoảng trung hòa. Một bên mạnh hơn là răng chạy liền.'),
  dict(boi='pk2', nv=NN(('nga', 'cuoi', 'noi', 'gio2'), ('be', 'to', 'noi', 'omma')), noi=D2('Vậy nên Na đừng mút tay nữa nha!', 'Dạ… mà mút kẹo thì sao dì?'))]),
 5: ('Ai giữ nhà, ai mở cửa', [
  dict(boi='cung', nv=LL(('mui', .6, .74, 'nham', 'noi', 'chong', 'múi chịu'), ('mui', .6, .7, 'cuoi', 'noi', 'chi', 'múi hướng dẫn')), noi=D2('Tui giữ chiều cao cho cả nhà.', 'Còn tui mở đường lúc hàm trượt.')),
  dict(boi='pk1', nv=NN(('men', 'cuoi', 'noi', 'cam2'), ('nga', 'to', 'o', 'chingang')), noi=D2('Răng 36 cộm hả? Mài cái đỉnh múi ngoài là xong!', 'Ê, múi đó là múi chịu mà!')),
  GT(XANHN, 'tuy', 'men', 'Hạ múi chịu là mất chỗ tựa. Mài sườn thôi, chừa đỉnh múi lại.'),
  dict(boi='pk2', nv=NN(('men', 'cuoi', 'noi', 'suynghi'), ('nga', 'liec', 'noi', 'khoanh')), noi=D2('Dưới ngoài, trên trong là múi chịu. Tui thuộc rồi!', 'Hồi nãy ông cũng nói câu đó.'))]),
 6: ('Bậc thềm so le', [
  dict(boi='quan', nv=NN(('bay', 'lolang', 'noi', 'omma'), ('men', 'to', 'o')), noi=D2('Từ bữa trám tới giờ ăn gì cũng dính ngay chỗ đó.', 'Con trám khít rồi mà chú!')),
  dict(boi='cung', nv=LL(('rang', .56, .62, 'nham', 'cuoi', None, 'gờ cao'), ('rang', .64, .62, 'xiet', 'meo', 'len', 'gờ thấp')), noi=D2('Đồ ăn từ tui trượt xuống ông hết á!', 'Trời ơi, cái kẽ của tui!')),
  GT(LAMN, 'tuy', 'men', 'Tiếp điểm chặt mà hai gờ bên lệch bậc thì múi đối diện vẫn chêm đồ ăn xuống.'),
  dict(boi='pk1', nv=NN(('bay', 'cuoi', 'cuoito', 'gio2'), ('men', 'cuoi', 'noi')), noi=D2('Bằng rồi, hết dính! Tui bớt được mớ tăm.', 'Dạ, chú đổi qua chỉ nha khoa luôn nha!'))]),
 7: ('Hai anh em không giống nhau', [
  dict(boi='pk1', nv=NN(('men', 'nham', 'noi', 'gio2'), ('nga', 'liec', 'noi', 'chong')), noi=D2('Đắp xong răng 11 rồi, góc nào cũng vuông vức!', 'Sao nhìn như răng 21 đi lạc vậy?')),
  dict(boi='cung', nv=LL(('cua', .6, .74, 'gian', 'noi', 'chong', 'răng 11'), ('cua', .6, .74, 'lim', 'cuoi', None, 'răng 21')), noi=D2('Góc xa của tui phải tròn chớ!', 'Nhìn tui mà làm nè.')),
  GT(KEM, 'nga', 'men', 'Góc gần vuông, góc xa tròn, tiếp điểm xa thấp hơn về phía cổ răng.'),
  dict(boi='pk2', nv=NN(('men', 'cuoi', 'noi', 'omdau'), ('nga', 'cuoi', 'cuoito')), noi=D2('Có xíu xiu mà nhìn khác hẳn ha!', 'Răng cửa mà, xa hai thước người ta cũng thấy.'))]),
 8: ('Người dẫn đường', [
  dict(boi='cung', nv=LL(('rang', .58, .62, 'lolang', 'meo', None, 'răng cối'), ('nanh', .6, .72, 'nham', 'noi', 'chong', 'răng nanh')), noi=D2('Hàm sắp trượt qua bên rồi, sợ quá!', 'Để đó tui dẫn, chân tui dài.')),
  dict(boi='cung', nv=LL(('rang', .58, .62, 'cuoi', 'cuoito', 'len', 'răng cối'), ('nanh', .6, .72, 'xiet', 'nghien', None, 'răng nanh')), noi=D2('Ủa, tui hở lên rồi, khỏe re!', 'Ừ, một mình tui chịu được.')),
  GT(LAMN, 'tuy', 'men', 'Răng nanh chân dài, xa khớp nên lực nhẹ hơn. Nhờ nó mà răng sau khỏi bị lực ngang.'),
  dict(boi='lop', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('nga', 'liec', 'noi')), noi=D2('Giống lớp trưởng: đi đầu, chịu trận, ai cũng nhờ!', 'Vậy mai Men làm lớp trưởng nha.'))]),
 9: ('Sinh đôi khác tính', [
  dict(boi='ban', nv=LL(('haichan', .58, .74, 'nham', 'noi', 'chi', 'răng 14'), ('cnho', .58, .7, 'cuoi', 'noi', None, 'răng 15')), noi=D2('Tui là số 4 nha!', 'Tui là số 5, đừng lộn.')),
  dict(boi='lop', nv=NN(('men', 'soc', 'o', 'omdau'), ('nga', 'cuoi', 'noi', 'chi')), noi=D2('Trời, y chang nhau, sao biết?', 'Nhìn mặt gần coi có lõm hông.')),
  GT(XANHN, 'nga', 'men', 'Răng 14: mặt gần lõm, rãnh giữa dài, hay có hai chân. Răng 15 thì tròn trịa, một chân.'),
  dict(boi='ban', nv=LL(('haichan', .6, .74, 'gian', 'noi', 'chong', 'răng 14'), ('cnho', .6, .7, 'lim', 'cuoito', None, 'răng 15')), noi=D2('Tui có má lúm mà không ai khen!', 'Má lúm của ông toàn giữ mảng bám.'))]),
 10: ('Ba chân mà bốn ống', [
  dict(boi='pk1', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('tuy', 'thuong', 'noi', 'khoanh')), noi=D2('Răng 26 ba chân, em tìm đủ ba ống rồi cô!', 'Coi kỹ lại chân gần ngoài đi em.')),
  dict(boi='tuy', nv=LL(('ongtuyr', .56, .74, 'nham', 'cuoi', None, 'ống chính'), ('ongtuyr', .58, .56, 'khoc', 'noi', 'len', 'MB2')), noi=D2('Đủ hết rồi đó bác sĩ, trám đi!', 'Còn con nữa mà, đừng bỏ con!')),
  GT(LAMN, 'tuy', 'men', 'Chân gần ngoài hay có hai ống. Bỏ sót ống nhỏ đó là vài tháng sau đau lại.'),
  dict(boi='pk2', nv=NN(('men', 'xiet', 'noi', 'cam2'), ('tuy', 'cuoi', 'cuoito')), noi=D2('Thấy rồi cô ơi, nhỏ như sợi tóc!', 'Nhỏ vậy chớ đủ sức làm em mất ngủ đó.'))]),
 11: ('Đếm rãnh cho lẹ', [
  dict(boi='lop', nv=NN(('nga', 'cuoi', 'noi', 'chi'), ('men', 'lolang', 'o', 'suynghi')), noi=D2('Mười giây! Răng 6 hay răng 7 dưới?', 'Đếm múi… một, hai, ba…')),
  dict(boi='ban', nv=LL(('rang', .58, .64, 'nham', 'noi', 'chong', 'răng 46'), ('rang', .58, .6, 'cuoi', 'noi', None, 'răng 47')), noi=D2('Mặt ngoài tui có hai rãnh.', 'Còn tui có một rãnh thôi.')),
  GT(KEM, 'nga', 'men', 'Khỏi đếm múi. Nhìn mặt ngoài: hai rãnh là răng 6, một rãnh là răng 7.'),
  dict(boi='lop', nv=NN(('men', 'cuoi', 'cuoito', 'gio2'), ('nga', 'liec', 'noi', 'khoanh')), noi=D2('Dễ ẹc! Vậy răng 8 thì mấy rãnh?', 'Răng 8 thì nó thích sao nó mọc vậy.'))]),
 12: ('Rồi cũng thay mà', [
  dict(boi='pk1', nv=NN(('tu', 'cuoi', 'noi', 'gio2'), ('nga', 'lolang', 'noi')), noi=D2('Răng sữa của cháu cô mà, sâu thì nhổ đại đi con.', 'Răng này mười một tuổi mới thay lận cô.')),
  dict(boi='cung', nv=LL(('rang', .58, .56, 'khoc', 'meo', 'chao', 'cối sữa'), ('rang', .58, .66, 'nham', 'cuoi', 'day', 'răng 6')), noi=D2('Tui đi sớm quá, ai giữ chỗ đây?', 'Để tui nhích lên, rộng rãi quá!')),
  GT(LAMN, 'nga', 'tu', 'Mất răng cối sữa sớm là răng 6 trượt tới. Răng thay mọc lên hết chỗ.'),
  dict(boi='pk2', nv=NN(('tu', 'soc', 'noi', 'omdau'), ('be', 'cuoi', 'cuoito', 'gio2')), noi=D2('Vậy chữa, chữa liền! Nhổ một cái mà tốn tiền niềng thì chết.', 'Con đánh răng kỹ mà cô Tư!'))]),
 13: ('Cái răng to nhất', [
  dict(boi='pk1', nv=NN(('men', 'cuoi', 'noi', 'cam2'), ('be', 'soc', 'mim', 'omma')), noi=D2('Nhổ răng 75. Chắc cái trong cùng to nhất đây.', 'Ưm ưm…')),
  dict(boi='cung', nv=LL(('rang', .6, .54, 'liec', 'noi', 'chi', 'răng 75'), ('rang', .58, .68, 'soc', 'o', 'len', 'răng 36')), noi=D2('Tui đây nè, đứng kế bên á!', 'Đừng đụng tui, tui xài cả đời đó!')),
  GT(XANHN, 'nga', 'men', 'Đếm từ giữa ra: 71, 72, 73, 74, 75. Cái thứ sáu là răng vĩnh viễn rồi.'),
  dict(boi='pk2', nv=NN(('men', 'xiet', 'meo', 'omdau'), ('be', 'cuoi', 'noi', 'chi')), noi=D2('Hú hồn. Xém nữa nhổ lộn răng 6!', 'Con đếm được tới một trăm, để con đếm cho.'))]),
 14: ('Múi tới sau', [
  dict(boi='ban', nv=[L('rtren', .5, .56, .7, 'cuoi', 'noi', nhan='răng cối lớn trên')], noi=[(0, 'Hồi xưa tui có ba múi à.', o(.5, .13))]),
  dict(boi=KEM, nv=LL(('mui', .6, .76, 'nham', 'noi', 'chong', 'ba múi cũ'), ('mui', .62, .56, 'cuoi', 'noi', 'chao', 'múi xa trong')), noi=D2('Ai mới dọn tới vậy?', 'Dạ, em chào mấy anh, em tới sau.')),
  GT(LAMN, 'tuy', 'nga', 'Múi xa trong có sau cùng nên cũng dễ mất trước. Răng 7, răng 8 hay thiếu nó.'),
  dict(boi='lop', nv=NN(('men', 'lolang', 'noi', 'omdau'), ('nga', 'cuoi', 'cuoito')), noi=D2('Giống tui, vô nhóm sau cùng mà hay bị cho ra trước.', 'Tại ông toàn ngủ lúc họp nhóm!'))]),
 15: ('Ước gì là cá mập', [
  dict(boi='quan', nv=NN(('bay', 'lolang', 'noi', 'omma'), ('men', 'cuoi', 'noi')), noi=D2('Phải chi răng tui rụng rồi mọc lại như cá mập.', 'Dạ, cá mập nó thay răng cả đời luôn chú.')),
  dict(boi='dem', nv=LL(('cua', .58, .66, 'nham', 'noi', 'chi', 'răng chuột'), ('nanh', .56, .66, 'cuoi', 'noi', None, 'răng cá mập')), noi=D2('Tui mòn tới đâu mọc tới đó.', 'Tui rụng thì có đứa sau lên thay.')),
  GT(XANHN, 'men', 'bay', 'Còn răng vĩnh viễn của mình có đúng một bộ. Mòn là hết, rụng là hết.'),
  dict(boi='quan', nv=NN(('bay', 'cuoi', 'noi', 'gio2'), ('men', 'to', 'noi')), noi=D2('Vậy thôi tui đi chải răng, khỏi làm cá mập.', 'Chú còn cái nợ cạo vôi tháng trước nữa!'))]),
 16: ('Hàm ngắn, răng đông', [
  dict(boi='dem', nv=LL(('rang', .58, .66, 'nham', 'cuoi', None, 'răng 7'), ('khon', .58, .62, 'xiet', 'meo', 'len', 'răng khôn')), noi=D2('Hết chỗ rồi bạn ơi.', 'Hồi đời ông cố tui còn chỗ mà!')),
  GT(KEM, 'tuy', 'nga', 'Cung hàm mình ngắn và loe ra. Hàm nhỏ lại nhanh hơn răng nên răng khôn hay kẹt.'),
  dict(boi='lop', nv=NN(('nga', 'cuoi', 'noi', 'chi'), ('men', 'suynghi' if 0 else 'liec', 'noi', 'suynghi')), noi=D2('Bù lại răng nanh mình nhỏ, nhai qua lại dễ hơn vượn.', 'Vậy là mình đổi răng khôn lấy cái miệng nhai giỏi.')),
  dict(boi='quan', nv=NN(('men', 'cuoi', 'cuoito', 'an'), ('nga', 'liec', 'noi', 'khoanh')), noi=D2('Đổi vậy quá lời! Cho con thêm chén nữa cô Tư!', 'Ông nhai giỏi thiệt.'))]),
 17: ('Cái võng của răng', [
  dict(boi='pk1', nv=NN(('nga', 'cuoi', 'noi', 'gio2'), ('men', 'to', 'o')), noi=D2('Đeo mắc cài mà răng chạy được, nhờ gì Men biết hông?', 'Nhờ… bác sĩ kéo mạnh?')),
  dict(boi='mieng', nv=[L('rang', .5, .56, .7, 'lim', 'cuoi', nhan='treo bằng dây chằng')], noi=[(0, 'Tui nằm võng, ai đẩy nhẹ là tui đưa.', o(.5, .13))]),
  GT(LAMN, 'tuy', 'men', 'Nhờ dây chằng nha chu. Dây chằng chết thì răng dính vào xương, hết kéo được.'),
  dict(boi='lop', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('nga', 'cuoi', 'cuoito')), noi=D2('Hèn chi răng rơi ra phải cắm lại liền!', 'Đúng rồi, để khô là võng đứt hết dây.'))]),
 18: ('Hồi xưa đâu có nhổ', [
  dict(boi='quan', nv=NN(('tam', 'nham', 'noi', 'chi'), ('ship', 'lolang', 'o', 'omma')), noi=D2('Hồi xưa bà đâu có biết nhổ răng khôn là gì.', 'Con mới bị hẹn nhổ hai cái đó bà Tám.')),
  dict(boi='dem', nv=LL(('rang', .6, .6, 'cuoi', 'noi', None, 'răng xưa'), ('rang', .58, .66, 'nham', 'cuoi', None, 'răng nay')), noi=D2('Tui ăn đồ dai, mòn cả hai bên hông.', 'Tui ăn trà sữa, còn nguyên bề ngang.')),
  GT(KEM, 'nga', 'ship', 'Mòn hai bên thì cung răng ngắn lại, chừa chỗ cho răng khôn. Giờ thì hết chỗ.'),
  dict(boi='quan', nv=NN(('ship', 'cuoi', 'noi', 'gio2'), ('tam', 'cuoi', 'cuoito')), noi=D2('Vậy từ mai con ăn khô mực cho mòn răng!', 'Trễ rồi con, đi nhổ đi.'))]),
 19: ('Chấm tròn giữa răng', [
  dict(boi='pk1', nv=NN(('tu', 'lolang', 'noi'), ('men', 'to', 'o', 'suynghi')), noi=D2('Răng nó đâu có sâu mà sưng nướu vậy con?', 'Dạ, giữa mặt nhai có chấm tròn lạ lắm.')),
  dict(boi='tuy', nv=LL(('mui', .62, .56, 'khoc', 'meo', 'len', 'núm phụ'), ('trum', .6, .6, 'xiet', 'o', None, 'tủy răng')), noi=D2('Tui bị cắn gãy mất rồi!', 'Trời, hở cửa rồi, vi khuẩn vô tới nhà!')),
  GT(LAMN, 'tuy', 'men', 'Đó là núm phụ mặt nhai, người mình hay có. Gãy núm là lộ tủy dù răng không sâu.'),
  dict(boi='pk2', nv=NN(('men', 'cuoi', 'noi', 'chi'), ('be', 'to', 'noi', 'chi')), noi=D2('Mấy răng còn núm, mình bọc composite giữ lại nha.', 'Dạ, giữ cho con cái núm dễ thương đó!'))]),
 20: ('Gọt quá tay', [
  dict(boi='lab', nv=NN(('men', 'xiet', 'noi', 'cam2'), ('nga', 'cuoi', 'mim')), noi=D2('Gọt thêm chút… chút nữa… thêm chút nữa thôi.', '…')),
  dict(boi='ban', nv=[L('cua', .5, .6, .6, 'gian', 'noi', 'chong', mau='#F2EEE4', nhan='răng 11 thạch cao')], noi=[(0, 'Giờ tui thành răng 41 luôn rồi nè!', o(.5, .13))]),
  GT(XANHN, 'nga', 'men', 'Đánh dấu chỗ lồi nhất, gọt từ xa tới gần, chừa dấu đó lại sau cùng.'),
  dict(boi='lab', nv=NN(('men', 'lolang', 'noi', 'omdau'), ('nga', 'liec', 'noi', 'khoanh')), noi=D2('Gọt rồi có cách nào đắp lại hông?', 'Có, qua Bài 21. Còn răng thiệt thì không.'))]),
 21: ('Từng chóp một', [
  dict(boi='lab', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('nga', 'to', 'o')), noi=D2('Tui đắp xong nguyên cái mặt nhai một lần luôn!', 'Có thử khớp chưa đó?')),
  dict(boi='ban', nv=[L('gkh', .5, .56, .84, 'xiet', 'meo', 'len', nhan='giá khớp')], noi=[(0, 'Cái múi này cao quá, tui khép hổng được!', o(.5, .13))]),
  GT(KEM, 'tuy', 'men', 'Đặt chóp múi trước, khép thử, trượt thử. Ổn rồi mới đắp tiếp.'),
  dict(boi='lab', nv=NN(('men', 'liec', 'noi', 'cam2'), ('nga', 'cuoi', 'cuoito')), noi=D2('Làm lại lần thứ ba. Lần này từng chóp một.', 'Chậm mà chắc, khỏi có lần thứ tư.'))]),
}
