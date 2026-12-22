# 3. Gọt răng sáp
from m import *
SO, NHAN, HOI, PHU, VAT = 3, '3 · Ở trường', ['Lần đầu', '*gọt răng sáp*'], 'Sao gọt hoài không ra cái múi?', 'sap'
MAU = dat_(SO); VATY = 44
SAPM = '#DB8089'
def bonbuoc(X, Y, s=1):
    """bốn bước gọt: khối, viền ngoài, múi, rãnh"""
    r = ''
    v = 'M-60,56 C-72,10 -66,-44 -40,-56 C-20,-62 20,-62 40,-56 C66,-44 72,10 60,56 Z'
    r += G(f'translate({X},{Y}) scale({s})', R(-66, -62, 132, 122, 4, SAPM, INK, 6) + P('M-66,-62 l18,-16 h132 l-18,16 M66,60 l18,-16 v-122', '#E9A3AA', INK, 5))
    r += G(f'translate({X+225*s},{Y}) scale({s})', R(-66, -62, 132, 122, 4, 'none', '#8296A6', 4, 'stroke-dasharray="10 9"') + P(v, SAPM, INK, 6))
    m = 'M-60,56 C-72,10 -68,-26 -56,-44 C-46,-62 -26,-62 -14,-40 C-6,-30 6,-30 14,-40 C26,-62 46,-62 56,-44 C68,-26 72,10 60,56 Z'
    r += G(f'translate({X+450*s},{Y}) scale({s})', P(m, SAPM, INK, 6))
    r += G(f'translate({X+675*s},{Y}) scale({s})', P(m, SAPM, INK, 6) + P('M0,-32 C-2,-12 2,0 0,14 M-36,-46 C-30,-28 -14,-20 0,-16 M36,-46 C30,-28 14,-20 0,-16 M0,2 C-12,8 -22,18 -26,28 M0,2 C12,8 22,18 26,28', K0, '#8F3A47', 5))
    return r
