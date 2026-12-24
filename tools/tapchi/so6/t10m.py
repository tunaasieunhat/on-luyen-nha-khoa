from ts import *
from t10 import *
A = ([(1.05, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='pk1', chu='Hai mươi tháng sau', nv=[('nga', .27, .67, .88, dict(mat='cuoi', mieng='cuoito', tay='gio2')), ('tuy', .77, .66, .9, dict(mat='cuoi', mieng='noi', tay='gio', do='khay', lat=True))], noi=[(0, 'Tháo niềng rồi! Tự do rồi!', dict(o=(.28, .22), n=1)), (1, 'Khoan, còn cái này nữa em.', dict(o=(.74, .15), n=2))]),
  dict(boi=LAMN, nv=[('nga', .5, .7, .96, dict(mat='soc', mieng='noi', tay='chixuong', lat=False))], noi=[(0, 'Hàm duy trì? Đeo tới chừng nào hả cô?', dict(o=(.5, .15), n=2))]),
  dict(boi=KEM, nv=[('tuy', .5, .7, .96, dict(mat='nham', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Tới chừng nào em còn muốn nó đứng yên.', dict(o=(.5, .15), n=2))]),
])
B = ([(1.05, [1]), (1.05, [1.05, 1], 12), (1.05, [1])], [
  dict(duoi=khe(ym=.5, yx=.86, trai=.24), chu='Quanh cổ răng', nv=[('thun', .42, .62, .72, dict(mat='lolang', mieng='noi', tay='keo', mau='#F3C08A', nhan='sợi nướu')), ('xuong', .8, .78, .62, dict(mat='thuong', mieng='noi'))], noi=[(0, 'Tụi tui còn căng như dây thun, nhớ chỗ cũ quá!', dict(o=(.46, .22), n=2)), (1, 'Tui thì chưa cứng hẳn.', dict(o=(.82, .4), n=2))]),
  dict(boi='tia:#F3D58A,#F9E9BC', nv=[('cua', .27, .62, .95, dict(mat='cuoi', mieng='noi', ngh=-14, tay='chi')), ('cua', .6, .63, .9, dict(mat='nham', mieng='cuoito', ngh=11)), ('cua', .86, .64, .85, dict(mat='cuoi', mieng='cuoito', ngh=-8))], noi=[(0, 'Về quê thôi anh em ơi!', dict(o=(.42, .15), n=1))]),
  dict(boi=XANHN, nv=[('khay', .5, .6, 1.0, dict(mat='gian', mieng='hela', tay='dang', nhan='hàm duy trì'))], noi=[(0, 'Đứng lại hết! Chưa ai cho về!', dict(o=(.5, .15), n=1))]),
  dict(boi='quan', tren=ban8, chu='Một tháng sau', nv=[('nga', .28, .64, .88, dict(mat='xiet', mieng='meo', tay='gio', do='khay', lat=False)), ('men', .78, .63, .88, dict(mat='liec', mieng='noi', tay='khoanh'))], noi=[(0, 'Sao hàm duy trì đeo vô chật cứng vậy nè?', dict(o=(.38, .25), n=2)), (1, 'Bà bỏ quên mấy bữa rồi?', dict(o=(.78, .17), n=2))]),
])
C_ = ([(1.0, [1, 1.05], 12), (1.05, [1]), (1.1, [1])], [
  dict(boi=HONG, nv=[('nga', .5, .71, .94, dict(mat='lolang', mieng='noi', tay='cam2', lat=False))], noi=[(0, 'Có… mười ngày thôi hà.', dict(o=(.5, .15), n=1))]),
  dict(boi=LAN, nv=[('tuy', .5, .71, .94, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Răng đang về quê đó. Còn đeo vô được thì đeo lại liền, rồi tới cô coi.', dict(o=(.5, .17), n=3))]),
  dict(boi='pk3', nv=[('men', .27, .67, .88, dict(mat='nham', mieng='noi', tay='chi')), ('nga', .77, .67, .88, dict(mat='xiet', mieng='nghien', tay='omma2'))], noi=[(0, 'Hai mươi tháng xây nhà, mười ngày bỏ hoang.', dict(o=(.3, .15), n=2)), (1, 'Ông im giùm tui đi!', dict(o=(.78, .16), n=1))]),
  dict(boi='quan', tren=ban8, nv=[('tam', .22, .64, .86, dict(mat='nham', mieng='noi', tay='gio', do='lyham', lat=False)), ('nga', .57, .64, .84, dict(mat='lim', mieng='mim', tay='xuoi', lat=True)), ('be', .86, .69, .74, dict(mat='cuoi', mieng='noi', tay='xuoi'))], noi=[(0, 'Răng bà tháo ra mỗi tối, có chạy đi đâu!', dict(o=(.24, .14), n=2)), (2, 'Nó ở trong ly, chạy đường nào được bà cố!', dict(o=(.76, .15), n=2))]),
])
