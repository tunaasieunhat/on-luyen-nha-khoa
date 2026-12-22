# 6. Cầm tay khoan
from m import *
SO, NHAN, HOI, PHU, VAT = 6, '6 · Ở trường', ['Lần đầu', '*cầm tay khoan*'], 'Sao phải có điểm tựa, sao mới chút xíu đã sâu quá?', 'tk'
MAU = dat_(SO); VATY = 34
def tua_(o, x=.5, y=.62, s=1):
    X, Y = o.X(x), o.Y(y); r = ''
    for i, (a, m) in enumerate(((-250, '#fff'), (-90, '#fff'), (70, '#fff'), (230, '#fff'))): r += G(f'translate({a},70) scale(.86)', P(RANG, m, INK, 7))
    r += P('M-360,96 Q0,64 360,96 V190 H-360 Z', '#F2A3AC', INK, 6)
    # tay khoan + bàn tay
    r += P('M-86,-14 V-52', K0, INK, 9) + P('M-112,-52 L-60,-60 L-52,-92 L-106,-86 Z', '#F4F7FA', INK, 6) + P('M-60,-78 C40,-104 150,-150 260,-214 L280,-178 C180,-112 60,-64 -52,-52 Z', '#DDE5EC', INK, 6)
    r += P('M88,-150 C60,-150 28,-128 14,-104 C6,-88 26,-76 42,-86 C60,-98 80,-104 98,-104 M108,-92 C84,-72 56,-60 38,-44 C26,-30 42,-14 60,-24 C84,-38 112,-48 132,-66 M140,-60 C146,-34 124,-16 100,-4 C82,6 66,8 66,-8', '#E6B48A', INK, 6) + P('M88,-152 C130,-176 210,-190 262,-150 C286,-108 246,-52 190,-34 C160,-24 130,-34 118,-56 C96,-84 80,-116 88,-152 Z', '#E6B48A', INK, 6) + P('M126,-52 C122,-30 108,-10 92,2 C80,12 58,14 58,-4 C58,-14 70,-22 80,-34 Z', '#E6B48A', INK, 6)
    return G(f'translate({X:.0f},{Y:.0f}) scale({s})', r) 
