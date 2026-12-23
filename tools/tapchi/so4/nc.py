# Dùng chung cho số 4: viền nướu cắt dọc, túi nha chu, mạch máu, mặt lưỡi
import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)) + '/../so3')
from rk import *
import rk
NUOU, NVIEM, XUONG, CHAN, MANGB, VOI = '#F2AAB1', '#DD6F78', '#F1DFB2', '#F6E7C4', '#E6D27F', '#D8BC7A'
def _tr(p): return 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in p)
class Rang:
    """răng một chân cắt dọc. cx tâm, yt đỉnh, yc đường nối men – xê măng, ya chóp, a nửa bề rộng"""
    def __init__(s, cx, yt, yc, ya, a): s.cx, s.yt, s.yc, s.ya, s.a = cx, yt, yc, ya, a
    def r(s, y):  # nửa bề rộng ở độ cao y
        if y <= s.yt: return 0
        if y < s.yc: t = (y - s.yt) / (s.yc - s.yt); return s.a * (min(1, (t / .16) ** .5) * .86 + .14 * math.sin(min(1, t * 1.25) * math.pi) + 0) if t < 1 else s.a * .86
        t = min(1, (y - s.yc) / (s.ya - s.yc)); return s.a * .86 * (1 - .66 * t ** 1.5) * (1 if t < .86 else max(0, 1 - ((t - .86) / .14) ** 2) ** .5)
    def bien(s, y0, y1, sg=1, g=0, n=26): return [(s.cx + sg * (s.r(y0 + (y1 - y0) * i / n) + g), y0 + (y1 - y0) * i / n) for i in range(n + 1)]
    def ve(s, sw=6, mau='#FFFDF6', chan=CHAN, tuy=True, them=''):
        p = s.bien(s.yt, s.ya, -1, 0, 60); q = s.bien(s.ya, s.yt, 1, 0, 60); o = P(_tr(p + q) + ' Z', chan, INK, sw)
        h = (s.yc - s.yt); d = f'M{s.cx-s.r(s.yc):.1f},{s.yc:.1f} C{s.cx-s.a*.5:.1f},{s.yc-h*.16:.1f} {s.cx+s.a*.5:.1f},{s.yc-h*.16:.1f} {s.cx+s.r(s.yc):.1f},{s.yc:.1f}'
        o += P(_tr(s.bien(s.yc, s.yt, 1)) + ' ' + _tr(s.bien(s.yt, s.yc, -1)).replace('M', 'L', 1) + f' C{s.cx-s.a*.5:.1f},{s.yc-h*.16:.1f} {s.cx+s.a*.5:.1f},{s.yc-h*.16:.1f} {s.cx+s.r(s.yc):.1f},{s.yc:.1f} Z', mau, INK, sw)
        o += P(f'M{s.cx-s.a*.66:.1f},{s.yt+h*.3:.1f} q{-s.a*.06:.1f},{h*.2:.1f} 0,{h*.36:.1f}', K0, '#DDE7EF', sw * 1.3)
        if tuy: t = s.yt + h * .52; o += P(f'M{s.cx:.1f},{t:.1f} C{s.cx+s.a*.32:.1f},{t+h*.1:.1f} {s.cx+s.a*.2:.1f},{s.yc+(s.ya-s.yc)*.4:.1f} {s.cx:.1f},{s.ya-6:.1f} C{s.cx-s.a*.2:.1f},{s.yc+(s.ya-s.yc)*.4:.1f} {s.cx-s.a*.32:.1f},{t+h*.1:.1f} {s.cx:.1f},{t:.1f} Z', '#EFA3A0', '#B9605F', sw * .55)
        return o + them
    def lien(s, y1): y = s.ya + s.a * .13 + 5; return R(s.cx - 9, y, 18, max(1, y1 - y), 0, XUONG, K0, 0)   # xoá đường nối giữa hai nửa xương dưới chóp
    def mo(s, sg, x1, y1, ym, tui, yx, viem=0, sw=5, soi=True, mach=True, mau=None, day=None):
        """nửa mô bên sg (1 phải, -1 trái): ym bờ nướu, tui sâu khe/túi, yx mào xương, tới biên x1,y1"""
        a, k = s.a, abs(x1 - s.cx); m = mau or mix(NUOU, NVIEM, min(1, viem)); yb = ym + tui; X = lambda d: s.cx + sg * d; g0 = a * (.05 + .13 * viem); W_ = k - s.r(ym); phong = a * .14 * viem
        tr_ = [(X(s.r(y) + g0 * (1 - (y - ym) / tui)), y) for y in [ym + tui * i / 10 for i in range(11)]]; duoi = s.bien(yb, min(y1, s.ya + 6), sg, 0, 30)
        ng = f'C{X(s.r(ym)+a*.16+phong):.1f},{ym-a*.10-phong*.6:.1f} {X(s.r(ym)+W_*.42+phong):.1f},{ym+a*.18-phong:.1f} {X(s.r(ym)+W_*.62):.1f},{ym+a*(.62-.1*viem):.1f} S{x1:.1f},{ym+a*1.0:.1f} {x1:.1f},{ym+a*1.05:.1f}'
        o = P(_tr(duoi[::-1] + tr_[::-1]) + ' ' + ng + f' L{x1:.1f},{y1:.1f} L{X(0):.1f},{y1:.1f} Z', m, INK, sw)
        if yx < y1:   # xương
            pd = a * .13; dx = [(X(s.r(y) + pd), y) for y in [yx + (min(y1, s.ya + 8) - yx) * i / 26 for i in range(27)]]
            if y1 > s.ya + 8: dx += [(X(0), s.ya + pd)]
            rg_ = k - s.r(yx) - pd
            o += P(_tr(dx[::-1]) + f' C{X(s.r(yx)+pd+a*.04):.1f},{yx-a*.12:.1f} {X(s.r(yx)+pd+rg_*.3):.1f},{yx-a*.1:.1f} {X(s.r(yx)+pd+rg_*.55):.1f},{yx+a*.28:.1f} S{x1:.1f},{yx+a*.7:.1f} {x1:.1f},{yx+a*.75:.1f} L{x1:.1f},{y1:.1f} L{X(0):.1f},{y1:.1f} Z', XUONG, '#B8955A', sw * .9)
            rd = random.Random(int(k * 7 + yx)); o += ''.join(E(X(s.r(yx) + pd + rg_ * (.22 + .66 * rd.random())), yx + a * .5 + (y1 - yx - a * .5) * rd.random(), a * .06, a * .042, '#D9BE82', K0, 0) for _ in range(int(rg_ * (y1 - yx) / (a * a) * 5) + 3))
            if soi: n = int((min(y1, s.ya) - yx) / (a * .13)); o += P(' '.join(f'M{X(s.r(yx+i*a*.13)):.1f},{yx+i*a*.13+a*.03:.1f} L{X(s.r(yx+i*a*.13)+pd):.1f},{yx+i*a*.13-a*.03:.1f}' for i in range(1, n)), K0, '#C78A5A', sw * .55)
        if soi and yb < yx: o += P(' '.join(f'M{X(s.r(yb+4+i*(yx-yb)/4)):.1f},{yb+4+i*(yx-yb)/4:.1f} q{sg*a*.2:.1f},{-a*.04:.1f} {sg*a*.32:.1f},{-a*.16:.1f}' for i in range(1, 4)), K0, mix(m, '#8A4B45', .35), sw * .55)
        if viem and mach: o += P(f'M{x1:.1f},{ym+a*1.3:.1f} C{X(s.r(ym)+W_*.6):.1f},{ym+a*1.0:.1f} {X(s.r(ym)+W_*.46):.1f},{ym+a*.7:.1f} {X(s.r(ym)+a*.3):.1f},{ym+a*.3:.1f} M{X(s.r(ym)+W_*.5):.1f},{ym+a*.86:.1f} q{-sg*a*.2:.1f},{a*.02:.1f} {-sg*a*.3:.1f},{a*.12:.1f}', K0, '#B3262F', sw * 1.1)
        return o
    def mang(s, sg, y0, y1, day=.09, mau='#EBDD9A', sw=4):   # lớp mảng bám mềm trên mặt răng
        n = 5; X = lambda y, d: s.cx + sg * (s.r(y) + d); h = y1 - y0; p = [(X(y0 + h * i / 12, 0), y0 + h * i / 12) for i in range(13)]; d = f' L{p[-1][0]:.1f},{p[-1][1]:.1f}'
        for i in range(n):
            ya, yb = y1 - h * i / n, y1 - h * (i + 1) / n; w = s.a * day * (.8 + .5 * math.sin(math.pi * (i + .5) / n)); d += f' C{X(ya,w*1.25):.1f},{ya:.1f} {X(yb,w*1.25):.1f},{yb:.1f} {X(yb, w*.35 if i < n - 1 else 0):.1f},{yb:.1f}'
        return P(_tr(p) + d + ' Z', mau, INK, sw)
    def voi(s, sg, y0, y1, day=.16, sw=4):   # cao răng: gồ ghề
        n = 7; p = [(s.cx + sg * s.r(y0 + (y1 - y0) * i / 12), y0 + (y1 - y0) * i / 12) for i in range(13)]; q = [(s.cx + sg * (s.r(y0 + (y1 - y0) * i / n) + (s.a * day * (.55 + .45 * (i % 2)) if 0 < i < n else 0)), y0 + (y1 - y0) * i / n) for i in range(n + 1)]
        return P(_tr(p + q[::-1]) + ' Z', VOI, INK, sw)
