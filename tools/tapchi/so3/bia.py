from rk import *
from khuonmau import chuto, logo
def bia():
    """răng khôn đội mũ cử nhân dựa vào răng 7, Men sưng má đứng nhìn"""
    s = tia(-14, -14, W + 28, H + 28, '#F2B65A', '#F7CF8C', .5, .62, 34)
    s += P('M-20,1016 C160,980 330,1050 500,1010 C680,970 840,1040 1020,1000 V1440 H-20 Z', '#EE9BA6', INK, 9) + P('M-20,1096 C180,1066 380,1122 560,1088 C740,1058 880,1108 1020,1080 V1440 H-20 Z', '#F1DFB2', '#C9A96A', 7)
    r = random.Random(5); s += ''.join(E(20 + 960 * r.random(), 1140 + 250 * r.random(), 13, 9, '#DDC48A', K0, 0) for _ in range(26))
    s += li('rang', 178, 984, 2.35, 'gian', 'mim', None, ngh=-3)[0]
    s += li('khon', 552, 956, 2.5, 'liec', 'nhech', None, ngh=-27)[0]
    s += li('vk', 372, 1236, .9, 'cuoi', 'cuoito', 'chao', ngh=-8)[0] + li('vk', 250, 1262, .66, 'nham', 'cuoito', 'len', mau='#E0B34A', ngh=9)[0]
    s += nguoi('men', 812, 1106, 1.06, 'lolang', 'meo', 'omma', do='chuom', them=('sung:#E6B48A:to', 'mohoi'), lat=False, ngh=2)[0]
    s += R(-14, -14, W + 28, 406, 0, '#C9604F', K0, 0) + loang(0, 0, W, 392, '#E79A86', 6, .3, 4) + P('M-10,392 C300,386 700,398 1010,391', K0, INK, 9)
    s += '<g transform="translate(500,290) rotate(-1.6)">' + ''.join(f'<text class="to" font-size="190" text-anchor="middle" x="{a}" y="{b}" fill="{f}" stroke="{k}" stroke-width="{q}" stroke-linejoin="round" textLength="880" lengthAdjust="spacingAndGlyphs">VÌ RĂNG?</text>' for a, b, f, k, q in ((7, 9, INK, INK, 24), (0, 0, INK, INK, 24), (0, 0, '#FFF3CF', 'none', 0))) + '</g>'
    s += logo(50, 24, 76, 5) + '<text class="tua" x="142" y="76" font-size="42" fill="#fff">Ôn Luyện Nha Khoa</text>' + T('Số 3', 950, 76, 40, '#fff', neo='end') + T('Tạp chí truyện tranh Răng - Hàm - Mặt', 500, 366, 42, '#fff')
    s += chuto(['Răng khôn', 'có *khôn* không?'], 500, 500, 104, neo='middle')
    return s + G('translate(500,1366)', R(-262, -34, 524, 66, 12, '#fff', INK, 6) + T('Tài liệu mang tính tham khảo', 0, 12, 38))
