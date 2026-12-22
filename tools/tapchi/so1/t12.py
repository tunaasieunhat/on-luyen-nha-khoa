# 12. Đọc phim
from m import *
SO, NHAN, HOI, PHU, VAT = 12, '12 · Đi lâm sàng', ['Lần đầu', '*đọc phim*'], 'Bóng đen ở cổ răng này là sâu hay không phải?', 'phim'
MAU = dat_(SO); VATS = 1.9; VATY = 44
def rangphim(X, Y, s=1, sau=False, chay=True):
    """răng cối dưới trên phim cánh cắn"""
    r = P('M-150,64 C-100,42 -92,50 -84,70 L-84,190 H-150 Z M150,64 C100,42 92,50 84,70 L84,190 H150 Z', '#8D979F', K0, 0) + P('M-84,-40 C-88,-96 -44,-104 0,-84 C44,-104 88,-96 84,-40 C82,-14 72,6 62,20 C64,60 62,120 52,190 H12 C12,130 8,104 0,100 C-8,104 -12,130 -12,190 H-52 C-62,120 -64,60 -62,20 C-72,6 -82,-14 -84,-40 Z', '#B9C2C8', K0, 0)
    r += P('M-84,-40 C-88,-96 -44,-104 0,-84 C44,-104 88,-96 84,-40 C82,-20 76,-4 68,8 C66,-20 60,-48 30,-58 C10,-62 -10,-62 -30,-58 C-60,-48 -66,-20 -68,8 C-76,-4 -82,-20 -84,-40 Z', '#EEF2F4', K0, 0) + P('M-26,-26 C-10,-36 10,-36 26,-26 C32,10 30,60 34,180 H24 C22,90 14,50 0,46 C-14,50 -22,90 -24,180 H-34 C-30,60 -32,10 -26,-26 Z', '#5E6970', K0, 0)
    if chay: r += P('M-70,16 C-54,24 -50,40 -62,58 Z', '#79858D', K0, 0) + ('' if sau else P('M70,16 C54,24 50,40 62,58 Z', '#79858D', K0, 0))
    if sau: r += P('M74,20 C44,14 30,34 38,56 C46,74 62,72 68,64 Z', '#2E373D', K0, 0)
    return G(f'translate({X},{Y}) scale({s})', r)
def phimlon(o, x=.5, y=.56, s=1):
    X, Y = o.X(x), o.Y(y); return R(X - 235 * s, Y - 150 * s, 470 * s, 300 * s, 14, '#1C2436', INK, 7) + f'<clipPath id="pl{int(X)}"><rect x="{X-228*s:.0f}" y="{Y-143*s:.0f}" width="{456*s:.0f}" height="{286*s:.0f}" rx="10"/></clipPath><g clip-path="url(#pl{int(X)})">' + rangphim(X - 105 * s, Y - 10 * s, 1.02 * s) + rangphim(X + 105 * s, Y - 10 * s, 1.02 * s) + '</g>'