def khe(ym=.36, tui=.12, yx=.74, viem=0, mang=0, voi=0, trai=.3, nen='#F8E9E3', sau=None, mau=None, dem=False):
    """cận cảnh viền nướu cho khung truyện: răng bên trái, nướu và xương bên phải"""
    def f(o):
        a = o.w * trai; R_ = Rang(o.x - a * .12, o.y - o.h * .9, o.Y(ym) + o.h * tui * .25, o.y + o.h * 2.4, a); s = R(o.x - 9, o.y - 9, o.w + 18, o.h + 18, 0, nen, K0, 0)
        y1 = o.y + o.h + 12; x1 = o.x + o.w + 12; k = a / 260
        s += _khenuou(R_, o, x1, y1, o.Y(ym), o.h * tui, o.Y(yx), viem, mau) + R_.ve(6, tuy=False)
        if mang: s += R_.mang(1, o.Y(ym) - o.h * mang, o.Y(ym) + o.h * tui * .8, .10)
        if voi: s += R_.voi(1, o.Y(ym) - o.h * voi, o.Y(ym) + o.h * tui * .7, .2)
        return s + (sau(o) if sau else '')
    return f
def _khenuou(T_, o, x1, y1, ym, tui, yx, viem, mau):
    m = mau or mix(NUOU, NVIEM, viem); g = o.w * (.012 + .035 * viem); yb = ym + tui; e_ = lambda y: T_.cx + T_.r(y); ph = o.h * .03 * viem
    p = [(e_(y), y) for y in [y1 - (y1 - yb) * i / 14 for i in range(15)]] + [(e_(yb - tui * i / 10) + g * i / 10, yb - tui * i / 10) for i in range(11)]
    x0 = e_(ym) + g; s = P(_tr(p) + f' C{x0+o.w*.05:.0f},{ym-o.h*.05-ph:.0f} {x0+o.w*.16:.0f},{ym-o.h*.03-ph:.0f} {x0+o.w*.27:.0f},{ym+o.h*.03:.0f} S{x1-o.w*.1:.0f},{ym+o.h*.09:.0f} {x1:.0f},{ym+o.h*.08:.0f} V{y1:.0f} Z', m, INK, 6)
    s += P(f'M{x0+o.w*.07:.0f},{ym+o.h*.01-ph:.0f} C{x0+o.w*.16:.0f},{ym+o.h*.0-ph:.0f} {x0+o.w*.24:.0f},{ym+o.h*.05:.0f} {x0+o.w*.34:.0f},{ym+o.h*.085:.0f}', K0, mix(m, '#ffffff', .5), 6)
    if yx < y1:
        pd = o.w * .03; q = [(e_(y) + pd, y) for y in [y1 - (y1 - yx) * i / 12 for i in range(13)]]
        s += P(_tr(q) + f' C{e_(yx)+pd+6:.0f},{yx-o.h*.05:.0f} {e_(yx)+o.w*.2:.0f},{yx-o.h*.04:.0f} {e_(yx)+o.w*.34:.0f},{yx+o.h*.02:.0f} S{x1:.0f},{yx+o.h*.05:.0f} {x1:.0f},{yx+o.h*.04:.0f} V{y1:.0f} Z', XUONG, '#B8955A', 5)
        n = int((y1 - yx) / 15); s += P(' '.join(f'M{e_(yx+i*15):.0f},{yx+i*15+4:.0f} L{e_(yx+i*15)+pd:.0f},{yx+i*15-4:.0f}' for i in range(1, n + 1)) or 'M0,0', K0, '#C78A5A', 3.6)
        r = random.Random(int(o.x + yx)); s += ''.join(E(e_(yx) + o.w * (.12 + .5 * r.random()), yx + 26 + max(0, y1 - yx - 30) * r.random(), 8, 5, '#D9BE82', K0, 0) for _ in range(8))
    return s
