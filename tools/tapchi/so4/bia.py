from nc import *
from khuonmau import chuto, logo
def bia():
    """cô Tư miệng đầy bọt hồng, bên cạnh cái răng lớn có cao răng và vi khuẩn"""
    s = tia(-14, -14, W + 28, H + 28, '#8FCFC4', '#BFE4DC', .5, .62, 34)
    nuou_ = 'M-20,1080 C60,1050 110,960 190,962 C290,966 330,1050 430,1060 C560,1074 760,1040 1020,1070 V1440 H-20 Z'
    s += P('M-20,1080 C60,1046 110,1030 180,1030 L420,1060 C560,1074 760,1040 1020,1070 V1440 H-20 Z', '#E58A94', INK, 9)
    s += li('rang', 262, 922, 2.7, 'lolang', 'meo', None, ngh=-4)[0]
    s += P('M-20,1064 C20,1020 60,1010 108,1034 C190,1090 330,1096 420,1036 C470,1010 520,1050 600,1058 C760,1074 880,1050 1020,1066 V1440 H-20 Z', '#DD6F78', INK, 9) + P('M60,1052 C90,1050 110,1066 136,1082 M470,1050 C520,1066 560,1076 620,1080', K0, '#F3A9AE', 9)
    s += li('voi', 452, 968, .98, 'lim', 'nhech', 'chong', ngh=8)[0] + li('vk', 440, 838, .72, 'cuoi', 'cuoito', 'len', ngh=-8)[0] + li('vk', 92, 1000, .7, 'nham', 'cuoito', 'chao', mau='#E0B34A', ngh=9)[0]
    s += G('translate(250,1130)', giot(0, 0, 2.6)) + giot(360, 1160, 1.9) + giot(170, 1176, 1.5)
    s += nguoi('tu', 742, 1010, 1.34, 'soc', 'noi', 'cam', do='bchaimau', them=('botkem:#F3A9B0',), lat=False, ngh=-2)[0]
    s += R(-14, -14, W + 28, 406, 0, '#8C4A6B', K0, 0) + loang(0, 0, W, 392, '#C07F9E', 6, .3, 4) + P('M-10,392 C300,386 700,398 1010,391', K0, INK, 9)
    s += '<g transform="translate(500,290) rotate(-1.6)">' + ''.join(f'<text class="to" font-size="190" text-anchor="middle" x="{a}" y="{b}" fill="{f}" stroke="{k}" stroke-width="{q}" stroke-linejoin="round" textLength="880" lengthAdjust="spacingAndGlyphs">VÌ RĂNG?</text>' for a, b, f, k, q in ((7, 9, INK, INK, 24), (0, 0, INK, INK, 24), (0, 0, '#FFF3CF', 'none', 0))) + '</g>'
    s += logo(50, 24, 76, 5) + '<text class="tua" x="142" y="76" font-size="42" fill="#fff">Ôn Luyện Nha Khoa</text>' + T('Số 4', 950, 76, 40, '#fff', neo='end') + T('Tạp chí truyện tranh Răng - Hàm - Mặt', 500, 366, 42, '#fff')
    s += chuto(['Nướu chảy máu,', '*kệ* nó hả?'], 500, 500, 104, neo='middle')
    return s + G('translate(500,1366)', R(-262, -34, 524, 66, 12, '#fff', INK, 6) + T('Tài liệu mang tính tham khảo', 0, 12, 38))
