from ts import *
from t01 import *
A = ([(1.0, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='quan', tren=ban8, nv=[('nga', .28, .63, .88, dict(mat='lolang', mieng='noi', tay='gio', do='guong')), ('be', .78, .69, .8, dict(mat='to', mieng='noi', tay='chi'))], noi=[(0, 'Cái răng nanh này chen hoài không vô được hàng.', dict(o=(.31, .16), n=2)), (1, 'Chắc nó tới trễ đó dì Ngà!', dict(o=(.78, .19), n=2))]),
  dict(boi=LAMN, nv=[('men', .5, .7, .96, dict(mat='cuoi', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Răng khểnh có duyên mà, niềng chi cho mắc công!', dict(o=(.5, .15), n=2))]),
  dict(boi=HONG, nv=[('nga', .5, .7, .96, dict(mat='lim', mieng='noi', tay='xuoi', lat=False))], noi=[(0, 'Duyên đâu không thấy, thấy dắt rau muống hoài!', dict(o=(.5, .16), n=2))]),
])
B = ([(1.05, [1]), (1.05, [1, 1.1], 12), (1.05, [1])], [
  dict(boi='mau:#F8E9E3', chu='Trong hàm trên của Ngà', nv=[('cua', .17, .64, 1.0, dict(mat='cuoi', mieng='cuoi', ngh=2)), ('cua', .28, .66, .95, dict(mat='xiet', mieng='noi', ngh=-10)), ('cua', .5, .63, 1.0, dict(mat='liec', mieng='ngang', ngh=9)), ('cua', .61, .65, .97, dict(mat='xiet', mieng='nghien', ngh=-6)), ('cua', .72, .64, 1.0, dict(mat='lolang', mieng='mim', ngh=4)), ('cua', .39, .53, 1.04, dict(mat='gian', mieng='noi', nhan='răng nanh', ngh=1, mau='#FFF1C9'))], noi=[(5, 'Nhích qua giùm! Tui đứng ngoài hàng nãy giờ!', dict(o=(.6, .16), n=2)), (1, 'Hết chỗ rồi!', dict(o=(.18, .27), n=1))]),
  dict(duoi=hangr({1: (.012, .03, 14), 2: (-.02, -.06, -10), 4: (-.01, .04, -13)}, False, y=.2, n=6, w=.085, h=.5), nv=[('vk', .3, .8, .6, dict(mat='nham', mieng='cuoito')), ('vk', .68, .8, .7, dict(mat='cuoi', mieng='noi', tay='chong', mau='#E0B34A'))], noi=[(1, 'Khúc này quanh co, trốn sướng ghê!', dict(o=(.5, .17), n=2))]),
  dict(boi='tia:#F3D58A,#F9E9BC', nv=[('cua', .5, .6, 1.2, dict(mat='soc', mieng='noi', ngh=-16, nhan='răng cửa chìa', them=('mohoi',)))], noi=[(0, 'Tui đứng ngoài cùng. Té một cái là tui lãnh trước!', dict(o=(.5, .15), n=2))]),
  dict(boi='pk1', nv=[('tuy', .5, .69, .92, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Răng lệch chưa phải là bệnh. Nhưng có vài kiểu nên chữa: chìa nhiều, cắn chéo, cắn trúng nướu.', dict(o=(.5, .18), n=3))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='pk3', nv=[('nga', .25, .67, .88, dict(mat='to', mieng='noi', tay='xuoi')), ('tuy', .75, .66, .9, dict(mat='cuoi', mieng='noi', tay='chong'))], noi=[(0, 'Vậy niềng xong là hết sâu răng luôn hả cô?', dict(o=(.27, .15), n=2)), (1, 'Không đâu em. Hết sâu là nhờ chải, không phải nhờ thẳng.', dict(o=(.74, .15), n=2))]),
  dict(boi=KEM, nv=[('men', .5, .71, .94, dict(mat='thuong', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Còn đau khớp hàm thì sao cô, niềng có hết không?', dict(o=(.5, .15), n=2))]),
  dict(boi=XANHN, nv=[('tuy', .5, .71, .94, dict(mat='thuong', mieng='noi', tay='cam2', lat=False))], noi=[(0, 'Chưa ai chứng minh được là niềng chữa hết. Cũng chưa ai chứng minh là niềng gây ra.', dict(o=(.5, .17), n=3))]),
  dict(boi='quan', tren=ban8, nv=[('nga', .2, .64, .84, dict(mat='cuoi', mieng='noi', tay='chong')), ('men', .53, .64, .84, dict(mat='lolang', mieng='noi', tay='xuoi', lat=True)), ('be', .85, .69, .74, dict(mat='nham', mieng='noi', tay='xuoi'))], noi=[(0, 'Vậy em niềng. Cho dễ chải, dễ cười!', dict(o=(.2, .17), n=2)), (1, 'Tiếc cái răng khểnh…', dict(o=(.52, .2), n=2)), (2, 'Chú Men xin về mà đeo!', dict(o=(.84, .18), n=2))]),
])
