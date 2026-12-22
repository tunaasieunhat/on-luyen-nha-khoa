# Câu 5, truyện
from chung import *
from t05 import *
def lamdung(o):
    X = o.X(.36); return P(f'M{X-34},{o.Y(.5)} L{X-46},{o.Y(.64)} H{X+46} L{X+34},{o.Y(.5)} Z', '#8FE0FF', K0, 0, 'opacity=".8"') + R(X - 34, o.Y(.1), 68, o.h * .4, 10, '#fff', INK, 6) + E(X, o.Y(.5), 34, 10, '#5EC1FF', INK, 5) + E(X, o.Y(.3), 96, 26, '#F0A05A', INK, 6) + G(f'translate({X:.0f},{o.Y(.79):.0f}) scale(.8)', P(RANG, '#fff', INK, 6) + P('M-46,-90 C-34,-58 34,-58 46,-90 C30,-96 24,-88 20,-86 C6,-78 -6,-78 -20,-86 C-26,-90 -32,-94 -46,-90 Z', '#A9D4FF', INK, 5))
toi_ = lambda o: P(f'M{o.X(.17)},{o.Y(.6)} H{o.X(.83)} L{o.X(.8)},{o.Y(.79)} H{o.X(.2)} Z', '#5B5F7A', K0, 0, 'opacity=".45"')
kinh = lambda o, x, y, s=1: G(f'translate({o.X(x):.0f},{o.Y(y):.0f}) scale({s})', R(-54, -20, 112, 44, 18, '#F0A05A', INK, 5, 'fill-opacity=".82"'))
A = ([(1.0, [1]), (1.0, [1, 1.12], 12)], [
  dict(boi='pk2', nv=[('men', .2, .6, .86, dict(mat='liec', mieng='nhech', tay=((-60, 190), (150, 110)), do='den', do2='phone', gang=True)), ('bay', .53, .68, .84, dict(mat='nham', mieng='hela', lat=False)), ('nga', .85, .62, .8, dict(mat='gian', mieng='noi', tay='chixuong'))],
    noi=[(0, 'Hai mươi giây lâu quá. Đếm lẹ nè: ba, hai, một, xong!', dict(o=(.27, .16), n=2)), (2, 'Đèn ông đang rọi vô má chú Bảy kìa!', dict(o=(.79, .17), n=2))]),
  dict(boi='mau:#CFE3E6', nv=[('bay', .5, .66, 1.02, dict(mat='thuong', mieng='noi', tay='omma', lat=False))], noi=[(0, 'Hèn chi nãy giờ má tui ấm ấm.')]),
  dict(boi='xoang', chu='Trong lớp composite dày 4 mm', duoi=toi_, nv=[('mono', .32, .49, .6, dict(mat='cuoi', mieng='cuoito', tay='len')), ('mono', .52, .48, .6, dict(mat='lap', mieng='noi', mau='#FFC145', tay='len')), ('mono', .4, .74, .6, dict(mat='lolang', mieng='mim')), ('mono', .64, .74, .6, dict(mat='gian', mieng='noi', mau='#FFC145'))],
    noi=[(1, 'Có đèn rồi, nắm tay nhau đi!', dict(o=(.58, .21), n=1)), (3, 'Ê, dưới này tối thui à!', dict(o=(.8, .5), n=3))]),
])
B = ([(1.0, [1.1, 1], 12), (1.05, [1]), (1.05, [1, 1.1], 12)], [
  dict(boi='mau:#5B5F7A', nv=[('mono', .28, .7, .8, dict(mat='nham', mieng='noi')), ('mono', .74, .72, .8, dict(mat='lolang', mieng='noi', mau='#FFC145'))], noi=[(0, 'Đợi hoài hổng thấy sáng.', dict(o=(.29, .24), n=3)), (1, 'Chắc người ta quên tụi mình rồi.', dict(o=(.72, .22), n=3))]),
  dict(boi='ongnga', nv=[('ad', .68, .62, .9, dict(mat='gian', mieng='noi', tay='chong', nhan='sợi Aδ')), ('mono', .27, .72, .66, dict(mat='nham', mieng='mim', nhan='monome dư'))], noi=[(0, 'Ai cho ông xuống dưới này?', dict(o=(.62, .15), n=2))]),
  dict(boi='pk3', nv=[('men', .24, .68, .84, dict(mat='cuoi', mieng='noi', tay='cam', do='co', gang=True)), ('tuy', .78, .67, .84, dict(mat='lim', mieng='noi', tay='chong'))], noi=[(0, 'Em gõ thử rồi cô, cứng ngắc hà.', dict(o=(.26, .19), n=2)), (1, 'Em mới gõ mặt trên thôi. Còn đáy thì sao?', dict(o=(.75, .19), n=2))]),
  dict(boi='mau:#CFE3E6', chu='Giống cái bánh lấy ra sớm quá', rchu=.98, duoi=lambda o: baanh(o, .5, .7, .95), nhan=[('ngoài: vàng ươm', .28, .27, .43, .58), ('trong: còn bột sống', .66, .93, .56, .77)]),
  dict(boi='mau:#F3D6CF', nv=[('men', .5, .72, .9, dict(mat='soc', mieng='noi', tay='omma2', lat=False))], noi=[(0, 'Vậy là chú Bảy đang ngậm bánh sống hả cô?')]),
])
C_ = ([(1.12, [1]), (1.0, [1.15, 1], 12), (1.0, [1, 1.1], 12)], [
  dict(boi='mau:#E3E9F4', chu='Làm lại cho đúng', duoi=lamdung, nv=[('tuy', .82, .7, .8, dict(mat='thuong', mieng='noi', tay='chingang', lat=True))], nhan=[('kính chắn màu cam', .15, .34, .27, .31), ('đầu đèn sát và thẳng', .14, .56, .32, .52), ('lớp dày tối đa 2 mm', .15, .8, .32, .64)], noi=[(0, 'Đầu đèn sạch, để sát, rồi chiếu đủ số giây hãng ghi nha.', dict(o=(.74, .17), n=2))]),
  dict(boi='pk1', nv=[('men', .27, .7, .82, dict(mat='gian', mieng='noi', tay='cam', do='den', gang=True)), ('nga', .79, .71, .78, dict(mat='nham', mieng='cuoi', tay='khoanh'))], noi=[(0, 'Lần này tui đếm thiệt chậm, mắt nhìn đèn không chớp luôn!', dict(o=(.4, .18), n=2))]),
  dict(boi='mau:#CFDCEB', nv=[('men', .5, .7, .98, dict(mat='chong', mieng='meo', tay='omdau', gang=True, lat=False))], noi=[(0, 'Ủa, sao nhìn đâu cũng thấy đốm xanh…')]),
  dict(boi='mau:#F3D6CF', nv=[('nga', .5, .74, .95, dict(mat='gian', mieng='hela', tay='chi', them=('tuc',), lat=False))], noi=[(0, 'Kính cam của ông đâu? Đeo vô liền!', dict(k='het', n=2))]),
  dict(boi='mau:#EFE0EC', nv=[('men', .5, .7, .95, dict(mat='thuong', mieng='cuoito', tay='khoanh', lat=False))], tren=lambda o: kinh(o, .525, .705, .98), noi=[(0, 'Đeo vô thấy cũng ngầu ghê ta.')]),
])
