from rk import *
from t08 import *
def tuket(o):   # cái tủ kẹt ở cửa
    X, Y = o.X(.52), o.Y(.2); h = o.h * .84
    s = R(X - 150, Y, 300, h, 4, '#F8EFE0', INK, 7) + R(X - 168, Y - 18, 336, 22, 4, '#A9744A', INK, 5) + R(X - 172, Y - 8, 26, h + 9, 4, '#A9744A', INK, 5) + R(X + 146, Y - 8, 26, h + 9, 4, '#A9744A', INK, 5)
    return s + G(f'translate({X+6:.0f},{Y+h*.55:.0f}) rotate(-7)', R(-176, -h * .4, 352, h * .8, 10, '#C58F5E', INK, 7) + P(f'M0,{-h*.4:.0f} V{h*.4:.0f}', K0, INK, 6) + C(-22, 0, 8, '#F1D27A', INK, 4) + C(22, 0, 8, '#F1D27A', INK, 4) + R(-158, -h * .34, 136, h * .68, 6, '#D6A374', '#8A5E3B', 4) + R(22, -h * .34, 136, h * .68, 6, '#D6A374', '#8A5E3B', 4))
def khucs(o):
    X, Y = o.X(.5), o.Y(.55); s = R(o.x - 9, o.y - 9, o.w + 18, o.h + 18, 0, '#E4EFF2', K0, 0) + loang(o.x, o.y, o.w, o.h, '#A9CBDD', 4, .3)
    s += P(f'M{X-190},{Y+96} C{X-190},{Y+150} {X+190},{Y+150} {X+190},{Y+96} Z', '#C8D3E0', INK, 6) + E(X, Y + 96, 190, 26, '#DDE5EC', INK, 6)
    s += G(f'translate({X-84},{Y+26}) rotate(-9) scale(.95)', P('M-84,20 C-92,-46 -44,-54 -20,-38 C-6,-30 6,-30 20,-38 C44,-54 92,-46 84,20 C60,34 40,22 16,32 C-10,40 -50,26 -84,20 Z', '#FFF1CC', INK, 7) + P('M-66,-6 C-64,-26 -44,-30 -34,-26', K0, '#fff', 7))
    s += G(f'translate({X+42},{Y+40}) rotate(14) scale(.95)', P('M-28,-46 C-10,-54 14,-52 26,-44 C26,0 12,46 -4,50 C-20,46 -30,0 -28,-46 Z', '#FBE7B4', INK, 7)) + G(f'translate({X+118},{Y+44}) rotate(-20) scale(.95)', P('M-28,-46 C-10,-54 14,-52 26,-44 C28,0 18,46 2,50 C-16,46 -30,0 -28,-46 Z', '#FBE7B4', INK, 7))
    return s
