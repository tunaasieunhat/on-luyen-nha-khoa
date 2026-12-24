# Bộ vẽ tạp chí "Vì Răng?": nhân vật người, nhân vật li ti, bối cảnh, bong bóng thoại tự xếp chỗ.
import math, html, os, random, re
from fontTools.ttLib import TTFont
import net
from net import diu
D = os.path.dirname(os.path.abspath(__file__))
INK = '#1F171E'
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
            t += (f'{sp}<tspan stroke="{mau}" stroke-width="1.15">{e(w)}</tspan>' if k else e(sp + w))
        s += f'<text x="{cx:.1f}" y="{y:.1f}" class="tay" font-size="{size}" fill="{mau}" text-anchor="{neo}" xml:space="preserve">{t}</text>'
    return s

# ---------- hình cơ bản (nét cọ) ----------
K0 = 'none'
NHAT = [0]          # đang vẽ bối cảnh: nét mảnh, nhạt; số = mức pha trắng để nền lùi ra sau nhân vật
def P(d, f='none', k=INK, sw=5, them=''):
    f, k = diu(f), diu(k) if k != INK else INK; o = ''
    if NHAT[0]:
        if k == INK: k, sw = '#A2989D', sw * .6
        elif k != K0: k = mix_(k, '#FFFEFA', NHAT[0])
        if f != K0 and len(f) == 7: f = mix_(f, '#FFFEFA', NHAT[0])
    a = max(.45, min(1.5, .22 * sw)) if k != K0 else 1.0
    if 'dasharray' in them or 'linecap' in them or (f == K0 and sw >= 14):
        return f'<path d="{net.giua(d, a)}" fill="{f}" stroke="{k}" stroke-width="{sw:.2f}" stroke-linejoin="round" stroke-linecap="round" {them}/>'
    if f != K0: o += f'<path d="{net.giua(d, a)}" fill="{f}" {them}/>'
    if k != K0: o += f'<path d="{net.muc(d, sw, a)}" fill="{k}" {them if f == K0 else them if them.startswith("opacity") else ""}/>'
    return o
def _e(x, y, a, b): c = .5523; return f'M{x-a:.2f},{y:.2f} C{x-a:.2f},{y-b*c:.2f} {x-a*c:.2f},{y-b:.2f} {x:.2f},{y-b:.2f} C{x+a*c:.2f},{y-b:.2f} {x+a:.2f},{y-b*c:.2f} {x+a:.2f},{y:.2f} C{x+a:.2f},{y+b*c:.2f} {x+a*c:.2f},{y+b:.2f} {x:.2f},{y+b:.2f} C{x-a*c:.2f},{y+b:.2f} {x-a:.2f},{y+b*c:.2f} {x-a:.2f},{y:.2f} Z'
def E(x, y, a, b, f='none', k=INK, sw=5, them=''): return P(_e(x, y, a, b), f, k, sw, them)
def C(x, y, r, f='none', k=INK, sw=5, them=''):
    if k == K0 and r < 5: return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{diu(f)}" {them}/>'
    return P(_e(x, y, r, r), f, k, sw, them)
def R(x, y, w, h, r=0, f='none', k=INK, sw=5, them=''):
    r = min(r, w / 2, h / 2)
    if r < 1: return P(f'M{x:.1f},{y:.1f} L{x+w:.1f},{y:.1f} L{x+w:.1f},{y+h:.1f} L{x:.1f},{y+h:.1f} Z', f, k, sw, them)
    q = r * .45; return P(f'M{x+r:.1f},{y:.1f} L{x+w-r:.1f},{y:.1f} C{x+w-q:.1f},{y:.1f} {x+w:.1f},{y+q:.1f} {x+w:.1f},{y+r:.1f} L{x+w:.1f},{y+h-r:.1f} C{x+w:.1f},{y+h-q:.1f} {x+w-q:.1f},{y+h:.1f} {x+w-r:.1f},{y+h:.1f} L{x+r:.1f},{y+h:.1f} C{x+q:.1f},{y+h:.1f} {x:.1f},{y+h-q:.1f} {x:.1f},{y+h-r:.1f} L{x:.1f},{y+r:.1f} C{x:.1f},{y+q:.1f} {x+q:.1f},{y:.1f} {x+r:.1f},{y:.1f} Z', f, k, sw, them)
def G(t, s): return f'<g transform="{t}">{s}</g>'
def T(t, x, y, size=30, f=INK, cls='tay', neo='middle', them=''): return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" font-size="{size}" fill="{diu(f) if f != INK else INK}" text-anchor="{neo}" {them}>{e(t)}</text>'

# ---------- khuôn mặt ----------
def mat_ve(loai, sw, da, dx=30, y=5, may=None, k=INK, ox=0, xa=1.0, day=1.0):
    s = ''
    for i in (-1, 1):
        x = 0; t = f'translate({ox+i*dx:.1f},{y}) scale({xa if i > 0 else 1:.2f},1)'; o = ''
        mi = P('M-13,-3 C-8,-15 6,-17 13,-6', K0, k, sw * 1.35)
        if loai in ('thuong', 'gian', 'lolang'): o = E(1, 3, 6.6, 10, k, K0, 0) + C(-1.4, -1.5, 2.6, '#fff', K0, 0) + mi
        elif loai == 'lap': o = E(1, 3, 9.5, 13, k, K0, 0) + C(-2.5, -3, 4, '#fff', K0, 0) + C(4, 8, 2.1, '#fff', K0, 0) + P('M-15,-4 C-9,-19 8,-21 15,-7', K0, k, sw * 1.35)
        elif loai == 'to': o = E(0, 1, 14, 16, '#fff', k, sw * .7) + E(1.5, 2, 6.2, 7.5, k, K0, 0) + C(-.5, -1, 2, '#fff', K0, 0) + P('M-15,-5 C-9,-19 8,-19 15,-6', K0, k, sw * 1.2)
        elif loai == 'soc': o = E(0, 0, 16, 18, '#fff', k, sw * .75) + C(1, 1, 3.6, k, K0, 0)
        elif loai == 'liec': o = E(0, 1, 13.5, 13.5, '#fff', k, sw * .65) + E(6.5, 2, 5.6, 7.2, k, K0, 0) + P('M-15,-3 C-9,-15 8,-16 15,-5', K0, k, sw * 1.25)
        elif loai == 'cuoi': o = P('M-14,5 C-8,-9 7,-10 14,4', K0, k, sw * 1.25)
        elif loai == 'nham': o = P('M-14,-1 C-7,10 7,10 14,-2', K0, k, sw * 1.2)
        elif loai == 'xiet': o = P(f'M{i*12},{-11} C{i*4},{-6} {-i*4},{-3} {-i*10},{1} C{-i*3},{4} {i*5},{7} {i*12},{12}', K0, k, sw * 1.15)
        elif loai == 'lim': o = P('M-9,0 C-8,13 9,13 10,0 Z', k, K0, 0) + C(-2, 3, 1.9, '#fff', K0, 0) + P('M-15,0 C-6,-3 8,-3 15,-1', K0, k, sw * 1.45) + P('M-11,-9 C-4,-12 5,-12 11,-10', K0, k, sw * .55)
        elif loai == 'chong': o = P('M0,0 q5,-5 7,1 q0,9 -9,8 q-11,-3 -8,-13 q6,-12 18,-6', K0, k, sw * .7)
        s += G(t, o)
    m = may or {'gian': 'xeo', 'lolang': 'lo', 'soc': 'cao', 'to': 'cao', 'xiet': 'lo', 'chong': 'lo', 'lim': 'phang'}.get(loai, 'cong'); b = sw * 1.35 * day
    for i in (-1, 1):
        x = ox + i * dx; w = 14 * (xa if i > 0 else 1)
        if m == 'cong': s += P(f'M{x-w},{y-23} C{x-w*.4},{y-32} {x+w*.5},{y-32} {x+w},{y-25}', K0, k, b)
        elif m == 'cao': s += P(f'M{x-w},{y-31} C{x-w*.4},{y-43} {x+w*.5},{y-43} {x+w},{y-33}', K0, k, b)
        elif m == 'phang': s += P(f'M{x-w},{y-22+i*2} C{x-w*.3},{y-25+i} {x+w*.4},{y-25-i} {x+w},{y-22-i*2}', K0, k, b)
        elif m == 'xeo': s += P(f'M{x+i*w*1.05},{y-32} C{x+i*w*.4},{y-30} {x-i*w*.4},{y-25} {x-i*w*.9},{y-17}', K0, k, b * 1.1)
        elif m == 'lo': s += P(f'M{x+i*w*1.05},{y-20} C{x+i*w*.4},{y-26} {x-i*w*.3},{y-31} {x-i*w*.8},{y-32}', K0, k, b)
    return s
