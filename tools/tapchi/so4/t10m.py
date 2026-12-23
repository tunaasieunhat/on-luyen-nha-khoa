from nc import *
from t10 import *
XK = '#B9CF7E'
A = ([(1.0, [1]), (1.0, [1.05, 1], 12)], [
  dict(duoi=nhatam, tren=bon, nv=[('men', .28, .62, .92, dict(mat='cuoi', mieng='noi', tay='cam', do='bchai')), ('be', .78, .69, .8, dict(mat='to', mieng='noi', tay='xuoi'))], noi=[(0, 'Chải ba lần, ngậm hai viên bạc hà. Bữa nay phải thơm!', dict(o=(.32, .16), n=2)), (1, 'Chú Men đi đâu mà chải dữ vậy?', dict(o=(.79, .19), n=2))]),
  dict(boi=KEM, nv=[('men', .5, .69, .98, dict(mat='nham', mieng='o', tay='chong', lat=False))], sfx=[('hà…', .8, .62, 48, '#7E9A3C', 6)], noi=[(0, 'Chú có hẹn. Thơm chưa?', dict(o=(.5, .15), n=1))]),
  dict(boi=HONG, nv=[('be', .5, .7, .98, dict(mat='xiet', mieng='meo', tay='omma2', lat=False))], noi=[(0, 'Chú mới ăn mắm hả?', dict(o=(.5, .15), n=1))]),
])
B = ([(1.15, [1]), (1.0, [1, 1.1], 12), (1.05, [1])], [
  dict(duoi=matluoi(1, .66), chu='Mặt trên của lưỡi, tuốt phía trong', rchu=.8, nv=[('vk', .2, .56, .82, dict(mat='cuoi', mieng='noi', tay='chong')), ('vk', .38, .64, .58, dict(mat='nham', mieng='cuoito', mau='#8C6BB1')), ('khoi', .74, .46, .9, dict(mat='liec', mieng='noi', mau=XK, tay='len', nhan='khí lưu huỳnh'))], noi=[(0, 'Cỏ ở đây rậm ghê. Trốn vô là khỏi ai thấy.', dict(o=(.26, .25), n=2)), (2, 'Tụi tui là mùi trứng thúi nè!', dict(o=(.74, .13), n=1))]),
  dict(boi='tia:#BFE3D6,#E3F4EE', nv=[('giot', .5, .62, 1.12, dict(mat='lolang', mieng='noi', tay='dang', mau='#6CC7A8', nhan='bạc hà'))], noi=[(0, 'Tui chỉ che mùi thôi, chớ đâu có đuổi được ai.', dict(o=(.5, .16), n=2))]),
  dict(duoi=nhatam, tren=bon, nv=[('men', .5, .66, .94, dict(mat='soc', mieng='hela', tay='omma2', lat=False))], noi=[(0, 'Trời, lưỡi mình trắng xóa!', dict(o=(.5, .15), n=1))]),
  dict(boi='pk3', nv=[('tuy', .26, .67, .9, dict(mat='thuong', mieng='noi', tay='chi')), ('men', .77, .67, .9, dict(mat='lolang', mieng='noi', tay='cam2'))], noi=[(0, 'Em quên cái lưỡi với kẽ răng. Nướu viêm cũng làm hôi nữa.', dict(o=(.31, .16), n=2)), (1, 'Dạ, kẽ răng em để dành cuối tuần.', dict(o=(.79, .16), n=2))]),
])
C_ = ([(1.05, [1, 1.1], 12), (1.0, [1.1, 1], 12), (1.1, [1])], [
  dict(boi=LAMN, nv=[('men', .5, .69, .96, dict(mat='xiet', mieng='hela', tay='an', do='cluoi', lat=False))], noi=[(0, 'Ọe!', dict(o=(.5, .14), n=1, k='het'))]),
  dict(duoi=matluoi(0, .66), nv=[('vk', .3, .52, .82, dict(mat='soc', mieng='hela', tay='len')), ('vk', .72, .56, .64, dict(mat='xiet', mieng='meo', mau='#8C6BB1'))], noi=[(0, 'Cào hết cỏ rồi, trốn đâu giờ?!', dict(o=(.5, .16), n=2))]),
  dict(boi='quan', nv=[('nga', .27, .68, .88, dict(mat='liec', mieng='noi', tay='xuoi')), ('men', .74, .68, .88, dict(mat='nham', mieng='noi', tay='chong'))], noi=[(0, 'Hẹn với ai mà kỹ dữ vậy?', dict(o=(.27, .16), n=2)), (1, 'Hẹn với cô Tủy.', dict(o=(.77, .17), n=1))]),
  dict(boi=HONG, nv=[('nga', .5, .69, .98, dict(mat='soc', mieng='hela', tay='omma2', lat=False))], noi=[(0, 'Hả?!', dict(o=(.5, .14), n=1, k='het'))]),
  dict(boi='lop', chu='Phòng thi vấn đáp', nv=[('tuy', .27, .67, .9, dict(mat='thuong', mieng='noi', tay='cam', do='so')), ('men', .76, .67, .9, dict(mat='xiet', mieng='meo', tay='omdau', them=('mohoi',)))], noi=[(0, 'Câu một: hôi miệng từ đâu ra?', dict(o=(.31, .23), n=2)), (1, 'Dạ, từ em ra…', dict(o=(.77, .16), n=1))]),
])