A = ([(1.1, [1]), (.95, [1.1, 1], 12)], [
  dict(boi='quan', duoi=tuket, nv=[('ship', .16, .66, .84, dict(mat='xiet', mieng='nghien', tay='dang', them=('mohoi',), lat=False)), ('tu', .87, .68, .78, dict(mat='soc', mieng='hela', tay='gio2'))], noi=[(0, 'Cái tủ bự quá, đẩy hoài không lọt cô Tư ơi!', dict(o=(.2, .2), n=3)), (1, 'Đẩy nữa là sập cửa tui đó!', dict(o=(.84, .24), n=2))]),
  dict(boi=KEM, nv=[('ship', .5, .69, .96, dict(mat='cuoi', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Vậy tháo ra từng khúc rồi đem vô!', dict(o=(.5, .16)))]),
  dict(boi=LAMN, nv=[('men', .5, .69, .98, dict(mat='liec', mieng='meo', tay='omma', them=('mohoi',), lat=False))], noi=[(0, 'Sao tui nghe quen quen ta…', dict(o=(.5, .16)))]),
])
B = ([(1.1, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='pk2', chu='Chiều đó, tới lượt Men', nv=[('tuy', .2, .63, .88, dict(mat='thuong', mieng='', tay='cam', do='tk', gang=True, khau=True)), ('men', .53, .71, .86, dict(mat='lolang', mieng='nghien', tay='xuoi', lat=False)), ('nga', .85, .64, .84, dict(mat='nham', mieng='', tay='cam', do='guong', gang=True, khau=True))],
    noi=[(0, 'Thấy rung, thấy ép là bình thường. Thấy đau thì giơ tay trái.', dict(o=(.29, .24), n=3)), (1, 'Dạ. Tủ cô Tư cũng bắt đầu y vậy.', dict(o=(.71, .2), n=2))]),
  dict(duoi=ham(.36), nv=[('rang', .18, .52, .88, dict(mat='xiet', mieng='meo', ngh=-4)), ('khon', .63, .66, .86, dict(mat='xiet', mieng='nghien', ngh=-50, them=('mohoi',)))], noi=[(1, 'Cửa nhỏ quá, tui ra không lọt!', dict(o=(.62, .16)))]),
  dict(duoi=ham(.3), nv=[('mk', .3, .42, .92, dict(mat='nham', mieng='noi', nhan='mũi khoan')), ('khon', .8, .7, .74, dict(mat='soc', mieng='o', ngh=-50))], noi=[(0, 'Để tui chia đôi cho.', dict(o=(.7, .13), n=1))]),
  dict(duoi=ham(.34), nv=[('xuong', .24, .7, 1.0, dict(mat='cuoi', mieng='cuoito')), ('khon', .72, .56, .9, dict(mat='lolang', mieng='noi', ngh=-46, them=('mohoi',)))], noi=[(0, 'Chia răng thì tui khỏi bị gọt nhiều. Đội ơn nghen!', dict(o=(.27, .2), n=2)), (1, 'Còn tui thì sao?!', dict(o=(.8, .17), n=1))]),
])
C_ = ([(1.05, [1, 1.05], 12), (1.0, [1]), (1.05, [1.1, 1], 12)], [
  dict(boi='tia:#8FA8D8,#B4C6E8', nv=[('khon', .5, .66, 1.05, dict(mat='xiet', mieng='hela', ngh=-8))], tren=lambda o: P(f'M{o.X(.49):.0f},{o.Y(.42):.0f} l16,40 l-20,34 l18,40 l-14,40', K0, INK, 9), sfx=[('Cắc!', .5, .14, 74, D0, -5)]),
  dict(duoi=khucs, nhan=[('thân răng', .3, .3, .36, .5), ('chân gần', .58, .25, .58, .48), ('chân xa', .84, .33, .74, .52)]),
  dict(boi='pk2', nv=[('nga', .25, .67, .88, dict(mat='thuong', mieng='', tay='cam', do='guong', gang=True, khau=True)), ('tuy', .76, .66, .9, dict(mat='cuoi', mieng='', tay='chi', gang=True, khau=True))], noi=[(0, 'Thân răng, chân gần, chân xa… đủ ba khúc rồi cô.', dict(o=(.28, .18), n=2)), (1, 'Ráp thử coi đủ chưa, bơm rửa sạch rồi hãy khâu.', dict(o=(.75, .18), n=2))]),
  dict(boi=HONG, nv=[('men', .5, .69, .98, dict(mat='liec', mieng='', tay='chi', them=('gon', 'sung:#E6B48A'), lat=False))], noi=[(0, 'Ba úc ì ính ấy ái ô?', dict(o=(.5, .15), n=1))]),
  dict(boi='pk1', nv=[('nga', .27, .71, .78, dict(mat='lim', mieng='noi', tay='khoanh')), ('tuy', .75, .69, .82, dict(mat='cuoi', mieng='cuoito', tay='xuoi'))], noi=[(0, 'Nó hỏi ba khúc thì tính tiền mấy cái.', dict(o=(.3, .19), n=3)), (1, 'Một cái!', dict(o=(.77, .2), n=1))]),
])