def mach(day=.86, to=60, mau='#D9574E', nen='#F8D4CE'):
    """mô nướu có mạch máu chạy ngang"""
    def f(o):
        a, w = o.x - 9, o.w + 18; s = R(a, o.y - 9, w, o.h + 18, 0, nen, K0, 0) + loang(o.x, o.y, o.w, o.h, '#EFA9A2', 5, .35)
        d = f'M{a},{o.Y(day+.03):.0f} C{o.X(.3):.0f},{o.Y(day-.12):.0f} {o.X(.6):.0f},{o.Y(day+.1):.0f} {a+w},{o.Y(day-.02):.0f}'
        return s + P(d, K0, INK, to + 10) + P(d, K0, mau, to) + P(d, K0, mix(mau, '#ffffff', .32), to * .3)
    return f
def trongmach(o):   # bên trong mạch máu
    a, w = o.x - 9, o.w + 18; s = R(a, o.y - 9, w, o.h + 18, 0, '#F3B9B2', K0, 0) + P(f'M{a},{o.Y(.12):.0f} C{o.X(.3):.0f},{o.Y(.18):.0f} {o.X(.7):.0f},{o.Y(.08):.0f} {a+w},{o.Y(.14):.0f} V{o.y-9} H{a} Z M{a},{o.Y(.92):.0f} C{o.X(.3):.0f},{o.Y(.86):.0f} {o.X(.7):.0f},{o.Y(.95):.0f} {a+w},{o.Y(.9):.0f} V{o.y+o.h+9} H{a} Z', '#D9736B', INK, 5)
    r = random.Random(int(o.x + o.y)); return s + ''.join(G(f'translate({o.X(r.random()):.0f},{o.Y(.24+.56*r.random()):.0f}) rotate({r.randint(-30,30)})', E(0, 0, 25, 17, '#E58A82', '#C4635C', 3) + E(0, 0, 13, 8, '#EFA59E', K0, 0)) for _ in range(9))
