# Truyện 4 khung của giáo trình Giải phẫu răng – ôn thi hành nghề (khác với truyện của bản tái bản 2)
MAU = '#1F5F8B'
N = lambda t, x, y, s, mat='cuoi', mieng='noi', tay='xuoi', **k: (t, x, y - .055, s * .93, dict(mat=mat, mieng=mieng, tay=tay, **k))
L = lambda t, x, y, s, mat='cuoi', mieng='noi', tay=None, **k: (t, x, min(y, .6) if t in ('lcau', 'nanh') else y, s * .94, dict(mat=mat, mieng=mieng, tay=tay, **k))
o = lambda x, y, n=2: dict(o=(x, y), n=n)
A, B = .25, .77
def NN(a, b): return [N(a[0], A, .8, .64, *a[1:]), N(b[0], B, .8, .64, *b[1:])]
def LL(a, b): return [L(a[0], .27, *a[1:-1], nhan=a[-1]) if a[-1] else L(a[0], .27, *a[1:-1]), L(b[0], .74, *b[1:-1], nhan=b[-1]) if b[-1] else L(b[0], .74, *b[1:-1])]
def D2(x, y): return [(0, x), (1, y)]
def GT(boi, ai, nghe, loi, tay='chi'): return dict(boi=boi, nv=NN((ai, 'cuoi', 'noi', tay), (nghe, 'to', 'o')), noi=[(0, loi, o(.42, .15))])
TR = {
 1: ('Đứng nhầm ghế', [
  dict(boi='pk1', nv=NN(('men', 'cuoi', 'noi', 'cam2'), ('nga', 'to', 'o')), noi=D2('Phiếu ghi nhổ 47. Tui đếm: 45, 46, 47. Đây nè!', 'Khoan, người ta mất một răng rồi mà.')),
  dict(boi='cung', nv=LL(('rang', .58, .64, 'liec', 'cuoi', None, 'răng 47'), ('khon', .58, .62, 'soc', 'noi', 'len', 'răng 48')), noi=D2('Ghế số 6 trống nên tui qua ngồi đỡ.', 'Trời, tui đâu phải 47!')),
  GT(LAMN, 'tuy', 'men', 'Có răng mất thì đừng đếm chỗ đứng. Nhìn số múi, nhìn rãnh, rồi coi lại phim.'),
  dict(boi='pk2', nv=NN(('men', 'lolang', 'noi', 'omdau'), ('nga', 'cuoi', 'noi', 'khoanh')), noi=D2('Bốn múi, rãnh dấu cộng… đúng là 47 ngồi nhầm ghế!', 'Xém nữa ông đuổi nhầm khách rồi đó.'))]),
 2: ('Ba câu hỏi', [
  dict(boi='lop', nv=NN(('nga', 'cuoi', 'noi', 'chi'), ('men', 'nham', 'noi', 'khoanh')), noi=D2('Răng này mòn hết đầu, đố ông biết răng gì.', 'Chóp cong qua phải, vậy là răng bên trái!')),
  dict(boi='ban', nv=[L('nanh', .5, .58, .8, 'liec', 'noi', 'chong')], noi=[(0, 'Mới hỏi có một câu mà đã kết luận rồi hả?', o(.5, .13))]),
  GT(KEM, 'tuy', 'men', 'Hỏi đủ ba câu: nhóm nào, hàm nào, bên nào. Mỗi câu phải có dấu hiệu làm chứng.'),
  dict(boi='lop', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('nga', 'cuoi', 'cuoito')), noi=D2('Chân dài, dẹt, viền gần thẳng: răng nanh dưới!', 'Đó, giờ mới giống người đi thi.'))]),
 3: ('Cái ghế gãy chân', [
  dict(boi='quan', nv=NN(('bay', 'cuoi', 'cuoito', 'gio2'), ('men', 'to', 'o')), noi=D2('Răng chú mẻ miếng nhỏ hà, hổng đau, kệ nó!', 'Chú há con coi mẻ chỗ nào.')),
  dict(boi='cung', nv=LL(('mui', .6, .74, 'xiet', 'meo', 'len', 'múi ngoài 36'), ('rtren', .56, .66, 'soc', 'noi', None, 'răng 26')), noi=D2('Tui gãy rồi, hết đỡ nổi ông.', 'Ơ, vậy là tui tuột xuống à!')),
  GT(LAMN, 'tuy', 'men', 'Múi đó là múi chịu. Mất nó thì răng trên trồi xuống, để lâu là hết chỗ làm.'),
  dict(boi='pk2', nv=NN(('bay', 'lolang', 'noi', 'suynghi'), ('men', 'cuoi', 'noi', 'chi')), noi=D2('Như ghế gãy một chân mà ráng ngồi ha.', 'Dạ, đóng lại chân ghế trước khi chú té!'))]),
 4: ('Tìm chỗ rò', [
  dict(boi='pk1', nv=NN(('tu', 'nham', 'noi', 'omma'), ('men', 'cuoi', 'noi', 'cam2')), noi=D2('Trám xong là thịt dắt hoài, xỉa muốn mòn tăm.', 'Dạ chắc hở, để con trám lại!')),
  dict(boi='pk1', nv=NN(('tuy', 'nghiem', 'noi', 'chi'), ('men', 'to', 'o')), noi=D2('Em đưa chỉ qua thử chưa?', 'Dạ, chỉ kêu cái "tách", chặt lắm cô.')),
  dict(boi='cung', nv=LL(('rang', .56, .62, 'cuoi', 'cuoito', None, 'răng 46'), ('rang', .63, .6, 'lolang', 'noi', 'len', 'răng 45')), noi=D2('Tui đứng cao hơn nè!', 'Tại vậy nên đồ ăn lăn hết xuống kẽ tui.')),
  dict(boi='pk2', nv=NN(('tu', 'cuoi', 'cuoito', 'gio2'), ('men', 'cuoi', 'noi', 'omdau')), noi=D2('Đắp cho hai răng bằng nhau là hết liền ha!', 'Dạ, con xém trám lại cái chỗ đang chặt.'))]),
 5: ('Cái góc tròn', [
  dict(boi='pk1', nv=NN(('ship', 'nham', 'noi', 'omma'), ('men', 'cuoi', 'noi', 'cam2')), noi=D2('Té xe mẻ góc răng cửa, mai anh đám cưới rồi.', 'Anh yên tâm, em đắp vuông đẹp luôn!')),
  dict(boi='cung', nv=LL(('cua', .6, .74, 'lim', 'cuoi', 'chong', 'răng 11'), ('cuato', .6, .66, 'lolang', 'meo', None, 'răng 21')), noi=D2('Góc ngoài của tui tròn tròn nè.', 'Sao của tui vuông như viên gạch?')),
  GT(KEM, 'tuy', 'men', 'Đắp một răng thì nhìn răng bên kia. Góc xa tròn hơn, chỗ chạm cũng thấp hơn.'),
  dict(boi='pk2', nv=NN(('ship', 'cuoi', 'cuoito', 'gio2'), ('men', 'cuoi', 'noi')), noi=D2('Giống y chang răng cũ! Khỏi cười mím môi rồi.', 'Mai anh nhớ đừng khui bia bằng răng nha!'))]),
 6: ('Người đi lạc', [
  dict(boi='pk1', nv=NN(('nga', 'cuoi', 'noi', 'chi'), ('be', 'to', 'noi')), noi=D2('Bé mười tuổi rồi, để dì sờ nướu coi răng nanh nha.', 'Dạ, hai cái luôn hả dì?')),
  dict(boi='cung', nv=LL(('cua', .58, .68, 'soc', 'noi', 'len', 'răng 22'), ('nanh', .6, .66, 'lolang', 'noi', None, 'răng 23')), noi=D2('Ai húc vô chân tui vậy?', 'Tui đi lạc, tối quá hổng thấy đường.')),
  GT(LAMN, 'tuy', 'nga', 'Một bên không phồng thì chụp phim liền. Để trễ, chân răng cửa bên có thể bị tiêu.'),
  dict(boi='pk2', nv=NN(('nga', 'cuoi', 'noi', 'gio2'), ('be', 'cuoi', 'cuoito')), noi=D2('Mình sẽ dẫn răng nanh về đúng chỗ cho con.', 'Nó đi lạc mà hổng gọi mẹ hả dì?'))]),
 7: ('Má lúm khó tính', [
  dict(boi='pk1', nv=NN(('men', 'cuoi', 'noi', 'cam2'), ('nga', 'to', 'o', 'cam2')), noi=D2('Trám mặt gần răng 24 xong, khít khịt!', 'Phim thấy dư một cục ở cổ kìa.')),
  dict(boi='cung', nv=LL(('haichan', .58, .74, 'nham', 'noi', 'chong', 'răng 24'), ('khuon', .58, .66, 'lolang', 'meo', None, 'khuôn phẳng')), noi=D2('Tui có má lúm, ôm sao cho hết!', 'Tui thẳng băng, ôm được có nhiêu đó.')),
  GT(XANHN, 'tuy', 'men', 'Mặt gần răng này lõm. Dùng khuôn cong, chêm cho ôm chỗ lõm rồi hãy trám.'),
  dict(boi='pk2', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('nga', 'liec', 'noi', 'khoanh')), noi=D2('Khuôn cong ôm một cái là hết dư liền!', 'Vậy mà hồi nãy đổ thừa tại răng khó tính.'))]),
 8: ('Đếm lại coi', [
  dict(boi='pk1', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('nga', 'to', 'noi', 'cam2')), noi=D2('Răng 16 ba chân, vậy là ba ống. Xong!', 'Bữa trước ai nói vậy rồi phải làm lại?')),
  dict(boi='tuy', nv=[L('ongtuyr', .3, .56, .66, 'cuoi', 'cuoi', nhan='ống gần ngoài'), L('ongtuyr', .72, .6, .46, 'liec', 'huyt', nhan='ống nhỏ kế bên')], noi=[(1, 'Hổng ai thấy mình, khỏe ghê…', o(.62, .13))]),
  GT(LAMN, 'tuy', 'men', 'Chân gần ngoài dẹt nên hay có thêm ống nhỏ. Soi kỹ theo đường nối tới ống trong.'),
  dict(boi='pk2', nv=NN(('men', 'cuoi', 'noi', 'chi'), ('nga', 'cuoi', 'cuoito')), noi=D2('Thấy rồi! Nó trốn dưới lớp ngà mỏng.', 'Chơi năm mười với nó thì phải đếm tới bốn!'))]),
 9: ('Quên nhìn bên hông', [
  dict(boi='pk1', nv=NN(('men', 'cuoi', 'noi', 'cam2'), ('be', 'to', 'noi')), noi=D2('Mặt nhai láng o, răng bé Na tốt lắm!', 'Mà con uống nước đá ê á chú.')),
  dict(boi='cung', nv=[L('rang', .62, .6, .72, 'khoc', 'noi', 'chi', nhan='răng 36')], noi=[(0, 'Lỗ sâu ở bên hông tui nè, chú nhìn có một phía hà!', o(.4, .14))]),
  GT(XANHN, 'tuy', 'men', 'Răng 6 dưới có hố ở mặt ngoài. Thổi khô, vén má ra rồi hãy nói là tốt.'),
  dict(boi='pk2', nv=NN(('men', 'cuoi', 'noi', 'omdau'), ('be', 'cuoi', 'cuoito', 'gio2')), noi=D2('Chú xin lỗi, chú trám cái hố đó cho con nha.', 'Mẹ nói rửa mặt cũng phải rửa hai bên đó chú!'))]),
 10: ('Răng này của ai?', [
  dict(boi='pk1', nv=NN(('tu', 'nham', 'noi', 'chingang'), ('men', 'to', 'o')), noi=D2('Răng sữa trong cùng của cháu cô sâu, nhổ đi con.', 'Cô ơi, cháu mấy tuổi rồi cô?')),
  dict(boi='cung', nv=LL(('rang', .6, .5, 'cuoi', 'cuoi', None, 'răng 85'), ('rang', .58, .7, 'soc', 'noi', 'len', 'răng 46')), noi=D2('Tui mới là răng sữa nè.', 'Tui ở tới già lận, đừng nhổ tui!')),
  GT(KEM, 'tuy', 'men', 'Sáu tuổi, răng nằm sau răng cối sữa 2 là răng vĩnh viễn. Nhổ là mất luôn.'),
  dict(boi='pk2', nv=NN(('tu', 'soc', 'noi', 'omdau'), ('men', 'cuoi', 'noi')), noi=D2('Trời, nó mọc lén mà hổng ai hay!', 'Dạ, mọc sau lưng nên hay bị tưởng lầm.'))]),
 11: ('Vụ án không dấu vết', [
  dict(boi='pk1', nv=NN(('nga', 'nham', 'noi', 'cam2'), ('men', 'lolang', 'noi', 'suynghi')), noi=D2('Răng 45 sưng mà hổng sâu, hổng té, lạ ghê.', 'Chắc phim chụp nhầm người rồi.')),
  dict(boi='cung', nv=LL(('cnho', .6, .74, 'khoc', 'noi', 'chi', 'răng 45'), ('cnho', .6, .74, 'lolang', 'meo', 'len', 'răng 35')), noi=D2('Tui từng có cái núm trên đầu, gãy mất rồi.', 'Tui còn núm nè, sợ quá!')),
  GT(TIMN, 'tuy', 'nga', 'Trong núm có tủy. Gãy một cái là vi khuẩn đi thẳng vô, răng không sâu vẫn chết tủy.'),
  dict(boi='pk2', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('nga', 'cuoi', 'noi', 'chi')), noi=D2('Phá án rồi! Hung thủ là cái núm bị gãy.', 'Giờ lo bảo vệ nhân chứng răng 35 kìa!'))]),
 12: ('Đôi dép', [
  dict(boi='pk1', nv=NN(('men', 'cuoi', 'noi', 'cam2'), ('nga', 'to', 'noi', 'chi')), noi=D2('Răng 41 có một lỗ thôi, vô trâm nha.', 'Sao cái lỗ nằm lệch ra ngoài vậy?')),
  dict(boi='tuy', nv=LL(('ongtuyr', .56, .66, 'lolang', 'noi', None, 'ống ngoài'), ('ongtuyr', .58, .56, 'lim', 'cuoi', None, 'ống trong')), noi=D2('Ông kia đâu, sao có mình tui?', 'Suỵt, để tui ngủ thêm chút.')),
  GT(LAMN, 'tuy', 'men', 'Lỗ nằm giữa thì một ống. Lỗ lệch một bên là bên kia còn một lỗ nữa.'),
  dict(boi='pk2', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('nga', 'cuoi', 'cuoito')), noi=D2('Như đôi dép: thấy một chiếc lệch là đi tìm chiếc kia!', 'Ừ, đừng có mang một chiếc về nhà.'))]),
 13: ('Trang điểm trước, tắm sau', [
  dict(boi='ban', nv=NN(('men', 'nham', 'noi', 'cam2'), ('nga', 'to', 'o')), noi=D2('Tui khắc rãnh trước cho đẹp đã.', 'Khối còn chưa vuông mà ông?')),
  dict(boi='ban', nv=NN(('men', 'soc', 'o', 'omdau'), ('nga', 'liec', 'noi', 'khoanh')), noi=D2('Ủa, gọt cho vuông là mất hết rãnh rồi!', 'Biết liền.')),
  GT(XANHN, 'tuy', 'men', 'Khối, đường viền, giữ điểm lồi, làm tròn, rồi mới tới rãnh với gờ.'),
  dict(boi='lop', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('nga', 'cuoi', 'cuoito')), noi=D2('Tui vừa trang điểm xong rồi mới đi tắm!', 'Lần sau tắm trước giùm.'))]),
 14: ('Hai cánh cửa', [
  dict(boi='pk1', nv=NN(('nga', 'cuoi', 'noi', 'cam2'), ('ship', 'cuoi', 'noi', 'gio2')), noi=D2('Khe này hai li, anh muốn đóng hết hả?', 'Đóng kín mít luôn đi em!')),
  dict(boi='cung', nv=LL(('cuato', .6, .74, 'lolang', 'meo', None, 'răng 11'), ('cuato', .6, .74, 'soc', 'noi', None, 'răng 21')), noi=D2('Sao tự nhiên tụi mình mập ú vậy?', 'Giống hai cánh cửa tủ quá!')),
  GT(KEM, 'tuy', 'nga', 'Rộng chừng tám phần mười cao là đẹp. Chia bớt khe cho hai răng kế bên.'),
  dict(boi='pk2', nv=NN(('ship', 'cuoi', 'cuoito', 'gio2'), ('nga', 'cuoi', 'noi')), noi=D2('Nhìn tự nhiên ghê, mà khe cũng hết luôn!', 'Dạ, bốn răng chia nhau thì ai cũng vừa.'))]),
 15: ('Đêm trước ngày thi', [
  dict(boi='dem', nv=NN(('men', 'lolang', 'noi', 'omdau'), ('nga', 'cuoi', 'noi')), noi=D2('Ba mươi hai răng, học sao cho hết đây?', 'Ông nhìn cái nào đập vô mắt trước đi.')),
  dict(boi='cung', nv=[L('cnho', .24, .6, .56, 'cuoi', 'noi', 'chi', nhan='răng 14'), L('rang', .5, .58, .56, 'nham', 'cuoi', 'chong', nhan='răng 46'), L('nanh', .77, .58, .54, 'cuoi', 'cuoi', nhan='răng 13')], noi=[(1, 'Mỗi đứa tụi tui có một nét riêng mà!', o(.5, .13))]),
  GT(LAMN, 'tuy', 'men', 'Thuộc nét riêng của từng răng. Gặp đề thì tìm nét đó trước, rồi mới chọn cách làm.'),
  dict(boi='dem', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('nga', 'liec', 'cuoito')), noi=D2('Vậy nét riêng của tui là gì?', 'Học bài lúc mười một giờ đêm.'))]),
}
