# Hình minh hoạ tự vẽ cho bốn giáo trình (khóa "v:tên").  python3 hinhve.py [tên…] -> out/ve/tên.png
import os, sys, subprocess, math
D = os.path.dirname(os.path.abspath(__file__)); RA = D + '/out/ve'; os.makedirs(RA, exist_ok=True)
F = ''.join(f"@font-face{{font-family:BV;src:url('file://{D}/../vlnk2/cov/BeVietnamPro-{a}.ttf');font-weight:{b}}}" for a, b in (('Medium', 500), ('SemiBold', 600), ('Bold', 700)))
M = '#24313D'; DO = '#C8402F'; XA = '#2F6FA8'; LU = '#2E7D4F'; CAM = '#D98A1F'; XUONG = '#F3E3BC'; VX = '#A98B4E'; SUN = '#8FC1D6'; NUOU = '#F2B3B0'; MEN = '#FFFFFF'; NGA = '#F6E3B0'; TUY = '#E88C86'
def T(t, x, y, z=20, c=M, w=600, a='middle'): return ''.join(f'<text x="{x}" y="{y + i * z * 1.28:.1f}" font-size="{z}" fill="{c}" font-weight="{w}" text-anchor="{a}">{l}</text>' for i, l in enumerate(t.split('|')))
def P(d, f='none', k=M, w=2.6, o=''): return f'<path d="{d}" fill="{f}" stroke="{k}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {o}/>'
def R(x, y, w, h, r=8, f='#fff', k=M, sw=2, o=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{k}" stroke-width="{sw}" {o}/>'
def C(x, y, r, f='#fff', k=M, w=2.4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{k}" stroke-width="{w}"/>'
def G(t, s): return f'<g transform="{t}">{s}</g>'
def mt(x1, y1, x2, y2, c=DO, w=4, dau=11):
    a = math.atan2(y2 - y1, x2 - x1); p = [(x2 + dau * 1.5 * math.cos(a + g), y2 + dau * 1.5 * math.sin(a + g)) for g in (2.6, -2.6)]; xe, ye = x2 - dau * math.cos(a), y2 - dau * math.sin(a)
    return f'<path d="M{x1},{y1} L{xe:.1f},{ye:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none"/><path d="M{x2},{y2} L{p[0][0]:.1f},{p[0][1]:.1f} L{p[1][0]:.1f},{p[1][1]:.1f}Z" fill="{c}"/>'
def dan(t, x, y, x2, y2, z=17, a='start', c=M):   # nhãn có đường dẫn
    return f'<path d="M{x2},{y2} L{x + (-6 if a == "start" else 6)},{y - z * .32}" stroke="#7B8794" stroke-width="1.6" fill="none"/>{C(x2, y2, 3, "#7B8794", "#7B8794", 0)}' + T(t, x, y, z, c, 600, a)
HV = {}
def hv(w, h):
    def d(f): HV[f.__name__] = (w, h, f); return f
    return d
# ---------- Cắn khớp ----------
def mui(x, y, s=1, len_=True):  # răng cối sữa nhìn từ mặt bên, cắt ngang: hai múi (răng trên: múi quay xuống)
    d = 'M-46,-40 C-50,-10 -44,18 -34,30 C-24,40 -14,30 0,14 C14,30 24,40 34,30 C44,18 50,-10 46,-40 C40,-78 26,-96 14,-96 C2,-96 6,-66 0,-58 C-6,-66 -2,-96 -14,-96 C-26,-96 -40,-78 -46,-40 Z'
    return G(f'translate({x},{y}) scale({s},{s if len_ else -s})', P(d, '#FFFDF3', M, 2.8 / s) + P('M-46,-40 C-50,-10 -44,18 -34,30 C-24,40 -14,30 0,14 C14,30 24,40 34,30 C44,18 50,-10 46,-40 C30,-30 -30,-30 -46,-40 Z', '#DCEBF7', M, 2.2 / s))
@hv(1000, 400)
def nonpheu():
    s = ''
    for i, (dx, uy, t) in enumerate(((30, 100, '1. Hai răng mọc,|chưa chạm nhau'), (24, 137, '2. Múi chạm|sườn nghiêng'), (12, 151, '3. Sườn dẫn múi|trượt vào trũng'), (0, 162, '4. Lồng múi ổn định'))):
        x = 118 + i * 252; s += mui(x + dx + 12, uy, .92) + mui(x - 12, 203, .92, False)
        if i in (1, 2): s += mt(x + dx + 40, uy - 118 + 4, x + dx - 6, uy - 118 + 4, DO, 4)
        if i == 0: s += mt(x + dx + 74, 70, x + dx + 74, 116, XA, 4)
        s += T(t, x, 344, 19)
        if i < 3: s += mt(x + 104, 190, x + 138, 190, '#9AA7B4', 5)
    return s
def ham(x, y, s=1):   # hõm khớp – lồi khớp (phía trước ở bên phải), gốc ở đáy hõm
    return G(f'translate({x},{y}) scale({s})', P('M-150,-64 H190 V-6 C170,-4 160,16 140,38 C124,56 100,58 84,40 C64,14 52,-22 0,-24 C-52,-24 -62,10 -78,34 C-92,52 -122,50 -150,44 Z', XUONG, VX, 3 / s))
def loi(x, y, s=1, g=0): return G(f'translate({x},{y}) rotate({g}) scale({s})', P('M-36,16 C-44,-16 -22,-34 2,-34 C28,-34 44,-12 36,14 C32,40 24,58 25,98 H-29 C-26,62 -32,44 -36,16 Z', XUONG, VX, 3 / s) + P('M-34,6 C-38,-18 -20,-32 2,-32 C26,-32 40,-12 35,8', 'none', '#C9A24B', 5 / s))
def dia(x, y, g=0, s=1, c=SUN): return G(f'translate({x},{y}) rotate({g}) scale({s})', P('M-44,2 C-52,-14 -40,-22 -26,-17 C-10,-9 8,-9 22,-16 C40,-22 50,-6 42,6 C34,14 24,8 14,5 C2,1 -12,3 -24,9 C-36,14 -42,10 -44,2 Z', c, '#2E6C86', 2.6 / s))
def day(d, c='#C87D8B', w=7): return P(d, 'none', c, w, 'opacity=".85"')
@hv(1080, 720)
def diakhop():
    s = ''; cot = ((180, 'Bình thường', LU), (540, 'Dời đĩa CÓ hồi phục', CAM), (900, 'Dời đĩa KHÔNG hồi phục', DO))
    for i, (x, t, c) in enumerate(cot):
        s += R(x - 172, 8, 344, 700, 14, '#FBFCFD', '#D4DCE4', 2) + R(x - 172, 8, 344, 44, 14, c, c, 0) + T(t, x, 38, 21, '#fff', 700)
        for j, y0 in enumerate((166, 470)):
            y = y0; s += ham(x - 30, y, .82)
            if j == 0:
                if i == 0: s += day(f'M{x-74},{y+6} C{x-96},{y+18} {x-104},{y+30} {x-112},{y+46}') + loi(x - 34, y + 34, .84) + dia(x - 26, y + 2, 14, .82)
                else: s += day(f'M{x+2},{y+20} C{x-30},{y-12} {x-70},{y-6} {x-108},{y+44}') + loi(x - 40, y + 32, .84) + dia(x + 24, y + 28, 58, .74)
            else:
                lx, ly = x + 38, y + 78
                if i == 0: s += day(f'M{lx-36},{ly-26} C{lx-70},{ly-30} {lx-110},{ly-20} {lx-140},{ly-34}') + loi(lx, ly, .84, -12) + dia(lx + 2, ly - 33, 2, .82)
                elif i == 1: s += day(f'M{lx-36},{ly-26} C{lx-70},{ly-30} {lx-110},{ly-20} {lx-140},{ly-34}') + loi(lx, ly, .84, -12) + dia(lx + 2, ly - 33, 2, .82)
                else: lx, ly = x - 6, y + 62; s += day(f'M{lx+34},{ly-14} C{lx},{ly-46} {lx-50},{ly-40} {lx-96},{ly-18}') + loi(lx, ly, .84, -6) + dia(lx + 52, ly + 2, 66, .66, '#7FB0C6')
        s += T('Ngậm', x - 160, 82, 17, '#5B6875', 700, 'start') + T('Há', x - 160, 386, 17, '#5B6875', 700, 'start') + P(f'M{x-160},362 H{x+160}', 'none', '#D4DCE4', 2)
    s += T('Đĩa nằm giữa lồi cầu|và lồi khớp', 180, 320, 17) + T('Đĩa lệch ra trước', 540, 330, 17) + T('Đĩa lệch ra trước', 900, 330, 17)
    s += T('Lồi cầu và đĩa cùng|trượt ra trước, không kêu', 180, 662, 17) + T('Lồi cầu leo lại lên đĩa:|nghe “cụp”, há rộng được', 540, 662, 17) + T('Đĩa chặn phía trước:|há hạn chế, không còn “cụp”', 900, 662, 17)
    return s + dan('đĩa khớp', 262, 90, 168, 164, 15) + dan('mô sau đĩa', 26, 268, 76, 210, 15, 'start')
@hv(1000, 470)
def mangnhai():
    s = R(8, 8, 480, 454, 14, '#FBFCFD', '#D4DCE4') + R(512, 8, 480, 454, 14, '#FBFCFD', '#D4DCE4') + T('Khi cắn khít', 248, 44, 22, LU, 700) + T('Khi hàm trượt', 752, 44, 22, XA, 700)
    for k, x in enumerate((248, 752)):
        # hàm trên có máng (mặt bên): răng sau đơn giản hóa
        s += P(f'M{x-200},88 H{x+200} V120 H{x-200}Z', NUOU, '#C77C79', 2)
        for i in range(6):
            w = 58 if i < 5 else 44; xx = x - 188 + i * 63; tip = 176 if i < 4 else 182 if i == 4 else 190
            s += P(f'M{xx},118 C{xx-3},150 {xx+4},{tip-6} {xx+w*.28},{tip} L{xx+w*.5},{tip-10} L{xx+w*.72},{tip} C{xx+w-4},{tip-6} {xx+w+3},150 {xx+w},118 Z' if i < 4 else f'M{xx},118 C{xx-2},150 {xx+6},{tip-8} {xx+w*.5},{tip+4} C{xx+w-6},{tip-8} {xx+w+2},150 {xx+w},118 Z', '#fff', M, 2)
        s += P(f'M{x-196},150 C{x-120},158 {x+60},158 {x+168},150 C{x+186},176 {x+190},200 {x+176},238 C{x+150},244 {x+136},222 {x+104},214 H{x-196} Z', '#BFE3EE', '#2E7C97', 2.6, 'opacity=".78"')
        dy, dx = (0, 0) if k == 0 else (26, 34)
        for i in range(6):
            w = 54 if i < 4 else 42; xx = x - 200 + i * 62 + dx; y = 214 + dy
            if i < 4: s += P(f'M{xx},{y+66} C{xx-3},{y+34} {xx+4},{y+8} {xx+w*.3},{y+2} L{xx+w*.5},{y+12} L{xx+w*.72},{y+2} C{xx+w-4},{y+8} {xx+w+3},{y+34} {xx+w},{y+66} Z', '#fff', M, 2)
            else: s += P(f'M{xx},{y+66} C{xx-2},{y+30} {xx+4},{y+8} {xx+w*.5},{y-2 if k == 0 else y-6} C{xx+w-4},{y+8} {xx+w+2},{y+30} {xx+w},{y+66} Z', '#fff', M, 2)
            if k == 0: s += C(xx + w * (.3 if i < 4 else .5), y + (1 if i < 4 else -2), 5, LU, LU, 0)
        s += P(f'M{x-212+dx},{278+dy} H{x+176+dx} V{312+dy} H{x-212+dx}Z', NUOU, '#C77C79', 2)
        if k: s += C(x - 200 + 5 * 62 + dx + 19, 234, 6, DO, DO, 0) + mt(x - 110, 338 + 14, x - 20, 338 + 14, XA, 5)
    s += T('Mọi răng dưới chạm máng cùng lúc,|dạng điểm, trên mặt phẳng nhẵn.|Răng trước chạm nhẹ hơn.', 248, 368, 18) + T('Răng nanh trượt trên bờ dốc phía trước.|Răng sau rời máng hoàn toàn.', 752, 396, 18)
    return s + dan('máng', 420, 262, 418, 226, 16)
@hv(1000, 440)
def thangdt():
    b = (('1', 'Giải thích, tự chăm sóc', 'Trấn an, ăn mềm, bỏ siết răng,|chườm ấm, tập nhẹ, ngủ đủ', '#DDEFE3', LU), ('2', 'Thuốc đợt ngắn, vật lý trị liệu', 'Kháng viêm không steroid,|paracetamol, giãn cơ buổi tối', '#E2EDF7', XA), ('3', 'Máng nhai ổn định', 'Chủ yếu mang ban đêm,|tái khám và điều chỉnh', '#FBF0D9', CAM), ('4', 'Chuyên khoa', 'Chọc rửa khớp, tiêm khớp;|phẫu thuật chỉ ở số ít', '#F9E1DC', DO))
    s = ''
    for i, (n, t, d, f, c) in enumerate(b):
        x = 20 + i * 243; y = 246 - i * 56; s += R(x, y, 236, 386 - y, 10, f, c, 2.4) + C(x + 30, y + 32, 18, c, c, 0) + T(n, x + 30, y + 39, 20, '#fff', 700)
        tt = {0: 'Giải thích,|tự chăm sóc', 1: 'Thuốc đợt ngắn,|vật lý trị liệu', 2: 'Máng nhai|ổn định', 3: 'Chuyên khoa'}[i]; s += T(tt, x + 58, y + 30 if '|' in tt else y + 40, 18, c, 700, 'start') + T(d, x + 118, y + 84, 15.2, M, 500)
    return s + mt(40, 222, 560, 84, '#8895A2', 5, 13) + T('Tăng dần mức can thiệp khi bậc trước không đủ', 30, 40, 20, '#4A5764', 700, 'start') + T('Bậc 1–3 hoàn nguyên được. Phần lớn người bệnh dừng ở đây.', 500, 424, 18, LU, 700)
# ---------- Giải phẫu răng ----------
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import polygonize, unary_union
def muot(p, kin=True, n=14):   # đường cong trơn qua các điểm (Catmull–Rom)
    q = []; m = len(p)
    for i in range(m if kin else m - 1):
        a, b, c, d = (p[(i + k) % m] if kin else p[min(max(i + k, 0), m - 1)] for k in (-1, 0, 1, 2))
        for t in (j / n for j in range(n)): q.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return q if kin else q + [p[-1]]
def dd(p, kin=False): return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in p) + (' Z' if kin else '')
CHIU, HUONG, VIENR = '#F9DDA4', '#CFE3F3', '#6B4A2B'
def matnhai(vien, mui, ranh, phu=(), ho=(), go=(), kho=1.0, tren=()):
    """vien: điểm đường viền; mui: {tên: (x, y, màu)}; ranh: rãnh chính (chạy tới viền thì chia vùng); phu: rãnh phụ; ho: hố; go: gờ tam giác (từ, tới, bề rộng)"""
    V = Polygon(muot(vien)); L = [LineString(muot(r, False)) for r in ranh]; vung = list(polygonize(unary_union([V.exterior] + [l.intersection(V.buffer(2)) for l in L]))); s = P(dd(V.exterior.coords), '#FFF8E8', VIENR, 0)
    for v in vung:
        m = min(mui.values(), key=lambda q: (not v.buffer(1).contains(Point(q[0], q[1])), v.distance(Point(q[0], q[1])))); s += P(dd(v.exterior.coords, True), m[2], m[2], .5)
    trong = V.buffer(-26 * kho); s += P(dd(trong.exterior.coords, True), '#FFFFFF', '#FFFFFF', 0, 'opacity=".34"')
    def nem(a, b, w):
        q = math.atan2(b[1] - a[1], b[0] - a[0]); n = (-math.sin(q) * w, math.cos(q) * w); c = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        return P(f'M{a[0]},{a[1]} Q{c[0]+n[0]:.0f},{c[1]+n[1]:.0f} {b[0]},{b[1]} Q{c[0]-n[0]:.0f},{c[1]-n[1]:.0f} {a[0]},{a[1]} Z', '#FFFFFF', '#C9B48C', 1.4, 'opacity=".8"')
    for g in go: s += nem(*g)
    for r in phu: s += P(dd(muot(r, False)), 'none', '#B08B5E', 2)
    for l in L:
        g = l.intersection(V.buffer(-3)); s += ''.join(P(dd(h.coords), 'none', '#7A4B25', 4.4) for h in getattr(g, 'geoms', [g]) if len(h.coords) > 1)
    for g in tren: s += nem(*g)
    s += P(dd(V.exterior.coords, True), 'none', VIENR, 4)
    for x, y in ho: s += C(x, y, 6.5, '#4A2A12', '#4A2A12', 0)
    for x, y, _ in mui.values(): s += C(x, y, 7, '#fff', DO, 3)
    return s
def chugx(x, y, w, h, phai='Gần', trai='Xa'): return T('NGOÀI', x, y - h - 14, 17, '#7B8794', 700) + T('TRONG', x, y + h + 28, 17, '#7B8794', 700) + T(phai.upper(), x + w + 14, y + 6, 17, '#7B8794', 700, 'start') + T(trai.upper(), x - w - 14, y + 6, 17, '#7B8794', 700, 'end')
def chugiai(x, y): return R(x, y, 26, 18, 4, CHIU, VIENR, 1.6) + T('múi chịu', x + 34, y + 15, 20, M, 600, 'start') + R(x + 148, y, 26, 18, 4, HUONG, VIENR, 1.6) + T('múi hướng dẫn', x + 184, y + 15, 20, M, 600, 'start')
def nd(t, x, y, x2, y2, a='start'): return dan(t, x, y, x2, y2, 22, a)
def r16():
    return matnhai([(345, 118), (430, 104), (482, 116), (560, 100), (640, 128), (640, 230), (612, 330), (596, 440), (530, 482), (440, 486), (396, 474), (318, 476), (262, 420), (270, 330), (296, 220), (306, 146)],
        {'gn': (566, 186, HUONG), 'xn': (388, 190, HUONG), 'gt': (500, 392, CHIU), 'xt': (326, 408, CHIU)},
        [[(486, 90), (484, 170), (486, 262)], [(486, 262), (550, 272), (608, 266), (660, 262)], [(486, 262), (430, 284), (372, 292), (318, 284), (270, 276)], [(320, 285), (352, 326), (392, 380), (408, 440), (404, 500)]],
        [[(608, 266), (622, 232)], [(608, 266), (616, 304)], [(318, 284), (306, 250)], [(318, 284), (298, 316)], [(520, 215), (548, 238)], [(440, 215), (420, 240)], [(548, 330), (528, 300)]],
        [(486, 262), (608, 266), (320, 285)], [((566, 186), (506, 246), 13), ((326, 408), (334, 330), 8)], tren=[((500, 392), (388, 190), 17)]) + P('M540,478 C560,462 590,452 600,430', 'none', VIENR, 3) 
@hv(1000, 610)
def nhai16():
    s = G('translate(40,36)', r16() + chugx(452, 292, 192, 196)); a = 40; b = 36
    for q in (('múi gần ngoài', 770, 90, 566, 186), ('hố gần', 770, 200, 608, 266), ('gờ bên gần', 770, 250, 622, 244), ('hố giữa', 770, 385, 486, 262), ('múi gần trong', 770, 440, 500, 392), ('núm Carabelli', 770, 495, 572, 468)): s += nd(q[0], q[1], q[2], q[3] + a, q[4] + b)
    for q in (('múi xa ngoài', 236, 90, 388, 190), ('rãnh ngoài', 236, 150, 484, 158), ('gờ bên xa', 236, 235, 300, 252), ('hố xa', 236, 360, 320, 285), ('gờ chéo', 236, 415, 440, 292), ('múi xa trong', 236, 470, 326, 408), ('rãnh xa trong', 236, 525, 402, 430)): s += nd(q[0], q[1], q[2], q[3] + a, q[4] + b, 'end')
    return s + chugiai(330, 578)
def r36():
    return matnhai([(300, 172), (360, 118), (430, 102), (500, 106), (580, 112), (642, 158), (650, 260), (634, 370), (596, 444), (520, 466), (454, 456), (380, 464), (312, 432), (272, 340), (266, 246)],
        {'gn': (570, 186, CHIU), 'xn': (424, 178, CHIU), 'x': (316, 244, CHIU), 'gt': (552, 392, HUONG), 'xt': (374, 392, HUONG)},
        [[(664, 280), (612, 288), (540, 280), (462, 292), (384, 296), (322, 312), (254, 318)], [(498, 90), (500, 170), (506, 282)], [(346, 118), (362, 200), (378, 296)], [(462, 292), (460, 370), (456, 474)]],
        [[(612, 288), (628, 250)], [(612, 288), (622, 330)], [(322, 312), (300, 340)], [(540, 215), (560, 240)], [(520, 340), (540, 350)], [(406, 340), (390, 350)]],
        [(462, 292), (612, 288), (322, 312)], [((570, 186), (540, 268), 14), ((424, 178), (446, 276), 15), ((316, 244), (350, 296), 8), ((552, 392), (520, 298), 14), ((374, 392), (408, 306), 13)])
@hv(1000, 610)
def nhai36():
    s = G('translate(40,36)', r36() + chugx(458, 284, 204, 186)); a = 40; b = 36
    for q in (('múi gần ngoài', 780, 90, 570, 186), ('rãnh gần ngoài', 780, 145, 500, 150), ('hố gần', 780, 245, 612, 288), ('rãnh giữa', 780, 385, 556, 281), ('múi gần trong', 780, 440, 552, 392), ('rãnh trong', 780, 500, 458, 430)): s += nd(q[0], q[1], q[2], q[3] + a, q[4] + b)
    for q in (('múi xa ngoài', 236, 90, 424, 178), ('rãnh xa ngoài', 236, 145, 356, 165), ('múi xa', 236, 215, 316, 244), ('hố xa', 236, 385, 322, 312), ('múi xa trong', 236, 440, 374, 392), ('hố giữa', 236, 500, 462, 292)): s += nd(q[0], q[1], q[2], q[3] + a, q[4] + b, 'end')
    return s + chugiai(330, 578)
def cnho(ten):
    if ten == '14': return matnhai([(-66, -112), (0, -128), (66, -110), (92, -50), (78, 30), (56, 96), (4, 118), (-46, 98), (-74, 30), (-88, -48)], {'n': (-6, -78, HUONG), 't': (8, 70, CHIU)}, [[(-104, 0), (-52, 2), (0, 6), (54, 0), (104, -4)]], [[(54, 0), (70, -34)], [(54, 0), (62, 26)], [(-52, 2), (-68, -30)], [(-52, 2), (-58, 28)]], [(-52, 2), (54, 0)], [((-6, -78), (0, 0), 14), ((8, 70), (4, 10), 12)], .7)
    if ten == '15': return matnhai([(-58, -106), (0, -118), (58, -106), (82, -46), (80, 28), (58, 94), (0, 112), (-56, 94), (-80, 28), (-82, -46)], {'n': (4, -70, HUONG), 't': (6, 68, CHIU)}, [[(-96, 4), (-28, 2), (28, 2), (96, 4)]], [[(28, 2), (52, -34)], [(28, 2), (54, 32)], [(-28, 2), (-54, -32)], [(-28, 2), (-52, 34)], [(28, 2), (60, 2)], [(-14, -30), (-34, -46)], [(20, 34), (36, 54)]], [(-28, 2), (28, 2)], [((4, -70), (2, -4), 13), ((6, 68), (2, 8), 12)], .7)
    if ten == '34': return matnhai([(-62, -84), (0, -108), (62, -86), (86, -24), (64, 46), (34, 88), (0, 96), (-40, 84), (-74, 40), (-88, -26)], {'n': (4, -44, CHIU), 't': (4, 66, HUONG)}, [[(-104, 34), (-46, 22), (0, 34), (44, 26), (104, 30)]], [[(44, 26), (56, -10)], [(-46, 22), (-62, -14)], [(44, 26), (48, 74)]], [(-46, 22), (44, 26)], [], .7, tren=[((4, -44), (4, 66), 15)])
    return matnhai([(-66, -92), (0, -106), (66, -92), (90, -26), (84, 44), (60, 92), (6, 102), (-56, 92), (-84, 42), (-90, -26)], {'n': (4, -56, CHIU), 'gt': (42, 58, HUONG), 'xt': (-46, 62, HUONG)}, [[(-106, 6), (-56, 6), (-6, 18), (56, 2), (106, 0)], [(-6, 18), (-8, 60), (-8, 116)]], [[(56, 2), (70, -28)], [(-56, 6), (-72, -26)], [(56, 2), (70, 28)]], [(-56, 6), (56, 2), (-6, 18)], [((4, -56), (-2, 6), 15), ((42, 58), (12, 18), 9), ((-46, 62), (-24, 20), 9)], .7)
@hv(1000, 660)
def nhaicn():
    s = ''
    for i, (r, t, g) in enumerate((('14', 'Cối nhỏ 1 trên (14)', 'Rãnh giữa dài. Có rãnh gờ bên gần.|Thân góc cạnh.'), ('15', 'Cối nhỏ 2 trên (15)', 'Rãnh giữa ngắn, nhiều rãnh phụ.|Thân tròn, hai múi gần bằng nhau.'), ('34', 'Cối nhỏ 1 dưới (34)', 'Múi trong rất nhỏ.|Gờ ngang nối hai múi.'), ('35', 'Cối nhỏ 2 dưới (35)', 'Dạng ba múi:|rãnh hình chữ Y,|có hố giữa.'))):
        x, y = 146 + (i % 2) * 500, 160 + (i // 2) * 306; s += G(f'translate({x},{y})', cnho(r) + T('N', 0, -132 if i < 2 else -114, 16, '#7B8794', 700) + T('G', 112, 6, 16, '#7B8794', 700) + T('X', -112, 6, 16, '#7B8794', 700)) + T(t, x + 128, y - 66, 21, M, 700, 'start')
        s += ''.join(T(l, x + 128, y - 30 + j * 25, 18, M, 500, 'start') for j, l in enumerate(sum([_xd(k) for k in g.split('|')], [])))
    return s + chugiai(330, 632)
def _xd(t, n=23):
    r = ['']
    for w in t.split(): r[-1:] = [r[-1] + ' ' + w if len(r[-1]) + len(w) < n and r[-1] else w] if not r[-1] or len(r[-1]) + len(w) < n else [r[-1], w]
    return r
@hv(1000, 456)
def fdi():
    s = ''; o = [('1', '5', 'Phải', '#FBF0D9', CAM), ('2', '6', 'Trái', '#E2EDF7', XA), ('4', '8', 'Phải', '#F9E1DC', DO), ('3', '7', 'Trái', '#DDEFE3', LU)]
    for i, (q, sua, b, f, c) in enumerate(o):
        x, y = 20 + (i % 2) * 486, 46 + (i // 2) * 186; tr = i % 2 == 0; s += R(x, y, 474, 172, 12, f, c, 2)
        for k in range(1, 9): xx = x + (474 - 34 - (k - 1) * 58 if tr else 34 + (k - 1) * 58); yy = y + (118 if i < 2 else 56); s += R(xx - 25, yy - 30, 50, 44, 8, '#fff', c, 2) + T(q + str(k), xx, yy, 22, M, 700)
        for k in range(1, 6): xx = x + (474 - 34 - (k - 1) * 58 if tr else 34 + (k - 1) * 58); yy = y + (52 if i < 2 else 122); s += R(xx - 21, yy - 25, 42, 36, 18, '#fff', c, 1.6) + T(sua + str(k), xx, yy, 18, c, 700)
        s += T('Răng sữa', x + (14 if tr else 460), y + (50 if i < 2 else 120), 15.5, c, 600, 'start' if tr else 'end')
    return s + T('BÊN PHẢI NGƯỜI BỆNH', 257, 30, 17, '#5B6875', 700) + T('BÊN TRÁI NGƯỜI BỆNH', 743, 30, 17, '#5B6875', 700) + T('Ô vuông: răng vĩnh viễn. Ô tròn: răng sữa. Nhìn vào mặt người bệnh, đếm phần tư theo chiều kim đồng hồ.', 500, 442, 16, '#5B6875', 600)
# ---------- Giải phẫu răng: ôn thi ----------
XM = '#D9B382'   # xê măng
def _d(d, f, k=M, w=2.6): return P(d, f, k, w)
def _cua(b=0, tuy=True):   # răng cửa cắt dọc nhìn thẳng, gốc ở cổ răng; b = chân gập
    r = f'M-26,0 C-26,40 -18,84 -8,106 C-4,116 4,116 8,106 C18,84 26,40 26,0 Z' if not b else 'M-26,0 C-26,30 -22,52 -14,66 C-4,82 22,92 44,96 C56,98 58,84 48,78 C34,70 26,58 26,0 Z'
    s = _d(r, NGA) + _d('M-26,0 C-34,-30 -38,-60 -34,-82 C-20,-90 20,-90 34,-82 C38,-60 34,-30 26,0 C10,8 -10,8 -26,0 Z', MEN) + _d('M-24,-2 C-28,-26 -28,-46 -24,-62 C-14,-68 14,-68 24,-62 C28,-46 28,-26 24,-2 Z', NGA, '#C9A95E', 1.6)
    t = 'M-10,-44 C-4,-52 4,-52 10,-44 C12,-10 8,60 0,98 C-8,60 -12,-10 -10,-44 Z' if not b else 'M-10,-44 C-4,-52 4,-52 10,-44 C12,0 6,44 14,62 C22,76 36,82 48,88 C30,88 6,80 -2,62 C-10,44 -12,0 -10,-44 Z'
    return s + (_d(t, TUY, '#B9544C', 1.8) if tuy else '')
def _coi(taur=False):   # răng cối lớn dưới cắt dọc
    s = _d('M-62,0 C-64,36 -58,84 -46,112 C-38,122 -28,118 -24,104 C-18,84 -12,62 0,58 C12,62 18,84 24,104 C28,118 38,122 46,112 C58,84 64,36 62,0 Z' if not taur else 'M-62,0 C-66,36 -62,84 -46,116 C-38,124 -28,122 -22,110 C-16,100 -8,96 0,96 C8,96 16,100 22,110 C28,122 38,124 46,116 C62,84 66,36 62,0 Z', NGA)
    s += _d('M-62,0 C-76,-26 -74,-60 -58,-78 C-44,-90 -28,-78 -20,-66 C-12,-60 12,-60 20,-66 C28,-78 44,-90 58,-78 C74,-60 76,-26 62,0 C30,10 -30,10 -62,0 Z', MEN) + _d('M-58,-2 C-62,-24 -58,-46 -48,-58 C-36,-62 -26,-52 -16,-48 C-8,-46 8,-46 16,-48 C26,-52 36,-62 48,-58 C58,-46 62,-24 58,-2 Z', NGA, '#C9A95E', 1.6)
    return s + _d('M-32,-30 C-24,-26 24,-26 32,-30 C36,-10 34,4 38,20 C44,50 42,84 36,104 C32,84 28,54 20,30 C10,22 -10,22 -20,30 C-28,54 -32,84 -36,104 C-42,84 -44,50 -38,20 C-34,4 -36,-10 -32,-30 Z' if not taur else 'M-32,-30 C-24,-26 24,-26 32,-30 C46,0 48,50 42,84 C40,98 38,104 36,110 C32,100 26,86 14,82 C6,80 -6,80 -14,82 C-26,86 -32,100 -36,110 C-38,104 -40,98 -42,84 C-48,50 -46,0 -32,-30 Z', TUY, '#B9544C', 1.8)
@hv(1000, 640)
def batthuong():
    s = ''
    doi = _d('M-34,0 C-36,40 -22,84 -8,106 C-4,116 4,116 8,106 C22,84 36,40 34,0 Z', NGA) + _d('M-34,0 C-58,-24 -66,-60 -60,-84 C-44,-92 -18,-90 -10,-82 L0,-58 L10,-82 C18,-90 44,-92 60,-84 C66,-60 58,-24 34,0 C12,8 -12,8 -34,0 Z', MEN) + _d('M-32,-2 C-48,-24 -52,-46 -46,-64 C-34,-70 -20,-68 -16,-62 L0,-36 L16,-62 C20,-68 34,-70 46,-64 C52,-46 48,-24 32,-2 Z', NGA, '#C9A95E', 1.6) + _d('M-36,-50 C-26,-52 -14,-22 0,-22 C14,-22 26,-52 36,-50 C34,-20 12,0 10,20 C8,60 4,80 0,98 C-4,80 -8,60 -10,20 C-12,0 -34,-20 -36,-50 Z', TUY, '#B9544C', 1.8)
    dinh = _d('M-60,0 C-58,40 -50,84 -40,106 C-36,116 -28,116 -24,106 C-16,84 -10,50 0,40 C10,50 16,84 24,106 C28,116 36,116 40,106 C50,84 58,40 60,0 Z', NGA) + _d('M-60,0 C-70,-30 -72,-60 -68,-82 C-54,-90 -18,-90 -8,-80 L0,-62 L8,-80 C18,-90 54,-90 68,-82 C72,-60 70,-30 60,0 C24,8 -24,8 -60,0 Z', MEN) + _d('M-58,-2 C-62,-26 -62,-46 -56,-62 C-44,-68 -22,-68 -14,-60 L0,-40 L14,-60 C22,-68 44,-68 56,-62 C62,-46 62,-26 58,-2 Z', NGA, '#C9A95E', 1.6) + ''.join(G(f'translate({x},0)', _d('M-8,-44 C-4,-50 4,-50 8,-44 C10,-10 6,60 0,96 C-6,60 -10,-10 -8,-44 Z', TUY, '#B9544C', 1.8)) for x in (-34, 34))
    xm = _d('M-14,16 C-6,4 6,4 14,16 C20,50 18,80 6,98 C2,102 -2,102 -6,98 C-18,80 -20,50 -14,16 Z', XM, '#8C6B3E', 2)
    dxm = G('translate(-36,0)', _cua()) + G('translate(36,0)', _cua()) + xm
    trong = _cua(tuy=False) + _d('M-20,-34 C-16,-44 -12,-40 -10,-30 L10,-30 C12,-40 16,-44 20,-34 C20,0 10,60 0,98 C-10,60 -20,0 -20,-34 Z', TUY, '#B9544C', 1.8) + _d('M-9,-88 C-7,-60 -14,-30 -11,-2 C-8,14 8,14 11,-2 C14,-30 7,-60 9,-88 Z', MEN, M, 2.2) + _d('M-3,-88 C-3,-60 -5,-30 -4,-8 C-2,0 2,0 4,-8 C5,-30 3,-60 3,-88 Z', '#8894A0', '#5B6875', 1)
    num = _d('M-30,0 C-28,44 -14,90 -4,108 C0,114 6,112 8,104 C18,70 30,40 30,0 Z', NGA) + _d('M-30,0 C-34,-30 -22,-70 -12,-88 C-8,-94 0,-92 2,-84 C6,-66 10,-58 14,-56 C18,-72 34,-80 40,-68 C46,-54 40,-20 30,0 C10,8 -10,8 -30,0 Z', MEN) + _d('M-26,-2 C-28,-26 -18,-56 -8,-70 C-2,-50 8,-38 18,-40 C22,-54 30,-58 32,-52 C34,-34 32,-16 27,-2 Z', NGA, '#C9A95E', 1.6) + _d('M-8,-44 C-2,-34 10,-24 18,-26 C22,-34 26,-40 28,-38 C28,-20 16,-6 12,10 C10,50 6,80 2,98 C-4,76 -10,40 -10,10 C-12,-10 -12,-30 -8,-44 Z', TUY, '#B9544C', 1.8)
    phu = _d('M-42,0 C-42,40 -20,90 -6,108 C-2,114 4,114 8,108 C22,90 42,40 42,0 Z', NGA) + _d('M-42,0 C-54,-26 -52,-56 -38,-72 C-28,-78 -20,-66 -14,-58 C-8,-60 -6,-90 0,-92 C6,-90 8,-60 14,-58 C20,-64 28,-72 36,-66 C50,-54 54,-26 42,0 C16,8 -16,8 -42,0 Z', MEN) + _d('M-38,-2 C-44,-24 -42,-42 -34,-54 C-24,-52 -18,-42 -8,-42 C-4,-46 -3,-66 0,-70 C3,-66 4,-46 8,-42 C18,-42 24,-48 32,-50 C42,-40 44,-22 38,-2 Z', NGA, '#C9A95E', 1.6) + _d('M-24,-34 C-14,-26 -6,-30 -2,-44 C0,-58 1,-58 2,-44 C6,-30 14,-26 24,-32 C22,-6 12,6 10,20 C8,60 4,80 0,98 C-6,80 -10,50 -12,20 C-14,6 -24,-8 -24,-34 Z', TUY, '#B9544C', 1.8)
    o = [('Sinh đôi', 'Một mầm chẻ hai.|Một chân, một ống tủy.', doi), ('Dính răng', 'Hai mầm dính nhau ở ngà.|Thường hai ống tủy.', dinh), ('Dính xê măng', 'Hai răng rời, chỉ dính|ở xê măng chân răng.', dxm), ('Răng trong răng', 'Men cuộn vào trong thân,|dễ viêm tủy sớm.', trong),
         ('Núm mặt trong', 'Múi thừa ở mặt trong|răng cửa, có sừng tủy.', num), ('Núm phụ mặt nhai', 'Núm nhỏ giữa mặt nhai|răng cối nhỏ, dễ gãy.', phu), ('Buồng tủy lớn', 'Buồng tủy kéo dài,|chẽ chân răng thấp.', _coi(True)), ('Chân răng gập', 'Chân đổi hướng đột ngột,|hay do chấn thương.', _cua(1))]
    for i, (t, g, h) in enumerate(o):
        x, y = 128 + (i % 4) * 248, 118 + (i // 4) * 318; s += R(x - 116, y - 108, 232, 306, 10, '#F8FAFC', '#D5DEE7', 1.6) + G(f'translate({x},{y}) scale(.9)', h) + T(t, x, y + 134, 20, XA, 700) + T(g, x, y + 160, 16.5, M, 500)
    return s
@hv(1000, 600)
def motuy():
    MO = lambda d: P(d, '#FBE3DF', DO, 4); O = lambda *q: ''.join(C(x, y, 5.5, '#5B1F1A', '#5B1F1A', 0) for x, y in q)
    def truoc(w, h, g): return P(f'M{-w},{h*.1} C{-w-6},{-h*.4} {-w*.9},{-h} 0,{-h} C{w*.9},{-h} {w+6},{-h*.4} {w},{h*.1} C{w},{h*.6} {w*.96},{h*.86} {w*.92},{h} ' + (f'L{-w*.92},{h}' if g == 'cua' else f'L0,{h*1.2} L{-w*.92},{h*.9}') + ' Z', '#FFFDF6', VIENR, 3.6) + P(f'M{-w*.6},{-h*.42} C{-w*.3},{-h*.2} {w*.3},{-h*.2} {w*.6},{-h*.42}', 'none', '#C9B48A', 2.6)
    p11 = truoc(62, 80, 'cua') + MO('M-26,28 L26,28 C22,4 10,-18 0,-26 C-10,-18 -22,4 -26,28 Z') + O((0, 2)); p13 = truoc(58, 78, 'nanh') + MO('M0,-30 C16,-30 18,34 0,36 C-18,34 -16,-30 0,-30 Z') + O((0, 2)); p41 = truoc(34, 76, 'cua') + MO('M0,-42 C12,-42 13,34 0,36 C-13,34 -12,-42 0,-42 Z') + O((0, 12), (0, -22))
    p14 = G('scale(.72)', cnho('14') + MO('M0,-72 C24,-72 26,66 2,68 C-22,66 -24,-72 0,-72 Z')) + O((0, -34), (1, 32)); p44 = G('scale(.8)', cnho('34') + MO('M4,-52 C26,-52 28,34 4,36 C-20,34 -18,-52 4,-52 Z')) + O((3, -8))
    p16 = G('translate(-172,-114) scale(.4)', r16() + P('M584,196 L436,222 C424,226 430,250 438,262 L456,400 C462,414 492,414 500,400 L592,214 C596,202 592,194 584,196 Z', '#FBE3DF', DO, 9)) + O((54, -30), (8, -20), (17, 40), (39, 0)); p46 = G('translate(182,-114) scale(-.4,.4)', r36() + P('M590,196 C602,240 598,330 584,372 L392,330 C376,320 376,254 392,246 Z', '#FBE3DF', DO, 9)) + O((-44, -28), (-42, 26), (18, 2))
    p47 = G('translate(182,-114) scale(-.4,.4)', matnhai([(300, 160), (360, 118), (430, 102), (500, 106), (580, 112), (642, 158), (650, 260), (634, 370), (596, 444), (520, 466), (454, 456), (380, 464), (312, 432), (284, 340), (282, 246)], {'gn': (560, 186, CHIU), 'xn': (384, 186, CHIU), 'gt': (552, 392, HUONG), 'xt': (384, 392, HUONG)}, [[(664, 288), (560, 286), (462, 288), (380, 290), (262, 290)], [(470, 84), (466, 180), (462, 288), (466, 380), (468, 486)]], [], [(462, 288)], []) + P('M596,200 C606,240 602,330 588,376 L390,350 C374,330 374,240 390,224 Z', '#FBE3DF', DO, 9)) + P('M-42,28 C-54,8 -52,-20 -36,-28 C-14,-36 10,-28 16,0', 'none', '#5B1F1A', 8)
    o = [('11', 'tam giác, đáy ở rìa cắn|1 ống', p11), ('13', 'bầu dục đứng|1 ống, dài nhất', p13), ('14', 'bầu dục ngoài – trong|thường 2 ống', p14), ('16', 'tam giác, chừa gờ chéo|3 ống và tìm MB2', p16), ('41', 'bầu dục đứng|1 ống, tìm ống trong', p41), ('44', 'bầu dục ngoài – trong|thường 1 ống', p44), ('46', 'hình thang, lệch gần|3 ống, có khi 4', p46), ('47', 'như răng 46|coi chừng ống chữ C', p47)]
    s = ''
    for i, (t, g, h) in enumerate(o):
        x, y = 128 + (i % 4) * 248, 116 + (i // 4) * 298; s += R(x - 116, y - 106, 232, 286, 10, '#F8FAFC', '#D5DEE7', 1.6) + G(f'translate({x},{y})', h) + T('Răng ' + t, x, y + 128, 20, XA, 700) + T(g, x, y + 152, 16.5, M, 500)
    return s
@hv(1000, 470)
def tile():
    r = {'1': (112, 148, 62), '2': (84, 124, 78), '3': (92, 140, 60)}
    s = R(20, 14, 960, 290, 10, '#F7DAD7', '#E9CFCB', 1.6) + P('M20,122 V24 Q20,14 30,14 H970 Q980,14 980,24 V122 C900,128 840,112 780,120 C740,128 260,128 220,120 C160,112 100,128 20,122 Z', NUOU, '#DB9A95', 2)
    x = 500; vt = []
    for k, (w, h, y) in (('1', r['1']), ('2', r['2']), ('3', r['3'])): vt.append((k, x + w / 2, w, h, y)); x += w - 1
    zen = []
    for k, cx, w, h, y in vt:
        for sg in (1, -1):
            zx = {'1': w * .08, '2': 0, '3': w * .1}[k]; g = lambda q, t: f'{q*w:.0f},{y+t*h:.0f}'; d = f'M{g(-.49,.5)} C{g(-.49,.26)} {g(-.36,.01)} {zx:.0f},{y} C{g(.38,.01)} {g(.48,.26)} {g(.49,.5)} '
            d += {'1': f'C{g(.5,.72)} {g(.48,.98)} {g(.36,1)} L{g(-.42,1)} C{g(-.49,.97)}', '2': f'C{g(.5,.72)} {g(.44,.97)} {g(.24,1)} L{g(-.34,1)} C{g(-.47,.97)}', '3': f'C{g(.49,.68)} {g(.36,.84)} {g(-.04,1)} C{g(-.36,.86)}'}[k] + f' {g(-.49,.72)} {g(-.49,.5)} Z'
            s += G(f'translate({1000 - cx if sg < 0 else cx:.1f},0) scale({sg},1)', P(d, '#FFFDF6', VIENR, 3)); X = cx + zx if sg > 0 else 1000 - cx - zx; zen.append((X, y, k))
    for X, y, k in zen: s += C(X, y, 5.5, DO, '#fff', 1.6)
    s += P('M500,30 V250', 'none', '#7B8794', 2, 'stroke-dasharray="7 6"') + P('M214,206 C330,236 670,236 786,206', 'none', XA, 3, 'stroke-dasharray="9 6"')
    for q in (('rộng', 0),): s += mt(444, 256, 394, 256, LU, 3, 8) + mt(444, 256, 496, 256, LU, 3, 8) + T('rộng', 445, 280, 17, LU, 700) + mt(560, 136, 560, 70, LU, 3, 8) + mt(560, 136, 560, 206, LU, 3, 8) + T('cao', 584, 142, 17, LU, 700)
    s += T('Răng cửa giữa: rộng = 75–80% cao', 40, 368, 19, LU, 700, 'start') + C(48, 396, 6, DO, '#fff', 1) + T('Điểm nướu cao nhất: răng 11, 13 hơi lệch xa; răng 12 ở giữa', 64, 402, 19, DO, 700, 'start') + T('Đường rìa cắn lượn theo môi dưới khi cười', 40, 436, 19, XA, 700, 'start')
    return s + T('Viền nướu răng 12 thấp hơn|răng 11 và 13 một chút', 800, 368, 18, M, 600) + T('Khe giữa hai góc cắn|rộng dần về phía xa', 800, 424, 18, M, 600)
if __name__ == '__main__':
    for n in sys.argv[1:] or HV:
        w, h, f = HV[n]; open('/tmp/hv.html', 'w').write(f'<meta charset=utf-8><style>{F}body{{margin:0;background:#fff}}svg{{display:block;font-family:BV}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{f()}</svg>')
        subprocess.run(['node', 'chup.js', '/tmp/hv.html', f'{RA}/{n}.png', str(w), str(h), '1.6'], cwd='/home/claude/work261', env={**os.environ, 'PLAYWRIGHT_BROWSERS_PATH': '/opt/pw-browsers'}, check=True); print(n)