def mieng_ve(loai, sw, y=42, r=1.0, k=INK):
    do, luoi = '#8A3B42', '#E39A96'; q = lambda v: v * r
    if loai == 'cuoi': return P(f'M{-q(16)},{y-3} C{-q(8)},{y+q(8)} {q(9)},{y+q(9)} {q(18)},{y-5}', K0, k, sw * 1.05) + P(f'M{q(17)},{y-9} q4,3 3,8', K0, k, sw * .6)
    if loai in ('nieng', 'niengnoi'):   # miệng đeo mắc cài
        m = mieng_ve('cuoito', sw, y, r, k) if loai == 'nieng' else P(f'M{-q(17)},{y-6} C{-q(6)},{y-9} {q(8)},{y-9} {q(19)},{y-8} C{q(20)},{y+q(9)} {q(10)},{y+q(18)} {q(1)},{y+q(18)} C{-q(10)},{y+q(18)} {-q(18)},{y+q(8)} {-q(17)},{y-6} Z', do, k, sw) + P(f'M{-q(13)},{y-4} C{-q(5)},{y-6} {q(8)},{y-6} {q(15)},{y-5} L{q(14)},{y+4} C{q(6)},{y+5} {-q(5)},{y+5} {-q(12)},{y+4} Z', '#fff', K0, 0) + E(q(1), y + q(13), q(8), q(3.6), luoi, K0, 0)
        d = 2 if loai == 'nieng' else 0; xs = (-12, -3, 7, 15) if loai == 'nieng' else (-9, -1, 7)
        return m + P(f'M{q(xs[0]-3)},{y+d+.4} C{q(-3)},{y+d+1.6} {q(7)},{y+d+.6} {q(xs[-1]+3)},{y+d-1.4}', K0, '#6F8296', sw * .42) + ''.join(R(q(x) - 2.9, y + d - 2.5 - (i * .5 if loai == 'nieng' else 0), 5.8, 5.6, 1.2, '#9FB2C4', '#46505E', sw * .3) for i, x in enumerate(xs))
    if loai == 'cuoito':
        return (P(f'M{-q(22)},{y-7} C{-q(10)},{y-3} {q(12)},{y-4} {q(24)},{y-10} C{q(24)},{y+q(12)} {q(12)},{y+q(24)} {q(1)},{y+q(24)} C{-q(12)},{y+q(24)} {-q(21)},{y+q(10)} {-q(22)},{y-7} Z', do, k, sw)
              + P(f'M{-q(17)},{y-3} C{-q(7)},{y} {q(10)},{y-1} {q(19)},{y-5} L{q(17)},{y+3} C{q(8)},{y+7} {-q(7)},{y+7} {-q(15)},{y+5} Z', '#fff', K0, 0) + E(q(1), y + q(17), q(10), q(5), luoi, K0, 0))
    if loai == 'noi': return P(f'M{-q(12)},{y-4} C{-q(4)},{y-8} {q(6)},{y-8} {q(14)},{y-6} C{q(14)},{y+q(8)} {q(7)},{y+q(15)} {q(1)},{y+q(15)} C{-q(7)},{y+q(15)} {-q(12)},{y+q(7)} {-q(12)},{y-4} Z', do, k, sw) + E(q(1), y + q(9), q(6.5), q(3.8), luoi, K0, 0)
    if loai == 'o': return E(q(1), y + 2, q(8), q(10.5), do, k, sw)
    if loai == 'hela':
        return (P(f'M{-q(25)},{y-9} C{-q(12)},{y-18} {q(12)},{y-19} {q(28)},{y-11} C{q(33)},{y+q(18)} {q(18)},{y+q(35)} {q(2)},{y+q(35)} C{-q(18)},{y+q(35)} {-q(31)},{y+q(16)} {-q(25)},{y-9} Z', do, k, sw)
              + P(f'M{-q(20)},{y-8} C{-q(9)},{y-14} {q(11)},{y-14} {q(23)},{y-9} L{q(21)},{y} C{q(8)},{y-4} {-q(9)},{y-4} {-q(19)},{y+1} Z', '#fff', K0, 0) + E(q(1), y + q(24), q(15), q(8), luoi, K0, 0))
    if loai == 'ngang': return P(f'M{-q(13)},{y+2} C{-q(4)},{y} {q(6)},{y+3} {q(15)},{y+1}', K0, k, sw * 1.05)
    if loai == 'meo': return P(f'M{-q(19)},{y+4} q{q(5)},{-q(9)} {q(10)},0 t{q(10)},0 t{q(10)},0 t{q(8)},-1', K0, k, sw)
    if loai == 'mim': return P(f'M{-q(14)},{y+8} C{-q(6)},{y-3} {q(8)},{y-4} {q(16)},{y+7}', K0, k, sw * 1.05)
    if loai == 'nhech': return P(f'M{-q(13)},{y+4} C{q(0)},{y+q(7)} {q(10)},{y+3} {q(19)},{y-8}', K0, k, sw * 1.1) + P(f'M{q(18)},{y-13} q4,3 3,7', K0, k, sw * .6)
    if loai == 'nghien':
        s = P(f'M{-q(20)},{y-7} C{-q(6)},{y-10} {q(10)},{y-10} {q(22)},{y-8} C{q(24)},{y+q(5)} {q(20)},{y+q(12)} {q(18)},{y+q(12)} C{q(4)},{y+q(15)} {-q(8)},{y+q(15)} {-q(18)},{y+q(12)} C{-q(22)},{y+q(6)} {-q(22)},{y-2} {-q(20)},{y-7} Z', '#fff', k, sw)
        for i in (-10, 1, 12): s += P(f'M{q(i)},{y-6} V{y+q(12)}', K0, k, sw * .45)
        return s + P(f'M{-q(19)},{y+q(3)} H{q(21)}', K0, k, sw * .45)
    return ''
