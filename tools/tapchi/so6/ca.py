# Hai ca khó đoán của số 6
from ts import *
CA1 = ([(1.05, [1]), (1.05, [1, 1.1], 12), (1.05, [1, 1.25], 12)], [
  dict(boi='pk1', chu='Men đeo tới khay số 14', nv=[('men', .27, .67, .88, dict(mat='lolang', mieng='noi', tay='gio', do='khay', lat=False)), ('nga', .78, .67, .88, dict(mat='liec', mieng='niengnoi', tay='chong'))], noi=[(0, 'Mấy răng kia chạy hết rồi, còn một đứa đứng im re!', dict(o=(.36, .23), n=2)), (1, 'Ông có đeo đủ giờ không đó?', dict(o=(.79, .2), n=2))]),
  dict(boi=KEM, nv=[('men', .5, .7, .96, dict(mat='gian', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Đủ mà! Ngủ cũng đeo, tắm cũng đeo!', dict(o=(.5, .15), n=2))]),
  dict(boi=HONG, nv=[('nga', .5, .7, .96, dict(mat='nham', mieng='niengnoi', tay='gio', do='thun' if 0 else 'tuavit', lat=False))], noi=[(0, 'Vậy ép mạnh thêm, thế nào nó cũng chịu thua!', dict(o=(.46, .15), n=2))]),
  dict(boi='tia:#B9CEDD,#DCE8EF', nv=[('cua', .5, .6, 1.16, dict(mat='nham', mieng='noi', ngh=1, nhan='răng 11'))], sfx=[('KENG!', .77, .44, 48, D0, 10)], noi=[(0, 'Gõ chi vậy? Tui không đi đâu hết.', dict(o=(.5, .13), n=2))]),
  dict(boi='pk3', nv=[('tuy', .5, .7, .96, dict(mat='thuong', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Khoan ép. Men, hồi nhỏ em có té đập răng lần nào không?', dict(o=(.5, .16), n=2))])])
CA2 = ([(1.05, [1]), (1.05, [1.1, 1], 12), (1.05, [1, 1.25], 12)], [
  dict(boi='quan', tren=ban8, nv=[('bay', .28, .63, .88, dict(mat='cuoi', mieng='o', tay='chi')), ('be', .78, .69, .82, dict(mat='nham', mieng='noi', tay='omma2'))], sfx=[('huýt huýt…', .5, .5, 34, X0, -8)], noi=[(0, 'Răng cửa thưa ra, tui huýt sáo kêu hẳn!', dict(o=(.31, .15), n=2)), (1, 'Ngoại kêu như ấm nước sôi!', dict(o=(.78, .18), n=2))]),
  dict(boi=LAMN, nv=[('men', .5, .7, .96, dict(mat='nham', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Thưa thì niềng sáu tháng là khít, dễ ợt!', dict(o=(.5, .15), n=2))]),
  dict(boi=KEM, nv=[('bay', .5, .7, .96, dict(mat='lolang', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Mà hai năm trước nó khít rịt mà ta…', dict(o=(.5, .15), n=2))]),
  dict(boi=XANHN, nv=[('nga', .5, .7, .96, dict(mat='to', mieng='noi', tay='gio', do='guong', lat=False))], noi=[(0, 'Răng chú dài ra, nướu cũng sưng nữa nè.', dict(o=(.46, .15), n=2))]),
  dict(boi='pk3', nv=[('tuy', .5, .7, .96, dict(mat='thuong', mieng='noi', tay='chingang', lat=False))], noi=[(0, 'Khoan niềng. Răng người lớn đâu có tự dưng bỏ nhà đi.', dict(o=(.5, .16), n=2))])])
KE = '<div class="ke"></div>'
HS1 = f'''
!vd Hồ sơ của Men: Nam 22 tuổi, đeo khay trong bảy tháng, đeo đủ giờ. Hồi **lớp bốn té xe đạp, răng 11 văng ra ngoài**, hơn một tiếng sau mới được cắm lại. Răng này đã lấy tủy từ nhỏ. Không đau.
|Khám|Kết quả|
|Răng 11|**Không nhúc nhích** chút nào khi đẩy. Các răng khác lung lay nhẹ như người đang niềng|
|Gõ răng|Răng 11 kêu **thanh và cao**, như gõ vào kim loại. Răng 21 kêu trầm|
|Rìa cắn|Răng 11 nằm **cao hơn** răng 21 khoảng 1 mm|
|Khay số 14|Hở rõ ở răng 11, khít ở các răng khác|
|Răng 12 và 21|Hơi lún, nghiêng về phía răng 11|
|Phim cận chóp|**Mất khe dây chằng** ở đoạn giữa chân răng 11, bờ chân răng lởm chởm, xương ăn sát vào|
# Bạn nghĩ sao?
1) Cùng một khay, vì sao răng khác chạy mà răng 11 đứng im?
{KE}{KE}
2) Có nên ép mạnh hơn, hay đổi qua mắc cài để kéo cho bằng được?
{KE}
3) Vì sao răng 12 và 21 lại lún xuống?
{KE}
4) Bây giờ kế hoạch nên đổi ra sao?
{KE}{KE}
!noi tuy:thuong:noi | Gợi ý nè: coi lại câu 2, cái gì phải có thì răng mới chạy được?
'''
HS2 = f'''
!vd Hồ sơ chú Bảy: Nam 60 tuổi, đái tháo đường, tăng huyết áp. Từng chữa nha chu. Từ khi gắn xong implant răng 46, chú thấy khỏe nên **bỏ tái khám hơn một năm**. Hai năm nay hai răng cửa trên **thưa dần**.
|Khám|Kết quả|
|Răng 11 và 21|Hở nhau 2,5 mm, **trồi dài ra** và chìa về trước. Hình chụp hai năm trước còn khít|
|Nướu|Đỏ, sưng, chảy máu khi đo|
|Túi quanh răng 11, 21|**6–8 mm**|
|Lung lay|Độ 2|
|Khớp cắn|Răng cửa dưới chạm mạnh vào mặt trong răng 11, 21 mỗi lần khép hàm|
|Phim|Xương quanh răng 11, 21 chỉ còn khoảng **nửa chân răng**|
|HbA1c|7,9%|
# Bạn nghĩ sao?
1) Răng cửa người lớn tự thưa ra thì phải nghĩ tới chuyện gì trước tiên?
{KE}{KE}
2) Niềng khép liền bây giờ thì chuyện gì xảy ra?
{KE}
3) Xếp thứ tự các việc cần làm cho chú Bảy.
{KE}{KE}
4) Khi nào mới được kéo? Kéo xong thì giữ bằng cách nào?
{KE}
!noi men:lolang:meo | “Sáu tháng là khít”… em xin rút lại lần thứ mấy rồi ta?
'''
DAPCA = '''
# Ca số 1, Men: răng 11 dính khớp sau khi cắm lại
!vd Vì sao nó đứng im?: Răng văng ra ngoài lâu thì **dây chằng nha chu khô và chết**. Xương dính thẳng vào chân răng, gọi là **dính khớp răng** (ankylosis). Không có dây chằng thì lực không thành tín hiệu, tế bào không làm việc[1]. // **Dấu để nhận ra:** không lung lay sinh lý, gõ kêu cao như kim loại[1], rìa cắn tụt so với răng kế, phim mất khe dây chằng[2]. // **Đừng ép mạnh:** răng 11 thành **neo đứng yên**, lực dội ngược làm răng 12 và 21 lún xuống. // **Đổi kế hoạch:** ngừng khay, sắp các răng khác theo răng 11, rồi **đắp composite** cho rìa cắn bằng nhau. Lệch nhiều thì bàn thêm: làm lỏng răng bằng phẫu thuật, dời cả khối xương – răng, hoặc cắt thân giữ chân răng để giữ xương. // **Dặn trước:** xương sẽ thay dần chân răng 11. Răng còn dùng được nhiều năm.
# Ca số 2, chú Bảy: răng di chuyển bệnh lý do nha chu
!vd Vì sao răng tự đi?: Xương nâng đỡ còn một nửa thì **lực cắn, môi, lưỡi** bình thường cũng đủ đẩy răng đi. Tên gọi: **di chuyển răng bệnh lý** (pathologic tooth migration). Một nghiên cứu gặp chuyện này ở khoảng một nửa số ca nha chu giai đoạn III và hơn 90% giai đoạn IV[3]. // **Niềng liền thì sao?** Kéo răng qua vùng đang viêm làm mất thêm xương, có khi mất răng. // **Thứ tự:** kiểm soát đường huyết, làm sạch trên và dưới nướu, chỉnh chỗ cắn chạm mạnh, đánh giá lại sau khoảng 3 tháng, phẫu thuật nha chu nếu cần. // **Được kéo khi:** không còn túi từ 6 mm, không còn túi 5 mm có chảy máu[4]. Dùng **lực nhẹ**, lún và kéo lui răng cửa. // **Giữ:** dây dán mặt trong **lâu dài**, tái khám nha chu mỗi 3 tháng.
!nn Một răng không chịu chạy: gõ, chụp phim, hỏi chấn thương cũ. // Răng cửa tự thưa ở người lớn: khám nha chu trước đã. // Kéo không được thì đổi kế hoạch.
'''
