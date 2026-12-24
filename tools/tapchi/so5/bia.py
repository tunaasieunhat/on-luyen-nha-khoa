from ic import *
from khuonmau import chuto, logo
def bia():
    """chú Bảy cầm cây mía, phía trước là hàm răng có chỗ trống, con ốc implant nhảy vô xin việc"""
    s = tia(-14, -14, W + 28, H + 28, '#8FBFD8', '#C3DDE9', .5, .62, 34)
    s += nguoi('bay', 768, 866, 1.36, 'cuoi', 'hela', 'gio', do='mia', lat=False, ngh=-2)[0]
    s += li('rang', 66, 1040, 1.36, 'liec', 'o', None, ngh=-3)[0] + li('rang', 520, 1044, 1.36, 'to', 'noi', None, ngh=3)[0]
    s += li('imp', 296, 906, 1.5, 'cuoi', 'cuoito', 'len', ngh=-6)[0] + li('mao', 288, 734, .8, 'to', 'o', None, ngh=8)[0]
    s += ''.join(P(d, K0, INK, 7) for d in ('M206,700 l-34,-20', 'M198,744 l-38,2', 'M382,692 l30,-22', 'M226,1056 q-8,16 -4,34', 'M366,1052 q10,16 8,34'))
    g = 'M-20,1112 C40,1096 120,1092 186,1112 C214,1124 226,1170 308,1172 C390,1170 402,1124 434,1112 C500,1092 600,1096 670,1110 C740,1122 780,1100 850,1102 C920,1104 960,1112 1020,1106 V1440 H-20 Z'
    s += P(g, '#EE9BA6', INK, 9) + P('M-20,1190 C60,1174 130,1172 190,1190 C222,1202 240,1238 308,1240 C378,1238 396,1202 430,1190 C520,1172 640,1186 700,1190 C800,1196 900,1178 1020,1186 V1440 H-20 Z', '#F1DFB2', '#B8955A', 8) + P('M40,1132 C80,1122 110,1122 150,1130 M470,1128 C520,1118 570,1118 620,1126', K0, '#F9CDD2', 9)
    r = random.Random(4); s += ''.join(E(20 + 960 * r.random(), 1260 + 130 * r.random(), 13, 8, '#DDC48A', K0, 0) for _ in range(26))
    s += T('chỗ trống', 308, 1284, 40, INK)
    s += R(-14, -14, W + 28, 406, 0, '#A8483A', K0, 0) + loang(0, 0, W, 392, '#D98A72', 6, .3, 4) + P('M-10,392 C300,386 700,398 1010,391', K0, INK, 9)
    s += '<g transform="translate(500,290) rotate(-1.6)">' + ''.join(f'<text class="to" font-size="190" text-anchor="middle" x="{a}" y="{b}" fill="{f}" stroke="{k}" stroke-width="{q}" stroke-linejoin="round" textLength="880" lengthAdjust="spacingAndGlyphs">VÌ RĂNG?</text>' for a, b, f, k, q in ((7, 9, INK, INK, 24), (0, 0, INK, INK, 24), (0, 0, '#FFF3CF', 'none', 0))) + '</g>'
    s += logo(50, 24, 76, 5) + '<text class="tua" x="142" y="76" font-size="42" fill="#fff">Ôn Luyện Nha Khoa</text>' + T('Số 5', 950, 76, 40, '#fff', neo='end') + T('Tạp chí truyện tranh Răng - Hàm - Mặt', 500, 366, 42, '#fff')
    s += chuto(['Mất răng rồi,', '*trồng* cách nào?'], 500, 500, 104, neo='middle')
    return s + G('translate(500,1366)', R(-262, -34, 524, 66, 12, '#fff', INK, 6) + T('Tài liệu mang tính tham khảo', 0, 12, 38))
