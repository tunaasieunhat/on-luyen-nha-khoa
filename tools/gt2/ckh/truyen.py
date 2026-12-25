# Truyện 4 khung của giáo trình Cắn khớp học (tái bản lần 2)
MAU = '#7A4A1F'
N = lambda t, x, y, s, mat='cuoi', mieng='noi', tay='xuoi', **k: (t, x, y - .055, s * .93, dict(mat=mat, mieng=mieng, tay=tay, **k))
L = lambda t, x, y, s, mat='cuoi', mieng='noi', tay=None, **k: (t, x, min(y, .6) if t in ('lcau', 'nanh') else y, s * .94, dict(mat=mat, mieng=mieng, tay=tay, **k))
o = lambda x, y, n=2: dict(o=(x, y), n=n)
TR = {
 1: ('Có miếng trám thôi mà', [
  dict(boi='pk1', nv=[N('bay', .25, .8, .64, 'lolang', tay='omma'), N('men', .77, .8, .64, 'cuoi', tay='gio2')], noi=[(0, 'Trám xong sao cái hàm tui mỏi quá con?', o(.28, .15)), (1, 'Con trám có một cái răng à!', o(.76, .15))]),
  dict(boi='khop', nv=[L('lcau', .27, .66, .78, 'xiet', 'meo', 'xuong', nhan='lồi cầu'), L('co', .74, .62, .74, 'gian', 'noi', 'chong', nhan='cơ hàm')], noi=[(1, 'Răng cộm chỗ nào là tui phải né chỗ đó, cả ngày!', o(.68, .14))]),
  dict(boi=LAMN, nv=[N('tuy', .26, .8, .64, 'thuong', tay='chi'), N('men', .77, .8, .64, 'to', 'o')], noi=[(0, 'Răng, cơ với khớp đi chung một bộ. Cộm một răng là ba nơi cùng mệt.', o(.42, .15))]),
  dict(boi='pk2', nv=[N('bay', .25, .8, .64, 'cuoi', 'cuoito', 'gio2'), N('men', .77, .8, .64, 'liec', 'noi', 'omdau')], noi=[(0, 'Mài có chút xíu mà nhẹ hẳn cái hàm!', o(.28, .15)), (1, 'Vậy mà con tưởng con trám có một cái răng.', o(.74, .15))])]),
 2: ('Hàm giả hồi đó khít lắm', [
  dict(boi='pk1', nv=[N('tam', .25, .8, .64, 'lolang', tay='cam', do='hamgia'), N('nga', .77, .8, .64, 'cuoi', tay='xuoi')], noi=[(0, 'Cái hàm này mười năm trước khít rịt, giờ nó rớt hoài con ơi.', o(.32, .15)), (1, 'Để con coi nha bà Tám.', o(.8, .3))]),
  dict(boi='mau:#F8DDD8', nv=[L('rang', .26, .62, .62, 'lim', 'cuoi', 'chao'), L('xuong', .74, .66, .74, 'khoc', 'meo', nhan='xương ổ răng')], noi=[(0, 'Tui đi nha, ở lại mạnh giỏi!', o(.74, .14)), (1, 'Hết răng thì tui ở đây làm gì nữa…', o(.26, .15))]),
  dict(boi=LAMN, nv=[N('nga', .25, .8, .64, 'thuong', tay='chi'), N('tam', .77, .8, .64, 'to', 'o')], noi=[(0, 'Răng mất rồi thì xương tiêu dần. Hàm trên teo nhỏ lại, hàm dưới thì xòe ra.', o(.42, .15))]),
  dict(boi='pk2', nv=[N('tam', .25, .8, .64, 'cuoi', 'noi', 'chi'), N('nga', .77, .8, .64, 'to', 'cuoito')], noi=[(0, 'Vậy là hàm giả còn y nguyên, có bà là ốm đi hả?', o(.3, .15)), (1, 'Dạ, mình đệm lại hàm cho bà nha!', o(.78, .15))])]),
 3: ('Qua phải thì hỏi bên trái', [
  dict(boi='lop', nv=[N('men', .25, .8, .64, 'suynghi' if 0 else 'liec', tay='suynghi'), N('nga', .77, .8, .64, 'cuoi', tay='chong')], noi=[(0, 'Đưa hàm qua phải thì cơ chân bướm ngoài bên phải kéo, đúng hông?', o(.36, .15)), (1, 'Chắc không đó?', o(.8, .3))]),
  dict(boi='khop', nv=[L('co', .27, .62, .74, 'nham', 'cuoi', nhan='bên phải'), L('co', .75, .62, .74, 'xiet', 'nghien', 'keo', nhan='bên trái')], noi=[(1, 'Tui kéo lồi cầu bên này ra trước nè!', o(.7, .14)), (0, 'Tui nghỉ.', o(.24, .16, 1))]),
  dict(boi=XANHN, nv=[N('nga', .5, .8, .66, 'cuoi', tay='chingang')], noi=[(0, 'Bên trái chạy tới trước, bên phải đứng tại chỗ. Vậy là cằm quay qua phải.', o(.5, .15))]),
  dict(boi='lop', nv=[N('men', .25, .8, .64, 'soc', 'o', 'omdau'), N('nga', .77, .8, .64, 'cuoi', 'cuoito')], noi=[(0, 'Hèn chi chèo ghe bên trái thì mũi ghe quẹo qua phải!', o(.3, .15)), (1, 'Trời, dân miền Tây có khác!', o(.78, .15))])]),
 4: ('Tiếng lụp cụp', [
  dict(boi='quan', nv=[N('ship', .25, .8, .64, 'lolang', 'o', 'omma'), N('men', .77, .8, .64, 'to', tay='cam', do='trada')], noi=[(1, 'Cái gì kêu "cụp" vậy anh?', o(.74, .15)), (0, 'Cái hàm anh đó, há ra là nó kêu.', o(.27, .15))]),
  dict(boi='khop', nv=[L('lcau', .28, .7, .7, 'soc', 'o', 'len', nhan='lồi cầu'), L('dia', .74, .6, .66, 'nham', 'cuoi', nhan='đĩa khớp')], noi=[(0, 'Ê, sao mày nằm tuốt đằng trước vậy?', o(.3, .14)), (1, 'Tui lỡ trượt ra đây rồi.', o(.76, .15))]),
  dict(boi=LAMN, nv=[N('tuy', .26, .8, .64, 'thuong', tay='chi'), N('ship', .77, .8, .64, 'to', 'o')], noi=[(0, 'Anh há ra, lồi cầu leo lại lên đĩa nên mới nghe tiếng cụp.', o(.42, .15))]),
  dict(boi='pk1', nv=[N('ship', .25, .8, .64, 'cuoi', 'noi', 'gio2'), N('tuy', .77, .8, .64, 'cuoi', 'cuoito', 'xuoi')], noi=[(0, 'Vậy là nó đi giao đĩa giống em đi giao hàng!', o(.3, .15)), (1, 'Dạ, miễn không đau thì mình theo dõi thôi.', o(.76, .15))])]),
 5: ('Bà Tám còn mốc', [
  dict(boi='pk2', nv=[N('tam', .25, .8, .64, 'cuoi', 'cuoito'), N('men', .77, .8, .64, 'lolang', tay='suynghi')], noi=[(1, 'Bà Tám hết răng rồi, lấy gì làm mốc cho hai hàm đây ta?', o(.62, .15))]),
  dict(boi='khop', nv=[L('rang', .27, .58, .6, 'lim', 'meo', 'chao'), L('lcau', .74, .7, .7, 'nham', 'noi', 'chi', nhan='lồi cầu')], noi=[(0, 'Răng đi thì lồng múi đi theo luôn.', o(.72, .14)), (1, 'Còn tui ở đây chi?', o(.24, .16))]),
  dict(boi=XANHN, nv=[N('tuy', .26, .8, .64, 'thuong', tay='chi'), N('men', .77, .8, .64, 'to', 'o')], noi=[(0, 'Tương quan trung tâm là vị trí của khớp. Hết răng thì khớp vẫn còn đó.', o(.42, .15))]),
  dict(boi='pk2', nv=[N('men', .25, .8, .64, 'cuoi', 'noi', 'gio2'), N('tam', .77, .8, .64, 'nham', 'cuoito')], noi=[(0, 'Dạ, bà còn cái mốc xịn lắm bà Tám ơi!', o(.3, .15)), (1, 'Ừ, bảy mươi mấy tuổi còn xài tốt!', o(.78, .15))])]),
 6: ('Cái hàm nhớ dai', [
  dict(boi='pk1', nv=[N('nga', .25, .8, .64, 'cuoi', tay='xuoi'), N('tu', .77, .8, .64, 'lolang', tay='omma')], noi=[(0, 'Răng bên trái của cô lành ba tháng rồi mà.', o(.27, .15)), (1, 'Ừa, mà cô cứ nhai bên phải hoài à.', o(.76, .15))]),
  dict(boi='tuy', nv=[L('ad', .27, .5, .72, 'gian', 'noi', 'chi'), L('co', .75, .6, .7, 'lim', 'meo', nhan='cơ hàm')], noi=[(0, 'Bên trái đau đó, né qua phải nghe chưa!', o(.36, .14)), (1, 'Dạ, né ba tháng nay rồi.', o(.74, .16))]),
  dict(boi=LAMN, nv=[N('tuy', .26, .8, .64, 'thuong', tay='chi'), N('tu', .77, .8, .64, 'to', 'o')], noi=[(0, 'Hàm học cách né lúc răng đau. Răng lành rồi mà nó chưa kịp học lại.', o(.42, .15))]),
  dict(boi='quan', nv=[N('tu', .25, .8, .64, 'cuoi', 'cuoito', 'an', do='banhmi'), N('nga', .77, .8, .64, 'cuoi', 'noi', 'gio2')], noi=[(1, 'Dạ, cô tập nhai đều hai bên lại nha.', o(.74, .15)), (0, 'Tập bằng bánh mì thịt thì cô tập liền!', o(.28, .15))])]),
 7: ('Mùa thi, cái hàm cũng thi', [
  dict(boi='dem', nv=[N('men', .3, .8, .64, 'lim', 'nghien', 'omdau'), N('nga', .78, .8, .6, 'lolang', tay='chingang')], noi=[(1, 'Men, ông cắn răng cái gì mà nghe ken két vậy?', o(.7, .15)), (0, 'Mai thi…', o(.24, .2, 1))]),
  dict(boi='khop', nv=[L('co', .28, .62, .74, 'xiet', 'nghien', 'len', nhan='cơ hàm'), L('lcau', .74, .68, .7, 'lolang', 'meo', nhan='lồi cầu')], noi=[(0, 'Sếp căng, tui căng theo!', o(.28, .13)), (1, 'Bớt ép tui lại coi!', o(.75, .15))]),
  dict(boi=KEM, nv=[N('men', .25, .8, .64, 'lolang', tay='omma'), N('tuy', .77, .8, .64, 'thuong', tay='chi')], noi=[(0, 'Răng em vẫn vậy mà sao giờ đau hàm hả cô?', o(.28, .15)), (1, 'Răng vẫn vậy, có sức chịu của em là giảm.', o(.76, .15))]),
  dict(boi='lop', nv=[N('men', .3, .8, .64, 'cuoi', 'cuoito', 'gio2'), N('nga', .78, .8, .62, 'liec', 'noi', 'khoanh')], noi=[(0, 'Thi xong ngủ một giấc là hết đau liền!', o(.28, .15)), (1, 'Vậy rớt môn này ông đau lại hông?', o(.76, .15))])]),
 8: ('Răng trước, răng sau chia ca', [
  dict(boi='cung', nv=[L('rang', .27, .58, .64, 'nham', 'noi', 'chong', nhan='răng cối'), L('nanh', .74, .6, .7, 'xiet', 'meo', 'len', nhan='răng nanh')], noi=[(0, 'Lúc cắn khít cứ để tui đỡ, lực mấy cũng được!', o(.68, .14))]),
  dict(boi='cung', nv=[L('rang', .27, .6, .64, 'xiet', 'o', 'len', nhan='răng cối'), L('nanh', .74, .6, .7, 'cuoi', 'noi', 'chi', nhan='răng nanh')], noi=[(0, 'Á, hàm trượt ngang, tui chịu hổng nổi!', o(.7, .14)), (1, 'Đưa đây tui dẫn!', o(.24, .16))]),
  dict(boi=XANHN, nv=[N('tuy', .26, .8, .64, 'cuoi', tay='chi'), N('men', .77, .8, .64, 'to', 'o')], noi=[(0, 'Cắn khít thì răng sau đỡ răng trước. Hàm trượt thì răng trước đỡ lại răng sau.', o(.42, .15))]),
  dict(boi='lop', nv=[N('men', .25, .8, .64, 'cuoi', 'noi', 'gio2'), N('nga', .77, .8, .64, 'gian', 'noi', 'chong')], noi=[(0, 'Giống tui với Ngà: tui ngủ thì Ngà chép bài!', o(.3, .15)), (1, 'Rồi chừng nào ông đỡ lại tui?', o(.78, .15))])]),
 9: ('Vịt con xấu xí', [
  dict(boi='pk1', nv=[N('be', .22, .86, .56, 'khoc', 'meo'), N('tu', .5, .8, .62, 'lolang', tay='chi', lat=False), N('nga', .82, .8, .62, 'cuoi')], noi=[(1, 'Răng cửa cháu nó hở vầy, niềng liền được hông con?', o(.46, .15))]),
  dict(boi='cung', nv=[L('cua', .27, .6, .66, 'lolang', 'meo', nhan='răng cửa bên'), L('nanh', .74, .56, .66, 'lim', 'noi', nhan='nanh chưa mọc', ngh=10)], noi=[(0, 'Ai chen vô chân tui vậy?', o(.27, .14)), (1, 'Tui nè, tui đang đợi tới lượt mọc.', o(.74, .14))]),
  dict(boi=KEM, nv=[N('nga', .26, .8, .64, 'cuoi', tay='chi'), N('be', .77, .86, .6, 'to', 'o')], noi=[(0, 'Răng nanh mọc xuống thì khe này thường tự khép lại. Mình chờ và theo dõi nha.', o(.42, .15))]),
  dict(boi='pk2', nv=[N('be', .25, .86, .6, 'cuoi', 'cuoito', 'gio2'), N('nga', .77, .8, .64, 'cuoi', 'cuoito')], noi=[(0, 'Vậy lớn lên con thành thiên nga hả dì Ngà?', o(.32, .16)), (1, 'Ừ, tên dì có sẵn chữ Ngà luôn!', o(.78, .15))])]),
 10: ('Răng này đâu có hư', [
  dict(boi='pk1', nv=[N('bay', .25, .8, .64, 'lolang', tay='chi'), N('men', .77, .8, .64, 'soc', 'noi', 'omdau')], noi=[(0, 'Cái răng bọc mão này nó lung lay con ơi.', o(.28, .15)), (1, 'Chết, chắc phải nhổ quá!', o(.77, .15))]),
  dict(boi='cung', nv=[L('rang', .28, .6, .66, 'xiet', 'meo', 'len', tram='mao', nhan='răng bọc mão'), L('rang', .75, .6, .62, 'nham', 'cuoi', nhan='răng kế bên')], noi=[(0, 'Tui cao hơn mọi người nên bị nện hoài!', o(.32, .14)), (1, 'Còn tui rảnh re.', o(.78, .16))]),
  dict(boi=LAMN, nv=[N('tuy', .26, .8, .64, 'thuong', tay='chi'), N('men', .77, .8, .64, 'to', 'o')], noi=[(0, 'Nướu lành, xương còn nguyên. Để ngón tay vô, cắn là thấy răng rung.', o(.42, .15))]),
  dict(boi='pk2', nv=[N('men', .25, .8, .64, 'cuoi', 'noi', 'gio2'), N('bay', .77, .8, .64, 'soc', 'cuoito')], noi=[(0, 'Con chỉnh cho mão hết cộm, răng nó chắc lại chú ơi!', o(.3, .15)), (1, 'Hú hồn, xém chút mất cái răng oan!', o(.77, .15))])]),
 11: ('Êm thì êm, mà chưa xong', [
  dict(boi='pk1', nv=[N('men', .25, .8, .64, 'cuoi', tay='cam', do='giaycan'), N('tu', .77, .8, .64, 'cuoi', 'cuoito')], noi=[(0, 'Cô cắn thẳng xuống coi, có cộm hông?', o(.28, .15)), (1, 'Êm ru! Cô về nha.', o(.78, .15))]),
  dict(boi='quan', nv=[N('tu', .3, .8, .64, 'xiet', 'meo', 'omma'), N('bay', .78, .8, .62, 'to', 'noi')], noi=[(0, 'Ui, nhai qua một bên là nó đụng cái cốp!', o(.3, .15)), (1, 'Bà nhai xương hả?', o(.8, .16))]),
  dict(boi=XANHN, nv=[N('tuy', .26, .8, .64, 'thuong', tay='chi'), N('men', .77, .8, .64, 'lolang', 'meo')], noi=[(0, 'Cắn thẳng mới có một nửa. Phải cho cô trượt hai bên với ra trước nữa.', o(.42, .15))]),
  dict(boi='pk2', nv=[N('men', .25, .8, .64, 'cuoi', tay='cam', do='giaycan'), N('tu', .77, .8, .64, 'liec', 'noi', 'chong')], noi=[(0, 'Dạ, cô đưa hàm qua trái, rồi qua phải giùm con.', o(.3, .15)), (1, 'Trám răng mà tập thể dục luôn!', o(.78, .15))])]),
 12: ('Dấu xanh, dấu đỏ', [
  dict(boi='pk1', nv=[N('men', .25, .8, .64, 'soc', tay='cam', do='tk' if 0 else 'giaycan'), N('nga', .77, .8, .64, 'to', 'o', 'chingang')], noi=[(0, 'Trời, răng này đầy dấu luôn! Để tui mài hết.', o(.3, .15)), (1, 'Khoan, đừng có mài!', o(.78, .15))]),
  dict(boi='cung', nv=[L('gcan', .27, .56, .8, 'nham', 'noi', 'chi', mau='#5E8FC0', nhan='cắn khít'), L('gcan', .74, .56, .8, 'liec', 'cuoi', nhan='trượt sang bên')], noi=[(0, 'Dấu xanh giữ chiều cao, đụng vô là sụp.', o(.3, .13)), (1, 'Dấu đỏ mới là chỗ vướng.', o(.75, .14))]),
  dict(boi=LAMN, nv=[N('tuy', .26, .8, .64, 'cuoi', tay='chi'), N('men', .77, .8, .64, 'lolang', 'mim')], noi=[(0, 'Chừa điểm xanh lại, mài nhẹ chỗ đỏ thôi. Men mất rồi không mọc lại đâu em.', o(.42, .15))]),
  dict(boi='pk1', nv=[N('men', .25, .8, .64, 'liec', 'noi', 'omdau'), N('nga', .77, .8, .64, 'cuoi', 'cuoito')], noi=[(0, 'Cô nói men răng hay nói em vậy cô?', o(.28, .15)), (1, 'Nói cả hai! Mài lộn là khỏi mọc lại.', o(.76, .15))])]),
 13: ('Hạt thạch cao nhỏ xíu', [
  dict(boi='lab', nv=[N('men', .25, .8, .64, 'gian', 'noi', 'cam', do='mauham'), N('nga', .77, .8, .64, 'cuoi', tay='xuoi')], noi=[(0, 'Khóa cắn đúng rồi mà mẫu cứ kênh lên hoài!', o(.3, .15)), (1, 'Đưa tui coi thử.', o(.79, .16))]),
  dict(boi='ban', nv=[L('gkh', .3, .56, .8, 'lolang', 'meo', nhan='giá khớp'), L('hat', .76, .6, .66, 'liec', 'noi', 'chao', mau='#F2EEE4', nhan='bọt thạch cao')], noi=[(0, 'Ai cấn ở dưới vậy?', o(.28, .13)), (1, 'Dạ, em bé xíu à.', o(.76, .15))]),
  dict(boi=XANHN, nv=[N('nga', .26, .8, .64, 'cuoi', tay='chi'), N('men', .77, .8, .64, 'soc', 'o')], noi=[(0, 'Có hột bọt ngay trũng răng 36 nè. Gọt nó đi rồi đặt lại coi.', o(.42, .15))]),
  dict(boi='lab', nv=[N('men', .25, .8, .64, 'cuoi', 'cuoito', 'gio2'), N('nga', .77, .8, .64, 'liec', 'noi', 'khoanh')], noi=[(0, 'Khít rồi! Vậy mà tui tính làm lại từ đầu.', o(.28, .15)), (1, 'Lần sau soi mẫu trước, giận sau nha.', o(.77, .15))])]),
}
