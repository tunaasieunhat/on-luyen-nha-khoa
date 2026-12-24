# Hai ca khó đoán của số 7
from mt import *
CA1 = ([(1.05, [1]), (1.05, [1, 1.1], 12), (1.05, [1.15, 1], 12)], [
  dict(boi='pk1', chu='Ô nhổ răng cuối cùng của Men', nv=[('tam', .27, .67, .88, dict(mat='xiet', mieng='noi', tay='omma', lat=False)), ('men', .78, .67, .88, dict(mat='cuoi', mieng='noi', tay='chi'))], noi=[(0, 'Còn cái chân răng dưới hàm giả, nó cấn đau quá con.', dict(o=(.33, .24), n=2)), (1, 'Nhổ cái này là đủ ô luôn!', dict(o=(.8, .18), n=2))]),
  dict(boi=KEM, nv=[('men', .5, .7, .96, dict(mat='thuong', mieng='noi', tay='gio', do='so', lat=False))], noi=[(0, 'Bà Tám có uống thuốc gì không bà?', dict(o=(.46, .15), n=2))]),
  dict(boi=HONG, nv=[('tam', .5, .7, .96, dict(mat='cuoi', mieng='noi', tay='chingang', lat=False))], noi=[(0, 'Không! Bà không uống viên nào hết trơn.', dict(o=(.5, .15), n=2))]),
  dict(boi=LAMN, nv=[('tam', .5, .7, .96, dict(mat='nham', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Sáu tháng bà mới đi chích một mũi cho chắc xương thôi à.', dict(o=(.5, .16), n=2))]),
  dict(boi='tia:#F3D58A,#F9E9BC', nv=[('tuy', .5, .7, .96, dict(mat='to', mieng='noi', tay='chingang', lat=False))], noi=[(0, 'Khoan nhổ! Mũi đó tên gì?', dict(o=(.5, .15), n=2))])])
CA2 = ([(1.05, [1]), (1.05, [1.1, 1], 12), (1.05, [1, 1.2], 12)], [
  dict(boi='pk2', chu='Bảy giờ sáng', nv=[('bay', .28, .66, .88, dict(mat='cuoi', mieng='noi', tay='chong')), ('nga', .78, .67, .88, dict(mat='cuoi', mieng='noi', tay='gio', do='socc', lat=False))], noi=[(0, 'Con hẹn sớm, tui uống thuốc xong là chạy qua liền nè!', dict(o=(.34, .23), n=2)), (1, 'Chú Bảy dễ thương nhất hẻm!', dict(o=(.78, .18), n=2))]),
  dict(boi=KEM, chu='Nửa tiếng sau', nv=[('bay', .5, .71, .94, dict(mat='lolang', mieng='noi', tay='xuoi', them=('mohoi',), lat=False))], noi=[(0, 'Sao… tay tui run quá ta…', dict(o=(.5, .23), n=2))]),
  dict(boi=LAMN, nv=[('men', .5, .7, .96, dict(mat='nham', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Chắc chú sợ kim nên sắp xỉu đó!', dict(o=(.5, .15), n=2))]),
  dict(boi=HONG, nv=[('bay', .5, .71, .94, dict(mat='lim', mieng='meo', tay='omdau', them=('mohoi',), lat=False))], noi=[(0, 'Cô… cô là ai vậy? Đây là đâu?', dict(o=(.5, .15), n=2))]),
  dict(boi='pk3', nv=[('tuy', .5, .7, .96, dict(mat='gian', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Đã chích tê đâu mà sợ kim. Ngà, sáng nay chú uống thuốc gì?', dict(o=(.5, .17), n=2))])])
KE = '<div class="ke"></div>'
HS1 = f'''
!vd Hồ sơ của bà Tám: Nữ 72 tuổi, mang hàm giả tháo lắp hai hàm. Dưới nền hàm dưới còn sót **chân răng 43**, đau khi nhai một tháng nay. Bà nói “không uống thuốc gì”. Bốn năm nay bà được **tiêm dưới da sáu tháng một lần** vì xương yếu, mũi gần nhất cách đây năm tháng.
|Khám|Kết quả|
|Toàn thân|Huyết áp 134/78, không sốt. Từng gãy cổ tay vì té nhẹ|
|Chân răng 43|Thấp ngang nướu, sâu nhiều, lung lay độ 1|
|Nướu quanh|Đỏ, có lỗ dò nhỏ, ấn ra ít mủ|
|Hàm giả|Nền hàm cấn đúng chỗ chân răng|
|Phim|Chân răng dài 9 mm, thấu quang quanh chóp 4 mm|
|Men|Còn thiếu đúng **một** ca nhổ răng một chân|
# Bạn nghĩ sao?
1) Mũi tiêm đó có thể là thuốc gì? Nó liên quan gì tới việc nhổ răng?
{KE}{KE}
2) Vậy chân răng này có còn được nhổ không?
{KE}
3) Có nên dặn bà bỏ luôn mũi tiêm sắp tới cho chắc?
{KE}
4) Ca này còn hợp cho Men làm một mình không? Phải chuẩn bị thêm gì?
{KE}{KE}
!noi tuy:thuong:noi | Gợi ý: hỏi “có uống thuốc không” là chưa đủ. Còn cách nào để đưa thuốc vô người nữa?
'''
HS2 = f'''
!vd Hồ sơ chú Bảy: Nam 60 tuổi, đái tháo đường típ 2, tăng huyết áp. Mỗi sáng uống **gliclazide** và thuốc huyết áp. Hẹn 7 giờ trám răng 14. Chú tới sớm, tươi tỉnh. **Chưa gây tê, chưa khoan.** Khoảng 7 giờ 30 thì đổi khác.
|Khám lúc 7 giờ 30|Kết quả|
|Nhìn|Vã mồ hôi, da **lạnh ẩm**, tay run, bứt rứt|
|Hỏi|Trả lời chậm, nói lộn, hỏi “đây là đâu”|
|Thở|Êm, 18 lần/phút, không khò khè|
|Mạch|**112**, đều, nảy mạnh|
|Huyết áp|146/84 mmHg|
|Da, môi|Không mề đay, không sưng|
|Nuốt|Còn nuốt được, còn làm theo lời|
# Bạn nghĩ sao?
1) Đây có phải ngất vì sợ kim không? Dấu nào không khớp?
{KE}{KE}
2) Con số nào phải đo **ngay bây giờ**?
{KE}
3) Trong lúc chờ đo, làm gì trước?
{KE}{KE}
4) Lần hẹn sau, câu nào phải hỏi trước khi cho chú ngồi ghế?
{KE}
!noi nga:lolang:noi | Em dặn chú tới sớm, mà em quên dặn một chuyện…
'''
DAPCA = '''
# Ca số 1, bà Tám: mũi tiêm chống tiêu xương
!vd Vì sao phải khoan nhổ?: Thuốc tiêm dưới da sáu tháng một lần cho xương yếu, hay gặp là **denosumab** 60 mg. Nó kìm hủy cốt bào nên xương hàm sửa chữa chậm. Nhổ răng là lúc hay khởi phát **hoại tử xương hàm do thuốc**[1]. // **Có nhổ được không? Được.** Ở liều loãng xương, nguy cơ thấp: tùy nguồn, từ dưới 0,1%[2] tới 0,3%[3]. Chân răng đang **nhiễm trùng**, để lại cũng nguy hiểm. // **Đừng bảo bà bỏ mũi tiêm:** ngừng denosumab đột ngột dễ **gãy đốt sống**. Một đồng thuận châu Âu khuyên nhổ lúc **5–6 tháng** sau mũi cuối, mũi kế tiếp tiêm sau nhổ 4–6 tuần[4]. Bà Tám đang ở tháng thứ năm: **gọi bác sĩ kê thuốc** để cùng chọn ngày. // **Làm sao cho lành:** nhổ nhẹ tay, làm nhẵn bờ xương, khâu kín, súc chlorhexidine, sửa nền hàm khỏi cấn, tái khám tới khi nướu phủ kín. // **Men làm được không?** Chỉ khi giảng viên đồng ý và kèm sát. Chuyển ca cũng là quyết định đúng.
# Ca số 2, chú Bảy: hạ đường huyết
!vd Vì sao không phải ngất?: Ngất phế vị thì **mạch chậm, huyết áp tụt**, nằm xuống là tỉnh. Chú Bảy mạch nhanh, nảy mạnh, vã mồ hôi, lú lẫn. Chú **uống gliclazide mà chưa ăn sáng**. // **Đo ngay đường huyết mao mạch.** Dưới **70 mg/dL (3,9 mmol/L)** là hạ[5]. Không có máy mà nghi nhiều thì **xử trí luôn**. // **Còn tỉnh, còn nuốt được:** cho **15–20 g đường** hấp thu nhanh (nửa ly nước ngọt có đường), đo lại sau **15 phút**, chưa lên thì lặp lại[5]. Lên rồi thì ăn thêm bánh, cơm. // **Lơ mơ, không nuốt được:** gọi 115, **không đổ gì vào miệng**. // **Sau đó:** dời hẹn, không cho về một mình. Gliclazide tác dụng dài nên có thể **hạ lại**. Báo bác sĩ điều trị.
!nn Hỏi thuốc uống, thuốc tiêm, thuốc dán, thuốc nam. // Hẹn người tiểu đường **sau bữa sáng**, hỏi “cô chú ăn chưa?” trước khi hạ ghế.
'''
