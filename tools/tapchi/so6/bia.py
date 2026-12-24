from ts import *
from khuonmau import chuto, logo
def bia():
    """Ngà cười lộ mắc cài, phía trước là hàng răng tí hon bị một sợi dây kéo vô hàng"""
    s = tia(-14, -14, W + 28, H + 28, '#D5B6DF', '#EBD9F1', .5, .62, 34)
    s += nguoi('nga', 500, 846, 1.42, 'cuoi', 'nieng', 'gio2', lat=False, ngh=2)[0]
    X = [92, 262, 440, 620, 790, 940]; M = [('cuoi', 'cuoito', 3, 0, 1.34), ('xiet', 'noi', -11, 10, 1.3), ('gian', 'noi', 7, -44, 1.46), ('to', 'o', -5, 6, 1.32), ('nham', 'cuoi', 8, 2, 1.32), ('cuoi', 'cuoito', -4, 0, 1.3)]
    for i, (a, b, q, dy, z) in enumerate(M): s += li('cua', X[i], 1098 + dy, z, a, b, None, ngh=q, mau='#FFF1C9' if i == 2 else None)[0]
    d = 'M-20,1124 L' + ' L'.join(f'{X[i]+(6 if i==1 else -4 if i==2 else 0)},{1124+M[i][3]*.9:.0f}' for i in range(6)) + ' L1020,1124'; s += P(d, K0, INK, 24) + P(d, K0, '#C6D0DB', 14) + ''.join(mcv(X[i] + (6 if i == 1 else -4 if i == 2 else 0), 1124 + M[i][3] * .9, 2.1, M[i][2]) for i in range(6))
    g = 'M-20,1192 ' + ' '.join(f'Q{x:.0f},{1236} {x+86:.0f},1186' for x in X) + ' V1440 H-20 Z'
    s += P(g, '#EE9BA6', INK, 9) + P('M-20,1300 C200,1284 400,1312 600,1296 C760,1286 900,1306 1020,1292 V1440 H-20 Z', '#F1DFB2', '#B8955A', 8)
    r = random.Random(4); s += ''.join(E(20 + 960 * r.random(), 1330 + 70 * r.random(), 13, 8, '#DDC48A', K0, 0) for _ in range(16))
    s += R(-14, -14, W + 28, 406, 0, '#4A4E9A', K0, 0) + loang(0, 0, W, 392, '#7F83C8', 6, .3, 4) + P('M-10,392 C300,386 700,398 1010,391', K0, INK, 9)
    s += '<g transform="translate(500,290) rotate(-1.6)">' + ''.join(f'<text class="to" font-size="190" text-anchor="middle" x="{a}" y="{b}" fill="{f}" stroke="{k}" stroke-width="{q}" stroke-linejoin="round" textLength="880" lengthAdjust="spacingAndGlyphs">VÌ RĂNG?</text>' for a, b, f, k, q in ((7, 9, INK, INK, 24), (0, 0, INK, INK, 24), (0, 0, '#FFF3CF', 'none', 0))) + '</g>'
    s += logo(50, 24, 76, 5) + '<text class="tua" x="142" y="76" font-size="42" fill="#fff">Ôn Luyện Nha Khoa</text>' + T('Số 6', 950, 76, 40, '#fff', neo='end') + T('Tạp chí truyện tranh Răng - Hàm - Mặt', 500, 366, 42, '#fff')
    s += chuto(['Niềng răng', 'có *yếu răng* không?'], 500, 494, 84, neo='middle')
    return s + G('translate(500,1366)', R(-262, -34, 524, 66, 12, '#fff', INK, 6) + T('Tài liệu mang tính tham khảo', 0, 12, 38))