def matluoi(rem=1, y=.56):   # mặt lưng lưỡi, gai lưỡi như bãi cỏ
    def f(o):
        a, w = o.x - 9, o.w + 18; Y = lambda x: o.Y(y) + 14 * math.sin(x * .012); s = R(a, o.y - 9, w, o.h + 18, 0, '#7E3A48', K0, 0) + loang(o.x, o.y, o.w, o.h * .5, '#A9566A', 4, .4); n = int(w / 34); p = ''
        for i in range(n + 1): x = a + i * 34; h = 34 + 12 * math.sin(i * 2.3); p += f'{"M" if not i else "L"}{x:.0f},{Y(x):.0f} C{x+2:.0f},{Y(x)-h:.0f} {x+24:.0f},{Y(x)-h:.0f} {x+26:.0f},{Y(x):.0f} '
        s += P(p + f'L{a+w+40},{Y(a+w):.0f} V{o.y+o.h+9} H{a} Z', '#E58F97', INK, 5)
        if rem: s += P(f'M{a},{Y(a)-6:.0f} ' + ' '.join(f'Q{a+i*60+30:.0f},{Y(a+i*60)-(30 if i%2 else 14):.0f} {a+i*60+60:.0f},{Y(a+i*60+60)-6:.0f}' for i in range(int(w / 60) + 1)) + f' V{o.Y(y)+26:.0f} ' + ' '.join(f'q-15,{12 if i%2 else -6} -30,0' for i in range(int(w / 30) + 2)) + ' Z', '#EFE6C8', '#B9A878', 4, 'opacity=".9"')
        return s
    return f
