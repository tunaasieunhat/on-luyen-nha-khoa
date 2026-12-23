from nc import *
from t06 import *
NH = '#E9BDBB'
A = ([(1.0, [1]), (1.0, [1, 1.05], 12)], [
  dict(boi='quan', tren=ban8, nv=[('ship', .27, .6, .9, dict(mat='nham', mieng='noi', tay='cam', do='thuocla')), ('tu', .78, .61, .8, dict(mat='to', mieng='noi', tay='chong'))], noi=[(0, 'Em hút mười năm, đánh răng chưa thấy giọt máu nào. Nướu em ngon nhất xóm!', dict(o=(.32, .18), n=3)), (1, 'Sao kỳ vậy? Tui có hút đâu!', dict(o=(.8, .19), n=2))]),
  dict(boi=XANHN, nv=[('nga', .5, .69, .98, dict(mat='liec', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Anh há miệng em coi thử.', dict(o=(.5, .15), n=1))]),
  dict(boi=KEM, nv=[('ship', .5, .69, .98, dict(mat='cuoi', mieng='cuoito', tay='chong', lat=False))], noi=[(0, 'Coi đi. Coi xong nhớ khen nghen!', dict(o=(.5, .16), n=2))]),
])
B = ([(1.05, [1]), (1.0, [1.1, 1], 12), (1.05, [1])], [
  dict(duoi=mach(.84, 24, '#B9615C', '#EBCFC9'), chu='Trong nướu anh Shipper', nv=[('khoi', .25, .52, .96, dict(mat='lim', mieng='noi', tay='chi', nhan='khói thuốc')), ('bc', .7, .6, .78, dict(mat='lolang', mieng='noi')), ('bc', .86, .64, .56, dict(mat='xiet', mieng='meo'))], noi=[(0, 'Khóa bớt van lại. Cho máu chảy ít thôi!', dict(o=(.32, .2), n=2)), (1, 'Đường hẹp quá, tụi tui chen hổng nổi!', dict(o=(.76, .19), n=2))]),
  dict(duoi=khe(viem=0, tui=.5, ym=.4, yx=.95, trai=.28, voi=.1, mau=NH), chu='Ngay bên dưới', nv=[('vk', .37, .64, .6, dict(mat='liec', mieng='noi', tay='chi')), ('vk', .35, .86, .5, dict(mat='gian', mieng='cuoito', mau='#8C6BB1'))], noi=[(0, 'Suỵt! Không ai hay hết. Đào tiếp đi.', dict(o=(.62, .22), n=2))]),
  dict(boi='mau:#F0D9C8', nv=[('xuong', .5, .66, 1.15, dict(mat='lolang', mieng='hela', tay='len'))], noi=[(0, 'Có ai không? Tui lùn xuống nữa rồi nè!', dict(o=(.5, .17), n=2))]),
  dict(duoi=khe(viem=0, tui=.4, ym=.44, yx=.92, trai=.2, mau=NH), nv=[('nuou', .5, .64, 1.0, dict(mat='xiet', mieng='meo', mau=NH, them=('mohoi',)))], noi=[(0, 'Tui muốn la lắm, mà la hổng ra tiếng.', dict(o=(.55, .16), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1.15, 1], 12), (1.05, [1, 1.35], 12)], [
  dict(boi='pk2', nv=[('nga', .26, .68, .88, dict(mat='soc', mieng='noi', tay='chi', do='tdo', gang=True)), ('ship', .77, .67, .88, dict(mat='to', mieng='noi', tay='xuoi'))], noi=[(0, 'Bảy milimet! Mà không chảy giọt nào.', dict(o=(.27, .16), n=2)), (1, 'Vậy là tốt hay xấu?', dict(o=(.78, .17), n=1))]),
  dict(boi=LAN, nv=[('tuy', .5, .69, .96, dict(mat='gian', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Nhà đang cháy mà chuông báo bị tắt. Em nói tốt hay xấu?', dict(o=(.5, .16), n=2))]),
  dict(boi=HONG, nv=[('ship', .5, .69, .98, dict(mat='soc', mieng='meo', tay='omdau', lat=False))], noi=[(0, 'Vậy em bỏ thuốc!', dict(o=(.5, .14), n=1, k='het'))]),
  dict(boi='pk1', nv=[('tuy', .5, .71, .92, dict(mat='cuoi', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Vài tuần đầu nướu có thể ra máu nhiều hơn. Chuông kêu lại đó, đừng sợ.', dict(o=(.5, .19), n=3))]),
  dict(boi='quan', nv=[('ship', .27, .68, .88, dict(mat='lolang', mieng='noi', tay='cam', do='che')), ('tu', .77, .68, .82, dict(mat='nham', mieng='cuoito', tay='chong'))], noi=[(0, 'Thèm thuốc là em ăn chè.', dict(o=(.27, .16), n=1)), (1, 'Vậy là tui có mối ruột rồi!', dict(o=(.76, .16), n=1))]),
])