A = ([(1.0, [1]), (1.0, [1, 1.1], 12)], [
  dict(boi='lab', chu='Bài tập: gọt răng 16 bằng sáp', tren=lambda o: banlab(o, .88, (('rang', .52),)), nv=[('men', .23, .6, .88, dict(mat='cuoi', mieng='cuoito', tay='cam', do='sap')), ('nga', .78, .61, .85, dict(mat='liec', mieng='noi', tay='chong'))],
    noi=[(0, 'Dễ ợt, một tiếng là xong chớ gì!', dict(o=(.27, .24), n=2)), (1, 'Răng này bốn múi đó nha ông, không phải củ khoai đâu.', dict(o=(.74, .18), n=2))]),
  dict(boi=HONG, nv=[('men', .5, .67, 1.0, dict(mat='soc', mieng='o', tay='cam', do='dao', lat=False))], sfx=[('Rụp!', .3, .13, 64, D0, -7)], noi=[(0, 'Ủa, cái múi của tui đâu rồi?')]),
  dict(boi=KEM, nv=[('rang', .5, .7, 1.0, dict(mat='gian', mieng='noi', mau=SAPM))], noi=[(0, 'Ông gọt tui thành củ khoai thiệt rồi!')]),
])
B = ([(1.0, [1]), (1.12, [1]), (1.05, [1, 1.1], 12)], [
  dict(boi='lab', tren=lambda o: banlab(o, .9), nv=[('men', .23, .64, .82, dict(mat='lolang', mieng='noi', tay='cam', do='dao')), ('tuy', .77, .62, .84, dict(mat='thuong', mieng='noi', tay='chong'))],
    noi=[(0, 'Gọt tới đâu là mất tới đó, sao kỳ vậy cô?', dict(o=(.26, .18), n=2)), (1, 'Tại em lo cái múi trước. Sáp cắt đi rồi thì đâu có mọc lại.', dict(o=(.73, .18), n=2))]),
  dict(boi='mau:#E3E9F4', chu='Đi từ lớn tới nhỏ', duoi=lambda o: bonbuoc(o.X(.16), o.Y(.52), .94), nhan=[('1. khối hộp', .16, .85), ('2. viền ngoài', .387, .85), ('3. múi', .615, .85), ('4. rãnh', .843, .85)]),
  dict(boi=XANHN, chu='Ba tiếng sau', nv=[('men', .5, .7, .9, dict(mat='cuoi', mieng='cuoito', tay='cam', do='rangnho', lat=False))], noi=[(0, 'Xong! Nhìn y như răng thật luôn nè.')]),
  dict(boi=TIMN, nv=[('nga', .27, .72, .78, dict(mat='nham', mieng='noi', tay='chi')), ('men', .77, .72, .78, dict(mat='chong', mieng='meo', tay='omdau'))], noi=[(0, 'Đẹp thiệt. Mà nó là răng 26, đâu phải 16.', dict(o=(.32, .2), n=3)), (1, '…', dict(co=44, o=(.8, .3)))]),
])
def h_mat():
    s = R(0, 0, 1000, 330, 0, '#fff', K0, 0)
    for X, d, ten, m in ((270, 1, 'Răng 16 (bên phải)', '#B4561B'), (730, -1, 'Răng 26 (bên trái)', '#1F4FA8')):
        f = lambda x: X + d * x
        s += P(f'M{f(-128)},150 C{f(-140)},70 {f(-80)},38 {f(-10)},50 C{f(60)},36 {f(132)},60 {f(126)},130 C{f(130)},210 {f(80)},262 {f(6)},250 C{f(-70)},268 {f(-126)},230 {f(-128)},150 Z', '#FFF6E0', INK, 6)
        # đường giữa nằm bên phải hình (răng 16) => phía gần ở bên phải
        s += P(f'M{f(16)},56 C{f(4)},100 {f(22)},120 {f(6)},150 M{f(6)},150 C{f(-30)},130 {f(-80)},120 {f(-122)},118 M{f(-30)},248 C{f(-40)},214 {f(-64)},196 {f(-112)},192', K0, '#B9803A', 6)
        s += P(f'M{f(-60)},112 L{f(56)},206', K0, '#E5853F', 9, 'stroke-dasharray="14 10"')
        s += C(f(66), 200, 34, '#F2C9A8', INK, 4) + C(f(66), 100, 26, '#F9E6CE', INK, 4) + C(f(-62), 92, 24, '#F9E6CE', INK, 4) + C(f(-82), 218, 15, '#F9E6CE', INK, 4) + C(f(112), 226, 11, '#D9574E', INK, 4)
        s += L(ten, X, 306, 27, 'middle', m, 800)
    s += L('ngoài', 500, 72, 23, 'middle') + L('gần', 500, 156, 23, 'middle', '#B4561B', 800) + L('trong', 500, 246, 23, 'middle') + P('M456,150 H424 M544,150 H576', K0, INK, 3)
    return 1000, 318, s
HINH = dict(mat=h_mat)
GIAI = '''
> Gọt sáp là lấy bớt đi. Người mới hay gọt múi và rãnh trước, trong khi khối và viền ngoài còn sai. Tới lúc sửa viền thì múi mất theo.
# Gọt theo thứ tự lớn trước, nhỏ sau
1) **Khối hộp**: đo và vạch kích thước thân răng, chừa dư khoảng 0,5 mm mỗi phía.
2) **Viền ngoài**: nhìn từ mặt ngoài, rồi mặt bên, rồi mặt nhai.
3) **Múi và gờ**: đánh dấu đỉnh múi trước rồi mới gọt.
4) **Rãnh và hố**: gọt sau cùng, từ giữa ra.
# Răng 16 hay răng 26?
!hinh mat | Hình 1. Mặt nhai răng cối lớn thứ nhất hàm trên. Vòng đậm: múi gần trong, lớn nhất. Chấm đỏ: núm Carabelli. Nét đứt: gờ chéo. | 38
- **Múi gần trong** lớn nhất, có thể kèm **núm Carabelli** ở phía trong của nó.
- **Gờ chéo** nối múi gần trong với múi xa ngoài. **Múi xa trong** nhỏ nhất.
!noi tuy:cuoi:cuoi | Gọt cho tay thuộc hình cái răng. Mai mốt trám composite, em phải đắp lại đúng những múi đó.
!sai Sáp cứng thì ấn mạnh cho nhanh. => Sáp lạnh giòn, ấn mạnh là mẻ. Dao phải bén, gọt từng lát mỏng.
!nn Khối, viền, múi, rãnh. // Chừa dư rồi gọt dần. // Múi gần trong và núm Carabelli giúp phân biệt trái, phải.
'''
