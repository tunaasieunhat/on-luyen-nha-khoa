from nc import *
from t08 import *
def nep(o):   # sợi nẹp dán ngang các răng cửa
    y = o.Y(.405); return P(f'M{o.X(.1):.0f},{y:.0f} C{o.X(.3):.0f},{y+10:.0f} {o.X(.7):.0f},{y+10:.0f} {o.X(.9):.0f},{y:.0f}', K0, INK, 13) + P(f'M{o.X(.1):.0f},{y:.0f} C{o.X(.3):.0f},{y+10:.0f} {o.X(.7):.0f},{y+10:.0f} {o.X(.9):.0f},{y:.0f}', K0, '#C8D3E0', 6)
def nuoutr(o, y=.8): return P(f'M{o.x-9},{o.Y(y-.06):.0f} ' + ' '.join(f'C{o.X(a-.05):.0f},{o.Y(y-.06):.0f} {o.X(a-.06):.0f},{o.Y(y+.06):.0f} {o.X(a):.0f},{o.Y(y+.06):.0f} C{o.X(a+.06):.0f},{o.Y(y+.06):.0f} {o.X(a+.06):.0f},{o.Y(y-.05):.0f} {o.X(a+.14):.0f},{o.Y(y-.05):.0f}' for a in (.22, .5, .78)) + f' L{o.x+o.w+9},{o.Y(y-.06):.0f} V{o.y+o.h+9} H{o.x-9} Z', '#EE9BA6', INK, 6)
A = ([(1.0, [1]), (1.0, [1.1, 1], 12)], [
  dict(boi='quan', tren=ban8, nv=[('bay', .28, .6, .88, dict(mat='lolang', mieng='noi', tay='chi')), ('be', .77, .66, .82, dict(mat='cuoi', mieng='noi', tay='gio', do='chinha'))], noi=[(0, 'Cái răng cửa này nó đung đưa như võng rồi.', dict(o=(.3, .16), n=2)), (1, 'Để con cột chỉ giựt cho. Con làm rồi, dễ ợt!', dict(o=(.76, .15), n=2))]),
  dict(boi=HONG, nv=[('be', .5, .71, .96, dict(mat='to', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Răng con rụng thì mọc răng mới. Răng ngoại rụng thì mọc cái gì?', dict(o=(.5, .16), n=3))]),
  dict(boi=XANHN, nv=[('bay', .5, .69, .96, dict(mat='lim', mieng='ngang', tay='xuoi', lat=False))], noi=[(0, '…', dict(o=(.5, .14), co=48))]),
])
B = ([(1.2, [1]), (1.0, [1, 1.15], 12), (1.05, [1])], [
  dict(duoi=lambda o: catdoc(o, .7, 1, .5, .1), chu='Dưới cái răng lung lay', nv=[('dc', .27, .74, .72, dict(mat='xiet', mieng='noi', tay='keo')), ('xuong', .82, .86, .74, dict(mat='lolang', mieng='noi'))], noi=[(0, 'Còn có mấy đứa tụi tui thôi, ráng ôm cho chặt!', dict(o=(.22, .27), n=2)), (1, 'Tui giờ lùn có một nửa hà.', dict(o=(.81, .3), n=2))]),
  dict(boi='tia:#F3D58A,#F9E9BC', nv=[('cua', .5, .6, 1.2, dict(mat='xiet', mieng='hela', ngh=-13, them=('mohoi',)))], sfx=[('lắc', .2, .56, 40, D0, -10), ('lắc', .8, .7, 40, D0, 8)], noi=[(0, 'Ai cắn mạnh là tui té thiệt đó!', dict(o=(.52, .13), n=2))]),
  dict(boi='pk1', nv=[('tuy', .5, .7, .94, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Xương còn giữ được một nửa thì còn cơ hội. Mình tìm coi vì sao nó lung lay đã.', dict(o=(.5, .17), n=3))]),
  dict(boi='pk3', nv=[('nga', .27, .67, .88, dict(mat='to', mieng='noi', tay='gio', do='phim')), ('men', .77, .67, .88, dict(mat='lolang', mieng='noi', tay='xuoi'))], noi=[(0, 'Dạ, vừa bị nha chu, vừa bị răng trên gõ trúng hoài.', dict(o=(.3, .15), n=2)), (1, 'Hèn chi. Ai mà chịu nổi!', dict(o=(.78, .16), n=2))]),
])
C_ = ([(1.1, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='mau:#F8E9E3', chu='Làm sạch túi, chỉnh chỗ cắn trúng, rồi nẹp lại', rchu=.9, nv=[('cua', .22, .6, 1.25, dict(mat='cuoi', mieng='noi', ngh=0)), ('cua', .5, .6, 1.25, dict(mat='nham', mieng='noi', ngh=0)), ('cua', .78, .6, 1.25, dict(mat='cuoi', mieng='cuoito', ngh=0))], tren=lambda o: nep(o) + nuoutr(o, .8), noi=[(0, 'Vịn tụi tui nè!', dict(o=(.27, .21), n=1)), (1, 'Cảm ơn hai anh nghen.', dict(o=(.62, .2), n=1))]),
  dict(boi='mau:#F0D9C8', chu='Vài tháng sau', nv=[('dc', .5, .64, 1.15, dict(mat='cuoi', mieng='cuoito', tay='keo'))], noi=[(0, 'Hết bị giật, tụi tui đỡ mệt rồi!', dict(o=(.56, .19), n=2))]),
  dict(boi=KEM, nv=[('bay', .5, .69, .96, dict(mat='cuoi', mieng='cuoito', tay='cam', do='che', lat=False))], noi=[(0, 'Nhai êm rồi! Đỡ đung đưa nhiều lắm.', dict(o=(.5, .15), n=2))]),
  dict(boi='quan', tren=ban8, nv=[('be', .27, .66, .82, dict(mat='lap', mieng='noi', tay='cam2')), ('bay', .75, .62, .86, dict(mat='soc', mieng='hela', tay='omma'))], noi=[(0, 'Vậy ngoại cho con mượn cái răng bỏ dưới gối nghen?', dict(o=(.28, .15), n=2)), (1, 'Không! Ngoại còn xài!', dict(o=(.77, .15), n=1))]),
])
