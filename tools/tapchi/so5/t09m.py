from ic import *
from t09 import *
def bay_(o):   # hàm giả đang bay
    x, y = o.X(.52), o.Y(.52); return P(f'M{o.X(.31):.0f},{o.Y(.6):.0f} C{o.X(.36):.0f},{o.Y(.44):.0f} {o.X(.42):.0f},{o.Y(.42):.0f} {o.X(.455):.0f},{o.Y(.47):.0f}', K0, '#8E9BB0', 7, 'stroke-dasharray="16 13"') + hamgiav(0, 0, 118).replace('translate(0,0)', f'translate({x:.0f},{y:.0f}) rotate(24)', 1)
A = ([(1.1, [1]), (1.0, [1.05, 1], 12)], [
  dict(boi='quan', tren=lambda o: ban8(o) + bay_(o), nv=[('tam', .21, .63, .88, dict(mat='cuoi', mieng='hela', tay='chong', lat=False)), ('tu', .81, .65, .8, dict(mat='soc', mieng='noi', tay='xuoi'))], sfx=[('vèo!', .5, .33, 44, D0, -8)], can=[(.42, .38, .64, .66)], noi=[(0, 'Ha ha ha… ha…', dict(o=(.22, .12), n=1)), (1, 'Má ơi, hàm răng bay vô nồi chè của con!', dict(o=(.76, .13), n=2))]),
  dict(boi=KEM, nv=[('be', .5, .72, .98, dict(mat='cuoi', mieng='cuoito', tay='gio', lat=False))], noi=[(0, 'Răng bà cố biết bay kìa! Cười nữa đi bà cố!', dict(o=(.5, .15), n=2))]),
  dict(boi=HONG, nv=[('tam', .5, .71, .96, dict(mat='xiet', mieng='meo', tay='omma', lat=False))], noi=[(0, 'Hồi mới làm nó khít lắm mà…', dict(o=(.5, .14), n=2))]),
])
B = ([(1.05, [1]), (1.0, [1.1, 1], 12), (1.05, [1])], [
  dict(duoi=duoiham(.66, .05), chu='Hồi mới làm, giữa hàm và nướu', rchu=.9, nv=[('hg', .84, .44, .62, dict(mat='cuoi', mieng='cuoi')), ('giot', .42, .52, .74, dict(mat='nham', mieng='noi', tay='dang'))], noi=[(1, 'Hàm khít thì chỉ cần một lớp tui mỏng dính là đủ giữ.', dict(o=(.62, .15), n=2))]),
  dict(duoi=duoiham(.74, .2), chu='Mười lăm năm sau', nv=[('xuong', .5, .9, .7, dict(mat='nham', mieng='noi'))], noi=[(0, 'Tui lùn dần. Còn cái hàm thì y như cũ.', dict(o=(.5, .24), n=2))], nhan=[('hở', .2, .6)]),
  dict(boi='dem', nv=[('nuou', .34, .74, .8, dict(mat='gian', mieng='noi', mau='#DD6F78')), ('vk', .78, .72, .66, dict(mat='nham', mieng='cuoito', mau='#E9E3D2', nhan='nấm Candida'))], noi=[(0, 'Ban đêm cũng đè tui, nghỉ chút đi!', dict(o=(.44, .2), n=2))]),
  dict(boi='pk1', nv=[('tuy', .28, .67, .88, dict(mat='thuong', mieng='noi', tay='gio', do='hamgia', gang=True)), ('tam', .78, .68, .88, dict(mat='cuoi', mieng='noi', tay='chong'))], noi=[(0, 'Hàm này mấy năm rồi bà? Tối bà có tháo ra không?', dict(o=(.33, .14), n=2)), (1, 'Mười lăm năm, còn mới! Tháo ra lỡ khuya có khách thì sao?', dict(o=(.76, .16), n=3))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='pk3', nv=[('men', .26, .67, .88, dict(mat='thuong', mieng='noi', tay='cam2')), ('nga', .75, .67, .88, dict(mat='cuoi', mieng='noi', tay='gio', do='mauham'))], noi=[(0, 'Hở ít thì đệm thêm nhựa vô mặt trong. Cũ quá thì làm hàm mới.', dict(o=(.3, .15), n=3)), (1, 'Hàm dưới lỏng hoài thì cắm hai implant, bấm vô như nút áo.', dict(o=(.76, .15), n=3))]),
  dict(boi=XANHN, nv=[('tam', .5, .71, .94, dict(mat='to', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Vậy tối tui tháo ra, bỏ nó ở đâu?', dict(o=(.5, .15), n=2))]),
  dict(boi=LAN, nv=[('tuy', .5, .71, .94, dict(mat='cuoi', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Chải sạch rồi ngâm trong ly nước mát. Nhớ dán nhãn cái ly!', dict(o=(.5, .16), n=2))]),
  dict(boi='quan', tren=ban8, chu='Sáng hôm sau', nv=[('bay', .27, .64, .88, dict(mat='cuoi', mieng='noi', tay='gio', do='lyham', lat=False)), ('tam', .78, .65, .88, dict(mat='soc', mieng='hela', tay='chi', lat=True))], noi=[(0, 'Cô Tư, trà đá bữa nay có topping hả?', dict(o=(.27, .24), n=2)), (1, 'Đừng uống! Răng của tui đó!', dict(o=(.78, .18), n=2))]),
])