def o4(x, y, w, h, nd, nen='#F8E9E3', r=12):   # ô hình bo góc, cắt nội dung
    IDC[0] += 1; c = f'q{IDC[0]}'; return f'<clipPath id="{c}"><rect x="{x+2}" y="{y+2}" width="{w-4}" height="{h-4}" rx="{r-1}"/></clipPath><g clip-path="url(#{c})">{R(x, y, w, h, 0, nen, K0, 0)}{nd}</g>' + R(x, y, w, h, r, K0, INK, 4)
def giot(x, y, s=1, mau='#D3313A'): return G(f'translate({x:.0f},{y:.0f}) scale({s})', P('M0,-16 C6,-6 11,0 11,7 C11,14 6,18 0,18 C-6,18 -11,14 -11,7 C-11,0 -6,-6 0,-16 Z', mau, INK, 3.4) + P('M-5,6 q0,6 4,8', K0, '#fff', 2.6))
def vk_(x, y, s=1, mau='#7BC950'): return G(f'translate({x:.0f},{y:.0f}) scale({s})', ''.join(P(f'M{9*math.cos(q):.1f},{8*math.sin(q):.1f} L{17*math.cos(q):.1f},{15*math.sin(q):.1f}', K0, INK, 3) for q in [i * 1.047 for i in range(6)]) + E(0, 0, 11, 10, mau, INK, 3))

# ---------- bối cảnh riêng của số 4 ----------
def nhatam(o):   # bồn rửa mặt có gương
    a, w = o.x - 9, o.w + 18; s = R(a, o.y - 9, w, o.h + 18, 0, '#D3E8E4', K0, 0); n = 74
    s += ''.join(P(f'M{o.x+i*n:.0f},{o.y} V{o.y+o.h}', K0, '#BCD8D3', 3.4) for i in range(1, int(o.w / n) + 1)) + ''.join(P(f'M{o.x},{o.y+i*n:.0f} H{o.x+o.w}', K0, '#BCD8D3', 3.4) for i in range(1, int(o.h / n) + 1))
    m = min(o.w * .42, 300); return s + R(o.X(.5) - m / 2, o.y + o.h * .05, m, o.h * .62, 26, '#F1F8FA', '#9BB8BE', 7) + P(f'M{o.X(.5)-m*.3:.0f},{o.Y(.4):.0f} l{m*.22:.0f},{-o.h*.2:.0f} M{o.X(.5)-m*.16:.0f},{o.Y(.46):.0f} l{m*.3:.0f},{-o.h*.27:.0f}', K0, '#FFFFFF', 9)
def bon(o, y=.86):   # mặt bồn ở tiền cảnh
    Y = o.Y(y); return P(f'M{o.x-9},{Y:.0f} C{o.X(.3):.0f},{Y-7:.0f} {o.X(.7):.0f},{Y+5:.0f} {o.x+o.w+9},{Y-3:.0f} V{o.y+o.h+9} H{o.x-9} Z', '#F7F4EC', INK, 5) + P(f'M{o.X(.3):.0f},{Y+20:.0f} q{o.w*.2:.0f},{o.h*.1:.0f} {o.w*.4:.0f},0', K0, '#C9C2B4', 5)
