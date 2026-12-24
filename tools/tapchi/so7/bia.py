from mt import *
from khuonmau import chuto, logo
def bia():
    """Men và Ngà ôm sổ, khay chạy tới; dụng cụ tí hon chạy theo; hai bên là nhà đóng cửa có mắt nhìn"""
    s = tia(-14, -14, W + 28, H + 28, '#F0B49E', '#F9DACD', .5, .62, 34)
    s += nhacua(-60, 760, 250, 420, '#F6E6CF', '#B9806F', 0, 1) + nhacua(812, 760, 250, 420, '#DDE8DF', '#8FA9A0', 0, 1)
    s += R(-14, 1150, W + 28, 300, 0, '#E6D6C2', INK, 8) + P('M60,1250 h140 M700,1230 h190 M340,1330 h220 M860,1350 h100 M30,1366 h90', K0, '#C9B59B', 9)
    s += nguoi('men', 318, 830, 1.12, 'soc', 'cuoito', 'gio', do='socc', lat=False)[0] + nguoi('nga', 670, 838, 1.1, 'cuoi', 'cuoito', 'gio', do='khaydc', lat=False)[0]
    s += R(-14, 1096, W + 28, 0, 0, K0, K0, 0)
    for k, x, y, z, a, b, t, q in (('lichc', 96, 1152, 1.06, 'lolang', 'noi', None, -8), ('gk', 262, 1150, 1.0, 'cuoi', 'cuoito', 'len', 10), ('rang', 430, 1156, 1.12, 'soc', 'noi', 'dang', -7), ('sct', 604, 1152, 1.12, 'gian', 'noi', 'chong', 6), ('dh', 766, 1158, 1.08, 'gian', 'noi', 'len', -8), ('mk', 908, 1176, 1.1, 'nham', 'cuoi', None, 14)): s += E(x, y + 96 * z, 62 * z, 15, '#00000026', K0, 0) + li(k, x, y, z, a, b, t, ngh=q, chan=k in ('rang', 'sct', 'lichc'))[0]
    s += R(-14, -14, W + 28, 406, 0, '#2F6F6B', K0, 0) + loang(0, 0, W, 392, '#6FB0A8', 6, .3, 4) + P('M-10,392 C300,386 700,398 1010,391', K0, INK, 9)
    s += '<g transform="translate(500,290) rotate(-1.6)">' + ''.join(f'<text class="to" font-size="190" text-anchor="middle" x="{a}" y="{b}" fill="{f}" stroke="{k}" stroke-width="{q}" stroke-linejoin="round" textLength="880" lengthAdjust="spacingAndGlyphs">VÌ RĂNG?</text>' for a, b, f, k, q in ((7, 9, INK, INK, 24), (0, 0, INK, INK, 24), (0, 0, '#FFF3CF', 'none', 0))) + '</g>'
    s += logo(50, 24, 76, 5) + '<text class="tua" x="142" y="76" font-size="42" fill="#fff">Ôn Luyện Nha Khoa</text>' + T('Số 7', 950, 76, 40, '#fff', neo='end') + T('Tạp chí truyện tranh Răng - Hàm - Mặt', 500, 366, 42, '#fff')
    s += chuto(['Mùa chỉ tiêu,', '*chuẩn bị gì*?'], 500, 498, 102, neo='middle')
    return s + G('translate(500,1366)', R(-262, -34, 524, 66, 12, '#fff', INK, 6) + T('Tài liệu mang tính tham khảo', 0, 12, 38))
