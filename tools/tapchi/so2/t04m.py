# Câu 4, truyện
from chung import *
from t04 import *
cl_ = lambda o: DAY(o, (.32, .44, .56, .68), .62)
hop_ = lambda o: G(f'translate({o.X(.64):.0f},{o.Y(.31):.0f}) scale(1.4)', P('M-100,-70 V60 H100 V-70', K0, '#fff', 8) + R(-92, -52, 184, 104, 4, '#E79AA0', '#fff', 4) + mui(-84, 0, 46, 0, '#FFE45C', 7) + mui(84, 0, -46, 0, '#FFE45C', 7) + mui(0, 48, 0, -40, '#FFE45C', 7))
def lop_(o):  # xoang đắp từng lớp xéo
    X, Y = o.X(.5), o.Y(.56); s = P(f'M{X-190},{Y-130} H{X-110} L{X-96},{Y+80} H{X+96} L{X+110},{Y-130} H{X+190} V{Y+150} H{X-190} Z', '#F4D58A', INK, 6) + P(f'M{X-190},{Y-130} H{X-110} L{X-107},{Y-90} H{X-190} Z M{X+190},{Y-130} H{X+110} L{X+107},{Y-90} H{X+190} Z', '#fff', INK, 5)
    s += P(f'M{X-100},{Y+8} L{X+40},{Y+78} H{X-95} Z', '#A9D4FF', INK, 5) + P(f'M{X+103},{Y-20} L{X+96},{Y+78} H{X+44} L{X-20},{Y+44} Z', '#7FB9EC', INK, 5) + P(f'M{X-106},{Y-84} L{X-101},{Y+4} L{X-24},{Y+42} L{X+103},{Y-24} L{X+107},{Y-84} Z', '#C9E4FF', INK, 5)
    return s + T('1', X - 66, Y + 62, 38, INK, 'tua') + T('2', X + 72, Y + 52, 38, INK, 'tua') + T('3', X, Y - 24, 38, INK, 'tua')
