# 2. Cầm răng thật
from m import *
SO, NHAN, HOI, PHU, VAT = 2, '2 · Ở trường', ['Lần đầu', '*cầm răng thật*'], 'Răng xin về phải xử lý sao mới được đụng vô?', 'hurang'
MAU = dat_(SO); VATS = 1.6; VATY = 34
def noihap(o, x=.5, y=.56, s=1):
    return G(f'translate({o.X(x):.0f},{o.Y(y):.0f}) scale({s})', R(-150, -96, 300, 190, 22, '#E9F0F5', INK, 7) + C(-46, 0, 70, '#C8D3E0', INK, 7) + C(-46, 0, 50, '#F6E2B0', INK, 5) + R(56, -62, 72, 40, 6, '#2B3A4A', INK, 4) + T('40:00', 92, -34, 25, '#9BE3B4', 'to') + C(72, 14, 10, '#D9574E', INK, 4) + C(108, 14, 10, '#5FB79C', INK, 4) + R(-120, 92, 40, 16, 4, '#8296A6', INK, 4) + R(80, 92, 40, 16, 4, '#8296A6', INK, 4)
      + ''.join(G(f'translate({-46+a},{b}) rotate({c}) scale(.19)', P(RANG, '#fff', INK, 15)) for a, b, c in ((-18, 6, 12), (16, 8, -14), (0, -16, 4))) + P('M-20,-108 q-10,-18 0,-34 t0,-30 M20,-108 q10,-18 0,-34 t0,-30', K0, '#8296A6', 6))
A = ([(1.0, [1]), (1.0, [1.05, 1], 12)], [
  dict(boi='quan', chu='Quán chè đầu hẻm', tren=ban8, nv=[('men', .22, .6, .86, dict(mat='cuoi', mieng='cuoito', tay=((-104, 246), (120, 130)), do='hurang')), ('nga', .77, .61, .84, dict(mat='soc', mieng='noi', tay='nhun'))],
    noi=[(0, 'Tui xin được nguyên hũ răng thật để thực tập nè!', dict(o=(.29, .25), n=2)), (1, 'Ông để nó kế ly chè của tui làm gì vậy?', dict(o=(.76, .23), n=2))]),
  dict(boi=XANHN, nv=[('tu', .5, .68, .95, dict(mat='to', mieng='noi', tay='nhun', lat=False))], noi=[(0, 'Mèn ơi, ai nhổ mà nhổ dữ thần vậy con?')]),
  dict(boi=HONG, nv=[('rang', .48, .7, 1.0, dict(mat='gian', mieng='noi', mau='#F3E3BE'))], tren=lambda o: ''.join(E(o.X(a), o.Y(b), 15, 9, '#C8574A', K0, 0) for a, b in ((.36, .62), (.61, .78), (.55, .55))), noi=[(0, 'Tui còn dính máu nè. Đừng bốc bằng tay không!')]),
])
B = ([(1.05, [1]), (1.0, [1, 1.15], 12), (1.05, [1.1, 1], 12)], [
  dict(boi='lab', tren=lambda o: banlab(o, .9, (('rang', .5),)), nv=[('men', .23, .63, .82, dict(mat='thuong', mieng='noi', tay='cam', do='hurang')), ('tuy', .77, .62, .84, dict(mat='to', mieng='noi', tay='gio'))],
    noi=[(0, 'Răng nhổ ra khỏi miệng rồi thì có gì đâu cô?', dict(o=(.26, .17), n=2)), (1, 'Có chớ. Máu với mô tủy còn trong đó, vẫn lây bệnh được.', dict(o=(.72, .17), n=2))]),
  dict(boi='mau:#F2C9C4', chu='Trong ống tủy', nv=[('vk', .32, .66, .84, dict(mat='lap', mieng='cuoito', tay='xuong')), ('vk', .72, .72, .7, dict(mat='cuoi', mieng='cuoito', mau='#E3A94F'))], noi=[(0, 'Lau bên ngoài thì sao thấy tụi tui!', dict(o=(.55, .25), n=2))]),
  dict(boi='mau:#E3E9F4', chu='Cạo sạch mô bám, rồi hấp tiệt khuẩn 40 phút', rchu=.98, duoi=lambda o: noihap(o, .5, .62, .92)),
  dict(boi=XANHN, nv=[('rang', .5, .7, .95, dict(mat='cuoi', mieng='cuoito'))], tren=lambda o: ''.join(P(f'M{o.X(a):.0f},{o.Y(b):.0f} l6,-16 l6,16 l16,6 l-16,6 l-6,16 l-6,-16 l-16,-6 Z', '#FFE27A', INK, 3.5) for a, b in ((.2, .5), (.8, .46), (.84, .8))), noi=[(0, 'Sạch bong rồi. Giờ mới được đụng vô tui nè!')]),
  dict(boi='quan', nv=[('tu', .28, .72, .74, dict(mat='cuoi', mieng='noi', tay='cam', do='hurang')), ('men', .78, .73, .74, dict(mat='soc', mieng='hela', tay='gio2'))], noi=[(0, 'Hũ này đẹp ghê, để cô đựng muối nghen.', dict(o=(.3, .27), n=3)), (1, 'Đừng cô ơi!', dict(o=(.79, .32), n=1))]),
])
HINH = {}
GIAI = '''
> Răng vừa nhổ còn dính máu và mô, có thể mang virus viêm gan B, viêm gan C hoặc HIV. Phải coi nó là vật có nguy cơ lây nhiễm cho tới khi được tiệt khuẩn.
# Bốn việc phải làm trước khi thực tập
Trung tâm Kiểm soát Dịch bệnh Hoa Kỳ (CDC) hướng dẫn cho trường nha như sau[1]:
1) **Mang găng, cạo sạch** máu và mô bám trên răng.
2) **Giữ ẩm** trong nước hoặc nước muối. Hũ có nắp kín, dán nhãn nguy cơ sinh học.
3) **Hấp ướt** (autoclave) trong chu kỳ 40 phút.
4) Răng **có miếng trám amalgam thì không hấp**. Ngâm formalin 10% trong 2 tuần.
# Vì sao mỗi bước lại như vậy?
|Câu hỏi|Lý do|
|Sao phải giữ ẩm?|Răng khô dễ nứt, mài khác răng trong miệng.|
|Sao không hấp amalgam?|Nhiệt làm amalgam nhả hơi thủy ngân.|
|Sao ngâm khử khuẩn chưa đủ?|Dung dịch khó thấm tới mô tủy nằm sâu bên trong[2].|
|Tiệt khuẩn rồi còn mang găng?|Có, cả kính và khẩu trang: mài răng văng bụi, mảnh.|
!noi tuy:thuong:noi | Xin răng thì qua phòng khám hoặc bộ môn, và bệnh nhân phải đồng ý cho nha em.
!sai Ngâm Javel qua đêm là sạch. => Javel phá collagen của ngà, mà vẫn không chắc tới được trong ống tủy.
!nn Coi mọi răng nhổ là có nguy cơ lây. // Sạch mô, giữ ẩm, hấp 40 phút. // Có amalgam: formalin 10%, 2 tuần, không hấp.
'''
