from chung import *
from khuonmau import chuto, logo
def bia():
    s = tia(0, 0, W, H, '#FF8A3A', '#FFB27A', .5, .7, 34)
    # mặt chú Bảy khổng lồ
    da = '#E0B08A'
    s += P('M60,1500 C-20,1100 0,760 150,640 C260,560 740,560 850,640 C1000,760 1020,1100 940,1500 Z', da, INK, 8)
    s += P('M112,770 C20,760 10,580 104,560 C124,640 118,710 112,770 Z M888,770 C980,760 990,580 896,560 C876,640 882,710 888,770 Z', '#9A9490', INK, 7.5)
    s += P('M300,640 q80,-42 170,-40', K0, '#fff', 20, 'opacity=".5"') + P('M460,586 q20,-70 74,-60 M520,584 q26,-54 70,-34', K0, INK, 9)
    for i in (-1, 1):
        x = 500 + i * 190; s += P(f'M{x+i*76},{700} L{x-i*60},{746} L{x+i*76},{792}', K0, INK, 13) + P(f'M{x+i*92},{640} Q{x},{606} {x-i*76},{664}', K0, INK, 13.5)
    s += P('M470,770 q30,34 60,0', K0, INK, 9) + P('M330,556 C420,540 580,540 676,558 M380,524 C440,512 560,512 622,526', K0, '#B98560', 7)
    # miệng
    s += P('M168,900 C300,850 700,850 832,900 C900,1080 830,1420 500,1424 C170,1420 100,1080 168,900 Z', '#8A3B42', INK, 8.5)
    s += '<clipPath id="mg"><path d="M168,900 C300,850 700,850 832,900 C900,1080 830,1420 500,1424 C170,1420 100,1080 168,900 Z"/></clipPath><g clip-path="url(#mg)">'
    s += P('M80,1500 V1290 C260,1180 420,1230 500,1262 C580,1230 740,1180 920,1290 V1500 Z', '#FF8A97', INK, 9) + P('M500,1270 V1420', K0, '#E0637A', 9)
    for i in range(8): s += R(172 + i * 83, 850 - abs(i - 3.5) * -9, 78, 86, 24, '#fff', INK, 6)
    s += '</g>'
    # răng 36 đã trám, phát sáng xanh
    s += G('translate(716,1150)', ''.join(P(f'M{(104)*math.cos(q):.0f},{104*math.sin(q):.0f} L{(150)*math.cos(q):.0f},{150*math.sin(q):.0f}', K0, '#8FE0FF', 13) for q in [i * .52 for i in range(12)]))
    s += li('rang', 716, 1150, 1.12, 'xiet', 'hela', None, tram='com', them=('khoc',))[0]
    # hai bạn sinh viên đứng trên lưỡi
    s += nguoi('men', 480, 1108, .62, 'soc', 'o', ((-92, 232), (150, 90)), do='den', gang=True, chan=True)[0]
    s += nguoi('nga', 312, 1120, .62, 'to', 'noi', ((-92, 232), (118, 20)), do='guong', gang=True, chan=True)[0]
    # ria mép
    s += P('M500,846 C440,790 330,806 262,896 C330,882 420,900 500,872 C580,900 670,882 738,896 C670,806 560,790 500,846 Z', '#4E4448', INK, 7)
    for x, y, k in ((82, 560, 1.7), (924, 500, 2.0), (70, 860, 1.2), (940, 850, 1.3)): s += bando(x, y, k)
    # tên tạp chí
    s += R(0, 0, W, 392, 0, '#4F83D9', K0, 0) + loang(0, 0, W, 392, '#8FB5F0', 6, .3, 4) + P('M-10,392 C300,386 700,398 1010,391', K0, INK, 9)
    s += f'<g transform="translate(500,290) rotate(-1.6)">' + ''.join(f'<text class="to" font-size="190" text-anchor="middle" x="{a}" y="{b}" fill="{f}" stroke="{k}" stroke-width="{q}" stroke-linejoin="round" textLength="880" lengthAdjust="spacingAndGlyphs">VÌ RĂNG?</text>' for a, b, f, k, q in ((7, 9, INK, INK, 24), (0, 0, INK, INK, 24), (0, 0, '#FFF3CF', 'none', 0))) + '</g>'
    s += logo(50, 24, 76, 5) + f'<text class="tua" x="142" y="76" font-size="42" fill="#fff">Ôn Luyện Nha Khoa</text>' + T('Số 1 · tháng 12/2026', 950, 76, 40, '#fff', neo='end') + T('Tạp chí truyện tranh Răng - Hàm - Mặt', 500, 366, 42, '#fff')
    s += chuto(['Trám xong', 'sao vẫn *ê*?'], 54, 500, 106)
    s += G('translate(822,492) rotate(7)', C(0, 0, 118, '#FFE27A', INK, 8) + T('10', 0, 6, 100, INK, 'to') + T('câu hỏi', 0, 46, 38) + T('80 trang', 0, 82, 34))
    s += G('translate(500,1360)', R(-262, -34, 524, 66, 12, '#fff', INK, 6) + T('Tài liệu mang tính tham khảo', 0, 12, 38))
    return s
