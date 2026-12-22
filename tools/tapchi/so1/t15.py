# 15. Cạo vôi răng
from m import *
SO, NHAN, HOI, PHU, VAT = 15, '15 · Đi lâm sàng', ['Lần đầu', '*cạo vôi răng*'], 'Sao đụng nhẹ mà chảy máu dữ vậy?', 'cao'
MAU = dat_(SO); VATS = 1.7; VATY = 34
def nuou(o):   # cổ răng với cục vôi, nướu viêm
    X, Y = o.X, o.Y
    return (P(f'M{o.x-9},{o.y-9} H{X(.36):.0f} C{X(.5):.0f},{Y(.08):.0f} {X(.5):.0f},{Y(.34):.0f} {X(.41):.0f},{Y(.5):.0f} C{X(.37):.0f},{Y(.62):.0f} {X(.35):.0f},{Y(.8):.0f} {X(.33):.0f},{o.y+o.h+9:.0f} H{o.x-9} Z', '#FFF6E0', INK, 6) + P(f'M{X(.41):.0f},{Y(.5):.0f} C{X(.28):.0f},{Y(.46):.0f} {X(.12):.0f},{Y(.46):.0f} {o.x-9:.0f},{Y(.5):.0f}', K0, '#C99B5B', 5)
      + P(f'M{X(.345):.0f},{o.y+o.h+9:.0f} C{X(.37):.0f},{Y(.82):.0f} {X(.39):.0f},{Y(.72):.0f} {X(.44):.0f},{Y(.62):.0f} C{X(.5):.0f},{Y(.48):.0f} {X(.62):.0f},{Y(.46):.0f} {X(1.05):.0f},{Y(.5):.0f} V{o.y+o.h+9:.0f} Z', '#E07A82', INK, 6))
A = ([(1.0, [1]), (1.0, [1.05, 1], 12)], [
  dict(boi='pk2', nv=[('men', .22, .61, .88, dict(mat='cuoi', mieng='noi', tay='cam', do='cao', gang=True)), ('tu', .77, .64, .84, dict(mat='thuong', mieng='noi'))],
    noi=[(0, 'Cô Tư yên tâm, con cạo nhẹ hều hà.', dict(o=(.27, .2), n=2)), (1, 'Ừa, cô mười năm nay chưa cạo lần nào.', dict(o=(.76, .17), n=2))]),
  dict(boi=KEM, nv=[('hat', .5, .7, 1.15, dict(mat='gian', mieng='noi', mau='#D8C48A', nhan='cao răng'))], sfx=[('Rột rột!', .3, .13, 52, V0, -5)], noi=[(0, 'Nhà tui ở đây mười năm rồi, đừng có đuổi!', dict(o=(.55, .34), n=2))]),
  dict(boi=HONG, nv=[('men', .5, .7, .98, dict(mat='soc', mieng='hela', tay='nhun', gang=True, lat=False))], noi=[(0, 'Chết rồi, chảy máu! Con làm rách nướu cô rồi hả?')]),
])
B = ([(1.0, [1]), (1.15, [1]), (1.05, [1, 1.15], 12)], [
  dict(boi='pk1', nv=[('tuy', .23, .67, .84, dict(mat='thuong', mieng='noi', tay='chi')), ('tu', .78, .71, .78, dict(mat='nham', mieng='noi'))],
    noi=[(0, 'Không phải tại em. Nướu cô Tư đang viêm sẵn, đụng nhẹ cũng chảy máu.', dict(o=(.32, .19), n=3)), (1, 'Hèn chi sáng nào đánh răng cũng thấy đỏ đỏ.', dict(o=(.78, .17), n=2))]),
  dict(boi='mau:#F6E1DE', duoi=nuou, nv=[('hat', .475, .44, .8, dict(mat='nham', mieng='cuoi', mau='#D8C48A', nhan='cao răng')), ('vk', .6, .34, .56, dict(mat='cuoi', mieng='cuoito')), ('vk', .53, .22, .5, dict(mat='lap', mieng='cuoito')), ('giot', .82, .76, .66, dict(mat='xiet', mieng='noi', mau='#D9574E', nhan='mạch máu'))],
    nhan=[('răng', .16, .3), ('chân răng', .16, .8), ('nướu viêm', .64, .92)], noi=[(1, 'Núp ở đây bàn chải đâu có tới!', dict(o=(.77, .14), n=1)), (3, 'Tụi tui phồng hết cỡ rồi nè!', dict(o=(.84, .4), n=2))]),
  dict(boi='pk2', chu='Hai tuần sau', nv=[('tu', .5, .73, .86, dict(mat='to', mieng='noi', tay='omma', lat=False))], noi=[(0, 'Hết chảy máu rồi con. Mà sao răng cô nó thưa ra vậy?', dict(o=(.5, .24), n=2))]),
  dict(boi=XANHN, nv=[('tuy', .28, .71, .78, dict(mat='cuoi', mieng='noi', tay='chong')), ('men', .78, .72, .76, dict(mat='nham', mieng='cuoi'))], noi=[(0, 'Hồi trước vôi trám hết kẽ răng. Giờ sạch nên cô thấy lại cái kẽ thôi.', dict(o=(.46, .2), n=3))]),
])
HINH = {}
GIAI = '''
> Nướu khỏe thì đụng nhẹ không chảy máu. Nướu **viêm** có nhiều mạch máu giãn, còn lớp biểu mô lót khe nướu thì mỏng và loét. Vì vậy dụng cụ vừa chạm là máu ra, dù bạn làm đúng.
# Cao răng ở đâu ra?
Mảng bám vi khuẩn nằm lâu trên răng sẽ hút khoáng từ nước bọt và **cứng lại** thành cao răng. Bản thân cục vôi không làm viêm nhiều. Nhưng mặt nó xù xì nên mảng bám mới cứ đậu lên, ngay sát nướu.
|Dấu hiệu|Nướu khỏe|Nướu viêm|
|Màu|Hồng nhạt, có thể lấm tấm sắc tố|Đỏ, đỏ bầm|
|Hình dạng|Bờ mỏng, ôm sát răng|Phù, tròn bờ, bóng|
|Khi thăm khám|Không chảy máu|**Chảy máu**|
# Khi nào chảy máu mới đáng lo?
- Tự chảy, hoặc ép gạc 15–20 phút vẫn không cầm.
- Kèm bầm tím ở da, sốt, xanh xao, sụt cân: nghĩ tới bệnh máu, gửi khám ngay.
- Đang uống thuốc chống đông, bệnh gan. Đây là lý do phải hỏi bệnh trước.
# Dặn gì trước khi về?
1) Hơi ê khi uống lạnh trong vài ngày là bình thường, vì cổ răng vừa mất lớp vôi che.
2) Vẫn **chải răng hai lần mỗi ngày**, chải nhẹ sát bờ nướu, làm sạch kẽ răng.
3) Hẹn coi lại nướu sau vài tuần. Nướu hết viêm thì hết chảy máu.
!sai Cạo vôi làm răng thưa và lung lay. => Kẽ răng có sẵn, trước đó bị vôi lấp. Răng lung lay là do viêm nha chu đã làm tiêu xương.
!nn Chảy máu khi thăm là dấu hiệu viêm. // Gốc của vấn đề là mảng bám. // Chảy máu không cầm hoặc kèm bầm tím: gửi khám.
'''
