from ts import *
from t03 import *
A = ([(1.0, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='dem', chu='Ba tháng sau, hai giờ khuya', nv=[('nga', .42, .69, .98, dict(mat='soc', mieng='niengnoi', tay='omma2', them=('mohoi',), lat=False))], noi=[(0, 'Chết rồi, răng mình lung lay hết trơn!', dict(o=(.42, .24), n=1))]),
  dict(boi='quan', tren=ban8, nv=[('tu', .5, .68, .86, dict(mat='nham', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Tui nghe nói niềng xong, bốn chục tuổi là rụng sạch đó!', dict(o=(.5, .15), n=2))]),
  dict(boi=HONG, nv=[('nga', .5, .7, .96, dict(mat='xiet', mieng='niengnoi', tay='omdau', lat=False))], noi=[(0, 'Cô Tư đừng có hù con!', dict(o=(.5, .14), n=1))]),
])
B = ([(1.05, [1]), (1.05, [1, 1.05], 12), (1.05, [1])], [
  dict(duoi=omrang(.26, xa=.18), chu='Trong khi đó, quanh chân răng', nv=[('dc', .31, .6, .84, dict(mat='nham', mieng='noi', tay='keo')), ('xuong', .78, .68, .74, dict(mat='cuoi', mieng='cuoi'))], noi=[(0, 'Đang dời nhà mà. Phải nới dây ra chút mới khiêng được!', dict(o=(.5, .17), n=2))]),
  dict(boi='mau:#F4E4BA', nv=[('hcb', .34, .6, .82, dict(mat='soc', mieng='noi', tay='xuong')), ('cua', .8, .52, .82, dict(mat='gian', mieng='noi', ngh=8))], noi=[(0, 'Ủa, chân răng hả? Xin lỗi, gặm lộn rồi!', dict(o=(.36, .16), n=2)), (1, 'Ê!', dict(o=(.76, .12), n=1))]),
  dict(boi=LAMN, nv=[('cuacut', .5, .56, 1.0, dict(mat='lolang', mieng='noi', nhan='tiêu chóp chân răng'))], noi=[(0, 'Tui lùn đi một chút nè.', dict(o=(.5, .14), n=1))]),
  dict(boi='pk1', nv=[('nga', .25, .68, .88, dict(mat='lolang', mieng='niengnoi', tay='xuoi')), ('tuy', .74, .67, .9, dict(mat='thuong', mieng='noi', tay='gio', do='phim'))], noi=[(0, 'Vậy là yếu thiệt hả cô?', dict(o=(.25, .15), n=2)), (1, 'Đa số chỉ mòn chút xíu ở chóp. Bị nặng thì chừng một tới năm phần trăm số răng.', dict(o=(.68, .17), n=3))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='pk3', nv=[('men', .26, .67, .88, dict(mat='to', mieng='noi', tay='xuoi')), ('tuy', .75, .66, .9, dict(mat='thuong', mieng='noi', tay='chi'))], noi=[(0, 'Làm sao biết ai nằm trong số xui đó?', dict(o=(.27, .15), n=2)), (1, 'Chụp phim trước. Niềng được nửa năm, một năm thì chụp lại. Mòn nhiều là phải nghỉ.', dict(o=(.72, .16), n=3))]),
  dict(boi=KEM, nv=[('nga', .5, .71, .94, dict(mat='to', mieng='niengnoi', tay='omma', lat=False))], noi=[(0, 'Còn lung lay thì sao cô? Em sợ rớt vô tô bún.', dict(o=(.5, .15), n=2))]),
  dict(boi=XANHN, nv=[('tuy', .5, .71, .94, dict(mat='cuoi', mieng='noi', tay='cam2', lat=False))], noi=[(0, 'Hết kéo thì xương chắc lại, răng cũng chắc theo. Lung lay nhiều thì báo cô liền.', dict(o=(.5, .17), n=3))]),
  dict(boi='quan', tren=ban8, nv=[('tu', .22, .65, .78, dict(mat='liec', mieng='noi', tay='xuoi')), ('tam', .56, .64, .84, dict(mat='cuoi', mieng='noi', tay='chi', lat=True)), ('nga', .86, .66, .78, dict(mat='cuoi', mieng='nieng', tay='xuoi', lat=True))], noi=[(0, 'Vậy chớ ai bốn chục tuổi rụng sạch?', dict(o=(.21, .16), n=2)), (1, 'Má nè! Mà má có niềng bữa nào đâu!', dict(o=(.61, .16), n=2))]),
])
