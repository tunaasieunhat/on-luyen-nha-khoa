# 1. Học số răng
from m import *
SO, NHAN, HOI, PHU, VAT = 1, '1 · Ở trường', ['Lần đầu', '*học số răng*'], 'Sao đọc “ba sáu” mà không phải “ba mươi sáu”?', 'so'
MAU = dat_(SO)
def bang4(o, x=.66, y=.3, s=1):
    X, Y = o.X(x), o.Y(y); r = P(f'M{X-190*s},{Y} H{X+190*s} M{X},{Y-88*s} V{Y+88*s}', K0, '#fff', 7)
    for a, b, t in ((-95, -30, '1'), (95, -30, '2'), (95, 62, '3'), (-95, 62, '4')): r += T(t, X + a * s, Y + b * s, 66 * s, '#FFE9A8', 'tua')
    return r + T('phải của bệnh nhân', X - 98 * s, Y + 108 * s, 23 * s, '#fff') + T('trái của bệnh nhân', X + 98 * s, Y + 108 * s, 23 * s, '#fff')
A = ([(1.0, [1]), (1.0, [1, 1.05], 12)], [
  dict(boi='lab', chu='Ngày đầu tiên vô phòng thực tập', tren=lambda o: banlab(o, .88, (('rang', .5), ('khay', .4))), nv=[('nga', .24, .6, .86, dict(mat='cuoi', mieng='cuoito', tay='gio')), ('men', .77, .6, .88, dict(mat='thuong', mieng='noi', tay='xuoi'))],
    noi=[(0, 'Chào ông, tui tên Ngà!', dict(o=(.3, .24), n=1)), (1, 'Còn tui là Men. Nghe tên là biết hai đứa dính nhau dài dài rồi.', dict(o=(.72, .19), n=2))]),
  dict(boi=HONG, nv=[('tuy', .5, .66, 1.0, dict(mat='thuong', mieng='noi', tay='chi', lat=False))], noi=[(0, 'Men, lấy giùm cô răng ba sáu.')]),
  dict(boi=KEM, nv=[('men', .5, .67, 1.0, dict(mat='soc', mieng='o', tay='omdau', lat=False))], noi=[(0, 'Miệng người ta có tới ba mươi sáu cái răng lận hả cô?')]),
])
B = ([(1.15, [1]), (1.0, [1, 1.1], 12), (1.05, [1])], [
  dict(boi='lop', duoi=lambda o: bang4(o, .66, .27, .92), nv=[('tuy', .2, .7, .84, dict(mat='cuoi', mieng='noi', tay='chingang'))], noi=[(0, 'Không phải ba mươi sáu. Đó là số ba với số sáu.', dict(o=(.64, .8), n=2))]),
  dict(boi=XANHN, nv=[('nga', .5, .7, .9, dict(mat='thuong', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Ba là hàm dưới bên trái. Sáu là cái thứ sáu, đếm từ giữa ra.')]),
  dict(boi=KEM, nv=[('men', .5, .7, .9, dict(mat='cuoi', mieng='cuoito', tay='chi', lat=False))], noi=[(0, 'Vậy răng cửa giữa hàm trên bên phải là một một!')]),
  dict(boi='lab', tren=lambda o: banlab(o, .9), nv=[('men', .17, .62, .82, dict(mat='cuoi', mieng='noi', tay='cam', do='rangnho')), ('tuy', .5, .63, .82, dict(mat='lim', mieng='noi', tay='chong', lat=True)), ('nga', .83, .64, .8, dict(mat='cuoi', mieng='cuoito', tay='xuoi'))],
    noi=[(0, 'Dạ đây, ba sáu của cô nè!', dict(o=(.16, .18), n=2)), (1, 'Em lấy theo bên trái của em rồi. Phải tính bên trái của bệnh nhân.', dict(o=(.5, .17), n=3)), (2, 'Mới ngày đầu mà nhầm răng rồi nha ông.', dict(o=(.84, .18), n=3))]),
])
def h_so():
    s = R(0, 0, 1000, 330, 0, '#fff', K0, 0) + P('M30,165 H970 M500,16 V314', K0, INK, 4)
    q = {1: (-1, 0, '#F7D9C4'), 2: (1, 0, '#D3EADF'), 3: (1, 1, '#D6E4F5'), 4: (-1, 1, '#F6E6B4')}
    for k, (d, h, c) in q.items():
        for i in range(1, 9):
            x = 500 + d * (i * 53 - 22); y = 122 if h == 0 else 208; m = '#E5853F' if (k, i) == (3, 6) else c
            s += R(x - 23, y - 26, 46, 52, 13, m, INK, 4) + T(f'{k}{i}', x, y + 10, 30, INK)
    s += L('hàm trên', 500, 62, 0) + L('Phải của bệnh nhân', 262, 60, 25, 'middle', dam=800) + L('Trái của bệnh nhân', 740, 60, 25, 'middle', dam=800) + L('36: phần tư 3, răng số 6', 796, 282, 24, 'middle', '#B4561B', 800) + P('M796,256 V240', K0, INK, 3)
    return 1000, 318, s
HINH = dict(so=h_so)
GIAI = '''
> Hai chữ số này không ghép thành một con số. Chữ số đầu là phần tư hàm, chữ số sau là thứ tự răng đếm từ đường giữa ra sau. Vì vậy 36 đọc là “ba sáu”.
!hinh so | Hình 1. Sơ đồ răng vĩnh viễn theo hệ FDI (ISO 3950). Nhìn như đang ngồi đối diện bệnh nhân. | 34
|Phần tư hàm|Trên phải|Trên trái|Dưới trái|Dưới phải|
|**Răng vĩnh viễn**, răng số 1–8|1|2|3|4|
|**Răng sữa**, răng số 1–5|5|6|7|8|
# Vì sao hay lộn trái, phải?
Bạn ngồi đối diện bệnh nhân nên **bên trái của họ nằm bên tay phải của bạn**. Lộn ở phòng thực tập thì cười, lộn ở phòng nhổ răng là sự cố y khoa.
# Kiểm tra ba lần trước khi đụng vô răng
1) Đọc số răng thành tiếng cho người phụ nghe.
2) Đối chiếu hồ sơ, phim và miệng bệnh nhân.
3) Nhờ bệnh nhân chỉ đúng răng.
!sai Nước nào cũng ghi răng giống nhau. => Mỹ hay dùng hệ Universal, từ 1 tới 32. Răng 36 của mình là số 19 của họ.
!nn Số đầu: phần tư hàm. Số sau: đếm từ giữa ra. // Trái, phải luôn là của bệnh nhân. // Răng sữa bắt đầu từ phần tư 5.
'''
