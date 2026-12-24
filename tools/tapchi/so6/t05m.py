from ts import *
from t05 import *
def ghebang(o): return P(f'M{o.X(.04):.0f},{o.Y(.86):.0f} H{o.X(.96):.0f} V{o.Y(.93):.0f} H{o.X(.04):.0f} Z', '#B98458', INK, 6) + ''.join(P(f'M{o.X(x):.0f},{o.Y(.93):.0f} V{o.y+o.h+9}', K0, INK, 20) + P(f'M{o.X(x):.0f},{o.Y(.93):.0f} V{o.y+o.h+9}', K0, '#8A5E3B', 12) for x in (.1, .9))
def hangghe(ds, y=.62, z=.6): return [('cua', x, y, z, dict(mat=m, mieng=mi, ngh=q, **kw)) for x, m, mi, q, kw in ds]
A = ([(1.05, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='pk1', nv=[('tuy', .27, .66, .9, dict(mat='thuong', mieng='noi', tay='gio', do='phim')), ('nga', .77, .66, .88, dict(mat='soc', mieng='niengnoi', tay='omma'))], noi=[(0, 'Ca của em phải nhổ bốn cái răng cối nhỏ.', dict(o=(.29, .15), n=2)), (1, 'Răng khỏe mà nhổ hả cô? Em tiếc đứt ruột!', dict(o=(.76, .15), n=2))]),
  dict(boi=HONG, nv=[('tu', .5, .72, .92, dict(mat='gian', mieng='noi', tay='chong', lat=False))], noi=[(0, 'Răng trời cho, ai lại nhổ!', dict(o=(.5, .14), n=1))]),
  dict(boi=XANHN, nv=[('bay', .5, .7, .96, dict(mat='lolang', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Tui bể có một cái mà khổ tới giờ nè con!', dict(o=(.5, .15), n=2))]),
])
B = ([(1.05, [1]), (1.05, [1]), (1.0, [1, 1.05], 12)], [
  dict(boi=KEM, chu='Băng ghế có bảy chỗ, tám người ngồi', rchu=.9, tren=ghebang, nv=hangghe([(.12, 'xiet', 'nghien', -7, {}), (.225, 'gian', 'noi', 5, {}), (.33, 'xiet', 'meo', -8, {}), (.435, 'xiet', 'nghien', 6, {}), (.54, 'lolang', 'noi', -5, {}), (.645, 'gian', 'meo', 7, {}), (.75, 'xiet', 'nghien', -6, {}), (.87, 'soc', 'o', 14, {})], .6, .92), noi=[(4, 'Ai đứng dậy giùm một người đi!', dict(o=(.6, .16), n=1))]),
  dict(boi=KEM, tren=ghebang, nv=[('rang', .5, .5, .66, dict(mat='nham', mieng='noi', tay='chong', ngh=1))] + hangghe([(.12, 'to', 'o', 0, {}), (.26, 'to', 'o', 0, {}), (.74, 'soc', 'o', 0, {}), (.88, 'lolang', 'mim', 0, {})], .6, .86), noi=[(0, 'Thôi để tui. Ở lại mạnh giỏi nghen anh em!', dict(o=(.5, .14), n=2))]),
  dict(boi=KEM, tren=ghebang, nv=hangghe([(.17, 'cuoi', 'cuoi', 0, {}), (.4, 'cuoi', 'cuoito', 0, dict(mau='#FFF1C9')), (.63, 'nham', 'cuoi', 0, {}), (.86, 'cuoi', 'cuoi', 0, {})], .6, .82), noi=[(1, 'Vậy là tui có chỗ ngồi rồi!', dict(o=(.5, .15), n=1))]),
  dict(boi='pk3', nv=[('tuy', .5, .71, .94, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Thiếu chỗ ít thì mài kẽ, nong hàm, dời răng sau. Thiếu nhiều, môi chìa thì mới tính nhổ.', dict(o=(.5, .17), n=3))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.05], 12), (1.05, [1])], [
  dict(boi='pk1', nv=[('men', .27, .67, .88, dict(mat='lolang', mieng='noi', tay='xuoi')), ('tuy', .75, .66, .9, dict(mat='thuong', mieng='noi', tay='chong'))], noi=[(0, 'Nhổ xong má có hóp, mặt có già không cô?', dict(o=(.28, .15), n=2)), (1, 'Môi lùi vô vài li thôi. Môi đang chìa thì đẹp, môi đã mỏng thì phải cân nhắc.', dict(o=(.72, .16), n=3))]),
  dict(boi=LAN, nv=[('nga', .5, .71, .94, dict(mat='to', mieng='niengnoi', tay='suynghi', lat=False))], noi=[(0, 'Vậy không phải ai niềng cũng nhổ hả cô?', dict(o=(.5, .15), n=2))]),
  dict(boi=KEM, nv=[('tuy', .5, .71, .94, dict(mat='cuoi', mieng='noi', tay='gio', do='mauham', lat=False))], noi=[(0, 'Ừ. Đo trên mẫu hàm, trên phim rồi mới tính. Em cứ hỏi cho hết ý.', dict(o=(.46, .17), n=3))]),
  dict(boi='quan', tren=ban8, nv=[('be', .26, .69, .84, dict(mat='cuoi', mieng='noi', tay='chi')), ('bay', .77, .63, .88, dict(mat='to', mieng='cuoito', tay='omma'))], noi=[(0, 'Bốn cái răng đó đừng bỏ. Để dành trồng cho ngoại!', dict(o=(.3, .14), n=2)), (1, 'Trời, cháu tui có hiếu dữ!', dict(o=(.77, .16), n=1))]),
])
