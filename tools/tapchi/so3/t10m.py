from rk import *
from t10 import *
def orang(sau=None, mau_=True):   # ổ răng vừa nhổ
    def f(o):
        s = ham(.3)(o); X, Y = o.X(.5), o.Y(.3); a, h = o.w * .2, o.h * .62
        s += P(f'M{X-a:.0f},{Y-8:.0f} C{X-a*.9:.0f},{Y+h*.5:.0f} {X-a*.8:.0f},{Y+h*.95:.0f} {X-a*.45:.0f},{Y+h:.0f} C{X-a*.15:.0f},{Y+h:.0f} {X-a*.12:.0f},{Y+h*.72:.0f} {X:.0f},{Y+h*.7:.0f} C{X+a*.12:.0f},{Y+h*.72:.0f} {X+a*.15:.0f},{Y+h:.0f} {X+a*.45:.0f},{Y+h:.0f} C{X+a*.8:.0f},{Y+h*.95:.0f} {X+a*.9:.0f},{Y+h*.5:.0f} {X+a:.0f},{Y-8:.0f} Z', '#E9A59A' if mau_ else '#8E6E4E', INK, 6)
        return s + (sau(o) if sau else '')
    return f
def gioh(o): return ''.join(P(f'M{o.X(.12+i*.2):.0f},{o.Y(.36-(i%2)*.06):.0f} C{o.X(.16+i*.2):.0f},{o.Y(.2):.0f} {o.X(.1+i*.2):.0f},{o.Y(.12):.0f} {o.X(.18+i*.2):.0f},{o.Y(-.02):.0f}', K0, '#9DB9C9', 9) for i in range(5))
A = ([(1.0, [1]), (1.05, [1.2, 1], 12)], [
  dict(boi='quan', tren=ban8, chu='Hai ngày sau khi anh Shipper nhổ răng 38', vtchu='tr', rchu=.98, nv=[('ship', .27, .6, .9, dict(mat='cuoi', mieng='cuoito', tay=((-104, 100), (110, 130)), do='trasua', do2='thuocla', lat=False)), ('tu', .77, .62, .8, dict(mat='to', mieng='noi', tay='cam', do='che'))], noi=[(0, 'Khỏe re! Làm hơi thuốc, ly trà sữa ăn mừng.', dict(o=(.33, .22), n=2)), (1, 'Bác sĩ dặn con kiêng mà?', dict(o=(.77, .26), n=2))]),
  dict(duoi=orang(), chu='Trong ổ răng', nv=[('mau', .5, .56, .9, dict(mat='nham', mieng='cuoi', ngh=1, nhan='cục máu đông'))], noi=[(0, 'Tui ngồi đây giữ ổ cho xương lành.', dict(o=(.55, .15), n=2))]),
  dict(boi=KEM, nv=[('xuong', .34, .6, .95, dict(mat='cuoi', mieng='noi')), ('xuong', .72, .72, .72, dict(mat='nham', mieng='cuoi'))], noi=[(0, 'Có anh đậy, tụi tui yên tâm.', dict(o=(.5, .2), n=2))]),
])
B = ([(1.1, [1]), (1.05, [1, 1], 12), (1.0, [1])], [
  dict(duoi=orang(gioh), nv=[('mau', .5, .5, 1.05, dict(mat='xiet', mieng='hela', tay='keo', them=('mohoi',), ngh=-6)), ('xuong', .13, .74, .8, dict(mat='soc', mieng='hela', tay='len'))], sfx=[('Rột rột rột!', .8, .2, 58, X0, -6)], noi=[(0, 'Ai hút mạnh dữ vậy? Tui bám hết nổi!', dict(o=(.33, .16), n=2)), (1, 'Đừng bỏ tụi tui!', dict(o=(.17, .46), n=1))]),
  dict(boi='tia:#9DB9C9,#C9DCE6', nv=[('mau', .55, .58, 1.0, dict(mat='xiet', mieng='hela', tay='len', ngh=26))], noi=[(0, 'Áaaa!', dict(o=(.3, .18), k='het', n=1, co=46))]),
  dict(duoi=orang(None, False), nv=[('xuong', .5, .56, .86, dict(mat='lolang', mieng='meo', tay='om', them=('khoc',))), ('ad', .86, .66, .5, dict(mat='xiet', mieng='hela', ngh=8))], noi=[(0, 'Trống trơn rồi…', dict(o=(.45, .14), n=1))]),
  dict(boi='dem', chu='Tối ngày thứ ba', nv=[('ship', .32, .67, .92, dict(mat='xiet', mieng='hela', tay='omma2', them=('nhoi',), lat=False)), ('tu', .8, .7, .78, dict(mat='lolang', mieng='noi', tay='cam2'))], noi=[(0, 'Bữa nhổ đâu có đau dữ vầy! Nó giật lên tới lỗ tai!', dict(o=(.42, .19), n=2)), (1, 'Miệng con có mùi nữa đó.', dict(o=(.82, .3), n=2))]),
])
C_ = ([(1.0, [1]), (1.0, [1, 1], 12), (1.15, [1])], [
  dict(boi='pk2', nv=[('ship', .23, .68, .9, dict(mat='lolang', mieng='noi', tay='omma', lat=False)), ('tuy', .75, .66, .92, dict(mat='thuong', mieng='noi', tay='cam', do='guong', gang=True))], noi=[(0, 'Uống kháng sinh là hết hả bác sĩ?', dict(o=(.24, .17), n=2)), (1, 'Dạ không. Cục máu đông mất rồi, xương trơ ra nên mới đau. Cái này là viêm ổ răng khô.', dict(o=(.68, .18), n=3))]),
  dict(boi=XANHN, nv=[('tuy', .5, .69, .96, dict(mat='nham', mieng='noi', tay='cam', do='chich', gang=True, lat=False))], noi=[(0, 'Tui bơm rửa nhẹ, đặt băng thuốc, rồi kê thuốc giảm đau.', dict(o=(.5, .17), n=3))]),
  dict(duoi=orang(None, False), nv=[('xuong', .5, .7, .8, dict(mat='nham', mieng='cuoi')), ('lot', .5, .4, .8, dict(mat='cuoi', mieng='noi', tay='dang', nhan='băng thuốc', mau='#F0DFA6'))], noi=[(1, 'Có tui đắp mền lại rồi nè.', dict(o=(.5, .12), n=1))]),
  dict(boi='quan', tren=ban8, chu='Cuối tháng, ở quán cô Tư', vtchu='tr', rchu=.9, nv=[('ship', .11, .62, .66, dict(mat='cuoi', mieng='cuoi', tay='cam', do='che')), ('nga', .3, .62, .68, dict(mat='cuoi', mieng='cuoito', tay='xuoi')), ('be', .5, .68, .66, dict(mat='to', mieng='noi', tay='chi', lat=False)), ('men', .72, .6, .72, dict(mat='nham', mieng='noi', tay='chong')), ('bay', .91, .62, .66, dict(mat='cuoi', mieng='cuoito', tay='cam', do='che'))],
    noi=[(2, 'Vậy rốt cuộc răng khôn có khôn không chú?', dict(o=(.32, .2), n=2)), (3, 'Nó không khôn. Nhưng bị nó hành một lần thì mình khôn ra.', dict(o=(.73, .235), n=2))]),
])
