# Hai ca khó đoán của số 3
from rk import *
SU = 'sung:#CF9568:to'
CA1 = ([(1.05, [1]), (1.05, [1, 1.1], 12), (1.05, [1.25, 1], 12)], [
  dict(boi='quan', tren=ban8, nv=[('tu', .27, .63, .8, dict(mat='xiet', mieng='noi', tay='omma', lat=False)), ('bay', .77, .63, .82, dict(mat='to', mieng='noi', tay='cam', do='trada'))], noi=[(0, 'Tui mọc răng khôn hay sao mà đau góc hàm cả tuần nay!', dict(o=(.32, .21), n=2)), (1, 'Bốn mươi lăm tuổi rồi mà?', dict(o=(.79, .22), n=2))]),
  dict(boi=LAMN, chu='Sáng nào cũng vậy', nv=[('tu', .5, .72, .9, dict(mat='xiet', mieng='hela', tay='omma2', lat=False))], sfx=[('cụp!', .8, .52, 46, D0, 8)], noi=[(0, 'Vừa ngủ dậy là đau nhất.', dict(o=(.52, .22), n=1))]),
  dict(boi='pk2', nv=[('men', .5, .69, .98, dict(mat='nham', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Đau góc hàm thì răng khôn chớ gì. Hẹn nhổ thôi cô ơi!', dict(o=(.5, .17), n=3))]),
  dict(boi='pk3', nv=[('nga', .5, .69, .96, dict(mat='to', mieng='noi', tay='gio', do='phim', lat=False))], noi=[(0, 'Khoan! Trên phim cô Tư đâu có cái răng khôn nào.', dict(o=(.46, .17), n=2))]),
  dict(boi=TIMN, nv=[('tuy', .5, .7, .94, dict(mat='thuong', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Vậy thì cái gì đang đau?', dict(o=(.5, .16), n=1))])])
CA2 = ([(1.05, [1]), (1.05, [1, 1.15], 12), (1.05, [1.25, 1], 12)], [
  dict(boi='quan', tren=ban8, nv=[('bay', .3, .62, .88, dict(mat='lim', mieng='meo', tay='cam2', them=(SU, 'mohoi'), lat=False)), ('be', .77, .69, .78, dict(mat='lolang', mieng='noi', tay='xuoi'))], noi=[(0, 'Đau răng khôn năm ngày rồi. Mua thuốc uống hoài không hết.', dict(o=(.34, .21), n=2)), (1, 'Sao giọng ngoại kỳ vậy?', dict(o=(.79, .24), n=2))]),
  dict(boi=HONG, nv=[('bay', .5, .69, 1.0, dict(mat='xiet', mieng='meo', tay='omma', them=(SU, 'mohoi'), lat=False))], noi=[(0, 'Nuốt nước miếng cũng đau.', dict(o=(.5, .15), n=1))]),
  dict(boi='pk1', nv=[('men', .5, .69, .98, dict(mat='thuong', mieng='noi', tay='cam', do='chich', gang=True, lat=False))], noi=[(0, 'Viêm quanh thân răng như em bữa trước. Để em bơm rửa cho chú!', dict(o=(.5, .18), n=3))]),
  dict(boi='pk3', nv=[('nga', .5, .69, .96, dict(mat='soc', mieng='noi', tay='cam', do='so', lat=False))], noi=[(0, 'Khoan! Chú sốt 38,9 độ, há miệng có 15 mm, dưới lưỡi sưng cứng ngắc!', dict(o=(.5, .18), n=3))]),
  dict(boi='tia:#E9A49A,#F4C8C0', nv=[('tuy', .5, .7, .96, dict(mat='gian', mieng='hela', tay='chingang', lat=False))], noi=[(0, 'Dừng lại hết! Gọi 115 liền!', dict(o=(.5, .16), n=2))])])
KE = '<div class="ke"></div>'
HS1 = f'''
!vd Hồ sơ cô Tư: Nữ 45 tuổi, bán chè. Đau **âm ỉ hai góc hàm**, nặng nhất lúc mới ngủ dậy, trưa thì bớt. Há miệng to nghe tiếng “cụp”. Cả tháng nay thức khuya nấu chè bán lễ. Con gái nói ban đêm mẹ ngủ hay nghe tiếng ken két.
|Khám|Kết quả|
|Phim toàn cảnh|Không có răng 18, 28, 38, 48. Không thấy mầm, không thấy nang|
|Nướu phía sau răng 7|Hồng, không sưng|
|Thử lạnh, gõ các răng sau|Bình thường, đều hai bên|
|Mặt nhai|Mòn phẳng nhiều răng|
|Rìa lưỡi|Có vết hằn của răng|
|Ấn cơ cắn hai bên|**Đau, giống đúng cơn đau hằng ngày**|
|Há miệng tối đa|34 mm, há thêm được khi bác sĩ đỡ nhẹ|
|Toàn thân|Không sốt|
# Bạn nghĩ sao?
1) Dữ kiện nào loại được răng khôn?
{KE}{KE}
2) Cấu trúc nào đang đau? Dựa vào hai dữ kiện nào trong bảng?
{KE}{KE}
3) Vì sao đau nhất lúc sáng sớm?
{KE}
4) Hôm nay bạn làm gì, và điều gì **không nên** làm?
{KE}{KE}
!noi nga:thuong:noi | Viết ra giấy rồi hãy lật tới trang 77 nha!
'''
HS2 = f'''
!vd Hồ sơ chú Bảy: Nam 60 tuổi, **đái tháo đường** hay quên uống thuốc. Đau răng 48 năm ngày, tự mua kháng sinh và thuốc giảm đau. Hai ngày nay sưng dưới hàm, nuốt đau, nói giọng ồm ồm.
|Khám|Kết quả|
|Nhiệt độ, mạch|38,9 °C, 112 lần/phút|
|Răng 48|Mọc lệch, lợi trùm sưng, có mủ|
|Há miệng|15 mm|
|Dưới hàm hai bên|Sưng **cứng như gỗ**, đỏ, ấn đau|
|Sàn miệng|Phồng lên, đẩy lưỡi lên cao và ra sau|
|Nước bọt|Chảy ra ngoài vì không nuốt được|
|Tư thế|Không chịu nằm, phải ngồi chồm tới trước mới dễ thở|
# Bạn nghĩ sao?
1) Vì sao đây không còn là viêm quanh thân răng đơn thuần?
{KE}{KE}
2) Nguy hiểm lớn nhất trong vài giờ tới là gì?
{KE}
3) Trong lúc chờ xe cấp cứu, bạn để chú ở tư thế nào? Bạn dặn gì?
{KE}{KE}
4) Bệnh nền nào làm nhiễm trùng lan nhanh hơn?
{KE}
!noi men:chong:meo | Suýt chút nữa em ngả ghế cho chú nằm rồi…
'''
DAPCA = '''
# Ca số 1, cô Tư: rối loạn thái dương hàm, thể đau cơ
!vd Vì sao không phải răng khôn?: Phim cho thấy cô **không có răng khôn nào**. Nướu, tủy và mô quanh chóp đều bình thường. // **Vì sao nghĩ tới cơ?** Ấn cơ cắn thì đau **đúng kiểu đau hằng ngày**. Răng mòn phẳng, rìa lưỡi hằn dấu răng, người nhà nghe tiếng ken két: gợi ý **nghiến răng khi ngủ**. Cơ làm việc cả đêm nên sáng dậy đau nhất. // **Hôm nay làm gì?** Giải thích, ăn mềm, tránh há miệng to, chườm ấm và xoa cơ, ngủ đủ giấc, cân nhắc máng nhai đeo ban đêm, hẹn lại. // **Không nên:** nhổ răng, lấy tủy hay mài răng để chữa cơn đau này. // **Cảnh giác:** người trên 50 tuổi, đau thái dương mới xuất hiện, nhai một lúc là mỏi đau, kèm mờ mắt thì nghĩ **viêm động mạch thái dương**, chuyển khám gấp.
# Ca số 2, chú Bảy: viêm tấy lan tỏa sàn miệng (Ludwig)
!vd Vì sao là cấp cứu?: Nhiễm trùng từ răng cối dưới lan vào các khoang **dưới lưỡi, dưới hàm** hai bên. Mô sưng cứng đẩy lưỡi lên và ra sau, có thể **bít đường thở**[1]. Sốt, chảy nước bọt, nói giọng ồm ồm, phải ngồi mới thở được là dấu hiệu rất nặng. // **Yếu tố làm nặng:** đái tháo đường[1]. // **Trong lúc chờ xe:** để **ngồi**, tuyệt đối không bắt nằm ngửa. Không cho ăn uống. Cho thở oxy nếu có. Theo dõi nhịp thở liên tục, sẵn sàng hồi sức. // **Ở bệnh viện:** giữ đường thở trước tiên, kháng sinh tĩnh mạch, dẫn lưu khi cần[1], kiểm soát đường huyết, xử trí răng gây bệnh. // **Đừng làm tại phòng nha:** bơm rửa, nhổ răng, hay kê thêm thuốc uống rồi cho về.
!noi tuy:thuong:noi | Cùng một cái răng khôn, cùng một câu “đau quá”. Khác nhau là em có đo há miệng, có nhìn dưới lưỡi hay không.
!nn Đau góc hàm chưa chắc là răng khôn. // Sưng sàn miệng, khó nuốt, khó thở: gọi 115, để bệnh nhân ngồi. // Đo độ há miệng ở mọi ca đau răng khôn.
'''
