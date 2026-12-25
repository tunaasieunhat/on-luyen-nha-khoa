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
if __name__ == '__main__':
    for n in sys.argv[1:] or HV:
        w, h, f = HV[n]; open('/tmp/hv.html', 'w').write(f'<meta charset=utf-8><style>{F}body{{margin:0;background:#fff}}svg{{display:block;font-family:BV}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{f()}</svg>')
        subprocess.run(['node', 'chup.js', '/tmp/hv.html', f'{RA}/{n}.png', str(w), str(h), '1.6'], cwd='/home/claude/work261', env={**os.environ, 'PLAYWRIGHT_BROWSERS_PATH': '/opt/pw-browsers'}, check=True); print(n)
