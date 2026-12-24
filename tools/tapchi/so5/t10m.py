from ic import *
from t10 import *
A = ([(1.0, [1]), (1.0, [1.1, 1], 12)], [
  dict(boi='pk1', nv=[('bay', .27, .66, .88, dict(mat='cuoi', mieng='noi', tay='chi')), ('tuy', .77, .66, .9, dict(mat='to', mieng='noi', tay='chong'))], noi=[(0, 'Cô bảo hành cái răng này trọn đời cho tui nghen!', dict(o=(.3, .15), n=2)), (1, 'Đời của ai? Đời chú hay đời cái răng?', dict(o=(.77, .15), n=2))]),
  dict(boi='pk3', nv=[('men', .5, .7, .96, dict(mat='nham', mieng='noi', tay='gio', do='phone', lat=False))], noi=[(0, 'Có chỗ quảng cáo “bảo hành trọn đời” nè cô!', dict(o=(.46, .15), n=2))]),
  dict(boi=HONG, nv=[('nga', .5, .7, .96, dict(mat='lim', mieng='noi', tay='chixuong', lat=False))], noi=[(0, 'Đọc luôn hàng chữ nhỏ ở dưới đi ông.', dict(o=(.5, .15), n=2))]),
])
B = ([(1.1, [1]), (1.0, [1, 1], 12), (1.05, [1])], [
  dict(boi='mau:#F3DDB8', chu='Mười năm sau, buổi họp lớp', nv=[('cau', .22, .68, .82, dict(mat='cuoi', mieng='noi')), ('imp', .53, .66, .92, dict(mat='cuoi', mieng='cuoito')), ('hg', .82, .68, .82, dict(mat='nham', mieng='noi'))], noi=[(0, 'Mười đứa còn gần chín đứa nè!', dict(o=(.26, .3), n=2)), (2, 'Tui thì thay áo mấy lần rồi.', dict(o=(.82, .3), n=2))]),
  dict(boi=XANHN, nv=[('rang', .5, .66, .88, dict(mat='lolang', mieng='noi', nhan='răng trụ'))], tren=lambda o: lo_sau(o.X(.62), o.Y(.8), 1.15), noi=[(0, 'Tui đỡ cầu hoài, bị sâu ngay cổ.', dict(o=(.5, .16), n=2))]),
  dict(boi=LAMN, nv=[('mao', .3, .74, .64, dict(mat='xiet', mieng='meo')), ('oc', .77, .72, .72, dict(mat='nham', mieng='noi', ngh=14))], tren=lambda o: P(f'M{o.X(.4):.0f},{o.Y(.62):.0f} l-14,22 l16,10 l-12,24', K0, INK, 5), noi=[(0, 'Tui mẻ miếng sứ.', dict(o=(.28, .16), n=2)), (1, 'Tui lỏng một lần, siết lại là xong!', dict(o=(.7, .3), n=2))]),
  dict(boi='pk1', nv=[('tuy', .28, .67, .9, dict(mat='thuong', mieng='noi', tay='chi')), ('ship', .78, .67, .88, dict(mat='to', mieng='noi', tay='xuoi'))], noi=[(0, 'Răng nào cũng phải bảo trì: khám, làm sạch, coi ốc, coi cắn, chụp phim.', dict(o=(.32, .15), n=3)), (1, 'Giống xe em phải thay nhớt đó hả cô!', dict(o=(.78, .15), n=2))]),
])
C_ = ([(1.0, [1, 1.05], 12), (1.0, [1]), (1.15, [1])], [
  dict(boi=KEM, nv=[('bay', .5, .71, .94, dict(mat='to', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Vậy răng nào bền nhất hả cô?', dict(o=(.5, .14), n=1))]),
  dict(boi=LAN, nv=[('tuy', .5, .71, .94, dict(mat='cuoi', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Răng thiệt của mình, chú Bảy. Giữ được thì khỏi trồng!', dict(o=(.5, .16), n=2))]),
  dict(boi='quan', tren=ban8, nv=[('tam', .24, .64, .86, dict(mat='nham', mieng='noi', tay='chong', lat=False)), ('tu', .76, .65, .8, dict(mat='liec', mieng='noi', tay='xuoi'))], noi=[(0, 'Phải chi má biết sớm. Con nhớ chải răng nghen!', dict(o=(.28, .15), n=2)), (1, 'Dạ, con bốn mươi lăm tuổi rồi má.', dict(o=(.76, .14), n=2))]),
  dict(boi='pk3', nv=[('be', .28, .7, .9, dict(mat='cuoi', mieng='cuoito', tay='gio', do='rangnho', lat=False)), ('tuy', .77, .67, .9, dict(mat='cuoi', mieng='cuoito', tay='cam2'))], noi=[(0, 'Cô ơi, răng con rụng rồi! Con cắm implant được chưa?', dict(o=(.31, .14), n=2)), (1, 'Khỏi! Răng mới sắp mọc lên rồi, miễn phí luôn!', dict(o=(.76, .15), n=2))]),
])
