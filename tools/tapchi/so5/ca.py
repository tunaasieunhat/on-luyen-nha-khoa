# Hai ca khó đoán của số 5
from ic import *
CA1 = ([(1.05, [1]), (1.05, [1, 1.1], 12), (1.05, [1, 1.25], 12)], [
  dict(boi='quan', tren=ban8, nv=[('tu', .28, .64, .82, dict(mat='nham', mieng='cuoito', tay='chi')), ('tam', .78, .64, .86, dict(mat='xiet', mieng='meo', tay='omma'))], noi=[(0, 'Má coi, răng mới nè! Nửa tiếng xong, khỏi tháo ra luôn!', dict(o=(.32, .21), n=2)), (1, 'Mà sao miệng con… hôi dữ vậy?', dict(o=(.79, .22), n=2))]),
  dict(boi=HONG, nv=[('tu', .5, .72, .92, dict(mat='lolang', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Con chải hoài. Mà có chỗ bàn chải chui vô không được.', dict(o=(.5, .14), n=2))]),
  dict(boi='pk2', nv=[('men', .5, .69, .96, dict(mat='nham', mieng='noi', tay='gio', do='maycao', gang=True, lat=False))], noi=[(0, 'Viêm nướu thôi! Cạo vôi một cái là thơm liền.', dict(o=(.46, .16), n=2))]),
  dict(boi=XANHN, nv=[('nga', .5, .7, .96, dict(mat='to', mieng='noi', tay='cam', do='tdo', lat=False))], noi=[(0, 'Cạo chỗ nào? Ba cái răng dính liền một khối nè.', dict(o=(.5, .16), n=2))]),
  dict(boi='pk3', nv=[('tuy', .5, .7, .94, dict(mat='thuong', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Cô Tư ơi, răng này ai làm, gắn bằng cái gì vậy cô?', dict(o=(.5, .16), n=2))])])
CA2 = ([(1.05, [1]), (1.05, [1.1, 1], 12), (1.05, [1, 1.25], 12)], [
  dict(boi='pk1', chu='Một năm sau khi anh Shipper cắm implant răng 21', rchu=.95, nv=[('ship', .27, .67, .88, dict(mat='soc', mieng='noi', tay='omma')), ('men', .77, .67, .88, dict(mat='soc', mieng='noi', tay='omdau'))], noi=[(0, 'Răng implant của em lung lay rồi!', dict(o=(.27, .24), n=2)), (1, 'Trời, implant hư rồi! Phải gỡ ra!', dict(o=(.76, .25), n=2))]),
  dict(boi=LAMN, nv=[('nga', .5, .7, .96, dict(mat='thuong', mieng='noi', tay='chixuong', lat=False))], noi=[(0, 'Khoan. Anh có đau không? Có chảy máu không?', dict(o=(.5, .15), n=2))]),
  dict(boi=KEM, nv=[('ship', .5, .69, .96, dict(mat='lolang', mieng='noi', tay='xuoi', lat=False))], noi=[(0, 'Dạ không. Mà lấy lưỡi đẩy là nó xoay xoay.', dict(o=(.5, .15), n=2))]),
  dict(boi='mau:#F8E9E3', nv=[('mao', .5, .4, .8, dict(mat='lolang', mieng='noi', ngh=9)), ('imp', .5, .76, .78, dict(mat='lim', mieng='ngang', ngh=1))], noi=[(0, 'Tui chóng mặt quá!', dict(o=(.5, .11), n=1))]),
  dict(boi='pk3', nv=[('tuy', .5, .7, .96, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Câu hỏi là: cái gì đang lắc? Cái răng ở trên, hay cái trụ ở dưới?', dict(o=(.5, .16), n=2))])])
KE = '<div class="ke"></div>'
HS1 = f'''
!vd Hồ sơ cô Tư: Nữ 45 tuổi. Mất răng 26 mười hai năm. Năm tháng trước, một người làm răng dạo gắn cho cô “răng khỏi tháo” trong nửa tiếng. Hai tháng nay **hôi miệng**, chải hay ra máu, nhai bên trái ê.
|Khám|Kết quả|
|Vùng răng 25–27|Một khối nhựa liền, trùm lên răng 25, 27 và ép sát nướu|
|Luồn chỉ nha khoa|**Không luồn được** chỗ nào|
|Nướu quanh khối nhựa|Đỏ rực, phù, chảy máu khi chạm, có dịch đục|
|Răng 27|Lung lay độ 1|
|Răng 25|Có bóng nâu dưới bờ nhựa, ê khi uống lạnh vài giây|
|Phim|Xương ở hai mặt kề khối nhựa tiêu nhẹ, chóp răng 25, 27 bình thường|
|Phần còn lại của miệng|Nướu gần như bình thường|
# Bạn nghĩ sao?
1) Vì sao chỉ có một chỗ trong miệng bị viêm nặng?
{KE}{KE}
2) Cạo vôi, súc miệng, uống kháng sinh có giải quyết được gốc không?
{KE}
3) Việc đầu tiên phải làm là gì? Phải báo trước với cô Tư điều gì?
{KE}{KE}
4) Sau khi lành thì trồng lại răng 26 bằng cách nào?
{KE}
!noi nga:thuong:noi | Gợi ý nè: chỗ nào bàn chải không vô được thì vi khuẩn ở đó.
'''
HS2 = f'''
!vd Hồ sơ anh Shipper: Nam 28 tuổi, đã bỏ thuốc lá. Implant răng 21 cắm một năm, gắn mão sứ tám tháng, loại **bắt ốc**. Ba ngày nay mão nhúc nhích. Không đau, không sưng, không sốt. Tuần trước ảnh dùng răng cửa cắn đứt dây buộc hàng.
|Khám|Kết quả|
|Mão răng 21|**Xoay và lúc lắc** nhẹ theo hai chiều|
|Nướu|Hồng, không phù|
|Đo quanh implant|3 mm, bằng lúc mới gắn. **Không chảy máu**|
|Ấn quanh vùng răng 21|Không đau|
|Khớp cắn|Chạm đậm ở mão 21 khi đưa hàm ra trước|
|Phim cận chóp|Xương ôm sát ren như cũ. Có **khe đen mảnh** giữa trụ nối và implant|
# Bạn nghĩ sao?
1) Cái đang lắc là mão, là trụ nối hay là implant? Dựa vào đâu?
{KE}{KE}
2) Nếu chính implant lung lay thì phim và khám sẽ khác thế nào?
{KE}{KE}
3) Nên làm gì hôm nay? Có cần gỡ implant ra không?
{KE}
4) Vì sao bị lỏng, và dặn gì để khỏi bị lại?
{KE}{KE}
!noi men:chong:meo | Em rút lại câu “phải gỡ ra” được không cô?
'''
DAPCA = '''
# Ca số 1, cô Tư: viêm nướu, nha chu tại chỗ do hàm nhựa dán chết
!vd Vì sao chỉ viêm một chỗ?: Khối nhựa ép lên nướu và bít hết kẽ răng nên **không chải, không luồn chỉ được**. Mảng bám nằm lại năm tháng. Nhựa tự cứng xốp nên dễ giữ mùi. // **Gốc của bệnh là khối nhựa.** Để nó lại thì cạo vôi, nước súc miệng hay kháng sinh chỉ đỡ được vài ngày. // **Việc đầu tiên:** cắt bỏ khối nhựa, làm sạch, chụp phim, thử tủy răng 25 và 27. Báo trước: bên dưới có thể đã sâu, và chỗ đó sẽ **trống** một thời gian. // **Trồng lại:** chờ nướu lành vài tuần, trám răng 25, đánh giá lại răng 27. Rồi mới bàn cầu răng, hàm tháo lắp đúng cách hay nâng xoang cắm implant. // **Nói với cô Tư:** không trách. Người hành nghề khám chữa răng phải có **giấy phép hành nghề**[1].
# Ca số 2, anh Shipper: lỏng ốc nối, implant vẫn tốt
!vd Vì sao không phải hư implant?: Implant mất tích hợp thì thường **cả trụ lung lay**, ấn đau, và phim có viền đen chạy **dọc theo ren**. Ở đây nướu khỏe, xương ôm sát, chỉ có khe ở **chỗ nối**. // **Có hay gặp không?** Khá hay gặp. Tổng hợp nhiều nghiên cứu ghi nhận khoảng 12,7% mão đơn có lỏng ốc hoặc trụ nối sau 5 năm[2]. Một nghiên cứu hồi cứu thấy phần lớn xảy ra trong **sáu tháng đầu** chịu lực[3]. // **Hôm nay:** mở lỗ ốc, tháo mão, rửa sạch, coi ốc có cong hay nứt không. Nên thay **ốc mới**, siết bằng cây siết **đo lực** theo số của hãng, chụp phim xem đã khít, rồi chỉnh cắn. // **Nguyên nhân:** cắn đứt dây bằng răng cửa, cộng với chạm đậm khi đưa hàm ra trước. // **Dặn:** không dùng răng thay kéo. Thấy lắc thì đi liền. Để lâu ốc có thể **gãy**.
!nn Viêm khu trú: tìm vật cản làm sạch ở đúng chỗ đó. // Răng implant lắc: hỏi “cái gì lắc” trước khi nói hư. // Phục hình tốt là phục hình chải được.
'''
