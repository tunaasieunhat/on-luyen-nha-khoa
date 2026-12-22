# Bộ vẽ tạp chí "Vì Răng?": nhân vật người, nhân vật li ti, bối cảnh, bong bóng thoại tự xếp chỗ.
import math, html, os, random
from fontTools.ttLib import TTFont
D = os.path.dirname(os.path.abspath(__file__))
INK = '#1B1B3A'
XANH, CAM, SAN, VANG, BACHA, TIM = '#1F5EFF', '#FF7A1A', '#F2616B', '#FFC145', '#17B794', '#7A5AF8'
W, H = 1000, 1412

# ---------- đo chữ ----------
class Do:
    def __init__(s, ten):
        s.f = []
        for p in ('vietnamese', 'latin-ext', 'latin'):
            q = f'{D}/font/{ten.replace("*", p)}'
            if os.path.exists(q):
                f = TTFont(q); s.f.append((f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm))
    def w(s, t, size):
        r = 0
        for c in t:
            for cm, hm, u in reversed(s.f):
                if ord(c) in cm: r += hm[cm[ord(c)]][0] / u; break
            else: r += .55
        return r * size
TAY = Do('patrick-hand-*-400-normal.woff2')
TO = Do('bungee-*-400-normal.woff2')

def e(t): return html.escape(t, quote=False)
def tu(t):
    """'*nhấn* thường' -> [(từ, nhấn?)]"""
    ra, on = [], False
    for w in t.split(' '):
        a = w.startswith('*'); w2 = w[1:] if a else w
        if a: on = True
        b = w2.endswith('*') or ('*' in w2)
        dau = ''
        if b:
            i = w2.rindex('*'); dau = w2[i+1:]; w2 = w2[:i]
        ra.append((w2 + dau, on))
        if b: on = False
    return ra
def goi(ws, size, rong):
    ds, cur, cw = [], [], 0; sp = TAY.w(' ', size)
    for w in ws:
        x = TAY.w(w[0], size) * (1.03 if w[1] else 1)
        if cur and cw + sp + x > rong: ds.append((cur, cw)); cur, cw = [], 0
        cw += (sp if cur else 0) + x; cur.append(w)
    if cur: ds.append((cur, cw))
    return ds
def can(ws, size, n):
    lo, hi = max(TAY.w(w[0], size) for w in ws) * 1.04, sum(TAY.w(w[0] + ' ', size) for w in ws) * 1.04 + 2
    if len(goi(ws, size, lo)) < n: return goi(ws, size, lo)
    for _ in range(18):
        m = (lo + hi) / 2
        if len(goi(ws, size, m)) <= n: hi = m
        else: lo = m
    return goi(ws, size, hi)
def dong(ds, cx, y0, size, mau=INK, lh=1.12, nhan='#D6351F', neo='middle'):
    s = ''
    for i, (ln, _) in enumerate(ds):
        y = y0 + i * size * lh; t = ''
        for j, (w, k) in enumerate(ln):
            sp = ' ' if j else ''
            t += (f'{sp}<tspan fill="{nhan}" stroke="{nhan}" stroke-width=".9">{e(w)}</tspan>' if k else e(sp + w))
        s += f'<text x="{cx:.1f}" y="{y:.1f}" class="tay" font-size="{size}" fill="{mau}" text-anchor="{neo}" xml:space="preserve">{t}</text>'
    return s

