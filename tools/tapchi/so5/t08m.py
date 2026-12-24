from ic import *
from t08 import *
A = ([(1.0, [1]), (1.0, [1.1, 1], 12)], [
  dict(boi='quan', tren=ban8, chu='Ngày chú Bảy gắn mão sứ lên implant', rchu=.95, nv=[('bay', .28, .64, .88, dict(mat='nham', mieng='cuoito', tay='chi')), ('tu', .78, .65, .8, dict(mat='to', mieng='noi', tay='chong'))], noi=[(0, 'Titan với sứ thì sâu nào ăn nổi! Từ nay khỏi chải.', dict(o=(.32, .23), n=2)), (1, 'Sướng dữ vậy trời!', dict(o=(.8, .24), n=1))]),
  dict(boi=KEM, nv=[('be', .5, .72, .98, dict(mat='cuoi', mieng='noi', tay='gio', lat=False))], noi=[(0, 'Con cũng muốn thay hết răng cho khỏi chải!', dict(o=(.5, .14), n=2))]),
  dict(boi=LAMN, nv=[('nga', .5, .7, .96, dict(mat='lim', mieng='meo', tay='khoanh', lat=False))], noi=[(0, 'Để coi được mấy bữa.', dict(o=(.5, .14), n=1))]),
])
B = ([(1.05, [1]), (1.05, [1]), (1.0, [1, 1.05], 12)], [
  dict(duoi=quanhimp(.52, .78, .35, 1), chu='Đêm đó chú Bảy nằm mơ, thấy hai năm sau', rchu=.95, nv=[('vk', .4, .42, .54, dict(mat='cuoi', mieng='noi')), ('nuou', .78, .74, .7, dict(mat='lolang', mieng='noi'))], noi=[(0, 'Ăn không được thì mình ở. Kín gió ghê!', dict(o=(.6, .15), n=1)), (1, 'Tui ôm implant không chắc bằng ôm răng thiệt đâu.', dict(o=(.76, .37), n=2))]),
  dict(duoi=quanhimp(.32, .72, .9, 1), nv=[('vk', .3, .6, .56, dict(mat='nham', mieng='noi', mau='#E0B34A')), ('vk', .4, .8, .48, dict(mat='cuoi', mieng='cuoito', mau='#8C6BB1')), ('xuong', .76, .78, .82, dict(mat='gian', mieng='noi'))], noi=[(0, 'Có tầng hầm nữa nè anh em!', dict(o=(.45, .16), n=1)), (2, 'Ê, đây là nhà tui!', dict(o=(.78, .42), n=1))]),
  dict(boi='tia:#D7C1C4,#EBDDDD', nv=[('imp', .5, .66, 1.08, dict(mat='lolang', mieng='noi', tay='xuong', them=('mohoi',)))], noi=[(0, 'Xương dưới chân tui đi đâu hết rồi? Mà ổng có đau đâu nên có hay!', dict(o=(.5, .17), n=3))]),
  dict(boi='pk2', nv=[('tuy', .26, .71, .8, dict(mat='thuong', mieng='noi', tay='gio', do='tdo')), ('bay', .77, .71, .8, dict(mat='soc', mieng='noi', tay='omma2'))], noi=[(0, 'Túi sáu li, chảy máu, tiêu xương.', dict(o=(.28, .15), n=2)), (1, 'Sao tui không thấy đau?', dict(o=(.77, .15), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1.1, 1], 12), (1.05, [1])], [
  dict(boi='dem', nv=[('bay', .42, .68, 1.0, dict(mat='soc', mieng='hela', tay='omdau', them=('mohoi',), lat=False))], noi=[(0, 'Trời ơi, cái răng của tui!', dict(o=(.44, .14), n=1))]),
  dict(boi='pk3', nv=[('tuy', .5, .71, .94, dict(mat='cuoi', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Mơ mà trúng đó chú. Implant không sâu, nhưng nướu với xương quanh nó vẫn viêm được.', dict(o=(.5, .17), n=3))]),
  dict(boi=XANHN, nv=[('men', .5, .71, .94, dict(mat='thuong', mieng='noi', tay='gio', do='bchai', lat=False))], noi=[(0, 'Chải y như răng thiệt, luồn chỉ quanh cổ, tái khám đúng hẹn.', dict(o=(.46, .17), n=3))]),
  dict(duoi=nhatam, tren=bon, nv=[('bay', .28, .62, .86, dict(mat='cuoi', mieng='noi', tay='cam', do='bchai', them=('botkem',))), ('be', .78, .68, .8, dict(mat='nham', mieng='noi', tay='xuoi'))], noi=[(0, 'Từ nay con canh cho ngoại chải ngày hai lần nghen!', dict(o=(.32, .15), n=2)), (1, 'Hồi khuya ngoại chải ba lần rồi. Tính trước luôn cho ngày mai!', dict(o=(.75, .16), n=3))]),
])