def rangcua(o, x, y, z, mau='#FFFDF6'): return G(f'translate({o.X(x):.0f},{o.Y(y):.0f}) scale({z*1.25:.2f},{z:.2f})', P('M-36,-72 C-30,-84 30,-84 36,-72 C41,-32 36,0 25,20 C20,60 10,104 0,108 C-10,104 -20,60 -25,20 C-36,0 -41,-32 -36,-72 Z', mau, INK, 6 / z))
def kehai(voi=1, viem=1, tut=.0):   # hai răng cửa dưới nhìn thẳng, cao răng lấp kẽ
    def f(o):
        a, w = o.x - 9, o.w + 18; z = o.h / 190; g = o.w * .5; d = 36 * z * 1.25 * 2 / o.w; X = (.5 - d * 1.62, .5 - d * .54, .5 + d * .54, .5 + d * 1.62)
        s = R(a, o.y - 9, w, o.h + 18, 0, '#F8E9E3', K0, 0) + ''.join(rangcua(o, x, .52, z) for x in X); Y = lambda q: o.Y(q); m = mix(NUOU, NVIEM, viem * .8)
        p = f'M{a},{Y(.6):.0f} '; ds = [x for x in X]
        k = o.w * d / 2
        p += f'L{o.X(X[0])-k:.0f},{Y(.55+tut):.0f} ' + ''.join(f'C{o.X(x)-k*.6:.0f},{Y(.78+tut*.4):.0f} {o.X(x)+k*.6:.0f},{Y(.78+tut*.4):.0f} {o.X(x)+k:.0f},{Y(.55+tut):.0f} ' for x in ds) + f'L{a+w},{Y(.6):.0f} V{o.y+o.h+9} H{a} Z'
        s += P(p, m, INK, 6)
        if voi: s += ''.join(P(f'M{o.X(x)-k*.42:.0f},{Y(.44):.0f} l{k*.2:.0f},{-o.h*.05:.0f} l{k*.24:.0f},{o.h*.03:.0f} l{k*.22:.0f},{-o.h*.04:.0f} l{k*.2:.0f},{o.h*.08:.0f} l{k*.1:.0f},{o.h*.13:.0f} l{-k*.26:.0f},{o.h*.05:.0f} l{-k*.24:.0f},{-o.h*.02:.0f} l{-k*.26:.0f},{o.h*.03:.0f} l{-k*.2:.0f},{-o.h*.1:.0f} Z', VOI, INK, 5) for x in (.5 - d * 1.08, .5 + d * 1.08)) if voi == 1 else ''
        return s
    return f
def catdoc(o, yx=.62, viem=.8, cx=.5, a=.13):   # cả cái răng cắt dọc, xương tiêu nhiều
    A_ = min(o.w * a, o.h * .24); T_ = Rang(o.X(cx), o.Y(.06), o.Y(.34), o.Y(.93), A_); yn = o.Y(.44); s = R(o.x - 9, o.y - 9, o.w + 18, o.h + 18, 0, '#F8E9E3', K0, 0)
    return s + T_.mo(-1, o.x - 9, o.y + o.h + 9, yn, o.h * .12, o.Y(yx), viem) + T_.mo(1, o.x + o.w + 9, o.y + o.h + 9, yn, o.h * .12, o.Y(yx), viem) + T_.lien(o.y + o.h + 9) + T_.ve(6)
def nuoc(o, x, y, n=7, r=60):   # tia nước quanh đầu cạo
    q = random.Random(int(o.x)); return ''.join(P(f'M{o.X(x)+r*math.cos(t):.0f},{o.Y(y)+r*math.sin(t):.0f} l{26*math.cos(t):.0f},{26*math.sin(t):.0f}', K0, '#6FA8D6', 7) for t in [i * 6.283 / n + q.random() * .4 for i in range(n)])