# ---------- hình cơ bản ----------
def P(d, f='none', k=INK, sw=5, them=''): return f'<path d="{d}" fill="{f}" stroke="{k}" stroke-width="{sw:.2f}" stroke-linejoin="round" stroke-linecap="round" {them}/>'
def C(x, y, r, f='none', k=INK, sw=5, them=''): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" stroke="{k}" stroke-width="{sw:.2f}" {them}/>'
def E(x, y, a, b, f='none', k=INK, sw=5, them=''): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}" fill="{f}" stroke="{k}" stroke-width="{sw:.2f}" {them}/>'
def R(x, y, w, h, r=0, f='none', k=INK, sw=5, them=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{f}" stroke="{k}" stroke-width="{sw:.2f}" {them}/>'
def G(t, s): return f'<g transform="{t}">{s}</g>'
def T(t, x, y, size=30, f=INK, cls='tay', neo='middle', them=''): return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" font-size="{size}" fill="{f}" text-anchor="{neo}" {them}>{e(t)}</text>'
K0 = 'none'

# ---------- khuôn mặt ----------
def mat_ve(loai, sw, da, dx=30, y=5, may=None, k=INK):
    s = ''
    for i in (-1, 1):
        x = i * dx
        if loai in ('thuong', 'gian', 'lolang'):
            s += E(x, y, 8, 12, k, K0, 0) + C(x - 3, y - 5, 3.2, '#fff', K0, 0)
        elif loai == 'lap':
            s += E(x, y, 13, 17, k, K0, 0) + C(x - 4, y - 6, 5.5, '#fff', K0, 0) + C(x + 5, y + 7, 2.8, '#fff', K0, 0)
        elif loai == 'to': s += E(x, y, 15, 18, '#fff', k, sw * .75) + C(x, y + 1, 7, k, K0, 0) + C(x - 2.5, y - 2, 2.4, '#fff', K0, 0)
        elif loai == 'soc': s += C(x, y, 19, '#fff', k, sw * .8) + C(x, y, 4, k, K0, 0)
        elif loai == 'liec': s += E(x, y, 14, 15, '#fff', k, sw * .75) + C(x + 7, y + 1, 6.5, k, K0, 0)
        elif loai == 'cuoi': s += P(f'M{x-13},{y+5} Q{x},{y-14} {x+13},{y+5}', K0, k, sw)
        elif loai == 'nham': s += P(f'M{x-13},{y-2} Q{x},{y+11} {x+13},{y-2}', K0, k, sw)
        elif loai == 'xiet': s += P(f'M{x+i*11},{y-11} L{x-i*9},{y} L{x+i*11},{y+11}', K0, k, sw)
        elif loai == 'lim':
            s += E(x, y, 14, 14, '#fff', k, sw * .75) + C(x, y + 4, 6.5, k, K0, 0)
            s += P(f'M{x-15},{y+1} A15,15 0 0 1 {x+15},{y+1} Z', da, k, sw * .75)
        elif loai == 'chong':
            s += P(f'M{x},{y} m0,0 q5,-5 7,1 q0,9 -9,8 q-11,-3 -8,-13 q6,-12 18,-6', K0, k, sw * .7)
    m = may or {'gian': 'xeo', 'lolang': 'lo', 'soc': 'cao', 'to': 'cao', 'xiet': 'lo', 'chong': 'lo', 'lim': 'phang'}.get(loai, 'cong')
    for i in (-1, 1):
        x = i * dx
        if m == 'cong': s += P(f'M{x-13},{y-24} Q{x},{y-32} {x+13},{y-24}', K0, k, sw)
        elif m == 'cao': s += P(f'M{x-13},{y-32} Q{x},{y-43} {x+13},{y-32}', K0, k, sw)
        elif m == 'phang': s += P(f'M{x-14},{y-23} L{x+14},{y-23}', K0, k, sw * 1.2)
        elif m == 'xeo': s += P(f'M{x+i*15},{y-31} L{x-i*12},{y-18}', K0, k, sw * 1.3)
        elif m == 'lo': s += P(f'M{x+i*15},{y-20} L{x-i*10},{y-31}', K0, k, sw)
    return s
def mieng_ve(loai, sw, y=42, r=1.0, k=INK):
    do, luoi = '#8E1F33', '#FF7C86'
    q = lambda v: v * r
    if loai == 'cuoi': return P(f'M{-q(17)},{y-3} Q0,{y+q(15)} {q(17)},{y-3}', K0, k, sw)
    if loai == 'cuoito':
        return (P(f'M{-q(24)},{y-8} Q0,{y-2} {q(24)},{y-8} Q{q(20)},{y+q(24)} 0,{y+q(25)} Q{-q(20)},{y+q(24)} {-q(24)},{y-8} Z', do, k, sw)
              + P(f'M{-q(19)},{y-4} Q0,{y+1} {q(19)},{y-4} L{q(17)},{y+4} Q0,{y+9} {-q(17)},{y+4} Z', '#fff', K0, 0) + E(0, y + q(17), q(11), q(5.5), luoi, K0, 0))
    if loai == 'noi': return P(f'M{-q(14)},{y-5} Q0,{y-9} {q(14)},{y-5} Q{q(13)},{y+q(15)} 0,{y+q(15)} Q{-q(13)},{y+q(15)} {-q(14)},{y-5} Z', do, k, sw) + E(0, y + q(9), q(7), q(4), luoi, K0, 0)
    if loai == 'o': return E(0, y + 2, q(9), q(11), do, k, sw)
    if loai == 'hela':
        return (P(f'M{-q(27)},{y-10} Q0,{y-20} {q(27)},{y-10} Q{q(32)},{y+q(34)} 0,{y+q(36)} Q{-q(32)},{y+q(34)} {-q(27)},{y-10} Z', do, k, sw)
              + P(f'M{-q(22)},{y-8} Q0,{y-15} {q(22)},{y-8} L{q(20)},{y+1} Q0,{y-4} {-q(20)},{y+1} Z', '#fff', K0, 0) + E(0, y + q(24), q(15), q(8), luoi, K0, 0))
    if loai == 'ngang': return P(f'M{-q(14)},{y+2} L{q(14)},{y+2}', K0, k, sw)
    if loai == 'meo': return P(f'M{-q(20)},{y+4} q{q(5)},{-q(9)} {q(10)},0 t{q(10)},0 t{q(10)},0 t{q(10)},0', K0, k, sw)
    if loai == 'mim': return P(f'M{-q(15)},{y+8} Q0,{y-6} {q(15)},{y+8}', K0, k, sw)
    if loai == 'nhech': return P(f'M{-q(15)},{y+3} Q{q(4)},{y+q(9)} {q(17)},{y-6}', K0, k, sw)
    if loai == 'nghien':
        s = R(-q(22), y - 7, q(44), q(20), 7, '#fff', k, sw)
        for i in (-11, 0, 11): s += P(f'M{q(i)},{y-6} V{y+q(12)}', K0, k, sw * .5)
        return s + P(f'M{-q(21)},{y+q(3)} H{q(21)}', K0, k, sw * .5)
    return ''
def them_ve(ds, sw, da='#F88'):
    s = ''
    for t in ds:
        if t == 'mohoi': s += P('M66,-46 q-13,20 0,27 q13,-7 0,-27 Z', '#7FD0FF', INK, sw * .7)
        elif t == 'do': s += E(-47, 27, 12, 7, '#FF8D8D', K0, 0, 'opacity=".65"') + E(47, 27, 12, 7, '#FF8D8D', K0, 0, 'opacity=".65"')
        elif t == 'tuc': s += G('translate(58,-58)', P('M-12,-3 q9,0 9,-9 M12,-3 q-9,0 -9,-9 M-12,5 q9,0 9,9 M12,5 q-9,0 -9,9', K0, '#E0322B', sw * 1.1))
        elif t == 'khoc': s += P('M-38,18 q-8,22 -4,40 h12 q0,-22 2,-38 Z M38,18 q8,22 4,40 h-12 q0,-22 -2,-38 Z', '#7FD0FF', INK, sw * .5)
        elif t == 'nhoi': s += G('translate(70,38)', P('M0,-6 L26,-24 L20,-6 L42,-10 L16,16 L20,0 Z', VANG, INK, sw * .7))
        elif t == 'uthe': s += P('M-26,-46 v26 M-14,-50 v26 M14,-50 v26 M26,-46 v26', K0, '#5B62A8', sw * .6, 'opacity=".7"')
    return s

# ---------- đồ cầm tay ----------
def do_ve(ten, sw):
    if ten == 'trada':
        return (P('M-26,-52 L26,-52 L20,34 Q0,42 -20,34 Z', '#fff', INK, sw, 'fill-opacity=".85"') + P('M-24,-30 L24,-30 L20,33 Q0,40 -20,33 Z', '#D98A3A', K0, 0)
              + G('rotate(14)', R(-16, -30, 20, 20, 4, '#EAF8FF', INK, sw * .6)) + G('rotate(-12)', R(-4, -8, 20, 20, 4, '#EAF8FF', INK, sw * .6)) + P('M8,-40 L22,-88 L36,-92', K0, INK, 10 + sw) + P('M8,-40 L22,-88 L36,-92', K0, SAN, 7)
              + P('M-26,-52 L26,-52 L20,34 Q0,42 -20,34 Z', K0, INK, sw))
    if ten == 'den':
        return (P('M-10,30 L12,30 L8,-14 L-12,-14 Z', '#fff', INK, sw) + P('M-22,-44 L46,-40 L46,-18 L-20,-12 Q-32,-28 -22,-44 Z', '#fff', INK, sw) + P('M46,-38 Q82,-42 92,-22', K0, INK, 15 + sw)
              + P('M46,-38 Q82,-42 92,-22', K0, '#9FB4C8', 13) + E(93, -18, 9, 6, '#5EC1FF', INK, sw * .8) + E(62, -36, 10, 32, CAM, INK, sw, 'fill-opacity=".85"') + C(4, -29, 5, XANH, K0, 0))
    if ten == 'xit':
        return P('M-8,34 L10,34 L12,-22 L-10,-22 Z', '#C8D3E0', INK, sw) + P('M0,-22 L6,-44 L52,-60 L64,-50', K0, INK, 13 + sw) + P('M0,-22 L6,-44 L52,-60 L64,-50', K0, '#EEF3F8', 10) + C(-3, -10, 5, XANH, INK, sw * .5) + C(6, -10, 5, SAN, INK, sw * .5)
    if ten == 'guong': return P('M0,30 L0,-46', K0, INK, 9 + sw) + P('M0,30 L0,-46', K0, '#C8D3E0', 8) + C(4, -62, 19, '#D7F1FF', INK, sw) + P('M-4,-68 l10,-6', K0, '#fff', 4)
    if ten == 'giaycan': return P('M0,26 L0,-30 M8,26 L4,-30', K0, INK, 5) + G('rotate(-8 0 -40)', R(-6, -52, 74, 20, 2, '#2B3FBF', INK, sw * .7))
    if ten == 'banhmi': return G('rotate(-24)', E(12, -16, 62, 25, '#E9A44C', INK, sw) + P('M-28,-24 l12,14 M0,-34 l12,16 M28,-32 l12,14', K0, '#B9722A', sw) + P('M-44,-8 Q10,14 66,-10', K0, '#5DBB4E', 9))
    if ten == 'phone': return R(-17, -44, 34, 66, 7, INK, INK, sw) + R(-12, -36, 24, 46, 2, '#BDE6FF', K0, 0)
    if ten == 'co': return P('M0,30 L0,-38', K0, INK, 9) + P('M0,30 L0,-38', K0, BACHA, 5) + C(0, -44, 8, '#fff', INK, sw * .7)
    if ten == 'bong': return P('M-6,26 L-2,-26 M10,26 L4,-26', K0, INK, 5) + C(1, -34, 13, '#fff', INK, sw * .8) + P('M-6,-36 q5,-6 9,0', K0, '#AAB', 3)
    if ten == 'so': return G('rotate(-6)', R(-34, -48, 68, 84, 5, '#fff', INK, sw) + R(-14, -56, 28, 14, 4, SAN, INK, sw * .7) + P('M-22,-26 h44 M-22,-12 h44 M-22,2 h30 M-22,16 h38', K0, '#9AA3C0', 4))
    if ten == 'phim': return G('rotate(6)', R(-36, -52, 72, 56, 5, '#1C2436', INK, sw) + P('M-20,-40 h16 v14 l-3,18 l-4,-14 l-4,14 l-4,-18 Z M4,-40 h16 v14 l-3,18 l-4,-14 l-4,14 l-4,-18 Z', '#C9D6E8', K0, 0))
    if ten == 'giaybac': return P('M-26,-34 L22,-42 L30,0 L-18,10 Z', '#D9DEE8', INK, sw) + P('M-20,-26 L18,-10 M4,-38 L-10,6 M22,-34 L-2,0', K0, '#9AA7BB', 3)
    if ten == 'kem': return P('M-14,30 L14,30 L8,-30 L-8,-30 Z', '#fff', INK, sw) + R(-9, -42, 18, 13, 3, SAN, INK, sw * .8) + P('M-9,10 h18 M-8,-4 h16', K0, BACHA, 6)
    if ten == 'loa': return P('M-8,-24 L44,-52 L44,12 L-8,-12 Z', CAM, INK, sw) + R(-24, -26, 18, 18, 4, '#fff', INK, sw)
    if ten == 'che': return P('M-34,-20 H34 Q30,24 0,26 Q-30,24 -34,-20 Z', '#fff', INK, sw) + E(0, -20, 34, 9, '#7B3F2A', INK, sw * .8) + C(-10, -22, 6, '#F6D9E6', K0, 0) + C(9, -20, 6, '#BFE8B0', K0, 0)
    return ''

# ---------- người ----------
DA = dict(nga='#FFDDBE', men='#F2C08F', tuy='#FFD3AE', bay='#E3A676', tu='#EDBB8E', ship='#E8B083')
TAYCU = {  # (tay trái, tay phải) theo hệ toạ độ người, gốc ở giữa đầu
 'xuoi': ((-92, 232), (92, 232)), 'chong': ((-60, 214), (60, 214)), 'dang': ((-150, 118), (150, 118)), 'nhun': ((-142, 86), (142, 86)),
 'chi': ((-92, 232), (104, 34)), 'chingang': ((-92, 232), (176, 116)), 'chixuong': ((-92, 232), (140, 210)), 'omma': ((-92, 232), (66, 54)), 'omma2': ((-68, 52), (68, 52)),
 'omdau': ((-88, -34), (88, -34)), 'cam': ((-92, 232), (100, 150)), 'cam2': ((-34, 190), (40, 190)), 'gio': ((-92, 232), (118, 20)), 'dua': ((-92, 232), (150, 130)),
 'khoanh': ((40, 178), (-40, 192)), 'suynghi': ((-20, 196), (28, 84)), 'gio2': ((-122, -10), (122, -10)), 'uong': ((-92, 232), (34, 96)), 'an': ((-92, 232), (52, 78)), 'cui': ((-20, 214), (30, 214)), 'nam': ((-60, 200), (60, 200))}
def ik(S, Hh, ben, a=68, b=66):
    dx, dy = Hh[0] - S[0], Hh[1] - S[1]; d = math.hypot(dx, dy) or 1
    if d > a + b - 1: Hh = (S[0] + dx / d * (a + b - 1), S[1] + dy / d * (a + b - 1)); dx, dy = Hh[0] - S[0], Hh[1] - S[1]; d = a + b - 1
    c = max(-1, min(1, (a * a + d * d - b * b) / (2 * a * d))); g = math.atan2(dy, dx); t = math.acos(c)
    ds = [(S[0] + a * math.cos(g + q), S[1] + a * math.sin(g + q)) for q in (t, -t)]
    E1 = min(ds, key=lambda p: p[0] * -ben - (p[1] - S[1]) * .15)
    return E1, Hh
def nguoi(ten, x, y, s=1.0, mat='thuong', mieng='cuoi', tay='xuoi', lat=False, ngh=0, do=None, do2=None, chan=False, them=(), gang=False, may=None, khau=False, ngoi=False):
    sw = 5 / max(s, .35) if s < 1.3 else 5 / s * 1.15
    da = DA[ten]; o = ''
    beo = 1.24 if ten == 'bay' else 1.06 if ten in ('men', 'ship') else 1.0
    ao = dict(nga='#35C2A5', men='#3D6BE8', tuy='#FFFFFF', bay='#FFC93C', tu='#9A6BD8', ship='#FF7A1A')[ten]
    day = 262 if chan else 460
    # tóc sau
    if ten == 'nga': o += C(0, -104, 34, '#3A2A4D', INK, sw) + P('M-88,-6 C-98,-84 -50,-104 0,-104 C50,-104 98,-84 88,-6 C92,40 86,66 70,76 L-70,76 C-86,66 -92,40 -88,-6 Z', '#3A2A4D', INK, sw)
    if ten == 'tuy': o += P('M-90,-10 C-104,-90 -52,-112 0,-112 C52,-112 104,-90 90,-10 C96,20 112,52 98,92 C84,110 64,100 58,86 L-58,86 C-64,100 -84,110 -98,92 C-112,52 -96,20 -90,-10 Z', '#7A2E3A', INK, sw)
    if ten == 'tu': o += C(0, 66, 40, '#2A2333', INK, sw) + P('M-82,0 C-90,-80 -46,-92 0,-92 C46,-92 90,-80 82,0 L70,50 L-70,50 Z', '#2A2333', INK, sw)
    # chân
    if chan:
        qu = dict(nga='#279A84', men='#2F54BC', tuy='#3B3F63', bay='#6C8AA8', tu='#2B2B40', ship='#34507A')[ten]
        for i in (-1, 1): o += P(f'M{i*6},{250} L{i*8*beo},{352} L{i*52*beo},{352} L{i*70*beo},{250} Z', qu, INK, sw) + P(f'M{i*4},{372} Q{i*4},{350} {i*28*beo},{350} Q{i*68*beo},{350} {i*70*beo},{372} Z', '#fff' if ten != 'bay' else '#8B5A3C', INK, sw)
    # thân
    o += R(-20, 62, 40, 48, 8, da, INK, sw)
    if ten == 'bay':
        o += P(f'M-52,92 C-86,98 -104,118 -108,150 C-120,200 -118,240 -106,{day} L106,{day} C118,240 120,200 108,150 C104,118 86,98 52,92 Q0,116 -52,92 Z', ao, INK, sw)
        for a, b in ((-70, 150), (-40, 214), (52, 160), (76, 224), (-86, 236), (18, 250), (-62, 300), (50, 310)):
            if b < day: o += G(f'translate({a},{b})', ''.join(E(9 * math.cos(q * 1.2566), 9 * math.sin(q * 1.2566), 6, 6, '#F2564B', K0, 0) for q in range(5)) + C(0, 0, 4, '#fff', K0, 0))
        o += P(f'M0,112 L0,{day}', K0, INK, sw * .7) + P('M-26,92 L0,122 L26,92', da, INK, sw)
    else:
        a = beo
        o += P(f'M{-46*a},92 C{-72*a},98 {-82*a},112 {-84*a},140 L{-78*a},{day} L{78*a},{day} L{84*a},140 C{82*a},112 {72*a},98 {46*a},92 Q0,112 {-46*a},92 Z', ao, INK, sw)
        if ten in ('nga', 'men'):
            o += P('M-27,90 L0,130 L27,90', da, INK, sw) + R(24, 156, 36, 34, 4, 'rgba(255,255,255,.28)', INK, sw * .6) + P('M34,148 v22 M44,146 v22', K0, '#fff' if ten == 'nga' else VANG, 5)
        elif ten == 'tuy':
            o += P(f'M-24,90 L0,150 L24,90 Z', '#FF6F61', INK, sw) + P(f'M-14,90 L0,112 L14,90', da, INK, sw * .8) + P(f'M-26,90 L-44,118 L-22,132 L0,{170} L0,{day} M26,90 L44,118 L22,132 L0,170', K0, INK, sw) + R(28, 176, 34, 32, 4, '#fff', INK, sw * .7) + P('M36,170 v18', K0, XANH, 5) + P('M46,168 v20', K0, SAN, 5)
        elif ten == 'tu':
            o += P(f'M-20,92 L0,112 L20,92 M0,112 V{day}', K0, INK, sw * .8) + ''.join(C(0, q, 4, '#fff', INK, sw * .5) for q in range(136, min(day, 330), 34))
        elif ten == 'ship':
            o += P(f'M-22,90 L0,120 L22,90 M0,120 V{day}', K0, INK, sw) + P(f'M-84,176 H84', K0, '#fff', 12) + P(f'M-86,168 H86 M-86,184 H86', K0, INK, sw * .5)
    # đầu
    if ten == 'men': dau = 'M-76,-14 C-80,-76 -44,-92 0,-92 C44,-92 80,-76 76,-14 C76,34 62,66 34,80 Q0,90 -34,80 C-62,66 -76,34 -76,-14 Z'
    elif ten == 'bay': dau = 'M-80,-8 C-82,-70 -44,-88 0,-88 C44,-88 82,-70 80,-8 C94,40 70,88 0,90 C-70,88 -94,40 -80,-8 Z'
    else: dau = 'M-76,-8 C-80,-72 -42,-88 0,-88 C42,-88 80,-72 76,-8 C76,44 48,82 0,84 C-48,82 -76,44 -76,-8 Z'
    tai = C(-78, 10, 14, da, INK, sw) + C(78, 10, 14, da, INK, sw)
    o += tai + P(dau, da, INK, sw)
    if ten == 'tuy': o += C(-80, 34, 7, '#fff', INK, sw * .7) + C(80, 34, 7, '#fff', INK, sw * .7)
    # mặt
    ym = 42
    if ten == 'bay': ym = 58
    o += mat_ve(mat, sw, da, 30, 5, may) + P('M-5,24 q5,6 10,0', K0, INK, sw * .75)
    if ten != 'bay': o += them_ve(('do',), sw) if ten in ('nga', 'tuy', 'tu') and 'do' not in them else ''
    if khau: o += P('M-62,18 Q0,2 62,18 Q58,70 0,76 Q-58,70 -62,18 Z', '#BFE4FF', INK, sw) + P('M-40,34 Q0,24 40,34 M-40,48 Q0,40 40,48', K0, '#7FB4DA', sw * .6)
    else: o += mieng_ve(mieng, sw, ym, 1.12 if ten == 'bay' else 1)
    if ten == 'bay' and not khau: o += P('M0,34 C-14,24 -34,30 -46,46 C-32,46 -14,50 0,44 C14,50 32,46 46,46 C34,30 14,24 0,34 Z', '#2A2333', INK, sw * .6)
    # tóc trước
    if ten == 'nga': o += P('M-80,0 C-84,-60 -50,-92 0,-92 C50,-92 84,-60 80,0 C72,-22 66,-34 58,-42 C40,-34 26,-40 14,-52 C2,-36 -26,-30 -46,-36 C-62,-32 -72,-18 -80,0 Z', '#3A2A4D', INK, sw) + G('translate(50,-58) rotate(18) scale(.62)', P('M-16,-14 C-20,-28 -6,-28 0,-22 C6,-28 20,-28 16,-14 C14,-2 12,12 7,14 C3,14 4,2 0,2 C-4,2 -3,14 -7,14 C-12,12 -14,-2 -16,-14 Z', '#fff', INK, sw))
    if ten == 'men': o += P('M-82,-8 C-92,-50 -84,-74 -62,-86 L-66,-112 L-38,-98 L-28,-126 L-4,-102 L18,-128 L30,-100 L58,-112 L60,-86 C84,-72 92,-48 82,-8 C78,-28 72,-40 62,-48 L44,-34 L30,-52 L10,-36 L-8,-54 L-28,-36 L-46,-50 C-66,-42 -76,-28 -82,-8 Z', '#22304F', INK, sw)
    if ten == 'tuy':
        o += P('M-82,4 C-90,-62 -52,-96 6,-94 C58,-94 90,-62 82,4 C76,-22 66,-42 40,-52 C10,-30 -40,-30 -64,-38 C-74,-26 -78,-12 -82,4 Z', '#7A2E3A', INK, sw)
        o += P('M-78,-62 Q0,-92 78,-62', K0, INK, 13) + P('M-78,-62 Q0,-92 78,-62', K0, '#3B3F63', 7) + ''.join(G(f'translate({i*24},-78)', R(-14, -15, 28, 26, 6, '#C8D3E0', INK, sw * .8) + C(0, -3, 7, '#8FE0FF', INK, sw * .6)) for i in (-1, 1))
    if ten == 'bay': o += P('M-80,6 C-98,0 -98,-44 -76,-52 C-72,-34 -74,-14 -80,6 Z M80,6 C98,0 98,-44 76,-52 C72,-34 74,-14 80,6 Z', '#73738A', INK, sw) + P('M-20,-84 q6,-22 20,-18 M0,-86 q8,-16 20,-10', K0, INK, sw * .8) + P('M-46,-66 q12,-10 24,-10', K0, '#fff', 6, 'opacity=".6"')
    if ten == 'tu': o += P('M-78,-4 C-80,-50 -44,-62 0,-70 C44,-62 80,-50 78,-4 C66,-36 34,-46 0,-52 C-34,-46 -66,-36 -78,-4 Z', '#2A2333', INK, sw) + P('M-150,-34 L0,-138 L150,-34 Q0,-6 -150,-34 Z', '#F3DFA6', INK, sw) + P('M-100,-52 Q0,-34 100,-52 M-54,-84 Q0,-74 54,-84', K0, '#C9A95C', sw * .7)
    if ten == 'ship': o += P('M-80,-30 C-82,-84 -44,-100 0,-100 C44,-100 82,-84 80,-30 Z', '#2B3A67', INK, sw) + P('M-20,-36 Q50,-52 118,-26 Q80,-16 -20,-24 Z', '#1D294C', INK, sw)
    o += them_ve(them, sw)
    # tay
    tl, tp = TAYCU[tay] if isinstance(tay, str) else tay
    vai = 66 * (1.3 if ten == 'bay' else beo)
    dai = ten in ('tuy', 'tu', 'ship')
    for ben, hh, dv in ((-1, tl, do2), (1, tp, do)):
        S = (ben * vai, 128); El, hh = ik(S, hh, ben)
        d1 = f'M{S[0]:.1f},{S[1]:.1f} L{El[0]:.1f},{El[1]:.1f} L{hh[0]:.1f},{hh[1]:.1f}'
        mgang = '#8CC9FF' if gang else da
        o += P(d1, K0, INK, 30 + sw * 2) + P(d1, K0, da, 30)
        if dai:
            q = .8; w1 = (El[0] + (hh[0] - El[0]) * q, El[1] + (hh[1] - El[1]) * q)
            d2 = f'M{S[0]:.1f},{S[1]:.1f} L{El[0]:.1f},{El[1]:.1f} L{w1[0]:.1f},{w1[1]:.1f}'
        else: w1 = (S[0] + (El[0] - S[0]) * .72, S[1] + (El[1] - S[1]) * .72); d2 = f'M{S[0]:.1f},{S[1]:.1f} L{w1[0]:.1f},{w1[1]:.1f}'
        o += P(d2, K0, INK, 38 + sw * 2, 'style="stroke-linecap:butt"') + C(S[0], S[1], 19 + sw, INK, K0, 0) + P(d2, K0, ao, 38, 'style="stroke-linecap:butt"') + C(S[0], S[1], 19, ao, K0, 0)
        gx, gy = (El if dai else S); vx, vy = w1[0] - gx, w1[1] - gy; vl = math.hypot(vx, vy) or 1; nx, ny = -vy / vl * 21, vx / vl * 21
        o += P(f'M{w1[0]+nx:.1f},{w1[1]+ny:.1f} L{w1[0]-nx:.1f},{w1[1]-ny:.1f}', K0, INK, sw)
        n = math.atan2(hh[1] - El[1], hh[0] - El[0])
        if dv: o += G(f'translate({hh[0]:.1f},{hh[1]:.1f}) {"scale(-1,1)" if ben < 0 else ""}', do_ve(dv, sw))
        if tay in ('chi', 'chingang', 'chixuong') and ben == 1:
            fx, fy = hh[0] + 34 * math.cos(n), hh[1] + 34 * math.sin(n); d3 = f'M{hh[0]:.1f},{hh[1]:.1f} L{fx:.1f},{fy:.1f}'
            o += P(d3, K0, INK, 13 + sw * 2) + P(d3, K0, mgang, 13)
        o += C(hh[0], hh[1], 19, mgang, INK, sw) + P(f'M{hh[0]-7:.1f},{hh[1]-3:.1f} q7,5 13,0', K0, INK, sw * .55)
    f = -1 if lat else 1
    svg = G(f'translate({x:.1f},{y:.1f}) scale({f*s:.3f},{s:.3f}) rotate({ngh})', o)
    tren = -140 if ten in ('nga', 'tu') else -126 if ten == 'men' else -112
    return svg, dict(dau=(x - 96 * s, y + tren * s, x + 96 * s, y + 88 * s), mieng=(x, y + (ym + 4) * s))
