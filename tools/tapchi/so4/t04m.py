from nc import *
from t04 import *
A = ([(1.0, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='pk2', nv=[('bay', .27, .6, .86, dict(mat='soc', mieng='noi', tay='chingang')), ('tu', .78, .61, .8, dict(mat='lolang', mieng='noi', tay='omma'))], noi=[(0, 'Đừng cạo cô ơi! Cạo xong là răng thưa rểu hết!', dict(o=(.32, .16), n=2)), (1, 'Vậy thôi, tui về bán chè.', dict(o=(.78, .17), n=2))]),
  dict(boi=XANHN, nv=[('nga', .5, .69, .98, dict(mat='soc', mieng='hela', tay='dang', lat=False))], noi=[(0, 'Cô Tư khoan về!', dict(o=(.5, .15), n=1, k='het'))]),
  dict(boi=LAN, nv=[('tuy', .5, .69, .96, dict(mat='thuong', mieng='noi', tay='gio', do='mauham', lat=False))], noi=[(0, 'Cô ngồi xuống coi trong đó có gì đã.', dict(o=(.44, .16), n=2))]),
])
B = ([(1.15, [1]), (1.0, [1, 1.1], 12), (1.05, [1])], [
  dict(duoi=kehai(1), chu='Giữa hai cái răng của cô Tư', nv=[('voi', .5, .56, .94, dict(mat='gian', mieng='noi', tay='chong')), ('xuong', .16, .84, .74, dict(mat='lim', mieng='noi'))], noi=[(0, 'Tui là tường nhà này. Dẹp tui là sập hết!', dict(o=(.56, .19), n=2)), (1, 'Xạo! Tại ông nên tui mới lùn xuống đó.', dict(o=(.25, .53), n=2))]),
  dict(boi='tia:#A9D6E0,#DDF0F3', nv=[('dcao', .5, .68, 1.15, dict(mat='cuoi', mieng='cuoito'))], tren=lambda o: nuoc(o, .54, .34, 8, 46), sfx=[('rè rè…', .24, .52, 44, X0, -8)], noi=[(0, 'Đội tháo dỡ tới đây!', dict(o=(.5, .13), n=1))]),
  dict(duoi=kehai(2), nv=[('voi', .5, .6, .9, dict(mat='xiet', mieng='hela'))], tren=lambda o: nuoc(o, .5, .58, 10, 96) + P(f'M{o.X(.5)-12:.0f},{o.Y(.42):.0f} l16,26 l-18,20 l20,34 l-14,22', K0, INK, 6), noi=[(0, 'Ê ê, nứt rồi, nứt rồi!', dict(o=(.5, .14), n=1))]),
  dict(boi='mau:#F8E9E3', nv=[('cua', .27, .72, 1.42, dict(mat='to', mieng='noi', ngh=-2)), ('cua', .73, .72, 1.42, dict(mat='nham', mieng='noi', ngh=2))],
    tren=lambda o: P(f'M{o.x-9},{o.Y(.72):.0f} C{o.X(.1):.0f},{o.Y(.72):.0f} {o.X(.16):.0f},{o.Y(.86):.0f} {o.X(.27):.0f},{o.Y(.86):.0f} C{o.X(.38):.0f},{o.Y(.86):.0f} {o.X(.42):.0f},{o.Y(.68):.0f} {o.X(.5):.0f},{o.Y(.68):.0f} C{o.X(.58):.0f},{o.Y(.68):.0f} {o.X(.62):.0f},{o.Y(.86):.0f} {o.X(.73):.0f},{o.Y(.86):.0f} C{o.X(.84):.0f},{o.Y(.86):.0f} {o.X(.9):.0f},{o.Y(.72):.0f} {o.x+o.w+9},{o.Y(.72):.0f} V{o.y+o.h+9} H{o.x-9} Z', '#EE9BA6', INK, 6), noi=[(0, 'Ủa, nhà mình rộng dữ vậy?', dict(o=(.27, .15), n=1)), (1, 'Hồi trước nó vậy mà. Bị lấp lâu quá nên quên.', dict(o=(.74, .16), n=2))]),
])
C_ = ([(1.05, [1]), (1.0, [1, 1.1], 12), (1.05, [1])], [
  dict(boi='pk3', nv=[('tu', .25, .68, .8, dict(mat='soc', mieng='noi', tay='gio', do='guong')), ('tuy', .75, .66, .92, dict(mat='cuoi', mieng='noi', tay='chong'))], noi=[(0, 'Đó, thấy chưa! Có khe hở nè cô!', dict(o=(.25, .16), n=2)), (1, 'Khe đó có sẵn. Bị cao răng lấp nên cô không thấy thôi.', dict(o=(.73, .16), n=2))]),
  dict(boi=LAMN, nv=[('tu', .5, .72, .92, dict(mat='xiet', mieng='nghien', tay='uong', do='trada', lat=False))], sfx=[('buốt!', .2, .44, 46, X0, -8)], noi=[(0, 'Ui da, ê quá!', dict(o=(.56, .13), n=1))]),
  dict(boi=KEM, nv=[('nga', .5, .69, .96, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Vài tuần là bớt. Cô nhớ dùng kem cho răng ê nghen.', dict(o=(.5, .16), n=2))]),
  dict(boi='quan', tren=ban8, nv=[('bay', .27, .62, .86, dict(mat='lolang', mieng='noi', tay='cam', do='trada')), ('tu', .77, .62, .84, dict(mat='nham', mieng='noi', tay='xuoi'))], noi=[(0, 'Sao rồi, răng có rụng không?', dict(o=(.27, .15), n=2)), (1, 'Không. Mà cái lưỡi tui lạ nhà, cứ đi vòng vòng hoài.', dict(o=(.74, .15), n=2))]),
])
