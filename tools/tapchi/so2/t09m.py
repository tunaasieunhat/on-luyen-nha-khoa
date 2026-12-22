# Câu 9, truyện
from chung import *
from t09 import *
from t08m import ban8
def mach_(o): return li('rang', o.X(.7), o.Y(.62), 1.35, 'xiet', 'nghien', None, tram='ama', ngh=1)[0] + giaybac(o, .3, .4, 1.25) + P(f'M{o.X(.4)},{o.Y(.36)} Q{o.X(.55)},{o.Y(.18)} {o.X(.67)},{o.Y(.33)}', K0, '#C08A10', 9, 'stroke-dasharray="16 12"')
A = ([(1.0, [1]), (1.0, [1.1, 1], 12)], [
  dict(boi='quan', tren=ban8, nv=[('tu', .25, .6, .82, dict(mat='cuoi', mieng='noi', tay='dua', do='giaybac')), ('bay', .76, .6, .86, dict(mat='lap', mieng='cuoito', tay='nhun'))],
    noi=[(0, 'Kẹo cao su nè chú Bảy, nhai cho thơm miệng.', dict(o=(.27, .2), n=2)), (1, 'Cảm ơn cô Tư nghen!', dict(o=(.77, .22), n=1))]),
  dict(boi='mau:#BFDDE0', nv=[('bay', .5, .64, 1.08, dict(mat='nham', mieng='meo', tay='suynghi', lat=False))], noi=[(0, 'Sao nhai nghe có gì lạo xạo vậy ta?')]),
  dict(boi='tia:#8FA8D8,#B4C6E8', nv=[('bay', .5, .66, 1.08, dict(mat='chong', mieng='nghien', tay='gio2', lat=False))], tren=lambda o: set_(o.X(.12), o.Y(.34), .8) + set_(o.X(.9), o.Y(.36), .8), sfx=[('Tách!', .5, .14, 80, '#C8402F', -5)]),
])
B = ([(1.05, [1]), (1.0, [1, 1], 12), (1.25, [1])], [
  dict(boi='pk1', nv=[('ship', .16, .67, .78, dict(mat='soc', mieng='hela', tay='gio')), ('bay', .5, .7, .8, dict(mat='lolang', mieng='noi', tay='omma', lat=False)), ('tuy', .84, .68, .8, dict(mat='thuong', mieng='ngang', tay='suynghi'))],
    noi=[(0, 'Bác sĩ ơi, chú Bảy bị điện giật!', dict(o=(.2, .18), n=2)), (1, 'Mà tui có đụng vô ổ điện đâu!', dict(o=(.55, .19), n=2))]),
  dict(boi='mau:#F3D6CF', nv=[('tuy', .5, .69, .92, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Chú có miếng trám bạc cũ ở răng khác đúng không?')]),
  dict(boi='mau:#BFDDE0', nv=[('bay', .5, .7, .95, dict(mat='nham', mieng='noi', tay='xuoi', lat=False))], noi=[(0, 'Ờ, tui trám hồi hai mươi tuổi lận.')]),
  dict(boi='mau:#CFE3E6', phong=1.0, duoi=mach_, nv=[('bot', .24, .78, .74, dict(mat='cuoi', mieng='cuoito', tay='dang')), ('e', .43, .31, .8, dict(mat='cuoi', mieng='cuoito')), ('e', .53, .25, .8, dict(mat='lap', mieng='cuoito')), ('e', .62, .3, .8, dict(mat='gian', mieng='cuoito'))],
    nhan=[('nhôm (giấy bạc): anode, nhả electron', .22, .57), ('amalgam: cathode', .89, .3, .745, .37), ('nước bọt: chất điện phân', .24, .95), ('chỗ chạm nhau: mạch đóng', .22, .12, .47, .29)], noi=[(2, 'Cửa mở rồi, chạy đi tụi bây!', dict(o=(.7, .1), n=1))]),
])
C_ = ([(1.18, [1, 1.1], 12), (1.0, [1]), (1.05, [1.1, 1], 12)], [
  dict(boi='tuy', nv=[('ad', .34, .64, .92, dict(mat='chong', mieng='hela', tay='len', nhan='sợi Aδ')), ('nbn', .77, .76, .74, dict(mat='soc', mieng='o'))], tren=lambda o: set_(o.X(.56), o.Y(.48), .7), noi=[(0, 'Có chút xíu điện mà giật muốn té ghế!', dict(o=(.42, .17), n=2))]),
  dict(boi='lop', duoi=lambda o: G(f'translate({o.X(.5):.0f},{o.Y(.17):.0f}) scale(.85)', R(-80, -34, 150, 68, 10, '#5FB79C', '#fff', 5) + R(70, -14, 14, 28, 3, '#fff', '#fff', 3) + T('−      +', -4, 14, 46, '#fff', 'to')), nv=[('tuy', .5, .85, .7, dict(mat='thuong', mieng='noi', tay='xuoi', lat=False))], noi=[(0, 'Hai kim loại khác nhau, có nước bọt ở giữa, là thành cục pin.', dict(o=(.5, .47), n=3))]),
  dict(boi='pk3', nv=[('men', .22, .68, .82, dict(mat='lolang', mieng='noi', tay='cam2')), ('tuy', .76, .67, .84, dict(mat='cuoi', mieng='noi', tay='chong'))], noi=[(0, 'Vậy phải tháo miếng trám ra hả cô?', dict(o=(.25, .19), n=2)), (1, 'Không cần. Nhả giấy bạc ra là hết giật liền.', dict(o=(.73, .19), n=2))]),
  dict(boi='mau:#BFDDE0', nv=[('bay', .5, .69, .95, dict(mat='lap', mieng='cuoito', tay='cam', do='phone', lat=False))], noi=[(0, 'Vậy tui ngậm dây sạc điện thoại được hông?')]),
  dict(boi='mau:#F3D6CF', nv=[('nga', .27, .74, .76, dict(mat='gian', mieng='hela', tay='xuoi')), ('men', .75, .73, .78, dict(mat='gian', mieng='hela', tay='xuoi'))], noi=[(0, 'Không được đâu chú ơi!', dict(k='het', n=1, o=(.5, .2)))]),
])
