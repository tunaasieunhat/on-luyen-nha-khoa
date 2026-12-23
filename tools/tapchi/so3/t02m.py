from rk import *
from t02 import *
def ghexe(o):   # hàng ghế xe đò
    Y = o.Y(.62); s = R(o.x - 9, o.Y(.12), o.w + 18, o.h * .5, 0, '#DCECF2', K0, 0) + ''.join(R(o.X(.03 + i * .245), o.Y(.17), o.w * .2, o.h * .3, 14, '#BFE0EE', '#8DB4C4', 5) for i in range(4))
    return s + R(o.x - 9, Y, o.w + 18, o.h, 0, '#C9B08A', K0, 0) + ''.join(R(o.X(.04 + i * .235), o.Y(.5), o.w * .19, o.h * .4, 18, '#5FA08E', INK, 5) for i in range(3))
def hang(o): return R(o.x - 9, o.y - 9, o.w + 18, o.h + 18, 0, '#D9C6A8', K0, 0) + P(f'M{o.x-9},{o.y-9} H{o.x+o.w+9} V{o.Y(.55):.0f} C{o.X(.9):.0f},{o.Y(.1):.0f} {o.X(.2):.0f},{o.Y(.05):.0f} {o.x-9},{o.Y(.6):.0f} Z', '#B79C78', '#A08560', 5) + loang(o.x, o.y, o.w, o.h, '#8A6E4C', 4, .14)
A = ([(1.0, [1]), (1.0, [1.25, 1], 12)], [
  dict(boi='lop', nv=[('nga', .24, .62, .88, dict(mat='to', mieng='noi', tay='cam', do='phim')), ('men', .76, .61, .9, dict(mat='nham', mieng='cuoito', tay='khoanh'))],
    noi=[(0, 'Ê Men, răng 48 của ông nằm xéo queo luôn nè.', dict(o=(.28, .16))), (1, 'Nó nằm nghỉ đó. Tui học nhiều quá mà.', dict(o=(.74, .16)))]),
  dict(duoi=ghexe, chu='Trong hàm dưới của Men, mấy năm trước', rchu=1.0, nv=[('rang', .15, .66, .66, dict(mat='nham', mieng='cuoi', ngh=1)), ('rang', .43, .66, .66, dict(mat='cuoi', mieng='cuoito', ngh=-2)), ('rang', .71, .66, .66, dict(mat='thuong', mieng='noi', nhan='răng 7', ngh=2))],
    noi=[(2, 'Ngồi sát vô anh em ơi!', dict(o=(.5, .25), n=1))]),
  dict(boi=KEM, nv=[('khon', .5, .6, .94, dict(mat='lolang', mieng='hela', tay='len', nhan='răng 8'))], noi=[(0, 'Chờ em với!', dict(o=(.5, .14), k='het', n=1))]),
])
B = ([(1.0, [1]), (1.0, [1, 1.1], 12), (1.05, [1])], [
  dict(duoi=ham(.44), nv=[('rang', .2, .5, .84, dict(mat='nham', mieng='mim', ngh=2, nhan='răng 6')), ('rang', .47, .5, .84, dict(mat='gian', mieng='noi', ngh=-2, nhan='răng 7')), ('khon', .77, .64, .78, dict(mat='lolang', mieng='noi', ngh=-26))],
    noi=[(1, 'Tới trễ vậy em? Kín hết chỗ rồi!', dict(o=(.36, .15))), (2, 'Cho em ngồi ké chút đi anh.', dict(o=(.8, .17)))]),
  dict(duoi=ham(.4), nv=[('rang', .27, .52, .82, dict(mat='xiet', mieng='meo', ngh=-5)), ('khon', .64, .6, .8, dict(mat='nham', mieng='cuoi', ngh=-52))], noi=[(1, 'Thôi, em dựa đỡ vô anh nghen.', dict(o=(.6, .16)))]),
  dict(duoi=ham(.4), nv=[('rang', .36, .56, 1.0, dict(mat='lim', mieng='noi', ngh=-6)), ('khon', .98, .62, .9, dict(mat='nham', mieng='o', ngh=-58))], noi=[(0, 'Ê, nặng à nha.', dict(o=(.38, .14), n=1))], sfx=[('khò… khò…', .8, .27, 32, X0, -6)]),
  dict(boi='lop', nv=[('nga', .25, .64, .92, dict(mat='thuong', mieng='noi', tay='suynghi')), ('men', .75, .63, .94, dict(mat='liec', mieng='noi', tay='chong'))], noi=[(0, 'Mà sao đủ ba mươi hai cái lại không đủ chỗ ta?', dict(o=(.28, .17))), (1, 'Chắc ông bà mình hồi xưa hàm bự hơn.', dict(o=(.74, .17)))]),
])
C_ = ([(1.05, [1, 1.05], 12), (1.0, [1]), (1.0, [1.1, 1], 12)], [
  dict(duoi=hang, chu='Ông bà hồi xưa', nv=[('bay', .5, .67, 1.0, dict(mat='cuoi', mieng='cuoito', tay='cam', do='dui', lat=False))], sfx=[('Rộp rộp!', .74, .2, 46, V0, 5)], noi=[(0, 'Dai mới ngon!', dict(o=(.27, .3), n=1))]),
  dict(boi=LAN, chu='Men bây giờ', nv=[('men', .5, .67, 1.0, dict(mat='nham', mieng='o', tay='uong', do='trasua', lat=False))], sfx=[('Rột… rột…', .66, .16, 48, X0, -4)]),
  dict(boi='pk1', nv=[('tuy', .24, .66, .9, dict(mat='thuong', mieng='noi', tay='cam2')), ('men', .77, .66, .9, dict(mat='to', mieng='noi', tay='xuoi'))], noi=[(0, 'Đồ ăn mềm, hàm ít phải nhai nên hàm nhỏ hơn. Đứa mọc sau cùng là đứa thiếu chỗ.', dict(o=(.34, .19), n=3)), (1, 'Vậy giờ em nhai khô mực thì nó có đứng lên không cô?', dict(o=(.8, .2), n=3))]),
  dict(boi=HONG, nv=[('tuy', .5, .7, .98, dict(mat='cuoi', mieng='noi', tay='xuoi', lat=False))], noi=[(0, 'Trễ rồi em. Hàm em lớn xong rồi.', dict(o=(.5, .16)))]),
  dict(boi=XANHN, nv=[('men', .5, .7, .98, dict(mat='xiet', mieng='nghien', tay='gio', do='khomuc', lat=False, them=('mohoi',)))], noi=[(0, 'Em lỡ mua một ký rồi…', dict(o=(.5, .15), n=1))]),
])
