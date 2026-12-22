from chung import *
from khuonmau import chuto, logo
def bia():
    """nhìn từ trong miệng ra: ai cũng đang run"""
    s = R(-14, -14, W + 28, H + 28, 0, '#E3F1EE', K0, 0) + loang(0, 600, W, 700, '#A9D6CC', 6, .3, 7)
    s += G('translate(860,640)', P('M0,-60 V30 L-60,70', K0, '#B9B2B6', 14) + P('M-30,40 L-120,84 L-104,130 L-6,92 Z', '#FFFEFA', '#B9B2B6', 5) + P('M-116,92 L-100,130 L-8,96 L-20,70 Z', '#FFF3A6', K0, 0))
    s += nguoi('tuy', 505, 860, .92, 'cuoi', 'cuoi', 'xuoi', lat=False, ngh=-2)[0]
    s += nguoi('men', 292, 940, 1.22, 'soc', 'nghien', ((-104, 246), (128, 170)), do='tk', gang=True, them=('mohoi',), lat=False, ngh=4)[0]
    s += nguoi('nga', 722, 950, 1.16, 'to', 'o', ((-104, 246), (124, 178)), do='guong', gang=True, lat=True, ngh=4)[0]
    # vách miệng
    lo = 'M500,652 C700,640 890,700 918,880 C940,1060 880,1230 720,1268 C590,1290 410,1290 280,1268 C120,1230 60,1060 82,880 C110,700 300,640 500,652 Z'
    s += f'<path d="M-20,380 H1020 V1440 H-20 Z {net.giua(lo, 1.4)}" fill="{diu("#8E4048")}" fill-rule="evenodd"/>'
    s += P(lo, K0, INK, 9)
    s += P('M60,560 C20,760 -10,980 60,1240 M944,560 C986,760 1010,980 940,1240 M130,520 C80,600 50,700 40,800', K0, '#6E2E37', 9, 'opacity=".55"')
    # răng trên (mặt trong), răng dưới
    for i in range(7):
        t = (i - 3) / 3; x = 500 + t * 318; y = 676 + 62 * t * t; w = 92 - 12 * abs(t)
        s += G(f'translate({x:.0f},{y:.0f}) rotate({t*20:.0f})', P(f'M{-w/2:.0f},-46 C{-w/2-6:.0f},20 {-w/2+6:.0f},64 {-w/4:.0f},74 C{-w/8:.0f},82 {w/8:.0f},82 {w/4:.0f},74 C{w/2-6:.0f},64 {w/2+6:.0f},20 {w/2:.0f},-46 Z', '#FFFDF6', INK, 6.5) + P(f'M{-w*.22:.0f},6 C{-w*.1:.0f},34 {w*.1:.0f},34 {w*.22:.0f},6', K0, '#D9CDB4', 5))
    s += P('M120,640 C260,560 740,560 880,640 C860,690 820,716 790,722 C700,664 300,664 210,722 C180,716 140,690 120,640 Z', '#E7949C', INK, 7)
    for i in range(7):
        t = (i - 3) / 3; x = 500 + t * 330; y = 1262 - 74 * t * t; w = 88 - 6 * abs(t)
        s += G(f'translate({x:.0f},{y:.0f}) rotate({-t*20:.0f})', P(f'M{-w/2:.0f},56 C{-w/2-4:.0f},0 {-w/2+4:.0f},-44 {-w/4:.0f},-52 C{-w/8:.0f},-58 {w/8:.0f},-58 {w/4:.0f},-52 C{w/2-4:.0f},-44 {w/2+4:.0f},0 {w/2:.0f},56 Z', '#FFFDF6', INK, 6.5))
    s += P('M60,1440 C70,1300 160,1230 210,1226 C300,1290 700,1290 790,1226 C850,1230 930,1300 940,1440 Z', '#E7949C', INK, 7) + P('M250,1440 C260,1330 380,1296 500,1322 C620,1296 740,1330 750,1440 Z', '#E27F8A', INK, 7)
    v = li('vk', 836, 1130, .92, 'cuoi', 'cuoito', 'chao', ngh=6); s += v[0] + bongbong((772, 1006, 980, 1058), [([('Vô đi, sợ gì!', False)], 170)], (836, 1100), dict(co=32))
    # tên tạp chí
    s += R(-14, -14, W + 28, 406, 0, '#5E9E8B', K0, 0) + loang(0, 0, W, 392, '#9CD0BF', 6, .3, 4) + P('M-10,392 C300,386 700,398 1010,391', K0, INK, 9)
    s += f'<g transform="translate(500,290) rotate(-1.6)">' + ''.join(f'<text class="to" font-size="190" text-anchor="middle" x="{a}" y="{b}" fill="{f}" stroke="{k}" stroke-width="{q}" stroke-linejoin="round" textLength="880" lengthAdjust="spacingAndGlyphs">VÌ RĂNG?</text>' for a, b, f, k, q in ((7, 9, INK, INK, 24), (0, 0, INK, INK, 24), (0, 0, '#FFF3CF', 'none', 0))) + '</g>'
    s += logo(50, 24, 76, 5) + f'<text class="tua" x="142" y="76" font-size="42" fill="#fff">Ôn Luyện Nha Khoa</text>' + T('Số 1', 950, 76, 40, '#fff', neo='end') + T('Tạp chí truyện tranh Răng - Hàm - Mặt', 500, 366, 42, '#fff')
    s += chuto(['*Lần đầu*'], 50, 516, 134) + chuto(['của sinh viên', 'Răng Hàm Mặt'], 54, 588, 56, lh=1.14)
    s += G('translate(836,520) rotate(7)', C(0, 0, 112, '#FFE27A', INK, 8) + T('20', 0, 20, 100, INK, 'to') + T('lần đầu', 0, 64, 42))
    s += G('translate(500,1372)', R(-262, -34, 524, 62, 12, '#fff', INK, 6) + T('Tài liệu mang tính tham khảo', 0, 9, 38))
    return s
