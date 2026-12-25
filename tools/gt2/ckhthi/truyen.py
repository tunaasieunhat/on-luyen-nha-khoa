# Truyện 4 khung của giáo trình Cắn khớp học – ôn thi hành nghề (khác với truyện của bản tái bản 2)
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
 1: ('Hai người khiêng một cái bàn', [
  dict(boi='khop', nv=LL(('lcau', .6, .72, 'nham', 'noi', 'chi', 'lồi cầu trái'), ('lcau', .6, .72, 'xiet', 'meo', None, 'lồi cầu phải')), noi=D2('Há ra nè, bước tới một hai!', 'Tui kẹt rồi, bước hổng nổi.')),
  dict(boi='pk1', nv=NN(('ship', 'lolang', 'o', 'omma'), ('men', 'nham', 'noi', 'chi')), noi=D2('Anh há ra sao thấy cằm nó quẹo qua phải?', 'Vậy là khớp trái bị kẹt đó anh!')),
  GT(LAMN, 'tuy', 'men', 'Ngược rồi em. Bên lành bước tới, bên kẹt đứng lại, nên hàm quay về bên kẹt.'),
  dict(boi='pk2', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('nga', 'liec', 'noi', 'khoanh')), noi=D2('Y như hai người khiêng bàn, một người đứng lại!', 'Ừ, mà ông hay là cái người đứng lại đó.'))]),
 2: ('Hẹn nhau ở đâu?', [
  dict(boi='lop', nv=NN(('men', 'nham', 'noi', 'gio2'), ('nga', 'to', 'o', 'chingang')), noi=D2('Câu này dễ: cứ cắn khít là lấy làm mốc!', 'Người ta mất hết răng, lấy gì cắn khít?')),
  dict(boi='khop', nv=LL(('lcau', .6, .72, 'cuoi', 'noi', 'chong', 'lồi cầu'), ('rang', .58, .56, 'lolang', 'meo', None, 'răng')), noi=D2('Răng đi hết thì tui vẫn còn đây.', 'Tui mòn, tui đổi chỗ hoài à.')),
  GT(XANHN, 'tuy', 'men', 'Răng còn vững thì theo răng. Mất răng, làm lại cả hàm thì theo khớp.'),
  dict(boi='lop', nv=NN(('men', 'cuoi', 'noi', 'suynghi'), ('nga', 'cuoi', 'cuoito')), noi=D2('Như hẹn nhau vậy: quán còn mở thì ra quán.', 'Quán dẹp rồi thì hẹn ở nhà cho chắc!'))]),
 3: ('Xấu mà khỏe', [
  dict(boi='pk1', nv=NN(('bay', 'cuoi', 'cuoito', 'gio2'), ('men', 'soc', 'o', 'omma')), noi=D2('Răng tui lộn xộn vầy mà ăn mía sáu chục năm!', 'Chú ơi, vầy phải chỉnh lại hết rồi!')),
  dict(boi='cung', nv=LL(('rang', .6, .6, 'cuoi', 'noi', 'chong', 'răng lệch'), ('co', .56, .62, 'lim', 'cuoi', None, 'cơ nhai')), noi=D2('Tui đứng hơi xéo, chớ hổng lung lay.', 'Tui cũng khỏe re, có mỏi gì đâu.')),
  GT(KEM, 'tuy', 'men', 'Không đau, không lung lay thì khớp cắn vậy là ổn. Mình theo dõi thôi.'),
  dict(boi='pk2', nv=NN(('bay', 'cuoi', 'cuoito', 'gio2'), ('men', 'lolang', 'meo', 'omdau')), noi=D2('Thấy chưa, răng tui xấu mà nết tốt!', 'Dạ, còn con suýt chữa cho người đang khỏe.'))]),
 4: ('Giữ chỗ', [
  dict(boi='pk1', nv=NN(('be', 'khoc', 'noi', 'omma'), ('men', 'cuoi', 'noi', 'gio2')), noi=D2('Răng con nhổ rồi, có mọc lại hông chú?', 'Có chớ, răng mới đang ở dưới đó Na.')),
  dict(boi='cung', nv=LL(('rang', .6, .64, 'liec', 'cuoi', 'chi', 'răng 36'), ('cnho', .66, .5, 'soc', 'o', 'len', 'răng 35')), noi=D2('Ủa, chỗ này trống hả? Tui nhích qua nha.', 'Ê ê, chỗ đó của tui mà!')),
  GT(LAMN, 'tuy', 'men', 'Mất răng sữa đó sớm là răng 36 đi tới liền. Phải đặt khí cụ giữ khoảng.'),
  dict(boi='pk2', nv=NN(('be', 'to', 'noi', 'gio2'), ('men', 'cuoi', 'cuoito')), noi=D2('Giống con để cái cặp giữ ghế cho bạn Bi!', 'Đúng rồi, mà con nhớ đừng làm mất cái cặp!'))]),
 5: ('Người vắng mặt trong hình', [
  dict(boi='pk1', nv=NN(('nga', 'cuoi', 'noi', 'cam2'), ('ship', 'lolang', 'noi', 'omma')), noi=D2('Phim toàn cảnh của anh bình thường nha.', 'Vậy sao há ra nó cứ kêu "cụp"?')),
  dict(boi='khop', nv=LL(('lcau', .6, .72, 'cuoi', 'cuoi', 'chong', 'lồi cầu'), ('dia', .56, .66, 'khoc', 'noi', 'len', 'đĩa khớp')), noi=D2('Chụp hình nè, tui lên hình đẹp lắm!', 'Có tui nữa mà hổng ai thấy hết!')),
  GT(TIMN, 'tuy', 'nga', 'Phim đó chỉ thấy xương. Đĩa khớp là mô mềm, muốn thấy phải chụp MRI.'),
  dict(boi='pk2', nv=NN(('ship', 'cuoi', 'noi', 'gio2'), ('nga', 'nham', 'noi', 'khoanh')), noi=D2('Vậy chụp MRI luôn cho chắc em ơi!', 'Anh không đau, há tốt. Chụp cũng có đổi gì đâu anh.'))]),
 6: ('Cộm lúc nào?', [
  dict(boi='pk1', nv=NN(('tu', 'nham', 'noi', 'omma'), ('men', 'cuoi', 'noi', 'cam2')), noi=D2('Cái răng mới này nó cấn cấn sao á con.', 'Dạ để con mài liền cho cô!')),
  dict(boi='pk1', nv=NN(('tuy', 'nghiem', 'noi', 'chi'), ('men', 'soc', 'o', 'suynghi')), noi=D2('Khoan. Em hỏi cô cấn lúc nào chưa?', 'Dạ… chưa cô.')),
  dict(boi='cung', nv=LL(('gcan', .58, .74, 'cuoi', 'noi', 'chi', 'giấy cắn'), ('rang', .6, .6, 'lolang', 'meo', None, 'răng 27')), noi=D2('Cắn thẳng thì êm ru nè.', 'Đưa hàm qua bên kia mới đụng tui.')),
  dict(boi='pk2', nv=NN(('tu', 'cuoi', 'cuoito', 'gio2'), ('men', 'cuoi', 'noi', 'omdau')), noi=D2('Hết cấn rồi! Mài có chút xíu hà.', 'Dạ, hỏi đúng thì mài ít, cô ơi!'))]),
 7: ('Hết kêu', [
  dict(boi='quan', nv=NN(('ship', 'cuoi', 'cuoito', 'gio2'), ('nga', 'to', 'o')), noi=D2('Khớp anh hết kêu rồi em, tự khỏi luôn!', 'Vậy anh há lớn cho em coi thử.')),
  dict(boi='quan', nv=NN(('ship', 'soc', 'o', 'omma'), ('nga', 'lolang', 'noi', 'chi')), noi=D2('Ơ… sao há có hai ngón tay à?', 'Mới hai mươi tám milimet. Đi khám liền anh!')),
  dict(boi='khop', nv=LL(('dia', .56, .66, 'xiet', 'meo', 'len', 'đĩa khớp'), ('lcau', .6, .72, 'gian', 'noi', 'day', 'lồi cầu')), noi=D2('Tui kẹt đằng trước, hổng về được.', 'Ông chặn vầy sao tui bước tới?')),
  dict(boi='pk2', nv=NN(('ship', 'lolang', 'noi', 'omdau'), ('tuy', 'cuoi', 'noi', 'gio2')), noi=D2('Vậy im lặng cũng chưa chắc là yên hả cô?', 'Ừ, mà đa số đỡ dần nếu tập đúng, anh đừng lo.'))]),
 8: ('Bắt nhầm người', [
  dict(boi='pk1', nv=NN(('tu', 'nham', 'noi', 'omma'), ('men', 'cuoi', 'noi', 'cam2')), noi=D2('Nó đau ngay cái răng này, lấy tủy giùm cô đi!', 'Dạ, để con thử răng trước đã.')),
  dict(boi='cung', nv=LL(('rang', .58, .62, 'khoc', 'noi', 'len', 'răng 16'), ('co', .56, .62, 'liec', 'huyt', None, 'cơ cắn')), noi=D2('Thử lạnh, gõ, chụp phim, tui bình thường hết!', 'Tui đâu có biết gì đâu ta…')),
  dict(boi='pk1', nv=NN(('men', 'nham', 'noi', 'chi'), ('tu', 'soc', 'noi', 'omma')), noi=D2('Con ấn chỗ cơ này, cô thấy sao?', 'Trời đất, đúng y cái đau răng đó con!')),
  dict(boi='pk2', nv=NN(('tu', 'cuoi', 'cuoito', 'gio2'), ('men', 'cuoi', 'noi', 'khoanh')), noi=D2('Hú hồn, xém chút oan cho cái răng!', 'Dạ, thủ phạm là cơ, răng chỉ đứng gần thôi.'))]),
 9: ('Xuống rồi mới ra sau', [
  dict(boi='quan', nv=NN(('bay', 'soc', 'o', 'suynghi'), ('ship', 'soc', 'noi', 'omdau')), noi=D2('Ơ… ơ… ơ…', 'Chú Bảy ngáp cái rồi ngậm hổng lại kìa!')),
  dict(boi='khop', nv=[L('lcau', .7, .6, .7, 'xiet', 'meo', 'len', nhan='lồi cầu')], noi=[(0, 'Tui trượt qua gờ rồi, kẹt luôn ở đằng trước!', o(.42, .14))]),
  GT(LAMN, 'tuy', 'men', 'Ấn xuống cho qua khỏi gờ, rồi mới đẩy ra sau. Đẩy thẳng ra sau là không vô đâu.'),
  dict(boi='pk2', nv=NN(('bay', 'cuoi', 'cuoito', 'gio2'), ('men', 'cuoi', 'noi')), noi=D2('Ngậm lại được rồi! Mừng muốn ngáp cái nữa.', 'Đừng chú! Có ngáp thì đỡ cằm giùm con!'))]),
 10: ('Cái chấm tròn', [
  dict(boi='lop', nv=NN(('tuy', 'cuoi', 'noi', 'gio2'), ('men', 'nham', 'noi', 'khoanh')), noi=D2('Em có siết răng ban ngày không?', 'Dạ không bao giờ luôn cô!')),
  dict(boi='lab', nv=[N('men', .3, .8, .64, 'nham', 'nghien', 'cam2')], noi=[(0, 'Cô dặn dán chấm tròn, hễ thấy là coi răng có chạm hông.', o(.58, .15))]),
  dict(boi='lab', nv=NN(('men', 'soc', 'o', 'omma'), ('nga', 'cuoi', 'noi', 'chi')), noi=D2('Trời, lần nào nhìn cũng đang cắn cứng ngắc!', 'Vậy là bắt được rồi đó.')),
  dict(boi='lop', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('nga', 'liec', 'cuoito')), noi=D2('Giờ tui môi khép, răng hở, nhẹ cả đầu!', 'Dán thêm chấm nữa để nhớ nộp bài đi!'))]),
 11: ('Cái máng cũng tái khám', [
  dict(boi='pk1', nv=NN(('tu', 'cuoi', 'noi', 'gio2'), ('nga', 'cuoi', 'noi', 'cam2')), noi=D2('Đeo máng hai tuần, sáng dậy đỡ mỏi hẳn.', 'Dạ, để con kiểm lại cái máng nha cô.')),
  dict(boi='cung', nv=LL(('mang', .54, .62, 'lolang', 'meo', None, 'máng nhai'), ('rang', .6, .6, 'xiet', 'meo', 'len', 'răng 17')), noi=D2('Có mình tui với răng 17 gánh à.', 'Mấy đứa kia đâu hết trơn rồi?')),
  GT(XANHN, 'tuy', 'nga', 'Cơ giãn ra thì hàm về chỗ khác. Phải chỉnh máng lại cho các răng chạm đều.'),
  dict(boi='pk2', nv=NN(('tu', 'cuoi', 'cuoito', 'gio2'), ('nga', 'cuoi', 'noi')), noi=D2('Tưởng hết đau là khỏi tái khám chớ!', 'Dạ, hết đau mới là lúc chỉnh cho vừa đó cô.'))]),
 12: ('Khoan, đừng khoan', [
  dict(boi='pk1', nv=NN(('tu', 'nham', 'noi', 'omma'), ('men', 'cuoi', 'noi', 'cam2')), noi=D2('Khớp cô đau, mà răng bên này tự nhiên cấn.', 'Dạ, con mài chỗ cấn là hết liền!')),
  dict(boi='khop', nv=LL(('lcau', .6, .72, 'khoc', 'noi', 'len', 'lồi cầu'), ('rang', .6, .56, 'soc', 'o', None, 'răng 26')), noi=D2('Tui đang sưng nên đứng lệch xíu.', 'Vậy mà ổng đòi mài tui!')),
  GT(LAMN, 'tuy', 'men', 'Khớp đang viêm thì chỗ cấn là tạm. Trị khớp êm trước, hai tuần sau coi lại.'),
  dict(boi='pk2', nv=NN(('tu', 'cuoi', 'cuoito', 'gio2'), ('men', 'cuoi', 'noi', 'omdau')), noi=D2('Hết đau, răng cũng hết cấn luôn con!', 'Dạ, may mà con khoan, chưa kịp khoan.'))]),
 13: ('Máy xịn, số sai', [
  dict(boi='lab', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('nga', 'to', 'o')), noi=D2('Có giá khớp xịn rồi, khỏi lo gì nữa!', 'Khóa cắn ông ghi mấy lần vậy?')),
  dict(boi='ban', nv=[L('gkh', .5, .56, .74, 'lolang', 'noi', nhan='giá khớp')], noi=[(0, 'Tui chỉ biết làm theo cái mà người ta đưa.', o(.5, .13))]),
  GT(KEM, 'tuy', 'men', 'Cơ chưa giãn, khóa cắn dày, mẫu còn bọt. Vô máy nào cũng ra sai như nhau.'),
  dict(boi='lab', nv=NN(('men', 'lolang', 'noi', 'omdau'), ('nga', 'cuoi', 'cuoito')), noi=D2('Giống chỉ đường sai cho xe hơi đời mới ha.', 'Ừ, chạy êm lắm, mà êm tới nhầm tỉnh!'))]),
 14: ('Ai giữ cái mão?', [
  dict(boi='pk1', nv=NN(('men', 'nham', 'noi', 'cam2'), ('nga', 'to', 'noi', 'chingang')), noi=D2('Mão cao quá, tui mài mặt nhai nha!', 'Khoan, bờ mão đang hở kìa.')),
  dict(boi='cung', nv=[L('rang', .2, .6, .54, 'cuoi', 'cuoi', nhan='răng 35'), L('rang', .5, .5, .58, 'xiet', 'noi', 'len', tram='mao', nhan='mão 36'), L('rang', .8, .6, .54, 'gian', 'mim', nhan='răng 37')], noi=[(1, 'Tui bị kẹt bên hông, xuống hổng hết!', o(.5, .13))]),
  GT(LAMN, 'tuy', 'men', 'Kiểm chỗ chạm hai bên trước, rồi tới bờ mão. Mặt nhai để coi sau.'),
  dict(boi='pk2', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('nga', 'liec', 'noi', 'khoanh')), noi=D2('Mài bên hông có xíu là xuống êm, hết cộm!', 'Mém nữa ông cắt đầu người ta cho vừa cửa.'))]),
 15: ('Bước tiếp theo', [
  dict(boi='lop', nv=NN(('men', 'nham', 'noi', 'chi'), ('nga', 'to', 'noi')), noi=D2('Đề hỏi làm gì tiếp, tui chọn mổ!', 'Người ta mới đau có ba ngày à ông.')),
  dict(boi='lop', nv=NN(('men', 'soc', 'o', 'omdau'), ('nga', 'cuoi', 'noi', 'chi')), noi=D2('Chọn cái to nhất cho chắc ăn mà!', 'Coi có gì nguy hiểm hông trước đã.')),
  GT(XANHN, 'tuy', 'men', 'Tìm dấu nguy hiểm trước. Không có thì chọn cách nhẹ, dừng lại được, rồi hẹn coi lại.'),
  dict(boi='quan', nv=NN(('men', 'cuoi', 'noi', 'gio2'), ('nga', 'cuoi', 'cuoito')), noi=D2('Vậy đói bụng thì bước tiếp theo là ăn chè!', 'Nhẹ nhàng, dừng lại được. Duyệt!'))]),
}