def them_ve(ds, sw, da='#F88', ox=0):
    s = ''
    for t in ds:
        if t == 'mohoi': s += P('M70,-50 C62,-36 56,-26 66,-22 C78,-20 78,-34 70,-50 Z', '#A9D6EA', INK, sw * .6)
        elif t == 'do':
            for x in (ox - 42, ox + 43): s += E(x, 28, 11 if x < 40 else 8, 6.5, '#E58F87', K0, 0, 'opacity=".38"') + P(f'M{x-6},31 l4,-8 M{x+1},31 l4,-8', K0, '#C4736E', sw * .5)
        elif t == 'tuc': s += G('translate(56,-62) scale(.95)', P('M-12,-3 q9,0 9,-9 M12,-3 q-9,0 -9,-9 M-12,5 q9,0 9,9 M12,5 q-9,0 -9,9', K0, '#B8433A', sw * 1.1))
        elif t == 'khoc': s += ''.join(P(f'M{ox+a},18 C{ox+a-6},30 {ox+a-9},44 {ox+a-2},50 C{ox+a+8},50 {ox+a+8},34 {ox+a},18 Z', '#A9D6EA', INK, sw * .5) for a in (-30, 34))
        elif t == 'nhoi': s += G('translate(76,40)', P('M0,-6 L26,-24 L20,-6 L42,-10 L16,16 L20,0 Z', '#F0C75E', INK, sw * .7))
        elif t.startswith('sung'): m = (t.split(':') + [''])[1] or '#E6B48A'; k = 1.2 if t.endswith(':to') else 1.0; s += P(f'M-54,2 C{-82*k:.0f},{2/k:.0f} {-104*k:.0f},38 {-84*k:.0f},{66*k:.0f} C{-70*k:.0f},{86*k:.0f} -36,{84*k:.0f} -18,{74*k:.0f} C-4,56 -10,18 -54,2 Z', m, K0, 0) + P(f'M-60,2 C{-84*k:.0f},{4/k:.0f} {-104*k:.0f},38 {-84*k:.0f},{66*k:.0f} C{-70*k:.0f},{86*k:.0f} -36,{84*k:.0f} -18,{76*k:.0f}', K0, INK, sw) + E(-54, 40, 17, 11, '#E58F87', K0, 0, 'opacity=".5"') + P('M-72,28 q-3,10 2,20', K0, '#fff', 5, 'opacity=".6"')
        elif t == 'kinhden': s += P(f'M{ox-54},-10 L{ox-6},-10 C{ox-6},18 {ox-14},28 {ox-30},28 C{ox-46},28 {ox-54},16 {ox-54},-10 Z M{ox+6},-10 L{ox+50},-10 C{ox+50},16 {ox+42},28 {ox+28},28 C{ox+14},28 {ox+6},18 {ox+6},-10 Z', '#2A2833', INK, sw) + P(f'M{ox-8},-6 h16 M{ox-54},-6 L-72,-12', K0, INK, sw) + P(f'M{ox-44},-2 l12,14 M{ox+16},-2 l12,14', K0, '#8D8A9C', sw * .7)
        elif t == 'gon': s += R(ox - 18, 42, 34, 17, 6, '#FFFFFF', INK, sw * .8) + P(f'M{ox-10},47 v8 M{ox-1},47 v8 M{ox+8},47 v8', K0, '#C9C2C6', sw * .4)
        elif t.startswith('botkem'): m = (t.split(':') + ['#FFFFFF'])[1]; s += ''.join(C(ox + q, w, r, m, INK, sw * .7) for q, w, r in ((-24, 46, 11), (30, 44, 12), (-10, 60, 13), (18, 62, 12), (4, 74, 10))) + ''.join(C(ox + q, w, r, m, K0, 0) for q, w, r in ((-24, 46, 9), (30, 44, 10), (-10, 60, 11), (18, 62, 10), (4, 74, 8), (2, 54, 12)))
        elif t == 'uthe': s += P('M-26,-50 v24 M-14,-54 v24 M14,-54 v24 M26,-50 v24', K0, '#7D7AA0', sw * .6)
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
    if ten == 'tk': return P('M-9,36 C-14,10 -10,-16 -2,-34 L16,-30 C12,-10 12,12 9,36 Z', '#DDE5EC', INK, sw) + P('M-2,-34 L4,-62 L46,-74 L50,-60 L18,-48 L16,-30 Z', '#F4F7FA', INK, sw) + P('M42,-62 l4,24', K0, INK, 6) + P('M-9,20 h18 M-10,10 h19', K0, '#8296A6', 3.4)
    if ten == 'sap': return R(-34, -62, 68, 74, 8, '#D9747A', INK, sw) + P('M-18,-62 C-14,-46 14,-46 18,-62 M-22,-30 C-8,-20 10,-22 22,-32', K0, '#A94A54', sw * .8)
    if ten == 'dao': return P('M-5,34 L-4,-20 L6,-20 L7,34 Z', '#8A5E3B', INK, sw) + P('M-3,-20 C-10,-44 -4,-60 6,-68 C10,-52 10,-36 5,-20 Z', '#E9F0F5', INK, sw)
    if ten == 'chen': return P('M-46,-30 H46 C44,8 24,28 0,28 C-24,28 -44,8 -46,-30 Z', '#6FA8D6', INK, sw) + E(0, -30, 46, 11, '#F2B8C2', INK, sw * .9) + P('M10,-32 L40,-84', K0, INK, 12 + sw) + P('M10,-32 L40,-84', K0, '#F4F0E6', 11)
    if ten == 'khaylay': return P('M-44,-14 C-46,-58 46,-58 44,-14 L30,-8 C28,-34 -28,-34 -30,-8 Z', '#F2B8C2', INK, sw) + P('M-48,-10 C-50,-70 50,-70 48,-10', K0, '#8296A6', sw * 1.3) + P('M-8,-44 L-6,30 L8,30 L8,-44 Z', '#C8D3E0', INK, sw)
    if ten == 'mauham': return P('M-44,24 L-38,-16 C-34,-56 34,-56 38,-16 L44,24 Z', '#F1DFA6', INK, sw) + ''.join(P(_e(34 * math.cos(q), -14 + 28 * math.sin(q), 9, 10), '#FFF6D8', INK, sw * .7) for q in [math.pi * (1 + i / 6) for i in range(7)])
    if ten == 'kepde': return P('M-26,-34 C-34,-66 -10,-78 0,-78 C10,-78 34,-66 26,-34 L14,-34 C16,-52 10,-60 0,-60 C-10,-60 -16,-52 -14,-34 Z', '#C8D3E0', INK, sw) + P('M-34,-36 h24 l-4,12 h-18 Z M34,-36 h-24 l4,12 h18 Z', '#C8D3E0', INK, sw)
    if ten == 'chich': return P('M-10,26 L10,26 L8,-34 L-8,-34 Z', '#E9F0F5', INK, sw) + P('M-6,14 L6,14 L5,-28 L-5,-28 Z', '#A9DCCB', K0, 0) + P('M0,-34 V-86', K0, INK, 3.4) + P('M-5,-34 h10 v-9 h-10 Z', '#E5853F', INK, sw * .7) + P('M0,26 v16 M-14,44 h28', K0, INK, sw * 1.4) + P('M-20,20 h40', K0, INK, sw * 1.3)
    if ten == 'cao': return P('M-6,36 L-4,-26 L6,-26 L7,36 Z', '#C8D3E0', INK, sw) + P('M1,-26 C0,-44 16,-46 14,-60 C12,-70 0,-72 -8,-66', K0, INK, 5.5) + P('M-7,18 h14 M-7,8 h13 M-6,-2 h12', K0, '#8296A6', 3)
    if ten == 'kemnho': return P('M-16,40 C-22,10 -12,-8 0,-18 C12,-8 24,10 18,40', K0, INK, 11 + sw) + P('M-16,40 C-22,10 -12,-8 0,-18 C12,-8 24,10 18,40', K0, '#C8D3E0', 9) + P('M-4,-14 C-20,-30 -16,-52 -6,-62 L0,-44 L8,-62 C18,-52 20,-30 6,-14 Z', '#C8D3E0', INK, sw) + C(0, -20, 6, '#8296A6', INK, sw * .7)
    if ten == 'tram': return P('M0,-10 V-74', K0, INK, 4) + P('M-3,-60 l6,-5 M-3,-48 l6,-5 M-3,-36 l6,-5 M-3,-24 l6,-5', K0, INK, 2.6) + R(-10, -12, 20, 40, 7, '#D9574E', INK, sw) + P('M-9,0 h18 M-9,9 h18', K0, '#fff', 2.6) + R(-8, -24, 16, 9, 3, '#5E86C9', INK, sw * .6)
    if ten == 'hurang': return R(-32, -54, 64, 78, 12, '#EAF4F8', INK, sw) + R(-28, -72, 56, 20, 5, '#D9747A', INK, sw) + ''.join(G(f'translate({a},{b}) rotate({c}) scale(.17)', P('M-84,-46 C-88,-96 -44,-102 -20,-86 C-6,-78 6,-78 20,-86 C44,-102 88,-96 84,-46 C82,-14 72,10 66,34 C60,70 54,112 38,116 C22,118 22,60 0,56 C-22,60 -22,118 -38,116 C-54,112 -60,70 -66,34 C-72,10 -82,-14 -84,-46 Z', '#FFF6E0', INK, 16)) for a, b, c in ((-14, 4, 20), (13, 6, -30), (-2, -20, 70), (18, -24, 10), (-19, -28, -14)))
    if ten == 'gau': return C(-20, -66, 11, '#B98560', INK, sw) + C(20, -66, 11, '#B98560', INK, sw) + E(0, 2, 28, 32, '#C99668', INK, sw) + C(0, -44, 30, '#C99668', INK, sw) + E(0, -34, 14, 11, '#F1DCC0', INK, sw * .7) + C(-10, -50, 3.6, INK, K0, 0) + C(10, -50, 3.6, INK, K0, 0) + C(0, -39, 3.4, INK, K0, 0) + E(0, 6, 14, 17, '#F1DCC0', K0, 0) + E(-28, -2, 9, 13, '#B98560', INK, sw) + E(28, -2, 9, 13, '#B98560', INK, sw)
    if ten == 'dongho': return C(0, -28, 32, '#fff', INK, sw * 1.2) + P('M0,-28 V-48 M0,-28 L14,-20', K0, INK, sw) + R(-7, -72, 14, 12, 3, '#C8D3E0', INK, sw)
    if ten == 'rangnho': return G('translate(0,-30) scale(.36)', P('M-84,-46 C-88,-96 -44,-102 -20,-86 C-6,-78 6,-78 20,-86 C44,-102 88,-96 84,-46 C82,-14 72,10 66,34 C60,70 54,112 38,116 C22,118 22,60 0,56 C-22,60 -22,118 -38,116 C-54,112 -60,70 -66,34 C-72,10 -82,-14 -84,-46 Z', '#FFF9EA', INK, sw * 2.4))
    if ten == 'gang': return P('M-34,40 L-34,-16 C-52,-32 -48,-52 -34,-46 L-22,-30 L-24,-66 C-22,-78 -8,-78 -6,-66 L-4,-38 L0,-72 C4,-82 18,-80 17,-68 L14,-36 L24,-60 C30,-68 42,-62 39,-52 L26,-4 L26,40 Z', '#A9CBDD', INK, sw) + P('M-34,26 H26', K0, INK, sw * .8)
    if ten == 'trasua': return P('M-26,-44 L26,-44 L19,36 Q0,42 -19,36 Z', '#D9B48C', INK, sw) + ''.join(C(x, y, 5, '#4A2F27', K0, 0) for x, y in ((-10, 28), (0, 31), (10, 28), (-6, 19), (6, 19), (13, 18), (-13, 17))) + R(-30, -54, 60, 13, 5, '#fff', INK, sw * .9) + P('M4,-52 L12,-96', K0, INK, 11 + sw) + P('M4,-52 L12,-96', K0, '#7FB69F', 10) + R(-17, -26, 32, 18, 5, '#fff', K0, 0)
    if ten == 'chuom': return P('M-36,-40 C-20,-50 20,-50 36,-40 C46,-22 46,6 36,22 C20,32 -20,32 -36,22 C-46,6 -46,-22 -36,-40 Z', '#8CC3E6', INK, sw) + G('translate(0,-9) scale(.72)', ''.join(G(f'rotate({q})', P('M0,0 V-34 M-9,-26 L0,-17 L9,-26', K0, '#fff', 6)) for q in range(0, 360, 60)))
    if ten == 'thuocla': return G('rotate(24)', R(-4, -46, 10, 52, 3, '#fff', INK, sw * .8) + R(-4, -8, 10, 16, 3, '#E09A4B', INK, sw * .8) + C(1, -47, 5, '#E5532F', K0, 0)) + P('M22,-52 C12,-66 32,-74 20,-92', K0, '#A9A3A8', sw * .8)
    if ten == 'khomuc': return P('M-24,-60 C-6,-74 8,-74 26,-60 L16,4 C22,14 18,26 12,34 M16,4 L-12,4 C-20,16 -16,26 -10,34 M2,6 V38', '#D79A62', INK, sw) + P('M-24,-60 C-6,-74 8,-74 26,-60 L16,6 L-12,6 Z', '#D79A62', INK, sw) + P('M-8,-50 q8,-6 18,0 M-6,-30 h16', K0, '#A9683A', sw * .7)
    if ten == 'dui': return G('rotate(28)', P('M-6,34 L-5,-6 L7,-6 L8,34 C16,38 12,48 2,46 C-8,50 -14,40 -6,34 Z', '#F6EEDC', INK, sw) + P('M-28,-34 C-32,-66 34,-70 32,-32 C30,-10 14,0 2,0 C-12,0 -26,-12 -28,-34 Z', '#A8553A', INK, sw) + P('M-14,-40 q12,-14 28,-8', K0, '#D98A62', sw))
    if ten == 'veso': return G('rotate(-8)', R(-46, -46, 92, 52, 5, '#F6D9A0', INK, sw) + R(-38, -38, 30, 36, 3, '#E58F87', K0, 0) + f'<text x="18" y="-14" class="to" font-size="19" fill="{INK}" text-anchor="middle">4545</text>' + P('M-2,-34 h38 M-2,-4 h38', K0, '#B07A3E', 3))
    if ten == 'bchai': return G('rotate(-12)', P('M-6,40 C-10,10 -8,-30 -5,-86 C-2,-94 8,-94 10,-86 C10,-30 12,10 8,40 Z', '#5BA7A0', INK, sw) + R(9, -88, 20, 36, 3, '#FFFFFF', INK, sw * .8) + P('M12,-79 h15 M12,-70 h15 M12,-61 h15', K0, '#9CC9E6', 3.4))
    if ten == 'bchaimau': return G('rotate(-12)', P('M-6,40 C-10,10 -8,-30 -5,-86 C-2,-94 8,-94 10,-86 C10,-30 12,10 8,40 Z', '#5BA7A0', INK, sw) + R(9, -88, 20, 36, 3, '#FFFFFF', INK, sw * .8) + P('M12,-79 h15 M12,-70 h15 M12,-61 h15', K0, '#E88A92', 3.8) + P('M30,-48 C24,-38 22,-30 29,-27 C37,-27 38,-36 30,-48 Z', '#D9574E', INK, sw * .6))
    if ten == 'tdo': return P('M-5,38 L-4,-22 L6,-22 L7,38 Z', '#C8D3E0', INK, sw) + P('M1,-22 L2,-46 L22,-84', K0, INK, 9) + P('M1,-22 L2,-46 L22,-84', K0, '#E9F0F5', 4) + P('M7,-60 l9,5 M12,-69 l9,5', K0, INK, 5) + P('M-6,20 h13 M-6,10 h13', K0, '#8296A6', 3)
    if ten == 'kemque': return P('M-5,42 L-4,-6 L6,-6 L7,42 Z', '#E3B98A', INK, sw) + P('M-28,-6 C-30,-52 -26,-86 2,-86 C30,-86 34,-52 32,-6 Z', '#F6B8C6', INK, sw) + P('M-28,-34 C-14,-22 14,-46 32,-30 L31,-60 C28,-80 18,-86 2,-86 C-22,-86 -28,-62 -28,-34 Z', '#8B5E4A', INK, sw * .8) + P('M-12,-66 q4,-8 12,-9', K0, '#C99A80', 5)
    if ten == 'maycao': return P('M-9,42 L-8,-28 L10,-28 L11,42 Z', '#F4F7FA', INK, sw) + P('M-8,10 h18 M-8,0 h18', K0, '#5BA7A0', 5) + P('M1,-28 C-2,-46 20,-50 20,-66 C20,-74 12,-76 8,-72', K0, INK, 7.5) + P('M1,-28 C-2,-46 20,-50 20,-66', K0, '#D5DCE5', 3.4) + P('M26,-74 l10,-6 M28,-64 l12,2', K0, '#6FA8D6', 4)
    if ten == 'cluoi': return P('M-4,40 L-3,-20 L6,-20 L7,40 Z', '#F2A65A', INK, sw) + P('M1,-20 C-34,-30 -32,-80 2,-80 C36,-80 38,-30 2,-20', K0, INK, 9 + sw * .6) + P('M1,-20 C-34,-30 -32,-80 2,-80 C36,-80 38,-30 2,-20', K0, '#F2A65A', 6)
    if ten == 'maydo': return R(-26, -50, 54, 78, 12, '#5E86C9', INK, sw) + R(-18, -40, 38, 30, 4, '#E6F2DC', INK, sw * .7) + f'<text x="1" y="-17" class="tay" font-size="24" fill="{INK}" text-anchor="middle">11,2</text>' + C(-8, 6, 6, '#fff', INK, sw * .6) + C(12, 6, 6, '#fff', INK, sw * .6) + R(-6, 28, 14, 16, 2, '#fff', INK, sw * .7)
    if ten == 'chinha': return P('M-34,-30 L-10,-4 L16,-34', K0, INK, 4) + R(-22, -6, 42, 40, 9, '#7FB69F', INK, sw) + R(-14, 4, 26, 16, 4, '#fff', K0, 0)
    if ten == 'cayrang': return G('translate(0,-34) rotate(-10) scale(.44)', P('M-36,-72 C-30,-84 30,-84 36,-72 C41,-32 36,0 25,20 C20,60 10,104 0,108 C-10,104 -20,60 -25,20 C-36,0 -41,-32 -36,-72 Z', '#FFF9EA', INK, sw * 2))
    if ten == 'hamgia': return G('translate(0,-34)', P('M-58,-8 C-60,-40 -30,-54 0,-54 C30,-54 60,-40 58,-8 C46,-18 26,-22 0,-22 C-26,-22 -46,-18 -58,-8 Z', '#E98B96', INK, sw) + ''.join(P(f'M{-54+i*18},{-10-13*math.sin((i+.5)*math.pi/6):.0f} q-1,{22 if i in (2,3) else 18} 9,{23 if i in (2,3) else 19} q10,-1 9,{-23 if i in (2,3) else -19} Z', '#FFFDF6', INK, sw * .7) for i in range(6)) + P('M-40,-34 C-24,-44 -8,-46 6,-46', K0, '#F8C4C9', 5))
    if ten == 'lyham': return G('translate(6,-34)', P('M-40,-66 L40,-66 L34,34 Q0,44 -34,34 Z', '#EAF6FB', INK, sw) + P('M-37,-40 L37,-40 L32,32 Q0,40 -32,32 Z', '#BFE3F2', K0, 0) + G('translate(0,8) scale(.52)', do_ve('hamgia', sw * 1.5)) + P('M-37,-40 H37', K0, '#7FB5CF', sw * .7) + C(18, -20, 4, '#fff', K0, 0) + C(-20, 18, 3.4, '#fff', K0, 0) + P('M-40,-66 L40,-66 L34,34 Q0,44 -34,34 Z', K0, INK, sw))
    if ten == 'implant': return G('translate(2,-34) scale(.62)', P('M-30,-86 C-34,-104 -18,-110 0,-106 C18,-110 34,-104 30,-86 C32,-66 26,-54 20,-48 L-20,-48 C-26,-54 -32,-66 -30,-86 Z', '#FFFDF6', INK, sw * 1.5) + P('M-14,-48 L14,-48 L18,-28 L-18,-28 Z', '#D5DCE5', INK, sw * 1.4) + P('M-24,-28 L24,-28 L24,-10 L18,-4 L24,4 L17,10 L22,18 L15,24 L20,32 L13,38 L17,46 L10,52 L12,60 Q0,72 -12,60 L-10,52 L-17,46 L-13,38 L-20,32 L-15,24 L-22,18 L-17,10 L-24,4 L-18,-4 L-24,-10 Z', '#AEBBC9', INK, sw * 1.4) + P('M-10,-20 V44', K0, '#E4EAF0', 6))
    if ten == 'lich': return G('rotate(-5)', R(-42, -74, 84, 88, 6, '#fff', INK, sw) + R(-42, -74, 84, 22, 5, '#D9574E', INK, sw) + ''.join(R(-33 + (i % 4) * 18, -44 + (i // 4) * 18, 12, 12, 2, '#E9E1D2' if i > 2 else '#F3B6B0', K0, 0) for i in range(12)) + P('M-32,-43 l10,10 m0,-10 l-10,10 M-14,-43 l10,10 m0,-10 l-10,10 M4,-43 l10,10 m0,-10 l-10,10', K0, '#C8402F', 3) + P('M-22,-82 v14 M22,-82 v14', K0, INK, sw * 1.3))
    if ten == 'keodan': return G('rotate(12)', P('M-20,34 L20,34 L15,-40 L-15,-40 Z', '#F7D9A0', INK, sw) + R(-9, -56, 18, 17, 3, '#5B8F96', INK, sw * .8) + P('M-14,2 h28 M-15,14 h30', K0, '#C8402F', 5) + R(-23, 32, 46, 9, 3, '#E9B65E', INK, sw * .8))
    if ten == 'tuavit': return P('M-9,38 L-9,-10 C-9,-18 11,-18 11,-10 L11,38 Z', '#D9574E', INK, sw) + P('M-3,34 V-6 M5,34 V-6', K0, '#8F2F2A', 3) + P('M1,-16 V-74', K0, INK, 8 + sw * .5) + P('M1,-16 V-74', K0, '#D5DCE5', 5) + P('M-5,-74 L7,-74 L4,-86 L-2,-86 Z', '#D5DCE5', INK, sw * .7)
    if ten == 'thuocx': return G('rotate(-6)', R(-34, -52, 68, 66, 6, '#EAF4F8', INK, sw) + R(-34, -52, 68, 20, 5, '#6C8FC4', INK, sw * .8) + P('M-22,-20 h44 M-22,-8 h30', K0, '#8296A6', 4) + G('translate(16,4) scale(.34)', P('M-52,-18 C-70,-44 -34,-60 -22,-38 C-6,-26 8,-26 22,-38 C36,-60 70,-44 52,-18 C70,8 36,24 22,2 C8,-10 -6,-10 -22,2 C-36,24 -70,8 -52,-18 Z', '#FFF6E0', INK, sw * 2)))
    if ten == 'socc': return G('rotate(-7)', R(-40, -70, 80, 96, 7, '#E39A55', INK, sw) + R(-40, -70, 16, 96, 5, '#B86F35', INK, sw * .7) + R(-16, -58, 46, 20, 4, '#fff', INK, sw * .6) + ''.join(R(-16 + i * 17, -28 + j * 19, 12, 13, 2, '#fff', INK, sw * .55) for i in range(3) for j in range(2)) + P('M-14,-22 l4,5 l7,-10', K0, '#3F9A6C', 4) + P('M-8,-48 h30', K0, '#8296A6', 4))
    if ten == 'bien': return P('M0,44 V-24', K0, INK, 11 + sw) + P('M0,44 V-24', K0, '#B98560', 10) + G('rotate(-4 0 -60)', R(-92, -104, 184, 82, 8, '#FFF6DC', INK, sw) + T('CẦN NGƯỜI', 0, -70, 27, INK, 'tua') + T('HÁ MIỆNG', 0, -38, 27, '#C8402F', 'tua'))
    if ten == 'khaydc': return P('M-72,-6 H72 L60,16 H-60 Z', '#D5DEE7', INK, sw) + P('M-46,-6 L-34,-48 M-8,-6 L-2,-52 M26,-6 L30,-44', K0, INK, 7 + sw * .6) + P('M-46,-6 L-34,-48 M-8,-6 L-2,-52 M26,-6 L30,-44', K0, '#EEF3F8', 6) + C(-30, -58, 13, '#D7F1FF', INK, sw * .8) + P('M-2,-52 q4,-18 16,-10 M30,-44 l12,-14 M24,-44 l-6,-16', K0, INK, 5)
    if ten == 'khay': return G('translate(0,-32)', P('M-50,12 C-58,-34 -30,-52 0,-52 C30,-52 58,-34 50,12 C44,24 34,22 31,12 C26,24 16,22 14,10 C10,20 -8,20 -12,10 C-16,22 -26,24 -31,12 C-34,22 -44,24 -50,12 Z', '#D3ECF5', INK, sw, 'fill-opacity=".9"') + P('M-34,-22 C-22,-34 -8,-36 6,-36 M-31,12 C-31,0 -29,-8 -26,-12 M-12,10 V-8 M14,10 V-8 M31,12 C31,0 29,-8 26,-12', K0, '#7FB5CF', sw * .7))
    if ten == 'hopkhay': return R(-44, -44, 88, 54, 14, '#8C6BB1', INK, sw) + P('M-44,-18 H44', K0, INK, sw * .8) + R(-9, -24, 18, 12, 4, '#F6EEDC', INK, sw * .7) + P('M-30,-36 q8,-4 18,-4', K0, '#C9B4E0', 5)
    if ten == 'thung': return R(-52, -66, 104, 78, 5, '#D7A66B', INK, sw) + P('M-52,-40 H52 M0,-66 V-40', K0, INK, sw * .7) + R(-10, -66, 20, 27, 0, '#F1DFB2', INK, sw * .6) + R(-40, -30, 46, 26, 3, '#fff', INK, sw * .6) + P('M-34,-22 h30 M-34,-13 h22', K0, '#8296A6', 3) + P('M22,-22 l8,-8 l8,8 M30,-30 v20', K0, INK, 4)
    if ten == 'raucau': return E(0, 12, 60, 14, '#F4F7FA', INK, sw) + ''.join(P(f'M{x-13},{8} C{x-17},{-14} {x-13},{-30} {x},{-30} C{x+13},{-30} {x+17},{-14} {x+13},{8} Z', c, INK, sw * .8) + P(f'M{x-7},-16 q2,-7 7,-8', K0, '#fff', 3) for x, c in ((-32, '#F2A0AE'), (0, '#9AD3B8'), (32, '#F4CF7A')))
    if ten == 'mia': return G('rotate(10)', P('M-10,44 L-8,-96 L8,-96 L10,44 Z', '#9DBB6A', INK, sw) + P('M-9,8 h19 M-9,-28 h18 M-8,-62 h16', K0, INK, sw * .9) + P('M-2,36 V14 M-2,-34 V-56', K0, '#C9DDA0', 4))
    if ten == 'dua': return P('M-10,34 L18,-70 M2,34 L34,-66', K0, INK, 7 + sw) + P('M-10,34 L18,-70 M2,34 L34,-66', K0, '#C58F5E', 6.5)
    return ''

# ---------- người (góc 3/4, quay về bên phải) ----------
DA = dict(nga='#F9D8BD', men='#E6B48A', tuy='#F6CDAC', bay='#CF9568', tu='#DDA57C', ship='#D79F72', be='#F9D8BD', tam='#D9A986')
AO = dict(nga='#5FB79C', men='#5E86C9', tuy='#FFFFFF', bay='#EDB23F', tu='#A67CC0', ship='#E5853F', be='#F2A08E', tam='#8E7A52')
TOC = dict(nga='#46323F', men='#2F3550', tuy='#8A4338', bay='#8F8885', tu='#382C34', ship='#382C34', be='#4A3540', tam='#D8D3CF')
def dung(h): return h  # màu nhân vật đã dịu sẵn
TAYCU = {
 'xuoi': ((-104, 246), (100, 246)), 'chong': ((-70, 222), (70, 222)), 'dang': ((-160, 130), (164, 118)), 'nhun': ((-142, 92), (142, 84)),
 'chi': ((-104, 246), (116, 26)), 'chingang': ((-104, 246), (178, 122)), 'chixuong': ((-104, 246), (146, 214)), 'omma': ((-104, 246), (66, 62)), 'omma2': ((-74, 56), (76, 58)),
 'omdau': ((-86, -40), (88, -40)), 'cam': ((-104, 246), (108, 156)), 'cam2': ((-30, 196), (40, 196)), 'gio': ((-104, 246), (124, 16)), 'dua': ((-104, 246), (158, 136)),
 'khoanh': ((46, 184), (-46, 200)), 'suynghi': ((-16, 204), (34, 98)), 'gio2': ((-122, -8), (124, -14)), 'uong': ((-104, 246), (44, 104)), 'an': ((-104, 246), (58, 84)), 'cui': ((-20, 214), (30, 214)), 'nam': ((-60, 200), (60, 200))}
KIEUTAY = {'xuoi': 'tt', 'chong': 'nn', 'dang': 'xx', 'nhun': 'xx', 'chi': 'tc', 'chingang': 'tc', 'chixuong': 'tc', 'omma': 'tx', 'omma2': 'xx', 'omdau': 'xx', 'cam': 'tn', 'cam2': 'nn', 'gio': 'tx', 'dua': 'tn', 'khoanh': 'nn', 'suynghi': 'nn', 'gio2': 'xx', 'uong': 'tn', 'an': 'tn'}
BAN = {
 'n': ('M-6,-13 C6,-19 24,-19 30,-10 C35,-3 34,8 28,14 C18,20 4,18 -6,12 Z', 'M30,-5 C24,-5 20,-4 17,-3 M33,2 C26,2 21,2 18,3 M29,9 C24,9 20,9 17,8'),
 'x': ('M-6,-12 C4,-16 8,-17 12,-18 C11,-26 14,-34 19,-33 C24,-31 21,-23 21,-17 L38,-23 C44,-24 45,-17 40,-14 L27,-8 L46,-9 C52,-8 51,-1 46,-1 L28,1 L43,5 C48,7 46,13 41,12 L24,9 L34,16 C37,20 33,24 28,21 L12,14 C4,15 0,14 -6,12 Z', 'M8,-6 C12,-3 14,2 12,7'),
 'c': ('M-6,-13 C6,-18 16,-18 22,-15 L47,-18 C54,-17 54,-9 47,-8 L29,-5 C35,1 34,11 26,15 C16,20 4,18 -6,12 Z', 'M29,-4 C23,-4 20,-2 18,0 M32,4 C26,4 22,5 19,6'),
 't': ('M-6,-12 C6,-16 18,-15 28,-7 C36,0 41,10 37,15 C33,17 29,11 25,9 C27,15 22,21 17,17 C12,20 4,16 -6,12 Z', 'M26,-2 C28,2 28,6 25,9 M19,3 C21,8 20,13 17,17')}
def ik(S, Hh, ben, a=72, b=70):
    dx, dy = Hh[0] - S[0], Hh[1] - S[1]; d = math.hypot(dx, dy) or 1; z = min(1, max(.6, (d + 46) / 142)); a, b = a * z, b * z   # tay gập sát thì thu ngắn cho khỏi nhăn
    if d > a + b - 2: Hh = (S[0] + dx / d * (a + b - 2), S[1] + dy / d * (a + b - 2)); dx, dy = Hh[0] - S[0], Hh[1] - S[1]; d = a + b - 2
    c = max(-1, min(1, (a * a + d * d - b * b) / (2 * a * d))); g = math.atan2(dy, dx); t = math.acos(c)
    return min([(S[0] + a * math.cos(g + q), S[1] + a * math.sin(g + q)) for q in (t, -t)], key=lambda p: p[0] * -ben - (p[1] - S[1]) * .15), Hh
def canhtay(S, E1, Hh, w0, w1):
    """trả về hàm vẽ một đoạn cánh tay [t0, t1] với độ rộng cộng thêm"""
    B = (S[0] + (E1[0] - S[0]) * .98, S[1] + (E1[1] - S[1]) * .98); D_ = (Hh[0] + (E1[0] - Hh[0]) * .82, Hh[1] + (E1[1] - Hh[1]) * .82)
    def pt(t): u = 1 - t; return tuple(u**3 * S[k] + 3 * u * u * t * B[k] + 3 * u * t * t * D_[k] + t**3 * Hh[k] for k in (0, 1))
    def ve(t0, t1, them, mau, sw, vien=.0, chop=False):
        n = 16; tr, ph = [], []
        for i in range(n + 1):
            t = t0 + (t1 - t0) * i / n; a, b = pt(max(0, t - .02)), pt(min(1, t + .02)); l = math.dist(a, b) or 1; nx, ny = (b[1] - a[1]) / l, -(b[0] - a[0]) / l
            w = (w0 + (w1 - w0) * t + 2.2 * math.sin(max(0, t - .45) * 5.7)) / 2 + them; p = pt(t); tr.append((p[0] + nx * w, p[1] + ny * w)); ph.append((p[0] - nx * w, p[1] - ny * w))
        d = lambda q: 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in q); k0 = int(n * vien)
        s = P(d(tr) + ' L' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in ph[::-1]) + ' Z', mau, K0, 0) + P(d(tr[k0:]), K0, INK, sw) + P(d(ph[k0:]), K0, INK, sw)
        if chop: a, b = tr[-1], ph[-1]; c = ((a[0] + b[0]) / 2 + (pt(1)[0] - pt(.9)[0]) * .25, (a[1] + b[1]) / 2 + (pt(1)[1] - pt(.9)[1]) * .25); s += P(f'M{a[0]:.1f},{a[1]:.1f} Q{c[0]:.1f},{c[1]:.1f} {b[0]:.1f},{b[1]:.1f}', K0, INK, sw)
        return s
    return ve
DEM = [0]
_hinh = re.compile(r'<path d="([^"]*)" fill="([^"]*)"[^>]*/>|<circle[^>]*/>|<text.*?</text>')
def vien(o, sw, ngoai=.36, sang=7.0, mau='#FFFEFA'):
    """viền bóng: bao quanh cả hình một nét mực dày rồi một viền sáng, để nhân vật nổi khỏi nền"""
    v = _hinh.sub(lambda m: f'<path d="{m[1]}"/>' if m[2] and m[2] not in ('none', INK) and len(m[1]) > 90 else '', o); v = re.sub(r'<g[^>]*></g>', '', v)
    m = lambda c, w: f'<g fill="{c}" stroke="{c}" stroke-width="{w:.1f}" stroke-linejoin="round">{v}</g>'
    return (m(mau, sw * (1 + 2 * ngoai) + 2 * sang) if sang else '') + m(INK, sw * (1 + 2 * ngoai)) + o
def nguoi(ten, x, y, s=1.0, mat='thuong', mieng='cuoi', tay='xuoi', lat=False, ngh=None, do=None, do2=None, chan=False, them=(), gang=False, may=None, khau=False, ngoi=False):
    DEM[0] += 1; net.dat(DEM[0] * .37); sw = 5.3 / max(s, .4) if s < 1.3 else 5.3 / s * 1.2
    if ngh is None: ngh = round(3.2 * math.sin(DEM[0] * 2.4), 1) + (2 if mat in ('gian',) else 0)
    da, ao, toc = DA[ten], AO[ten], TOC[ten]; mda = mix_(da, '#8A4B45', .28); mao = mix_(ao, '#4A3A55', .22); o = ''; day = 268 if chan else 470; G_ = G
    nam = ten in ('men', 'bay', 'ship'); sx = 1.2 if ten == 'bay' else 1.08 if nam else .72 if ten == 'be' else .94
    # ----- tóc sau -----
    if ten == 'nga':
        o += P('M-52,-96 C-72,-104 -74,-134 -50,-142 C-34,-152 -8,-146 -4,-126 C0,-108 -16,-94 -30,-92 Z', toc, INK, sw) + P('M-58,-116 C-48,-128 -30,-134 -16,-126 M-52,-104 C-42,-112 -26,-116 -12,-110', K0, mix_(toc, '#fff', .3), sw * .6) + P('M-66,-134 C-74,-140 -78,-148 -76,-154 M-14,-140 C-8,-146 -2,-148 4,-146', K0, INK, sw * .7)
        o += P('M-60,-40 C-84,0 -84,44 -70,78 C-58,90 -40,84 -34,66 L-20,10 Z', toc, INK, sw)
    if ten == 'tuy': o += P('M-40,-96 C-92,-86 -92,-20 -88,20 C-86,60 -104,84 -92,116 C-78,134 -48,126 -40,108 L40,96 C62,110 86,96 82,70 C76,46 88,20 76,-20 C70,-70 20,-108 -40,-96 Z', toc, INK, sw)
    if ten == 'be': pass
    if ten == 'tam': o += C(-70, -34, 30, toc, INK, sw) + P('M-88,-48 C-78,-58 -60,-56 -52,-44 M-92,-30 C-80,-22 -66,-22 -56,-28', K0, '#9C9590', sw * .7) + P('M-96,-60 L-46,-14', K0, INK, sw * 1.9) + P('M-96,-60 L-46,-14', K0, '#B5654A', sw * .9)
    if ten == 'tu': o += P('M-62,-30 C-82,10 -70,60 -46,78 C-20,92 10,86 20,60 L-10,0 Z', toc, INK, sw)
    # ----- chân -----
    if chan:
        qu = dict(nga='#4C9D85', men='#486FAE', tuy='#5A5270', bay='#7A8B9C', tu='#4E4150', ship='#5A6A88', be='#7C89D6', tam='#3F3A48')[ten]
        for a, b in ((-1, 0), (1, 6)): o += P(f'M{a*4+b},256 C{a*6+b},300 {a*10+b},330 {a*12+b},358 L{a*54*sx+b},358 C{a*62*sx+b},320 {a*72*sx+b},290 {a*78*sx+b},252 Z', qu, INK, sw) + P(f'M{a*30*sx+b-26},374 C{a*30*sx+b-28},356 {a*30*sx+b-8},352 {a*30*sx+b+6},354 C{a*30*sx+b+28},356 {a*30*sx+b+42},364 {a*30*sx+b+42},375 Z', '#F6F1E8' if ten != 'bay' else '#A07A5C', INK, sw)
    # ----- cổ, thân -----
    o += P('M-20,58 C-20,82 -24,94 -34,106 L36,108 C26,94 24,82 24,58 Z', da, K0, 0) + P('M-20,60 C-20,82 -24,94 -34,104 M24,60 C24,82 26,94 36,104', K0, INK, sw * .95) + P('M-20,68 C-6,92 14,94 24,80 L24,98 C6,106 -14,100 -22,88 Z', mda, K0, 0, 'opacity=".55"')
    if ten == 'bay':
        than = f'M-40,98 C-84,104 -108,124 -112,158 C-126,210 -120,260 -112,{day} L108,{day} C120,260 126,212 110,160 C104,124 78,106 42,100 C24,116 -18,116 -40,98 Z'
        o += P(than, ao, INK, sw)
        for a, b in ((-74, 158), (-38, 224), (58, 166), (84, 238), (-92, 250), (24, 270), (-60, 316), (56, 330)):
            if b < day - 6: o += G(f'translate({a},{b}) rotate({a})', ''.join(E(9.5 * math.cos(q * 1.2566), 9.5 * math.sin(q * 1.2566), 5.6, 7, '#CF8272', K0, 0) for q in range(5)) + C(0, 0, 3.6, '#F7EBD3', K0, 0)) + P(f'M{a+10},{b+12} q8,2 12,9', K0, '#8FAF8B', sw * .7)
        o += P(f'M8,112 C12,170 8,230 10,{day}', K0, INK, sw * .75) + P('M-34,92 C-24,108 -8,120 8,124 C18,114 32,106 40,94 L26,88 C16,100 -8,100 -22,86 Z', mix_(ao, '#fff', .25), INK, sw)
    else:
        than = f'M{-34*sx:.0f},98 C{-64*sx:.0f},104 {-86*sx:.0f},116 {-91*sx:.0f},148 C{-95*sx:.0f},204 {-84*sx:.0f},254 {-86*sx:.0f},{day} L{84*sx:.0f},{day} C{84*sx:.0f},254 {93*sx:.0f},204 {86*sx:.0f},150 C{80*sx:.0f},118 {60*sx:.0f},106 {37*sx:.0f},100 C{18*sx:.0f},114 {-16*sx:.0f},114 {-34*sx:.0f},98 Z'
        o += P(than, ao, INK, sw)
        if ten in ('nga', 'men'): o += P('M-30,95 C-18,114 -2,130 8,142 C16,126 26,112 35,97 C20,108 -14,108 -30,95 Z', da, INK, sw * .9) + P('M-36,98 C-22,120 -4,138 8,150 C18,134 30,118 41,100', K0, INK, sw * .55) + P('M34,176 L66,174 L64,206 C54,210 44,210 36,207 Z', mix_(ao, '#fff', .22), INK, sw * .6) + P('M44,186 V164 M54,185 V166', K0, '#F7F1E4' if ten == 'nga' else '#E9C46A', 4.5)
        elif ten == 'tuy': o += P('M-26,94 C-14,120 0,146 10,164 C18,142 28,118 34,96 C20,108 -10,108 -26,94 Z', '#D79A92', INK, sw * .9) + P(f'M-32,94 C-46,106 -52,120 -50,132 L-28,136 C-16,154 0,176 10,192 C18,170 30,150 38,136 L58,132 C58,118 50,106 38,96', K0, INK, sw * .85) + P(f'M10,192 C12,240 8,300 10,{day}', K0, INK, sw * .8) + P('M36,200 L68,198 L66,228 C56,232 46,232 38,229 Z', '#fff', INK, sw * .55) + P('M46,210 V190', K0, '#7D97C9', 4.5)
        elif ten == 'tu': o += P('M-26,96 C-14,110 0,118 8,120 C18,114 28,106 33,97', K0, INK, sw) + P(f'M8,120 C14,170 10,220 12,{day}', K0, INK, sw * .75) + ''.join(C(11, q, 3.4, '#F7F1E4', INK, sw * .5) for q in range(142, min(day, 330), 34))
        elif ten == 'tam':
            o += P(f'M8,128 C13,170 9,220 11,{day}', K0, INK, sw * .75) + ''.join(C(11, q, 3.6, '#F0E3C4', INK, sw * .5) for q in range(166, min(day, 330), 32))
            kh = 'M-44,84 C-54,96 -56,112 -48,122 C-22,140 26,140 48,124 C56,112 54,96 44,84 C22,104 -20,104 -44,84 Z'; d2 = 'M20,126 C30,142 34,176 30,206 L62,200 C66,168 60,138 44,118 Z'
            o += P(d2, '#F6F1E6', INK, sw * .9) + P('M26,146 L58,138 M31,164 L62,156 M32,182 L63,175 M42,124 C50,146 52,174 50,202', K0, '#3E3744', sw * .7) + P('M32,206 v9 M40,205 v9 M48,204 v9 M56,202 v9', K0, INK, sw * .6)
            o += P(kh, '#F6F1E6', INK, sw * .9) + P('M-50,104 C-22,122 24,122 50,106 M-34,92 L-40,124 M-18,98 L-22,132 M0,101 L-1,135 M18,99 L21,133 M34,92 L40,126', K0, '#3E3744', sw * .7)
        elif ten == 'ship': o += P('M-30,95 L-22,122 L8,116 L34,122 L38,97', mix_(ao, '#fff', .2), INK, sw * .85) + P(f'M8,116 C12,180 8,240 10,{day}', K0, INK, sw * .85) + P(f'M-92,190 C-40,200 40,198 92,188 L92,206 C40,216 -40,216 -92,208 Z', '#F3EDE0', INK, sw * .55)
    o += P(f'M{-86*sx:.0f},150 C{-91*sx:.0f},204 {-80*sx:.0f},254 {-82*sx:.0f},{day-4} L{-60*sx:.0f},{day-4} C{-62*sx:.0f},250 {-68*sx:.0f},200 {-62*sx:.0f},140 Z', mao, K0, 0, 'opacity=".5"') + P(f'M{-58*sx:.0f},200 C{-50*sx:.0f},212 {-40*sx:.0f},218 {-30*sx:.0f},220 M{58*sx:.0f},232 C{50*sx:.0f},242 {42*sx:.0f},246 {32*sx:.0f},247', K0, mao, sw * .8)
    # ----- đầu -----
    h = ''
    dau = {'men': 'M-58,-58 C-70,-26 -70,8 -62,30 C-58,48 -50,62 -38,72 C-20,86 4,95 22,93 C40,91 54,74 60,50 C64,34 71,28 71,12 C72,0 66,-8 68,-24 C68,-62 40,-92 0,-92 C-30,-92 -48,-80 -58,-58 Z',
           'bay': 'M-60,-52 C-76,-22 -80,18 -74,44 C-68,78 -32,97 12,97 C46,97 70,80 75,50 C79,32 77,20 74,8 C72,-4 68,-10 68,-24 C66,-62 38,-88 0,-88 C-32,-88 -50,-74 -60,-52 Z',
           'ship': 'M-58,-58 C-70,-26 -70,8 -63,30 C-58,50 -48,64 -34,74 C-16,86 6,92 20,90 C40,88 54,72 60,50 C64,34 71,28 71,12 C72,0 66,-8 68,-24 C68,-62 40,-92 0,-92 C-30,-92 -48,-80 -58,-58 Z'}.get(ten, 'M-56,-60 C-70,-30 -70,12 -60,36 C-50,62 -20,85 14,87 C36,87 52,68 59,46 C64,32 70,26 70,11 C71,0 65,-8 67,-22 C68,-60 38,-92 0,-92 C-28,-92 -46,-80 -56,-60 Z')
    h += P(dau, da, INK, sw) + P('M-57,-40 C-68,-10 -66,22 -56,42 C-46,62 -26,78 -6,84 C-30,64 -44,40 -46,10 C-48,-10 -46,-30 -38,-48 Z', mda, K0, 0, 'opacity=".3"')
    if ten not in ('tuy', 'tu'): h += P('M-60,-2 C-74,-14 -86,-2 -82,14 C-80,28 -68,36 -58,28 Z', da, INK, sw) + P('M-64,6 C-72,2 -76,10 -72,16 C-70,20 -66,20 -64,18', K0, INK, sw * .6)
    ox = 13; ym = 46 if ten != 'bay' else 62
    if 'do' in them or ten in ('nga', 'tuy', 'tu', 'be', 'tam'): h += them_ve(('do',), sw, ox=ox)
    h += mat_ve(mat, sw, da, 27, 4, may, INK, ox, .88, 1.35 if nam else 1.0)
    h += P('M28,18 C36,26 36,32 24,32' if ten != 'bay' else 'M24,14 C40,22 42,36 24,36 C18,36 16,33 16,30', K0, INK, sw * .85)
    if ten == 'tuy': h += ''.join(P(_e(ox + a, 6, b, 20), K0, '#4B3B46', sw * .75) for a, b in ((-28, 21), (27, 19))) + P('M6,2 q7,-5 14,0 M-36,2 L-58,-4', K0, '#4B3B46', sw * .7)
    if khau: h += P('M-50,20 C-24,8 40,6 66,16 C68,44 54,74 20,80 C-16,80 -44,56 -50,20 Z', '#CFE3EC', INK, sw) + P('M-30,36 C-6,28 30,27 52,32 M-24,50 C-4,44 26,43 46,47', K0, '#9FBFCC', sw * .7) + P('M-50,22 L-66,10', K0, INK, sw * .6)
    else: h += G_(f'translate({ox+3},0) rotate(-3 0 {ym})', mieng_ve(mieng, sw, ym, 1.1 if ten == 'bay' else .98))
    if ten == 'bay':
        if not khau: h += P('M18,36 C4,28 -16,34 -30,50 C-34,54 -30,58 -24,56 C-10,54 6,56 18,48 C28,56 46,56 58,54 C64,56 66,52 62,48 C50,32 32,28 18,36 Z', '#4E4448', INK, sw * .5) + P('M-18,48 C-6,42 6,40 14,42 M26,42 C36,40 46,43 54,48', K0, '#8B8086', sw * .55)
        h += P('M-14,-48 C0,-54 26,-54 40,-49 M-8,-60 C4,-64 22,-64 34,-60', K0, mda, sw * .75) + P('M50,20 q7,5 6,13 M-34,22 q-6,5 -4,13', K0, mda, sw * .7)
    # ----- tóc trước -----
    hl = mix_(toc, '#fff', .28)
    if ten == 'nga':
        h += P('M-62,8 C-82,-48 -50,-102 4,-101 C52,-101 80,-64 71,-12 C66,-34 56,-48 42,-58 C36,-44 22,-32 2,-28 C10,-38 13,-46 12,-55 C-4,-36 -32,-26 -49,-26 C-57,-16 -59,-4 -62,8 Z', toc, INK, sw) + P('M-58,-8 C-70,20 -66,48 -54,68 C-50,48 -51,18 -47,-10 Z', toc, INK, sw * .85) + P('M-46,-52 C-34,-74 -14,-86 8,-88 M-34,-40 C-20,-54 0,-68 14,-72 M34,-84 C50,-74 60,-56 63,-40', K0, hl, sw * .75) + P('M-6,-100 C-2,-110 6,-114 14,-112 M66,-20 C74,-10 76,0 72,8', K0, INK, sw * .65)
        h += G_('translate(-44,-62) rotate(-24) scale(.5)', P('M-16,-14 C-20,-28 -6,-28 0,-22 C6,-28 20,-28 16,-14 C14,-2 12,12 7,14 C3,14 4,2 0,2 C-4,2 -3,14 -7,14 C-12,12 -14,-2 -16,-14 Z', '#fff', INK, sw * 1.2))
    if ten == 'be':
        h += P('M-62,2 C-80,-50 -46,-102 6,-101 C52,-100 80,-64 71,-14 C62,-30 60,-40 58,-48 C44,-34 26,-30 10,-32 C14,-38 15,-42 15,-46 C-2,-30 -26,-24 -48,-26 C-56,-18 -60,-8 -62,2 Z', toc, INK, sw) + P('M-44,-54 C-32,-74 -12,-86 8,-88 M28,-84 C44,-76 56,-62 60,-46', K0, hl, sw * .75)
    if ten == 'men':
        h += P('M-64,8 C-76,-22 -78,-60 -58,-82 C-60,-92 -68,-98 -76,-99 C-60,-106 -48,-104 -40,-99 C-35,-112 -26,-121 -12,-125 C-14,-116 -12,-111 -8,-108 C8,-121 30,-121 46,-112 C39,-110 36,-106 38,-101 C60,-96 79,-74 73,-30 C70,-42 64,-50 56,-56 C52,-46 44,-40 32,-37 C38,-46 38,-54 36,-61 C22,-42 0,-35 -20,-35 C-12,-42 -9,-48 -10,-55 C-26,-38 -42,-31 -52,-29 C-58,-20 -60,-6 -64,8 Z', toc, INK, sw) + P('M-54,-62 C-44,-78 -30,-88 -14,-92 M-32,-58 C-20,-72 -4,-80 10,-82 M20,-92 C36,-88 50,-78 58,-64', K0, hl, sw * .75)
    if ten == 'tuy':
        h += P('M-64,26 C-84,-46 -52,-104 6,-101 C54,-101 82,-62 72,14 C68,-10 62,-34 46,-50 C38,-60 28,-68 20,-74 C4,-48 -24,-28 -50,-20 C-58,-8 -62,8 -64,26 Z', toc, INK, sw) + P('M-46,-40 C-30,-52 -8,-70 4,-88 M-54,-22 C-50,-34 -44,-44 -38,-52 M36,-78 C52,-64 62,-44 65,-22', K0, hl, sw * .75) + P('M-60,16 C-70,40 -62,64 -72,92 C-60,82 -52,60 -54,36', toc, INK, sw * .8)
    if ten == 'bay':
        h += P('M-60,14 C-82,10 -88,-30 -66,-50 C-58,-44 -56,-34 -58,-26 C-52,-16 -54,2 -60,14 Z', toc, INK, sw) + P('M-74,-6 C-72,-18 -70,-28 -65,-36', K0, '#C6C0BC', sw * .7) + P('M-14,-86 C-14,-100 -4,-108 8,-106 M4,-88 C8,-100 18,-106 28,-102 M16,-87 C22,-94 30,-96 38,-93', K0, INK, sw * .8) + P('M-34,-66 C-24,-74 -14,-77 -4,-78', K0, '#fff', 5, 'opacity=".5"')
    if ten == 'tu':
        h += P('M-62,30 C-80,-20 -66,-62 0,-72 C46,-70 74,-46 70,2 C62,-26 40,-44 8,-50 C-20,-46 -44,-30 -50,-8 C-54,6 -58,18 -62,30 Z', toc, INK, sw) + G_('rotate(-7)', P('M-152,-28 C-104,-66 -40,-122 -2,-146 C36,-120 104,-62 152,-32 C96,-6 -92,-4 -152,-28 Z', '#EEDDB0', INK, sw) + P('M-104,-46 C-50,-34 50,-34 106,-50 M-62,-82 C-26,-74 28,-74 64,-86 M-28,-116 C-10,-112 10,-112 28,-119', K0, '#C9AE74', sw * .75) + P('M-2,-144 C-20,-104 -46,-60 -70,-18 M0,-144 C6,-100 10,-58 12,-13 M2,-143 C34,-104 62,-64 88,-22', K0, '#D9C48F', sw * .6)) + P('M-50,0 C-46,40 -30,72 4,90 M66,0 C64,40 50,70 22,88', K0, '#C98C86', sw * .8)
    if ten == 'tam':
        h += P('M-60,14 C-84,-42 -56,-100 2,-101 C52,-101 80,-66 70,-12 C66,-34 56,-54 36,-66 C10,-74 -24,-62 -44,-34 C-52,-20 -56,-4 -60,14 Z', toc, INK, sw) + P('M-52,-26 C-42,-54 -18,-76 14,-84 M-60,-20 C-56,-52 -36,-80 -6,-92 M30,-82 C46,-74 58,-58 63,-40', K0, '#A39C97', sw * .75)
        h += P('M-20,-44 C-4,-50 22,-51 38,-46 M-12,-56 C2,-60 18,-60 30,-57', K0, mda, sw * .7) + P('M52,18 q8,4 8,12 M-34,20 q-8,4 -7,12 M-24,38 C-28,46 -27,54 -22,60 M52,36 C56,44 55,52 50,58', K0, mda, sw * .8)
    if ten == 'ship':
        h += P('M-60,20 C-70,0 -68,-24 -62,-36 L-48,-34 C-54,-16 -54,4 -60,20 Z', toc, INK, sw * .8) + P('M-64,-30 C-74,-78 -38,-106 4,-104 C48,-104 76,-76 72,-36 C30,-46 -20,-44 -64,-30 Z', '#7D8FB3', INK, sw) + P('M18,-44 C50,-54 96,-48 122,-26 C96,-24 50,-28 20,-32 Z', '#66789E', INK, sw) + P('M4,-104 C2,-82 4,-60 8,-42 M-40,-90 C-46,-72 -48,-54 -46,-38', K0, '#5E6F94', sw * .65)
    h += them_ve([t for t in them if t != 'do'], sw, ox=ox)
    if ten == 'be':
        sau = ''.join(P(f'M{k*50},-50 C{k*84},-78 {k*122},-64 {k*118},-24 C{k*116},8 {k*104},30 {k*88},36 C{k*92},10 {k*80},-14 {k*52},-20 Z', toc, INK, sw) + C(k * 62, -42, 10, '#F2C14E', INK, sw * .8) for k in (-1, 1)); h = G_('translate(0,-19) scale(1.22)', sau + h)
    o += G_(f'rotate({ngh*.55+ (1.5 if mat in ("lim","liec") else -2 if mat in ("cuoi","lap") else 0):.1f} 0 80)', h)
    # ----- tay -----
    tl, tp = TAYCU[tay] if isinstance(tay, str) else tay; kt = KIEUTAY.get(tay, 'tn') if isinstance(tay, str) else 'tn'
    if do: kt = kt[0] + 'n'
    if do2: kt = 'n' + kt[1]
    vai = 63 * sx; dai = ten in ('tuy', 'tu', 'ship', 'tam'); cap = [(-1, tl, do2, kt[0]), (1, tp, do, kt[1])]
    if tay == 'khoanh': cap = cap[::-1]
    for ben, hh, dv, kk in cap:
        S = (ben * vai, 143 if ten != 'bay' else 152); El, hh = ik(S, hh, ben); ve = canhtay(S, El, hh, 36 if nam else 31, 25 if nam else 21); md = '#A9CBDD' if gang else da
        huong = math.degrees(math.atan2(hh[1] - El[1], hh[0] - El[0])); lt = -1 if (ben > 0 and abs(huong) < 95) or (ben < 0 and huong < 0 and huong > -90) else 1
        t_ = .46 if not dai else .9
        o += ve(.36 if not dai else .7, 1, 0, md if gang and dai else da, sw * .95)
        if dv: o += G_(f'translate({hh[0]+math.cos(math.radians(huong))*14:.1f},{hh[1]+math.sin(math.radians(huong))*14:.1f}) {"scale(-1,1)" if ben < 0 else ""}', do_ve(dv, sw))
        b, v = BAN[kk]; o += G_(f'translate({hh[0]:.1f},{hh[1]:.1f}) rotate({huong:.1f}) scale(.98,{.98*(1 if ben > 0 else -1)*(-1 if kk in "xc" and ben > 0 and 0 else 1):.2f})', P(b, md, INK, sw * .95) + P(v, K0, INK, sw * .55))
        o += ve(0, t_, 5.5 if not dai else 4.5, ao, sw * .95, .3 if not dai else .17, True)
        q = (S[0] + (El[0] - S[0]) * .92, S[1] + (El[1] - S[1]) * .92); o += P(f'M{q[0]-ben*4:.0f},{q[1]-12:.0f} q{ben*7},8 {ben*3},18' if dai else f'M{S[0]-ben*20:.0f},{S[1]+30:.0f} q{ben*4},10 {ben*2},20', K0, mao if ten != 'tuy' else '#B9AFB4', sw * .8)
    f = -1 if lat else 1
    svg = G(f'translate({x:.1f},{y:.1f}) scale({f*s:.3f},{s:.3f}) rotate({ngh*.45:.1f} 0 200)', vien(o, sw, sang=6.5 / s))
    tren = -152 if ten in ('nga', 'tu', 'be') else -126 if ten == 'men' else -112; rong = (84, 80) if ten not in ('tu', 'be') else (96, 96)
    if f < 0: rong = rong[::-1]
    return svg, dict(dau=(x - rong[0] * s, y + tren * s, x + rong[1] * s, y + 92 * s), mieng=(x + f * 22 * s, y + (ym + 4) * s))
def mix_(a, b, t):
    A = [int(a[i:i+2], 16) for i in (1, 3, 5)]; b = b if len(b) == 7 else '#' + ''.join(c * 2 for c in b[1:]); B = [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(p+(q-p)*t):02x}' for p, q in zip(A, B))
