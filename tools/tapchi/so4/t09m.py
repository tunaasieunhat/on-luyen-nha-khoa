from nc import *
from t09 import *
A = ([(1.0, [1]), (1.0, [1, 1.05], 12)], [
  dict(boi='quan', tren=ban8, nv=[('nga', .28, .6, .9, dict(mat='xiet', mieng='hela', tay='cam', do='kemque')), ('men', .77, .6, .9, dict(mat='liec', mieng='noi', tay='xuoi'))], noi=[(0, 'Á, buốt quá!', dict(o=(.28, .15), n=1, k='het')), (1, 'Bà cắn cây kem hay cây kem cắn bà vậy?', dict(o=(.76, .17), n=2))]),
  dict(boi=HONG, nv=[('nga', .5, .69, .98, dict(mat='lolang', mieng='meo', tay='omma', lat=False))], noi=[(0, 'Ê ngay chỗ răng nanh nè.', dict(o=(.5, .15), n=1))]),
  dict(boi=XANHN, nv=[('men', .5, .69, .98, dict(mat='soc', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Bà chải ngày bốn lần mà cũng ê răng hả?', dict(o=(.5, .16), n=2))]),
])
B = ([(1.15, [1]), (1.0, [1, 1.1], 12), (1.05, [1])], [
  dict(duoi=khe(viem=0, tui=.07, ym=.66, yx=.93, trai=.3, sau=None), chu='Cổ răng nanh của Ngà', nv=[('bchai', .43, .5, 1.0, dict(mat='gian', mieng='hela', ngh=-24)), ('nuou', .78, .74, .86, dict(mat='xiet', mieng='noi'))], sfx=[('xoẹt', .6, .42, 44, D0, -8)], noi=[(0, 'Chà nữa! Có mạnh mới sạch!', dict(o=(.5, .13), n=1)), (1, 'Chị ơi nhẹ tay, em mỏng lắm!', dict(o=(.8, .32), n=2))]),
  dict(boi='tia:#BCD8E8,#E4F0F6', nv=[('cua', .5, .62, 1.2, dict(mat='xiet', mieng='nghien', mau=CHAN, nhan='chân răng'))], noi=[(0, 'Lạnh quá! Dưới này tui đâu có mặc men.', dict(o=(.5, .14), n=2))]),
  dict(duoi=khe(viem=0, tui=.07, ym=.78, yx=.98, trai=.26), nv=[('nuou', .58, .78, .84, dict(mat='nham', mieng='noi'))], noi=[(0, 'Em né xuống chút nữa nghen.', dict(o=(.62, .26), n=2))], tren=lambda o: mui(o.X(.86), o.Y(.4), 0, o.h * .22, '#C8402F', 10)),
  dict(boi='pk2', nv=[('tuy', .26, .67, .9, dict(mat='thuong', mieng='noi', tay='gio', do='guong', gang=True)), ('nga', .77, .67, .88, dict(mat='lolang', mieng='noi', tay='cam2'))], noi=[(0, 'Chỗ này nướu tụt hai milimet. Em chải ngang, chải mạnh đúng không?', dict(o=(.32, .16), n=2)), (1, 'Dạ. Em tưởng càng mạnh càng sạch.', dict(o=(.79, .16), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.15], 12), (1.05, [1])], [
  dict(boi='pk3', nv=[('nga', .26, .67, .9, dict(mat='to', mieng='noi', tay='suynghi')), ('tuy', .76, .66, .92, dict(mat='thuong', mieng='noi', tay='xuoi'))], noi=[(0, 'Vậy nó có mọc lại không cô?', dict(o=(.26, .16), n=2)), (1, 'Nướu tụt rồi thì không tự mọc lên lại đâu em.', dict(o=(.76, .16), n=2))]),
  dict(boi=LAMN, nv=[('nga', .5, .69, .98, dict(mat='xiet', mieng='hela', tay='omma2', them=('khoc',), lat=False))], noi=[(0, 'Em mới hai hai tuổi mà!', dict(o=(.5, .15), n=1))]),
  dict(boi=LAN, nv=[('tuy', .5, .7, .96, dict(mat='cuoi', mieng='noi', tay='gio', do='bchai', lat=False))], noi=[(0, 'Chải mềm tay, đúng chiều thì nó đứng yên. Khi cần, mình ghép nướu che lại được.', dict(o=(.48, .16), n=3))]),
  dict(boi='quan', tren=ban8, nv=[('men', .27, .62, .9, dict(mat='cuoi', mieng='cuoito', tay='chong')), ('tuy', .76, .62, .9, dict(mat='lim', mieng='noi', tay='cam', do='trada'))], noi=[(0, 'Hóa ra em lười mà đúng!', dict(o=(.27, .15), n=1)), (1, 'Em thì phải chải thêm một lần nữa mới đủ.', dict(o=(.77, .15), n=2))]),
])
