# Câu 1 viết lại: 3 trang truyện liền mạch, lời nói thường ngày
from chung import *
from t01 import SO, HOI, TUA, HINH, GIAI
MAU = CAM
def ban(o):
    y = o.Y(.86); return P(f'M{o.x-9},{y:.0f} C{o.X(.3):.0f},{y-8:.0f} {o.X(.7):.0f},{y+4:.0f} {o.x+o.w+9},{y-4:.0f} L{o.x+o.w+9},{o.y+o.h+9} L{o.x-9},{o.y+o.h+9} Z', '#C58F5E', INK, 5) + P(f'M{o.X(.05):.0f},{y+24:.0f} q90,-7 180,2 M{o.X(.5):.0f},{y+34:.0f} q110,8 240,-3', K0, '#8A5E3B', 3.4) + G(f'translate({o.X(.52):.0f},{y-34:.0f}) scale(.8)', R(-20, -44, 40, 76, 8, '#DDEBE6', INK, 5) + P('M-20,-8 h40', K0, '#B0705A', 5) + R(-14, -56, 28, 14, 4, '#B0705A', INK, 4)) + G(f'translate({o.X(.6):.0f},{y-14:.0f}) scale(.8)', R(-17, -26, 34, 38, 5, '#F2D9A0', INK, 4.6))
A = ([(1.0, [1]), (1.0, [1, 1.12], 12)], [
  dict(boi='quan', tren=lambda o: ban(o), nv=[('bay', .3, .5, .84, dict(mat='cuoi', mieng='cuoito', tay=((-104, 246), (138, 60)))), ('tu', .76, .5, .82, dict(mat='to', mieng='noi', tay='cam', do='trada'))],
    noi=[(0, 'Cô Tư ơi, cho tui ly trà đá coi!', dict(o=(.23, .2), n=2)), (1, 'Ủa, hôm qua chú mới đi trám răng mà. Uống đá được chưa đó?', dict(o=(.68, .2), n=2))]),
  dict(boi='mau:#BFDDE0', nv=[('bay', .5, .62, 1.0, dict(mat='nham', mieng='cuoi', tay=((-104, 246), (6, 206)), lat=False))], noi=[(0, 'Răng trám rồi thì phải chắc hơn răng thường chớ!', dict(n=2))]),
  dict(boi='mau:#A9CBDD', nv=[('bay', .5, .62, 1.3, dict(mat='nham', mieng='o', tay='uong', do='trada', lat=False))], sfx=[('ực… ực… ực…', .5, .13, 54, '#2F6C96', -3)]),
])
B = ([(1.1, [.8, 1.2], 14), (1.1, [1]), (1.1, [1.12, 1], 12)], [
  dict(boi='mau:#DCE6EC', nv=[('bay', .5, .58, 1.12, dict(mat='soc', mieng='ngang', tay='cam', do='trada', lat=False, them=('mohoi',)))], noi=[(0, '…', dict(co=44))]),
  dict(boi='tia:#5C8BFF,#8FB0FF', nv=[('bay', .44, .62, 1.22, dict(mat='xiet', mieng='hela', tay='omma2', lat=False, them=('khoc', 'nhoi'))), ('tu', .88, .86, .7, dict(mat='lim', mieng='ngang'))], sfx=[('Ui da daaa!', .46, .13, 70, '#C8402F', -5)], noi=[(1, 'Đó, tui nói rồi.')]),
  dict(boi='pk2', chu='Lát sau, ở phòng khám', nv=[('bay', .27, .5, .86, dict(mat='lolang', mieng='noi', tay='omma')), ('tuy', .78, .48, .86, dict(mat='thuong', mieng='cuoi', tay='chingang'))],
    noi=[(0, 'Hồi chưa trám uống đá có sao đâu. Trám xong nó buốt lên tới óc luôn bác sĩ!', dict(o=(.45, .19), n=3)), (1, 'Dạ, chú ngồi xuống đây con coi cho.', dict(o=(.83, .2), n=2))]),
  dict(boi='pk3', nv=[('nga', .25, .68, .8, dict(mat='lolang', mieng='noi', tay='suynghi')), ('men', .77, .68, .8, dict(mat='lim', mieng='ngang', tay='chong'))],
    noi=[(0, 'Men cũng đụng đá lạnh mà. Sao có mình ngà bị ê ta?', dict(o=(.32, .19), n=3)), (1, 'Hỏi tui hả?', dict(o=(.82, .22), n=2))]),
  dict(boi='pk1', nv=[('men', .5, .62, .96, dict(mat='nham', mieng='noi', tay='khoanh', lat=False))], noi=[(0, 'Tui tên Men thôi, chớ có phải men răng đâu mà biết.', dict(o=(.5, .15), n=2))]),
])
def ongnam(o):  # các ống ngà nằm ngang, đầu hẹp phía ngoài (trái)
    s = R(o.x - 9, o.y - 9, o.w + 18, o.h + 18, 0, '#F6E2B4', K0, 0) + loang(o.x, o.y, o.w, o.h, '#E0B872', 5, .22)
    for i, (y, h) in enumerate(((.42, .34), (.86, .36))):
        a, b = o.Y(y) - o.h * h * .36, o.Y(y) + o.h * h * .36; c, d = o.Y(y) - o.h * h * .5, o.Y(y) + o.h * h * .5
        s += P(f'M{o.x-20},{a:.0f} C{o.X(.3):.0f},{a-6:.0f} {o.X(.7):.0f},{c+4:.0f} {o.x+o.w+20},{c:.0f} L{o.x+o.w+20},{d:.0f} C{o.X(.7):.0f},{d-4:.0f} {o.X(.3):.0f},{b+6:.0f} {o.x-20},{b:.0f} Z', '#D5EAF4', '#B98F4E', 6)
    return s
