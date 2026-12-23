# Hai ca khó đoán của số 4
from nc import *
CA1 = ([(1.05, [1]), (1.05, [1, 1.1], 12), (1.05, [1, 1.25], 12)], [
  dict(boi='quan', tren=ban8, nv=[('bay', .28, .62, .88, dict(mat='to', mieng='cuoito', tay='chi')), ('tu', .78, .63, .8, dict(mat='liec', mieng='noi', tay='chong'))], noi=[(0, 'Nướu tui nó mọc dài ra, che gần hết răng rồi nè!', dict(o=(.31, .22), n=2)), (1, 'Tuổi này còn mọc được gì là mừng rồi anh.', dict(o=(.79, .23), n=2))]),
  dict(boi=LAMN, nv=[('bay', .5, .7, .96, dict(mat='lolang', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Không đau gì hết. Mà cười lên thấy toàn nướu.', dict(o=(.5, .16), n=2))]),
  dict(boi='pk2', nv=[('men', .5, .69, .96, dict(mat='nham', mieng='noi', tay='gio', do='maycao', gang=True, lat=False))], noi=[(0, 'Viêm nướu chớ gì. Cạo vôi, chải kỹ là xẹp!', dict(o=(.46, .16), n=2))]),
  dict(boi=XANHN, nv=[('nga', .5, .7, .96, dict(mat='lim', mieng='noi', tay='cam', do='so', lat=False))], noi=[(0, 'Ông cạo hai lần rồi đó. Nó vẫn mọc.', dict(o=(.5, .16), n=2))]),
  dict(boi='pk3', nv=[('tuy', .5, .7, .94, dict(mat='thuong', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Chú Bảy, năm nay chú có uống thêm thuốc gì mới không?', dict(o=(.5, .16), n=2))])])
CA2 = ([(1.05, [1]), (1.05, [1.1, 1], 12), (1.05, [1, 1.25], 12)], [
  dict(boi='pk1', nv=[('ship', .27, .64, .9, dict(mat='lim', mieng='meo', tay='omma', them=('mohoi',))), ('men', .77, .64, .9, dict(mat='cuoi', mieng='noi', tay='chingang'))], noi=[(0, 'Nướu em tự chảy máu từ sáng, chưa kịp chải răng luôn.', dict(o=(.31, .21), n=2)), (1, 'Viêm nướu! Lên ghế em cạo vôi cho.', dict(o=(.78, .22), n=2))]),
  dict(boi=HONG, nv=[('ship', .5, .69, .98, dict(mat='xiet', mieng='meo', tay='omdau', them=('mohoi',), lat=False))], noi=[(0, 'Sốt bốn bữa, nay hết sốt rồi mà mệt hơn nữa.', dict(o=(.5, .14), n=2))]),
  dict(boi=XANHN, nv=[('nga', .5, .69, .96, dict(mat='soc', mieng='noi', tay='chixuong', lat=False))], noi=[(0, 'Khoan! Chân ảnh có chấm đỏ li ti nè.', dict(o=(.5, .16), n=2))]),
  dict(boi=LAMN, nv=[('ship', .5, .7, .96, dict(mat='xiet', mieng='noi', tay='cam2', lat=False))], noi=[(0, 'Với lại em đau bụng, ói từ khuya tới giờ.', dict(o=(.5, .16), n=2))]),
  dict(boi='tia:#E9A49A,#F4C8C0', nv=[('tuy', .5, .7, .96, dict(mat='gian', mieng='hela', tay='chingang', lat=False))], noi=[(0, 'Cất máy cạo vôi! Đưa em nó đi bệnh viện liền!', dict(o=(.5, .16), n=2))])])
KE = '<div class="ke"></div>'
HS1 = f'''
!vd Hồ sơ chú Bảy: Nam 60 tuổi, đái tháo đường, tăng huyết áp. Năm tháng nay **nướu phồng to dần**, không đau. Đã cạo vôi hai lần, chải răng kỹ hơn trước. Nướu bớt đỏ nhưng vẫn phồng.
|Khám|Kết quả|
|Nướu kẽ răng trước|Phồng tròn, **săn chắc**, hồng, che một phần ba thân răng|
|Đo túi răng trước|5–6 mm, trước đây 3 mm|
|Mất bám dính|**Không tăng** so với sáu tháng trước|
|Phim|Mức xương như cũ|
|Chảy máu khi đo|Ít|
|Công thức máu|Bình thường|
|Thuốc đang uống|Metformin nhiều năm. **Amlodipine**, mới thêm tám tháng nay|
# Bạn nghĩ sao?
1) Túi sâu thêm mà xương và bám dính vẫn như cũ. Vậy túi này là túi gì?
{KE}{KE}
2) Dữ kiện nào làm bạn nghĩ tới thuốc? Thuốc nào?
{KE}{KE}
3) Có nên bảo chú ngưng thuốc đó ngay hôm nay không?
{KE}
4) Kể thêm hai thuốc khác cũng làm nướu phồng.
{KE}
!noi nga:thuong:noi | Gợi ý nè: hỏi thuốc trước khi cầm dao cắt nướu!
'''
HS2 = f'''
!vd Hồ sơ anh Shipper: Nam 27 tuổi. **Sốt cao 39–40 °C bốn ngày**, tự mua **ibuprofen** uống. Sáng nay hết sốt nhưng mệt lả, đau bụng, ói bốn lần. Nướu tự rỉ máu từ lúc ngủ dậy. Trong xóm đang có hai người bị sốt xuất huyết.
|Khám|Kết quả|
|Nhiệt độ|37,2 °C|
|Mạch|108 lần/phút|
|Huyết áp|100/80 mmHg|
|Tay chân|Lạnh, ẩm|
|Da cẳng chân|Nhiều **chấm đỏ li ti**, căng da ra không mất|
|Bụng|Ấn đau dưới sườn phải|
|Nướu|Rỉ máu nhiều chỗ, dù mảng bám không nhiều|
# Bạn nghĩ sao?
1) Chảy máu nướu lần này khác viêm nướu ở những điểm nào?
{KE}{KE}
2) Hết sốt là đang khỏe lên, hay đang bước vào giai đoạn nguy hiểm?
{KE}
3) Thuốc ảnh tự uống có gì đáng lo?
{KE}
4) Mười phút tới bạn làm gì? Điều gì tuyệt đối không làm?
{KE}{KE}
!noi men:chong:meo | Em cầm sẵn máy cạo vôi rồi đó cô ơi…
'''
DAPCA = '''
# Ca số 1, chú Bảy: phì đại nướu do thuốc amlodipine
!vd Vì sao không phải nha chu nặng thêm?: Mức xương và bám dính vẫn như cũ. Bờ nướu dâng lên nên túi đo thấy sâu, còn đáy túi không đi xuống. Đó là **túi giả**. // **Vì sao nghĩ tới thuốc?** Nướu phồng dần sau khi thêm **amlodipine**, thuốc huyết áp nhóm chẹn kênh canxi. Chỉ vài phần trăm người uống bị vậy[2]. Mảng bám nhiều thì dễ bị hơn[1]. // **Hôm nay:** làm sạch thật kỹ, viết thư hỏi bác sĩ tim mạch xem có đổi thuốc được không. **Không tự ngưng thuốc huyết áp.** Vài tháng sau khi đổi thuốc mà vẫn phồng thì mới tính cắt nướu. // **Thuốc khác cũng gây ra:** phenytoin (trị động kinh), cyclosporine (chống thải ghép). // **Cảnh giác:** nướu phồng nhanh trong vài tuần, tím, dễ chảy máu, kèm xanh xao, sốt thì nghĩ **bạch cầu cấp**, xét nghiệm máu ngay.
# Ca số 2, anh Shipper: sốt xuất huyết Dengue có dấu hiệu cảnh báo
!vd Vì sao không phải viêm nướu?: Máu **tự chảy**, kèm sốt cao nhiều ngày và chấm xuất huyết dưới da. Chảy máu nướu, đau bụng nhiều, ói liên tục là **dấu hiệu cảnh báo** của Dengue[3]. // **Hết sốt chưa phải là khỏe.** Giai đoạn nguy hiểm bắt đầu quanh lúc hạ sốt, kéo dài 24–48 giờ[3]. Tay chân lạnh, huyết áp tối đa và tối thiểu chỉ cách nhau 20 mmHg là dấu hiệu **sắp sốc**. // **Thuốc:** tránh **ibuprofen và aspirin** vì làm tăng nguy cơ chảy máu[4]. // **Mười phút tới:** dừng mọi thủ thuật, cho nằm, ép gạc chỗ chảy máu, gọi 115 hoặc đưa đi cấp cứu ngay, báo cho bệnh viện biết thuốc đã uống. // **Cạo vôi:** chờ khỏe hẳn, tiểu cầu về bình thường.
!nn Nướu phồng: hỏi thuốc trước khi cắt. // Nướu tự chảy máu kèm sốt, chấm đỏ: đi bệnh viện, không cạo vôi. // Hết sốt mà mệt hơn là dấu hiệu xấu.
'''