A = ([(1.0, [1]), (1.0, [1.05, 1], 12)], [
  dict(boi='lab', tren=lambda o: banlab(o, .88, (('rang', .52),)), nv=[('men', .23, .6, .88, dict(mat='cuoi', mieng='cuoito', tay=((-104, 246), (130, 110)), do='tk', gang=True)), ('nga', .78, .61, .85, dict(mat='lolang', mieng='noi', tay='xuoi'))],
    noi=[(0, 'Cầm viết sao thì cầm tay khoan vậy thôi.', dict(o=(.28, .18), n=2)), (1, 'Ủa, ông kê ngón tay vô đâu đó chưa?', dict(o=(.76, .18), n=2))]),
  dict(boi=TIA, nv=[('men', .4, .67, 1.0, dict(mat='soc', mieng='nghien', tay=((-104, 246), (140, 90)), do='tk', gang=True, lat=False))], sfx=[('Rèèè!', .28, .14, 62, D0, -6)], noi=[(0, 'Ui, nó chạy đi đâu vậy?')]),
  dict(boi=KEM, nv=[('rang', .5, .7, 1.0, dict(mat='xiet', mieng='hela', tram='nut'))], noi=[(0, 'Kêu mài có 2 mm mà ông khoan tui lủng luôn!')]),
])
B = ([(1.0, [1]), (1.2, [1]), (1.05, [1, 1.1], 12)], [
  dict(boi='lab', tren=lambda o: banlab(o, .9), nv=[('tuy', .23, .62, .84, dict(mat='thuong', mieng='noi', tay='chingang')), ('men', .77, .63, .82, dict(mat='chong', mieng='mim', tay='cam', do='tk', gang=True))],
    noi=[(0, 'Tay em lơ lửng giữa trời. Trượt một cái là đi thẳng vô tủy.', dict(o=(.29, .18), n=2)), (1, 'Vậy em phải kê ở đâu hả cô?', dict(o=(.76, .19), n=2))]),
  dict(boi='mau:#F6E1DE', duoi=lambda o: tua_(o, .5, .64, .98), nhan=[('ngón áp út tựa lên răng bên cạnh', .3, .16, .585, .66)], chu='Phải có điểm tựa', vtchu='tr'),
  dict(boi=XANHN, nv=[('nga', .5, .71, .9, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Có chỗ tựa thì người ta nhúc nhích, tay mình đi theo luôn.')]),
  dict(boi='quan', chu='Giờ ăn trưa', tren=lambda o: ban8(o), nv=[('nga', .25, .74, .68, dict(mat='liec', mieng='noi', tay='xuoi')), ('men', .77, .74, .7, dict(mat='nham', mieng='cuoi', tay='cam', do='che'))], noi=[(0, 'Ăn chè mà ông cũng kê ngón áp út hả?', dict(o=(.31, .32), n=3)), (1, 'Quen tay rồi.', dict(o=(.78, .3), n=2))]),
])
def h_sau():
    s = R(0, 0, 1000, 300, 0, '#fff', K0, 0)
    for i, (t, d, m) in enumerate((('Đủ sâu: vừa qua ranh giới men – ngà', 74, '#2F7D5C'), ('Quá sâu: sát sừng tủy', 128, '#C8402F'))):
        x = 60 + i * 480; s += R(x, 20, 400, 220, 14, '#F4C95D', INK, 5) + P(f'M{x},60 V34 Q{x},20 {x+14},20 H{x+386} Q{x+400},20 {x+400},34 V60 Q{x+200},84 {x},60 Z', '#fff', INK, 4) + P(f'M{x+70},240 C{x+76},186 {x+104},160 {x+132},176 C{x+160},196 {x+240},196 {x+268},176 C{x+296},160 {x+324},186 {x+330},240 Z', '#FF9FAA', INK, 5)
        s += P(f'M{x+124},17 V{20+d} Q{x+124},{26+d} {x+132},{26+d} H{x+188} Q{x+196},{26+d} {x+196},{20+d} V17 Z', '#EAF6FF', INK, 5) + P(f'M{x+216},26 V{24+d} M{x+208},26 h16 M{x+208},{24+d} h16', K0, m, 5) + L(t, x + 200, 278, 25, 'middle', m, 800)
        s += R(x + 148, 20 + d - 50, 24, 44, 8, '#C8D3E0', INK, 4) + P(f'M{x+160},{20+d-50} V-10', K0, INK, 7)
    return 1000, 292, s
HINH = dict(sau=h_sau)
GIAI = '''
> Tay khoan tốc độ cao quay mấy trăm nghìn vòng mỗi phút. Tay không có điểm tựa thì chỉ cần trượt nhẹ là mất cả milimet mô răng. Có điểm tựa, bàn tay và hàm bệnh nhân di chuyển cùng nhau.
# Điểm tựa tốt là như thế nào?
- Dùng **ngón áp út**, đặt lên **răng cứng, khô, cùng hàm**, gần răng đang làm.
- Đừng tựa lên môi, má, răng lung lay hay hàm đối diện: những chỗ đó tự di chuyển.
# Vì sao mới chút xíu đã quá sâu?
|Lý do|Cách sửa|
|Không biết mũi khoan dài bao nhiêu|Đo **phần cắt** của mũi trước, rồi dùng nó làm thước|
|Nhấn mạnh cho nhanh|Chạm nhẹ như quét cọ, để mũi khoan tự cắt|
|Khoan một mạch|Khoan vài giây, nhấc ra, thổi khô, đo lại|
|Nước phun che mất tầm nhìn|Đổi góc gương, nhờ người phụ hút nước|
!hinh sau | Hình 1. Cùng một răng. Xoang càng sâu thì càng gần sừng tủy, chỗ tủy nhô lên dưới đỉnh múi. | 37
!noi tuy:gian:noi | Đừng tắt nước cho dễ nhìn. Mài khô vài giây là đủ làm nóng tủy đó.
!nn Chưa có điểm tựa thì chưa đạp khoan. // Mũi khoan là cây thước của bạn. // Khoan nhẹ, ngắt quãng, luôn có nước.
'''
