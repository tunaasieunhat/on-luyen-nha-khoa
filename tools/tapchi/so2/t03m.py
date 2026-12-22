# Câu 3, truyện
from chung import *
from t03 import *
phim_ = lambda o, y=.8, m='#A9E4DE': P(f'M{o.x-9},{o.Y(y)} q{o.w*.12},-18 {o.w*.25},0 t{o.w*.25},0 t{o.w*.25},0 t{o.w*.27},0 V{o.Y(y+.08)} H{o.x-9} Z', m, INK, 5)
def de_(o, x, y, s=1):  # tấm đê che miệng chú Bảy
    X, Y = o.X(x), o.Y(y); return G(f'translate({X:.0f},{Y:.0f}) scale({s})', R(-88, 14, 176, 112, 14, '#4FA98A', INK, 6) + C(-80, 22, 7, '#C8D3E0', INK, 4) + C(80, 22, 7, '#C8D3E0', INK, 4) + R(-20, 46, 40, 38, 9, '#fff', INK, 5) + P('M-30,84 h60', K0, '#8E9BB0', 9))
A = ([(1.0, [1]), (1.0, [1, 1.12], 12)], [
  dict(boi='pk2', chu='Đang dán răng 46 cho chú Bảy', nv=[('men', .19, .6, .84, dict(mat='gian', mieng='ngang', tay=((-104, 246), (140, 160)), do='co', gang=True, khau=True)), ('bay', .52, .66, .84, dict(mat='lolang', mieng='hela', lat=False)), ('nga', .84, .62, .82, dict(mat='to', mieng='noi', tay='cam', do='so'))],
    noi=[(1, 'Ưỡi ui ỏi á…', dict(o=(.5, .24), n=1)), (2, 'Chú nói lưỡi chú mỏi quá kìa.', dict(o=(.82, .2), n=2))]),
  dict(boi='xoang', nv=[('bot', .5, .56, 1.0, dict(mat='lap', mieng='cuoito', tay='len'))], tren=lambda o: giotbot(o, ((.26, .5, 12), (.74, .42, 14), (.7, .7, 10))), sfx=[('Tõm!', .5, .16, 78, '#2F6C96', -6)]),
  dict(boi='mau:#F3DDB8', nv=[('men', .5, .66, 1.05, dict(mat='soc', mieng='hela', tay='gio2', gang=True, lat=False))], noi=[(0, 'Chết rồi, nước bọt văng vô răng!')]),
])
B = ([(1.05, [1]), (1.0, [1, 1.1], 12), (1.05, [1])], [
  dict(boi='xoang', nv=[('bot', .33, .62, .96, dict(mat='cuoi', mieng='cuoito', tay='chao', nhan='nước bọt')), ('moi', .7, .64, .78, dict(mat='gian', mieng='noi', tay='chong', nhan='keo dán'))],
    noi=[(0, 'Chào cả nhà! Cho tui ngồi ké chút nghen.', dict(o=(.35, .17), n=2)), (1, 'Ủa, ai mời ông vô đây?', dict(o=(.74, .24), n=2))]),
  dict(boi='mau:#CFE3E6', nv=[('bot', .5, .66, 1.05, dict(mat='nham', mieng='noi', tay='chong'))], noi=[(0, 'Tui 99 phần là nước, còn 1 phần là protein. Dính dai lắm nghen!')]),
  dict(boi='pk3', nv=[('men', .5, .7, .92, dict(mat='liec', mieng='nhech', tay='cam', do='xit', gang=True, lat=False))], noi=[(0, 'Có chút xíu hà, thổi khô là xong chớ gì.')]),
  dict(boi='lai', chu='Thổi khô xong', duoi=lambda o: phim_(o, .77, '#8CCFC8'), nv=[('bot', .24, .68, .84, dict(mat='liec', mieng='nhech', mau='#8CCFC8')), ('moi', .56, .6, .74, dict(mat='xiet', mieng='hela', tay='len', ngh=24)), ('mono', .82, .6, .76, dict(mat='soc', mieng='o', tay='len', ngh=-20))],
    nhan=[('màng protein', .42, .93)], noi=[(0, 'Nước bay thôi, chớ tui vẫn nằm đây nè.', dict(o=(.33, .24), n=2)), (2, 'Trơn quá, tui bám hổng được!', dict(o=(.77, .2), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1.1, 1], 12), (1.05, [1.15, 1], 12)], [
  dict(boi='pk1', nv=[('nga', .2, .68, .8, dict(mat='gian', mieng='noi', tay='chixuong')), ('men', .5, .69, .8, dict(mat='lolang', mieng='noi', tay='cam2', gang=True, lat=False)), ('tuy', .81, .67, .82, dict(mat='thuong', mieng='noi', tay='chi'))],
    noi=[(0, 'Khoan bôi keo! Protein còn y nguyên đó.', dict(o=(.2, .19), n=3)), (1, 'Vậy giờ làm sao?', dict(o=(.5, .25), n=2)), (2, 'Rửa nước cho kỹ, thấm bớt, rồi bôi keo lại nha.', dict(o=(.81, .19), n=3))]),
  dict(boi='mau:#F3D6CF', duoi=lambda o: ''.join(P(f'M{o.X(.46):.0f},{o.Y(.46+i*.06):.0f} L{o.X(1.0):.0f},{o.Y(.42+i*.13):.0f}', K0, '#8CC6E6', 11, 'stroke-dasharray="26 16"') for i in range(4)), nv=[('nga', .24, .7, .9, dict(mat='gian', mieng='nghien', tay=((-104, 246), (120, 104)), do='xit', gang=True, lat=False)), ('bot', .84, .66, .66, dict(mat='xiet', mieng='hela', tay='len', ngh=20))], sfx=[('Xèèè!', .26, .15, 58, '#2F6C96', -4)], noi=[(1, 'Ơ kìa, tui mới tới mà!', dict(o=(.74, .2), n=2))]),
  dict(boi='mau:#CFE3E6', nv=[('tuy', .5, .7, .9, dict(mat='thuong', mieng='cuoito', tay='chong', lat=False))], noi=[(0, 'Lần sau đặt đê cao su từ đầu, khỏi ai vô ngồi ké.')]),
  dict(boi='pk2', nv=[('men', .23, .7, .8, dict(mat='cuoi', mieng='noi', tay='xuoi', gang=True)), ('bay', .73, .66, .86, dict(mat='cuoi', mieng=''))], tren=lambda o: de_(o, .73, .66, .86), noi=[(0, 'Có đê rồi, chú thấy sao chú Bảy?', dict(o=(.27, .2), n=3)), (1, 'Ưm ưm ưm!', dict(o=(.74, .19), n=1))]),
  dict(boi='mau:#EFE0EC', nv=[('nga', .5, .7, .9, dict(mat='cuoi', mieng='cuoito', tay='nhun', lat=False))], noi=[(0, 'Chú nói: “Êm ru luôn bác sĩ ơi!”')]),
])
