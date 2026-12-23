from rk import *
from t05 import *
NG = -78
def sau7(o): return ''
A = ([(1.0, [1]), (1.05, [1, 1.3], 12)], [
  dict(boi='pk2', nv=[('ship', .25, .62, .9, dict(mat='cuoi', mieng='cuoito', tay='nhun')), ('tuy', .77, .61, .9, dict(mat='thuong', mieng='noi', tay='cam', do='phim'))], noi=[(0, 'Răng khôn tui đâu có đau. Không đau là không nhổ nghen!', dict(o=(.3, .17), n=2)), (1, 'Dạ, để tui coi phim cái đã.', dict(o=(.77, .17)))]),
  dict(duoi=ham(.5), chu='Răng 48', nv=[('khon', .5, .6, 1.0, dict(mat='nham', mieng='cuoito', tay='chong', ngh=2))], noi=[(0, 'Tui đứng thẳng, nhai được.', dict(o=(.58, .16)))]),
  dict(duoi=ham(.36), chu='Răng 38', vtchu='tr', nv=[('rang', .27, .52, .9, dict(mat='lolang', mieng='mim', ngh=-3, nhan='răng 37')), ('khon', .72, .66, .82, dict(mat='liec', mieng='nhech', ngh=NG))], noi=[(1, 'Tui cũng đâu có đau…', dict(o=(.52, .14), n=1))]),
])
B = ([(1.1, [1]), (1.0, [1, 1.1], 12), (1.0, [1])], [
  dict(duoi=ham(.42), tren=lambda o: lo_sau(o.X(.405), o.Y(.46), 1.5), nv=[('rang', .32, .55, 1.0, dict(mat='xiet', mieng='noi', ngh=-3)), ('khon', .72, .68, .86, dict(mat='nham', mieng='o', ngh=NG)), ('vk', .51, .44, .56, dict(mat='liec', mieng='cuoito', tay='chi'))], noi=[(0, 'Đau thì chưa, mà sau lưng tui có cái lỗ rồi nè!', dict(o=(.26, .15))), (2, 'Suỵt, nói nhỏ thôi!', dict(o=(.68, .18), n=1))]),
  dict(boi='pk1', nv=[('ship', .5, .67, .98, dict(mat='soc', mieng='noi', tay='omma', lat=False))], noi=[(0, 'Có lỗ mà sao tui không hay?', dict(o=(.5, .16)))]),
  dict(boi=XANHN, nv=[('tuy', .5, .68, .96, dict(mat='thuong', mieng='noi', tay='chixuong', lat=False))], noi=[(0, 'Chỗ kẹt đó soi gương không thấy, chải không tới. Chờ đau thì sâu đã gần tủy rồi.', dict(o=(.5, .19), n=3))]),
  dict(boi='pk3', nv=[('men', .24, .68, .9, dict(mat='nham', mieng='noi', tay='chi')), ('tuy', .77, .66, .9, dict(mat='gian', mieng='noi', tay='xuoi'))], noi=[(0, 'Vậy ai có răng khôn cũng nhổ hết cho chắc ăn hả cô?', dict(o=(.27, .17))), (1, 'Không. Nhổ cũng có rủi ro. Có bệnh mới nhổ, chưa bệnh thì phải cân nhắc.', dict(o=(.72, .18), n=3))]),
])
def bacot(o):
    s = R(o.x - 9, o.y - 9, o.w + 18, o.h + 18, 0, '#F6EFE0', K0, 0)
    for i, m in enumerate(('#CDE6D8', '#F3DDB8', '#F1CFC8')): s += R(o.X(.02 + i * .327), o.Y(.16), o.w * .306, o.h * .79, 20, m, INK, 5)
    return s
C_ = ([(1.2, [1]), (1.0, [1.25, 1], 12), (.95, [1])], [
  dict(duoi=bacot, nv=[('khon', .173, .5, .74, dict(mat='cuoi', mieng='cuoi', ngh=1)), ('khon', .5, .5, .74, dict(mat='liec', mieng='mim', ngh=-16)), ('khon', .827, .5, .74, dict(mat='xiet', mieng='meo', ngh=-40, them=('mohoi',)))], tren=lambda o: T('Ba cái răng khôn, ba cách xử', o.X(.5), o.Y(.115), 36) + ''.join(T(a, o.X(x), o.Y(.83), 30) + T(b, o.X(x), o.Y(.91), 34, D0) for x, a, b in ((.173, 'lành, chải tới được', 'để lại, khám định kỳ'), (.5, 'lành, khó chải', 'bàn với bệnh nhân'), (.827, 'có bệnh', 'tính chuyện nhổ')))),
  dict(boi='pk2', nv=[('ship', .5, .69, .96, dict(mat='cuoi', mieng='cuoito', tay='chi', lat=False))], noi=[(0, 'Hiểu rồi! Giống giao hàng: đúng địa chỉ thì để, sai địa chỉ thì trả về.', dict(o=(.5, .19), n=3))]),
  dict(boi=KEM, nv=[('tuy', .5, .69, .96, dict(mat='cuoi', mieng='noi', tay='xuoi', lat=False))], noi=[(0, 'Đúng luôn. Vậy mình trả cái 38 nha.', dict(o=(.5, .16)))]),
  dict(boi='pk1', nv=[('ship', .25, .69, .88, dict(mat='soc', mieng='nghien', tay='xuoi', them=('mohoi',))), ('nga', .77, .7, .84, dict(mat='nham', mieng='noi', tay='cam', do='so'))], noi=[(0, 'Trả… liền bữa nay hả?', dict(o=(.25, .18), n=1)), (1, 'Dạ không, anh hẹn giờ giao đi.', dict(o=(.76, .18)))]),
])