C_ = ([(1.0, [1, 1.12], 12), (1.12, [.72, 1.4], 12), (1.05, [1.1, 1], 12)], [
  dict(duoi=ongnam, chu='Bên trong ngà có hàng chục ngàn ống nhỏ, ống nào cũng đầy dịch.', rchu=1.0, nv=[('giot', .26, .5, .74, dict(mat='nham', mieng='cuoi', tay='xuong')), ('giot', .7, .52, .8, dict(mat='cuoi', mieng='cuoito'))], noi=[(1, 'Trong này mát mẻ, êm ru ha.', dict(o=(.5, .86), n=1))]),
  dict(duoi=lambda o: ongnam(o) + mui(o.X(.62), o.Y(.93), -170, 0, '#6E9DBB', 8), nv=[('giot', .24, .54, .8, dict(mat='xiet', mieng='hela', tay='keo', ngh=-16)), ('giot', .53, .6, .76, dict(mat='soc', mieng='hela', tay='keo', ngh=-12)), ('giot', .82, .54, .74, dict(mat='lolang', mieng='meo', tay='keo', ngh=-15))],
    tren=lambda o: bando(o.X(.08), o.Y(.3), .8, '#7FA9C9') + bando(o.X(.07), o.Y(.76), .6, '#7FA9C9'), noi=[(1, 'Trời ơi lạnh! Chạy ra ngoài lẹ đi!')]),
  dict(boi='mau:#F7DFA6', nv=[('ad', .5, .6, 1.0, dict(mat='gian', mieng='hela', tay='len', nhan='dây thần kinh'))], noi=[(0, 'Ê ê, đứa nào giật dây tui đó?!')]),
  dict(boi='pk2', nv=[('tuy', .2, .68, .84, dict(mat='thuong', mieng='noi', tay='xuoi')), ('bay', .81, .69, .82, dict(mat='to', mieng='noi', tay='cam2'))],
    noi=[(0, 'Dịch chạy một cái là dây thần kinh giật mình, vậy là chú thấy buốt đó.', dict(o=(.3, .19), n=3)), (1, 'Hèn chi! Mà mấy bữa nữa có hết không?', dict(o=(.795, .19), n=3)), (0, 'Dạ, mỗi ngày mỗi bớt là chú yên tâm.', dict(o=(.515, .66), n=3))]),
  dict(boi='pk3', nv=[('men', .26, .72, .8, dict(mat='lim', mieng='nhech', tay='khoanh')), ('nga', .76, .73, .8, dict(mat='gian', mieng='noi', tay='chong'))], noi=[(0, 'Men răng đặc cứng, đâu có ống nên nó lì. Y chang tui.', dict(o=(.26, .23), n=4)), (1, 'Còn tui là Ngà nên tui nhạy, được chưa?', dict(o=(.745, .2), n=3))]),
  dict(boi='mau:#EFE6F0', nv=[('men', .2, .66, .78, dict(mat='liec', mieng='nhech', tay='chingang')), ('nga', .77, .68, .76, dict(mat='xiet', mieng='hela', tay='omma2'))], noi=[(0, 'Nhạy cỡ nào? Khều thử coi…', dict(o=(.285, .17), n=2)), (1, 'UI DA!!!', dict(co=42, k='het', o=(.76, .17), n=1))]),
])