A = ([(1.0, [1]), (1.0, [1, 1.15], 12)], [
  dict(boi='lab', tren=lambda o: banlab(o, .88, (('rang', .5), ('tube', .6), ('khay', .4))), nv=[('men', .23, .6, .88, dict(mat='cuoi', mieng='cuoito', tay='cam', do='den', gang=True)), ('nga', .78, .61, .85, dict(mat='lolang', mieng='noi', tay='nhun'))],
    noi=[(0, 'Xoang này nhỏ xíu, đắp một cục rồi chiếu đèn là xong!', dict(o=(.28, .17), n=2)), (1, 'Khoan khoan, coi chừng nó co lại đó!', dict(o=(.77, .18), n=2))]),
  dict(boi='mau:#F3DDB8', nv=[('men', .5, .66, 1.05, dict(mat='liec', mieng='nhech', tay='khoanh', lat=False))], noi=[(0, 'Composite chớ có phải áo đâu mà co.')]),
  dict(boi='xoang', chu='Trong xoang trám, lúc chưa chiếu đèn', nv=[('mono', .3, .56, .72, dict(mat='cuoi', mieng='cuoi')), ('mono', .5, .7, .72, dict(mat='nham', mieng='cuoi', mau='#FFC145')), ('mono', .7, .56, .74, dict(mat='thuong', mieng='noi'))], noi=[(2, 'Đứng xa xa ra cho thoáng nghen mấy bạn.', dict(o=(.62, .26), n=2))]),
])
B = ([(1.0, [1.1, 1], 12), (1.0, [1]), (1.1, [1.25, 1], 12)], [
  dict(boi='tia:#5C8BFF,#8FB0FF', nv=[('goc', .5, .64, 1.08, dict(mat='gian', mieng='cuoito', tay='len', nhan='gốc tự do'))], sfx=[('Tách!', .19, .13, 54, '#C8402F', -8)], noi=[(0, 'Đèn bật rồi! Ai nắm tay tui trước nào?', dict(o=(.6, .27), n=2))]),
  dict(boi='xoang', nv=[('mono', .36, .64, .8, dict(mat='lap', mieng='cuoito', tay='len')), ('mono', .66, .64, .8, dict(mat='cuoi', mieng='cuoito', tay='len', mau='#FFC145'))], noi=[(0, 'Tui nè!', dict(o=(.32, .26))), (1, 'Tui nữa!', dict(o=(.68, .2)))]),
  dict(boi='xoang', duoi=cl_, nv=[('mono', .32, .62, .74, dict(mat='xiet', mieng='nghien')), ('mono', .44, .62, .74, dict(mat='to', mieng='noi', mau='#FFC145')), ('mono', .56, .62, .74, dict(mat='chong', mieng='meo')), ('mono', .68, .62, .74, dict(mat='lim', mieng='noi', mau='#FFC145'))],
    noi=[(1, 'Ủa, nắm tay xong sao chật dữ vậy?', dict(o=(.37, .19), n=2)), (3, 'Thì đứng sát lại chớ sao.', dict(o=(.69, .21), n=2))]),
  dict(boi='xoang', duoi=lambda o: DAY(o, (.4, .5, .6), .5), nv=[('moi', .22, .68, .66, dict(mat='xiet', mieng='hela', tay='keo', nhan='keo dán', mau='#FFB36B')), ('mono', .4, .5, .66, dict(mat='gian', mieng='nghien')), ('mono', .5, .5, .66, dict(mat='gian', mieng='nghien', mau='#FFC145')), ('mono', .6, .5, .66, dict(mat='gian', mieng='nghien')), ('moi', .78, .68, .66, dict(mat='soc', mieng='hela', tay='keo', mau='#FFB36B'))],
    noi=[(0, 'Kéo từ từ thôi, tui tuột tay bây giờ!', dict(o=(.31, .16), n=2)), (4, 'Tui cũng vậy!', dict(o=(.8, .24), n=1))]),
  dict(boi='mau:#EBD9A8', duoi=lambda o: R(o.X(.66), o.y - 9, o.w * .4, o.h + 18, 0, '#A9D4FF', INK, 6) + P(f'M{o.X(.54)},{o.y-9} l-18,{o.h*.2} l26,{o.h*.2} l-22,{o.h*.22} l20,{o.h*.2} l-10,{o.h*.24} H{o.X(.66)} V{o.y-9} Z', '#2B2333', INK, 5), nv=[('vk', .27, .62, .92, dict(mat='lap', mieng='cuoito', tay='day'))], sfx=[('Rắc!', .8, .14, 60, '#C8402F', 8)], noi=[(0, 'Có khe kìa, vô tụi bây ơi!', dict(o=(.27, .25), n=3))]),
])
C_ = ([(1.05, [1]), (1.0, [1.1, 1], 12), (1.05, [1, 1.1], 12)], [
  dict(boi='lop', duoi=hop_, nv=[('tuy', .25, .68, .86, dict(mat='thuong', mieng='noi', tay='chingang'))], noi=[(0, 'Composite dính hết mấy vách xoang rồi. Nó muốn co mà đâu còn chỗ để co.', dict(o=(.66, .8), n=2))]),
  dict(boi='mau:#F3DDB8', nv=[('men', .27, .71, .78, dict(mat='to', mieng='noi', tay='suynghi')), ('tuy', .77, .7, .78, dict(mat='nham', mieng='noi', tay='xuoi'))], noi=[(0, 'Nên nó kéo bung chỗ dán luôn hả cô?', dict(o=(.27, .19), n=3)), (1, 'Ừ, chỗ nào dán yếu là bung chỗ đó.', dict(o=(.76, .19), n=3))]),
  dict(boi='pk3', nv=[('men', .5, .7, .9, dict(mat='cuoi', mieng='noi', tay='chi', gang=True, lat=False))], noi=[(0, 'Vậy em đắp từng lớp xéo, mỗi lớp 2 mm thôi.')]),
  dict(boi='mau:#CFE3E6', duoi=lop_, chu='Đắp từng lớp, chiếu đèn từng lớp', rchu=.98),
  dict(boi='mau:#EFE0EC', nv=[('men', .25, .71, .8, dict(mat='lolang', mieng='noi', tay='cam2')), ('nga', .78, .72, .78, dict(mat='lim', mieng='noi', tay='chong'))], noi=[(0, 'Sao áo tui mặc cũng thấy chật vậy ta?', dict(o=(.27, .19), n=3)), (1, 'Áo đâu có co. Tại bữa nào ông cũng hai tô phở.', dict(o=(.75, .19), n=3))]),
])
