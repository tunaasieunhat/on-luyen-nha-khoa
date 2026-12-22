# Câu 10, truyện
from chung import *
from t10 import *
def haiben(o): return R(o.X(.5), o.y - 9, o.w * .55, o.h + 18, 0, '#7E88BF', K0, 0) + R(o.x - 9, o.Y(.9), o.w * .52, 80, 0, '#5FB79C', INK, 6) + R(o.X(.5), o.Y(.9), o.w * .55, 80, 0, '#D98A90', INK, 6) + tudien(o)
DT = ((-104, 246), (84, 60))
DT2 = ((-84, 60), (104, 246))
hop10 = lambda o: P(f'M{o.x-9},{o.y-9} H{o.x+o.w+9} V{o.Y(.99)} H{o.x-9} Z M{o.x+34},{o.Y(.34)} V{o.Y(.93)} H{o.x+o.w-34} V{o.Y(.34)} Z', '#EBC66A', INK, 6, 'fill-rule="evenodd"')
A = ([(1.0, [1]), (1.0, [1, 1], 12)], [
  dict(boi='mau:#5B6399', chu='2 giờ sáng', duoi=haiben, nv=[('bay', .24, .61, .88, dict(mat='lolang', mieng='noi', tay=DT, do='phone', lat=False)), ('tuy', .76, .62, .86, dict(mat='lim', mieng='noi', tay=DT, do='phone', lat=True))],
    noi=[(0, 'Bác sĩ ơi, răng tui còn ê! Có sao không bác sĩ?', dict(o=(.27, .24), n=2)), (1, 'Dạ chú… bây giờ mới hai giờ sáng…', dict(o=(.76, .2), n=2))]),
  dict(boi='dem', nv=[('bay', .42, .66, 1.0, dict(mat='xiet', mieng='meo', tay=DT, do='phone', lat=False))], noi=[(0, 'Tui lo quá, ngủ hổng được!', dict(o=(.35, .2), n=2))]),
  dict(boi='mau:#9AA3CF', nv=[('tuy', .5, .66, 1.0, dict(mat='nham', mieng='noi', tay=DT, do='phone', lat=False))], noi=[(0, 'Dạ, vậy chú trả lời con ba câu nghen.')]),
])
B = ([(1.0, [1, 1], 12), (1.0, [1, 1], 12), (1.1, [1])], [
  dict(boi='mau:#9AA3CF', nv=[('tuy', .42, .68, .9, dict(mat='thuong', mieng='noi', tay=DT, do='phone', lat=False))], noi=[(0, 'Răng tự nhiên đau, hay uống lạnh mới ê hả chú?')]),
  dict(boi='mau:#BFDDE0', nv=[('bay', .5, .7, .92, dict(mat='thuong', mieng='noi', tay=DT, do='phone', lat=False))], noi=[(0, 'Uống lạnh mới ê, chớ không tự nhiên đau.')]),
  dict(boi='mau:#9AA3CF', nv=[('tuy', .42, .68, .9, dict(mat='thuong', mieng='noi', tay=DT, do='phone', lat=False))], noi=[(0, 'Hết lạnh rồi thì bao lâu mới hết ê?')]),
  dict(boi='mau:#BFDDE0', nv=[('bay', .5, .7, .92, dict(mat='cuoi', mieng='noi', tay=((-84, 60), (116, 26)), do2='phone', lat=False))], noi=[(0, 'Đếm một, hai là hết. Mà bữa nay đỡ hơn bữa qua.')]),
  dict(boi='tuy', chu='Hai người báo tin trong tủy', vtchu='tl', nv=[('ad', .24, .64, .92, dict(mat='gian', mieng='noi', tay='chi', nhan='sợi Aδ: nhanh, nhói')), ('c', .74, .64, .92, dict(mat='lim', mieng='noi', nhan='sợi C: chậm, âm ỉ'))],
    noi=[(0, 'Tui la một tiếng rồi thôi.', dict(o=(.27, .25), n=1)), (1, 'Còn tui mà lên tiếng là nhức cả đêm.', dict(o=(.72, .2), n=2))]),
])
C_ = ([(1.05, [1]), (1.1, [1.25, 1], 12), (1.0, [1, 1], 12)], [
  dict(boi='tuy', chu='Khi tủy viêm nặng', phong=1.1, duoi=hop10, nv=[('giot', .16, .66, .66, dict(mat='xiet', mieng='meo', mau='#E8706C')), ('nbn', .37, .7, .7, dict(mat='xiet', mieng='nghien')), ('giot', .6, .66, .68, dict(mat='soc', mieng='noi', mau='#E8706C')), ('giot', .83, .67, .66, dict(mat='chong', mieng='meo', mau='#E8706C'))], noi=[(2, 'Sưng lên mà vách cứng ngắc, không nở ra được!', dict(o=(.62, .17), n=2))]),
  dict(boi='mau:#F3D6CF', duoi=lambda o: den3(o, .84, .6, 1.0), nv=[('tuy', .34, .71, .82, dict(mat='thuong', mieng='noi', tay='chingang', lat=False))], can=[(.72, .3, .96, .98)], noi=[(0, 'Tự nhiên đau, đau lâu không hết, hay đang ngủ mà đau thức dậy là phải đi khám liền nha chú.', dict(o=(.42, .19), n=4))]),
  dict(boi='mau:#BFDDE0', nv=[('bay', .5, .69, .95, dict(mat='lap', mieng='cuoito', tay=DT, do='phone', lat=False))], noi=[(0, 'Tui không bị cái nào hết. Vậy là yên tâm rồi!')]),
  dict(boi='dem', nv=[('bay', .42, .69, .92, dict(mat='cuoi', mieng='cuoito', tay=DT, do='phone', lat=False))], noi=[(0, 'Mà tui gọi giờ này có phiền bác sĩ không?', dict(o=(.36, .2), n=3))]),
  dict(boi='mau:#9AA3CF', nv=[('tuy', .5, .69, .95, dict(mat='lim', mieng='nghien', tay=DT, do='phone', them=('tuc', 'uthe'), lat=False))], noi=[(0, 'Dạ… không… phiền… đâu… chú…', dict(k='thi'))]),
])
