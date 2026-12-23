from rk import *
from t07 import *
def nuatren(o):   # ổ mắt, xoang hàm, răng trên xếp từ trên xuống
    a, w = o.x - 9, o.w + 18; s = R(a, o.y - 9, w, o.h + 18, 0, '#F1DFB2', K0, 0) + ''.join(E(o.X(.04 + .92 * random.Random(i).random()), o.Y(.1 + .8 * random.Random(i + 50).random()), 9, 6, '#DDC48A', K0, 0) for i in range(26))
    s += P(f'M{o.X(.3):.0f},{o.Y(.3):.0f} C{o.X(.1):.0f},{o.Y(.3):.0f} {o.X(.04):.0f},{o.Y(.04):.0f} {o.X(.3):.0f},{o.Y(-.02):.0f} C{o.X(.5):.0f},{o.Y(-.06):.0f} {o.X(.62):.0f},{o.Y(.12):.0f} {o.X(1.02):.0f},{o.Y(.1):.0f} V{o.Y(.22):.0f} C{o.X(.6):.0f},{o.Y(.24):.0f} {o.X(.5):.0f},{o.Y(.32):.0f} {o.X(.3):.0f},{o.Y(.3):.0f} Z', '#F7D3C9', '#C9A96A', 6)
    s += P(f'M{o.X(.4):.0f},{o.Y(.14):.0f} C{o.X(.6):.0f},{o.Y(.2):.0f} {o.X(.8):.0f},{o.Y(.16):.0f} {o.X(1.02):.0f},{o.Y(.16):.0f}', K0, INK, 30) + P(f'M{o.X(.4):.0f},{o.Y(.14):.0f} C{o.X(.6):.0f},{o.Y(.2):.0f} {o.X(.8):.0f},{o.Y(.16):.0f} {o.X(1.02):.0f},{o.Y(.16):.0f}', K0, '#F3C95B', 20)
    X, Y, r = o.X(.31), o.Y(.13), o.h * .115; s += C(X, Y, r, '#fff', INK, 6) + C(X - r * .5, Y, r * .5, '#7A5237', INK, 5) + C(X - r * .62, Y, r * .22, INK, K0, 0) + C(X - r * .75, Y - r * .2, r * .11, '#fff', K0, 0)
    s += P(f'M{a},{o.Y(.86):.0f} H{a+w} V{o.y+o.h+9} H{a} Z', '#F2AAB1', INK, 5)
    return s + P(f'M{a},{o.Y(.93):.0f} H{a+w} V{o.y+o.h+9} H{a} Z', '#F8E9E3', K0, 0)
A = ([(1.0, [1]), (1.05, [1.1, 1], 12)], [
  dict(boi='pk1', nv=[('bay', .3, .6, .92, dict(mat='thuong', mieng='meo', tay='cam2', them=('kinhden',))), ('be', .75, .68, .82, dict(mat='to', mieng='noi', tay='xuoi'))], noi=[(0, 'Lại đây ngoại ngó con lần chót. Chút nữa biết đâu ngoại hết thấy.', dict(o=(.32, .17), n=2)), (1, 'Ủa, ngoại đi nhổ răng mà?', dict(o=(.77, .2), n=2))]),
  dict(boi=LAN, nv=[('bay', .5, .69, .98, dict(mat='thuong', mieng='noi', tay='chi', them=('kinhden',), lat=False))], noi=[(0, 'Bà Tám đầu ngõ nói nhổ răng hàm trên là mù mắt đó con!', dict(o=(.5, .17), n=3))]),
  dict(boi='pk3', nv=[('tuy', .5, .69, .96, dict(mat='lim', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Chú Bảy ơi, tới lượt chú!', dict(o=(.5, .15)))]),
])
B = ([(1.35, [1]), (1.0, [1.1, 1], 12), (1.0, [1])], [
  dict(duoi=nuatren, nv=[('xg', .5, .5, 1.0, dict(mat='cuoi', mieng='noi', tay='chao', nhan='xoang hàm')), ('khon', .8, .74, .68, dict(mat='lim', mieng='noi', nguoc=True, ngh=2))], nhan=[('dây thị giác, đi thẳng lên não', .75, .05, .76, .15), ('răng 28', .9, .93)],
    noi=[(None, 'Tui có quen anh đâu!', dict(o=(.17, .37), toi=(.27, .22), n=2)), (0, 'Hàng xóm của ảnh là tui nè.', dict(o=(.24, .6), n=2)), (1, 'Tui cũng đâu có dây nào nối tới mắt.', dict(o=(.54, .8), n=2))]),
  dict(boi='pk1', nv=[('tuy', .5, .69, .94, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Mắt nhìn bằng dây thị giác. Răng trên có dây khác, đường đi khác chú ơi.', dict(o=(.5, .18), n=3))]),
  dict(boi=KEM, nv=[('bay', .5, .7, .96, dict(mat='thuong', mieng='noi', tay='xuoi', them=('kinhden',), lat=False))], noi=[(0, 'Vậy sao có người nhổ răng xong, ít lâu mắt mờ?', dict(o=(.5, .16)))]),
  dict(boi='pk2', nv=[('tuy', .25, .67, .9, dict(mat='thuong', mieng='noi', tay='cam2')), ('bay', .77, .67, .88, dict(mat='thuong', mieng='cuoi', tay='omdau' if 0 else 'cam2', them=('kinhden',)))], noi=[(0, 'Lớn tuổi hay phải nhổ răng, mà cũng hay bị cườm mắt. Trùng lúc nên người ta đổ cho cái răng.', dict(o=(.36, .19), n=3)), (1, 'À, trùng hợp!', dict(o=(.84, .2), n=1))]),
])
C_ = ([(1.0, [1]), (1.05, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='pk2', chu='Mười phút sau', nv=[('bay', .3, .67, .92, dict(mat='thuong', mieng='', tay='nhun', them=('kinhden', 'gon')))  , ('be', .76, .72, .82, dict(mat='lim', mieng='noi', tay='chi'))], noi=[(0, 'Trời ơi, tối thui! Tui hết thấy rồi!', dict(o=(.42, .16), n=2)), (1, 'Tại ngoại chưa gỡ kính.', dict(o=(.8, .2), n=2))]),
  dict(boi='tia:#F6D88C,#FBEBC2', nv=[('bay', .5, .68, 1.0, dict(mat='to', mieng='cuoito', tay='gio2', lat=False))], noi=[(0, 'Thấy rồi! Thấy hết trơn!', dict(o=(.5, .15)))]),
  dict(boi=XANHN, nv=[('nga', .5, .69, .96, dict(mat='cuoi', mieng='noi', tay='dua', do='so', lat=False))], noi=[(0, 'Dạ, vậy chú thấy tờ hóa đơn này chưa?', dict(o=(.5, .16)))]),
  dict(boi='pk1', nv=[('bay', .25, .68, .9, dict(mat='thuong', mieng='meo', tay='xuoi', them=('kinhden',))), ('tuy', .76, .66, .9, dict(mat='cuoi', mieng='noi', tay='chong'))], noi=[(0, 'Ủa, sao tự nhiên tối lại rồi ta…', dict(o=(.24, .17), n=2)), (1, 'Chú đừng hỉ mũi mạnh nghen. Uống nước mà trào lên mũi thì quay lại liền.', dict(o=(.7, .18), n=3))]),
])