A = ([(1.0, [1]), (1.0, [1.15, 1], 12)], [
  dict(boi='pk3', nv=[('men', .23, .61, .88, dict(mat='gian', mieng='noi', tay='cam', do='phim')), ('nga', .78, .62, .85, dict(mat='liec', mieng='noi', tay='suynghi'))],
    noi=[(0, 'Sâu chà bá luôn nè! Cổ răng đen thui.', dict(o=(.27, .18), n=2)), (1, 'Mà sao răng nào cũng đen y chang chỗ đó vậy?', dict(o=(.75, .18), n=2))]),
  dict(boi='mau:#C3CCD8', duoi=lambda o: phimlon(o, .5, .5, .96), nhan=[('chỗ này?', .5, .9, .5, .56)]),
  dict(boi=HONG, nv=[('rang', .5, .7, 1.0, dict(mat='gian', mieng='noi'))], noi=[(0, 'Tui có sâu đâu! Tui chỉ có eo thôi mà.')]),
])
B = ([(1.0, [1]), (1.0, [1, 1.05], 12), (1.15, [1])], [
  dict(boi='pk3', nv=[('tuy', .24, .67, .84, dict(mat='thuong', mieng='noi', tay='chi')), ('men', .78, .69, .8, dict(mat='lolang', mieng='mim'))],
    noi=[(0, 'Cổ răng không có men che, cũng chưa có xương chồng lên. Tia đi qua nhiều nên nó đen.', dict(o=(.44, .19), n=3))]),
  dict(boi=KEM, nv=[('men', .5, .71, .92, dict(mat='to', mieng='noi', tay='suynghi', lat=False))], noi=[(0, 'Vậy làm sao biết cái nào mới là sâu thiệt hả cô?')]),
  dict(boi=XANHN, nv=[('tuy', .5, .7, .92, dict(mat='cuoi', mieng='noi', tay='cam', do='guong', lat=False))], noi=[(0, 'Phim để nghi thôi. Phải nhìn tận mắt, thăm nhẹ rồi mới chắc.')]),
  dict(boi='mau:#EFE0EC', nv=[('men', .25, .7, .82, dict(mat='cuoi', mieng='noi', tay='nhun')), ('nga', .78, .71, .8, dict(mat='lim', mieng='noi', tay='khoanh'))], noi=[(0, 'May quá, xém chút nữa trám cái eo của người ta!', dict(o=(.3, .19), n=2)), (1, 'Eo mà trám thì mập luôn đó.', dict(o=(.76, .2), n=2))]),
])
def h_ss():
    s = R(-10, -10, 1020, 400, 0, '#1C2436', K0, 0) + rangphim(270, 128, 1.0) + rangphim(730, 128, 1.0, True)
    s += C(332, 164, 34, K0, '#9BE3B4', 6) + C(784, 170, 42, K0, '#FF9A8A', 6)
    return 1000, 372, s + L('Vùng thấu quang cổ răng', 270, 354, 26, 'middle', '#9BE3B4', 800) + L('Sâu chân răng', 730, 354, 26, 'middle', '#FF9A8A', 800)
HINH = dict(ss=h_ss)
GIAI = '''
> Đó thường là **vùng thấu quang cổ răng** (cervical burnout), một ảo giác trên phim chứ không phải lỗ sâu. Cổ răng thắt lại, không có men che và chưa bị xương ổ chồng lên, nên tia X đi qua nhiều hơn.
!hinh ss | Hình 1. Hai bóng đen cùng ở cổ răng. Bên trái bờ mờ, hình tam giác. Bên phải khoét lõm vào ngà, bờ không đều. | 36
|So sánh|Vùng thấu quang cổ răng|Sâu chân răng|
|Hình dạng|Tam giác, mờ dần, đối xứng hai bên|Khoét lõm như cái chén|
|Đổi góc chụp|Nhạt đi hoặc biến mất|Vẫn còn|
|Trong miệng|Bề mặt cứng, nhẵn|Mềm, đổi màu, hay kèm tụt nướu|
**Thêm một ảo giác nữa: dải Mach.** Chỗ sáng nằm sát chỗ tối làm mắt mình **tự vẽ** thêm một viền đen. Che phần men sáng lại mà viền đen mất thì đó là dải Mach. Cả hai hay gặp trên phim cánh cắn, dễ làm chẩn đoán dư[1].
# Đọc phim trong ba bước
1) Đúng tên, đúng ngày, đúng bên? Phim có chồng răng, thiếu chóp không?
2) Đi theo một đường cố định: men, ngà, tủy, dây chằng, xương ổ.
3) **Đối chiếu với miệng** rồi mới kết luận.
!sai Phim không thấy sâu là răng không sâu. => Phải mất khoảng 30–70% khoáng thì phim mới thấy[2].
!nn Cổ răng đen, mờ, đối xứng: nghĩ ảo giác trước. // Che chỗ sáng để thử dải Mach.
'''
