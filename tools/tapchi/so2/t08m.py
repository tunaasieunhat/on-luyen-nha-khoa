# Câu 8, truyện
from chung import *
from t08 import *
loi_ = lambda o: P(f'M{o.x-9},{o.Y(.8)} Q{o.X(.5)},{o.Y(.75)} {o.x+o.w+9},{o.Y(.8)} V{o.y+o.h+9} H{o.x-9} Z', '#F2A3AC', INK, 6) + P(f'M{o.x-9},{o.Y(.12)} Q{o.X(.5)},{o.Y(.17)} {o.x+o.w+9},{o.Y(.12)} V{o.y-9} H{o.x-9} Z', '#F2A3AC', INK, 6)
def ban8(o): y = o.Y(.88); return P(f'M{o.x-9},{y:.0f} C{o.X(.3):.0f},{y-8:.0f} {o.X(.7):.0f},{y+4:.0f} {o.x+o.w+9},{y-4:.0f} V{o.y+o.h+9} H{o.x-9} Z', '#C58F5E', INK, 5) + P(f'M{o.X(.05):.0f},{y+24:.0f} q90,-7 180,2 M{o.X(.5):.0f},{y+30:.0f} q110,8 240,-3', K0, '#8A5E3B', 3.4)
def daugiay(o):  # mặt nhai răng 46 với một chấm đậm
    X, Y = o.X(.5), o.Y(.6); s = P(f'M{X-150},{Y-20} C{X-160},{Y-100} {X-70},{Y-116} {X},{Y-100} C{X+80},{Y-116} {X+160},{Y-90} {X+150},{Y-10} C{X+158},{Y+80} {X+70},{Y+108} {X},{Y+94} C{X-80},{Y+108} {X-156},{Y+80} {X-150},{Y-20} Z', '#FFFDF6', INK, 7)
    s += P(f'M{X-88},{Y-6} C{X-50},{Y-50} {X-16},{Y-10} {X},{Y-14} C{X+20},{Y-60} {X+80},{Y-40} {X+92},{Y+2} C{X+70},{Y+52} {X+20},{Y+18} {X},{Y+22} C{X-20},{Y+56} {X-74},{Y+44} {X-88},{Y-6} Z', '#A9D4FF', INK, 5)
    return s + C(X + 52, Y - 6, 25, '#2B3FBF', K0, 0) + C(X + 52, Y - 6, 9, '#fff', K0, 0) + C(X - 104, Y + 34, 7, '#7C89D6', K0, 0) + C(X + 114, Y + 46, 7, '#7C89D6', K0, 0) + C(X - 96, Y - 56, 7, '#7C89D6', K0, 0)
