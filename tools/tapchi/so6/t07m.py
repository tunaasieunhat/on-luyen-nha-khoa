from ts import *
from t07 import *
def hobo(o):   # hồ trà sữa trong khay
    a, w = o.x - 9, o.w + 18; Y = o.Y; return R(a, o.y - 9, w, o.h + 18, 0, '#F2E4D2', K0, 0) + P(f'M{a},{Y(.42):.0f} ' + ' '.join(f'q{w/16:.0f},{-14 if i%2 else 14} {w/8:.0f},0' for i in range(8)) + f' V{o.y+o.h+9} H{a} Z', '#D9B48C', INK, 6) + P(f'M{a},{Y(.09):.0f} H{a+w}', K0, INK, 30) + P(f'M{a},{Y(.09):.0f} H{a+w}', K0, '#CFEAF4', 22) + ''.join(C(o.X(x), Y(y), 15, '#4A2F27', INK, 4) for x, y in ((.1, .9), (.3, .93), (.52, .9), (.7, .94), (.9, .9)))
A = ([(1.05, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='pk1', nv=[('tuy', .27, .66, .9, dict(mat='thuong', mieng='noi', tay='gio', do='phim', lat=False)), ('nga', .78, .66, .88, dict(mat='to', mieng='niengnoi', tay='xuoi'))], noi=[(0, 'Bạn này mới tháo niềng, trên răng còn mấy ô trắng.', dict(o=(.32, .15), n=2)), (1, 'Dính keo hả cô?', dict(o=(.79, .17), n=1))]),
  dict(boi=HONG, nv=[('tuy', .5, .71, .94, dict(mat='lim', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Không phải keo. Men răng chỗ đó bị mất khoáng.', dict(o=(.5, .15), n=2))]),
  dict(boi=KEM, nv=[('nga', .5, .7, .96, dict(mat='lolang', mieng='niengnoi', tay='gio', do='bchai', lat=False))], noi=[(0, 'Em chải ngày bốn lần mà nghe còn sợ!', dict(o=(.45, .15), n=2))]),
])
B = ([(1.1, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(duoi=matrang(bam=1), chu='Ở chân mắc cài', nv=[('bot', .38, .64, .52, dict(mat='nham', mieng='cuoi', mau='#E6D27F')), ('vk', .62, .58, .68, dict(mat='cuoi', mieng='noi', tay='chong')), ('vk', .87, .6, .56, dict(mat='cuoi', mieng='cuoito', mau='#E0B34A'))], noi=[(1, 'Có mái hiên che nè! Bàn chải đi ngang mà không thấy tụi mình.', dict(o=(.6, .17), n=2))]),
  dict(duoi=matrang(mc=False, dom=1), nv=[('duong', .26, .5, .62, dict(mat='cuoi', mieng='cuoito')), ('vk', .7, .52, .72, dict(mat='nham', mieng='noi', tay='chi', mau='#8C6BB1'))], noi=[(1, 'Ăn đường, thả axit. Men trắng bệch luôn!', dict(o=(.6, .16), n=2))]),
  dict(duoi=matrang(mc=False, dom=2), nv=[('giot', .5, .48, .86, dict(mat='thuong', mieng='noi', tay='cam2' if 0 else 'len'))], noi=[(0, 'Sạch rồi, có fluor nữa thì tui trả khoáng lại được một phần.', dict(o=(.5, .15), n=2))]),
  dict(boi='quan', tren=ban8, nv=[('men', .29, .63, .88, dict(mat='nham', mieng='noi', tay='gio', do='trasua', lat=False)), ('nga', .78, .63, .88, dict(mat='soc', mieng='niengnoi', tay='chi'))], noi=[(0, 'Tui đeo khay, có mắc cài đâu mà lo.', dict(o=(.3, .15), n=2)), (1, 'Ông đang ngậm khay mà uống trà sữa hả?', dict(o=(.77, .15), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(duoi=hobo, chu='Trong khay của Men', vtchu='bl', nv=[('vk', .22, .47, .66, dict(mat='cuoi', mieng='cuoito', tay='len')), ('vk', .52, .5, .76, dict(mat='nham', mieng='noi', mau='#E0B34A')), ('vk', .82, .46, .62, dict(mat='cuoi', mieng='cuoito', tay='len', mau='#8C6BB1'))], noi=[(1, 'Hồ bơi trà sữa, có nắp đậy luôn!', dict(o=(.52, .2), n=1))]),
  dict(boi=XANHN, nv=[('tuy', .5, .71, .94, dict(mat='gian', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Đang đeo khay thì chỉ uống nước lọc. Uống ngọt thì tháo ra, chải rồi đeo lại.', dict(o=(.5, .17), n=3))]),
  dict(boi=LAMN, nv=[('men', .5, .71, .94, dict(mat='xiet', mieng='meo', tay='cam2', lat=False))], noi=[(0, 'Dạ, em đi chải liền.', dict(o=(.5, .15), n=1))]),
  dict(duoi=nhatam, tren=bon, nv=[('men', .28, .63, .86, dict(mat='cuoi', mieng='noi', tay='cam', do='bchai', them=('botkem',))), ('be', .78, .68, .8, dict(mat='cuoi', mieng='noi', tay='gio', do='dongho'))], noi=[(0, 'Được mấy phút rồi bé Na?', dict(o=(.29, .14), n=1)), (1, 'Dạ mười phút. Hai phút chải răng, tám phút chải trân châu!', dict(o=(.72, .16), n=2))]),
])