tay_ = lambda o: P(f'M{o.X(.9)},{o.Y(.1)} L{o.X(.62)},{o.Y(.34)}', K0, INK, 26) + P(f'M{o.X(.9)},{o.Y(.1)} L{o.X(.62)},{o.Y(.34)}', K0, '#C8D3E0', 17) + C(o.X(.59), o.Y(.365), 13, '#8E9BB0', INK, 5)
BM = ((-104, 246), (112, 150))
A = ([(1.0, [1]), (1.0, [1, 1.15], 12)], [
  dict(boi='quan', chu='Một ngày sau khi trám răng 46', tren=ban8, nv=[('bay', .28, .6, .86, dict(mat='cuoi', mieng='cuoito', tay=((-104, 246), (138, 70)))), ('ship', .77, .61, .84, dict(mat='thuong', mieng='cuoito', tay='cam', do='banhmi'))],
    noi=[(0, 'Răng tui hết ê rồi nghen! Cho ổ bánh mì ăn mừng coi.', dict(o=(.3, .25), n=2)), (1, 'Có liền! Bánh mới ra lò, giòn rụm luôn chú.', dict(o=(.76, .23), n=2))]),
  dict(boi='mau:#BFDDE0', nv=[('bay', .5, .62, 1.18, dict(mat='nham', mieng='cuoito', tay='an', do='banhmi', lat=False))], sfx=[('Cụp!', .5, .14, 78, '#A8682E', -5)]),
  dict(boi='tia:#8FA8D8,#B4C6E8', nv=[('bay', .5, .64, 1.2, dict(mat='soc', mieng='hela', tay='omma', them=('nhoi', 'mohoi'), lat=False))], sfx=[('Á á á!', .5, .14, 80, '#C8402F', 5)]),
])
B = ([(1.05, [1]), (1.0, [1.2, 1], 12), (1.15, [1])], [
  dict(boi='pk2', nv=[('men', .18, .68, .8, dict(mat='gian', mieng='noi', tay='gio')), ('bay', .52, .71, .8, dict(mat='lolang', mieng='mim', tay='omma', lat=False)), ('tuy', .84, .68, .8, dict(mat='to', mieng='hela', tay='gio'))],
    noi=[(0, 'Cắn mà đau là viêm tủy rồi. Để em đi lấy tay khoan!', dict(o=(.27, .17), n=2)), (2, 'Khoan, đừng khoan!', dict(o=(.8, .19), n=1))]),
  dict(boi='mau:#CFE3E6', nv=[('bay', .5, .68, .95, dict(mat='chong', mieng='noi', tay='nhun', lat=False))], noi=[(0, 'Rốt cuộc là khoan hay là khoan vậy trời?')]),
  dict(boi='mau:#EFE0EC', nv=[('tuy', .26, .71, .76, dict(mat='thuong', mieng='noi', tay='xuoi')), ('bay', .78, .73, .74, dict(mat='thuong', mieng='noi'))], noi=[(0, 'Uống lạnh có ê không chú?', dict(o=(.27, .19), n=3)), (1, 'Không, cắn trúng mới đau.', dict(o=(.75, .23), n=3))]),
  dict(boi='mau:#B8646E', phong=1.0, duoi=loi_, nv=[('rang', .2, .28, .98, dict(mat='gian', mieng='noi', nguoc=True)), ('rang', .2, .73, .98, dict(mat='xiet', mieng='meo', tram='cao', them=('mohoi',))), ('rang', .84, .25, .92, dict(mat='nham', mieng='cuoi', nguoc=True)), ('rang', .84, .8, .92, dict(mat='nham', mieng='cuoi'))],
    noi=[(0, 'Sao bữa nay mày cao dữ vậy? Đụng tao hoài!', dict(o=(.52, .23), n=2)), (1, 'Tại hôm qua người ta đội cho em cái mũ.', dict(o=(.52, .78), n=2))], nhan=[('răng 16', .06, .34), ('răng 46', .06, .7), ('miếng trám bị cao', .5, .5, .26, .52)]),
])
C_ = ([(1.0, [1.05, 1], 12), (1.0, [1, 1.15], 12), (1.05, [1])], [
  dict(boi='mau:#F3D6CF', nv=[('lx', .24, .64, .9, dict(mat='xiet', mieng='noi')), ('lx', .52, .7, .9, dict(mat='chong', mieng='meo')), ('lx', .8, .64, .9, dict(mat='lolang', mieng='mim'))], nhan=[('dây chằng nha chu', .5, .94)], noi=[(0, 'Cắn cái nào tụi tui lãnh đủ cái đó!', dict(o=(.42, .19), n=2))]),
  dict(boi='pk3', nv=[('tuy', .27, .7, .8, dict(mat='thuong', mieng='noi', tay='cam', do='giaycan', gang=True)), ('bay', .78, .72, .78, dict(mat='to', mieng='noi'))], noi=[(0, 'Chú cắn nhẹ lên tờ giấy này giùm con.', dict(o=(.29, .19), n=3)), (1, 'Ăn được hông bác sĩ?', dict(o=(.78, .22), n=2))]),
  dict(boi='mau:#E3E9F4', chu='Mặt nhai răng 46', duoi=daugiay, nhan=[('chấm đậm: chỗ chạm trước', .5, .93, .61, .62)]),
  dict(boi='mau:#CFE3E6', nv=[('rang', .4, .66, .95, dict(mat='cuoi', mieng='noi', tram='com'))], tren=tay_, noi=[(0, 'Mài bớt chỗ đó xong, em nhẹ cả đầu!', dict(o=(.38, .16), n=2))]),
  dict(boi='quan', tren=ban8, nv=[('bay', .2, .64, .8, dict(mat='cuoi', mieng='cuoito', tay=BM, do='banhmi')), ('nga', .55, .65, .78, dict(mat='nham', mieng='noi', tay='chixuong', lat=False)), ('men', .84, .64, .8, dict(mat='lolang', mieng='mim', tay='cam2'))],
    noi=[(0, 'Cắn ngon lành, hết đau rồi!', dict(o=(.2, .27), n=2)), (1, 'Cắn mới đau thì coi khớp cắn trước, nghe chưa ông?', dict(o=(.62, .25), n=2))]),
])
