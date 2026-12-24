# Dùng chung cho số 6: mắc cài, dây cung, cung răng nhìn từ mặt nhai, dây chằng lúc răng chạy
import sys, os
_d = os.path.dirname(os.path.abspath(__file__)); sys.path += [_d + '/../so5', _d + '/../so4', _d + '/../so3']
from ic import *
MC, DAY, CREAM = '#AFC0CF', '#7D8FA3', '#F6E7C4'
def mcv(x, y, s=1, q=0, mau=MC, thun=None):   # mắc cài nhỏ
    return G(f'translate({x:.1f},{y:.1f}) rotate({q}) scale({s})', ''.join(R(a - 6, b, 12, 10, 3, mau, INK, 2.6) for a in (-8, 8) for b in (-17, 7)) + R(-15, -11, 30, 22, 4, thun or mau, INK, 3) + R(-15, -3, 30, 6, 0, '#5C6B7B', K0, 0))
def rtruoc(cx, ym, w, h, tren=1, q=0, mau='#FFFDF6', sw=5, dx=0):
    """thân răng trước nhìn thẳng. tren=1: hàm trên (cổ răng ở trên, ym là bờ nướu)"""
    g = cuarang(0, 0, w, h, sw, mau); return G(f'translate({cx:.1f},{ym:.1f}) rotate({q})' + (' scale(1,-1)' if tren else ''), g)
def hangtruoc(x, ym, w, h, n=6, tren=1, lech=None, mc=True, mau=None, sw=5, khoang=2, thun=None):
    """hàng răng trước nhìn thẳng, có mắc cài và dây. lech = {i: (dx, dy, độ xoay)}"""
    lech = lech or {}; mau = mau or {}; s = ''; pt = []; sg = 1 if tren else -1
    for i in range(n):
        dx, dy, q = lech.get(i, (0, 0, 0)); cx = x + (2 * w + khoang) * i + w + dx; y = ym + dy; s += rtruoc(cx, y, w, h, tren, q, mau.get(i, '#FFFDF6'), sw); a = math.radians(q); L_ = sg * h * .52; pt.append((cx - L_ * math.sin(a), y + L_ * math.cos(a), q))
    if mc:
        d = f'M{pt[0][0]-w*1.2:.0f},{pt[0][1]:.0f} ' + ' '.join(f'L{a:.0f},{b:.0f}' for a, b, _ in pt) + f' L{pt[-1][0]+w*1.2:.0f},{pt[-1][1]:.0f}'
        s += P(d, K0, INK, sw + 3) + P(d, K0, '#C6D0DB', sw * .8) + ''.join(mcv(a, b, w / 40, q, thun=thun) for a, b, q in pt)
    return s
RONG = [8.6, 6.7, 7.7, 7.0, 6.9, 10.2, 9.6]; SAU = [6.6, 6.2, 8.0, 9.0, 9.0, 11.2, 11.0]
def cung(cx, cy, z=3.4, bo=(), lech=None, mau=None, so=True, tren=True, co=1.0, sw=4, mo=(), day=False, a=None, b=None):
    """cung răng nhìn từ mặt nhai: 14 răng dọc elip. bo = răng bị nhổ (vd '14'), lech = {'13': (ra ngoài, dọc cung, độ)}, co = hệ số khoảng"""
    a = a or 26 * z; b = b or 43 * z; lech = lech or {}; mau = mau or {}; ten = [f'1{i}' for i in range(7, 0, -1)] + [f'2{i}' for i in range(1, 8)] if tren else [f'4{i}' for i in range(7, 0, -1)] + [f'3{i}' for i in range(1, 8)]
    N = 900; T0 = 1.62; pts = [(a * math.sin(t), -b * math.cos(t)) for t in [-T0 + 2 * T0 * i / N for i in range(N + 1)]]; L_ = [0]
    for i in range(N): L_.append(L_[-1] + math.dist(pts[i], pts[i + 1]))
    w = [RONG[int(t[1]) - 1] * z * co for t in ten]; con = [i for i, t in enumerate(ten) if t not in bo or t in mo]; tong = sum(w[i] for i in con); p0 = (L_[-1] - tong) / 2; s = ''; ra = {}
    def tai(l):
        l = max(0, min(L_[-1] - .01, l)); i = next(k for k in range(N) if L_[k + 1] >= l); u = (l - L_[i]) / (L_[i + 1] - L_[i]); x, y = (pts[i][k] + (pts[i + 1][k] - pts[i][k]) * u for k in (0, 1)); return x, y, math.degrees(math.atan2(pts[i + 1][1] - pts[i][1], pts[i + 1][0] - pts[i][0]))
    for i in con:
        t = ten[i]; k = int(t[1]) - 1; x, y, q = tai(p0 + w[i] / 2); p0 += w[i]; no, do, xo = lech.get(t, (0, 0, 0)); an = math.radians(q); x += no * math.sin(an) + do * math.cos(an); y += -no * math.cos(an) + do * math.sin(an)
        W2, D2 = RONG[k] * z / 2 * .97, SAU[k] * z / 2; m = mau.get(t, '#FFFDF6'); ra[t] = (cx + x, cy + y)
        g = P(f'M{-W2:.1f},{-D2*.3:.1f} C{-W2*.96:.1f},{-D2*1.02:.1f} {W2*.96:.1f},{-D2*1.02:.1f} {W2:.1f},{-D2*.3:.1f} C{W2*1.02:.1f},{D2*.9:.1f} {W2*.6:.1f},{D2*1.06:.1f} 0,{D2:.1f} C{-W2*.6:.1f},{D2*1.06:.1f} {-W2*1.02:.1f},{D2*.9:.1f} {-W2:.1f},{-D2*.3:.1f} Z', m, INK, sw, 'stroke-dasharray="9 7" fill-opacity=".45"' if t in mo else '')
        if k >= 3: g += P(f'M{-W2*.5:.1f},{D2*.05:.1f} Q0,{D2*.3:.1f} {W2*.5:.1f},{D2*.05:.1f}' + (f' M0,{-D2*.4:.1f} V{D2*.6:.1f}' if k > 4 else ''), K0, '#C9BFA8', sw * .7)
        s += G(f'translate({cx+x:.1f},{cy+y:.1f}) rotate({q+xo:.1f})', g)
        if t in mo: s += P(f'M{cx+x-W2*.7:.0f},{cy+y-D2*.7:.0f} L{cx+x+W2*.7:.0f},{cy+y+D2*.7:.0f} M{cx+x+W2*.7:.0f},{cy+y-D2*.7:.0f} L{cx+x-W2*.7:.0f},{cy+y+D2*.7:.0f}', K0, D0, sw * 1.6)
        elif so and (so is True or t in so): s += L(t, cx + x, cy + y + z * 1.6, z * 4.8, 'middle', dam=800)
    return s, ra
def vomcung(cx, cy, z=3.4, mau=NUOU): a, b = 26 * z, 43 * z; g = 9 * z; return P(f'M{cx-a-g:.0f},{cy+b*.14:.0f} C{cx-a-g*1.2:.0f},{cy-b*.8:.0f} {cx-a*.6:.0f},{cy-b-g:.0f} {cx},{cy-b-g:.0f} C{cx+a*.6:.0f},{cy-b-g:.0f} {cx+a+g*1.2:.0f},{cy-b*.8:.0f} {cx+a+g:.0f},{cy+b*.14:.0f} Z', mau, INK, 5)

# ---------- bối cảnh truyện ----------
def omrang(day=.16, ho=0, moi=0, xa=.2, nen='#F8D9D2', soi=1, xiu=0, phai=False, sau=None):
    """cận cảnh dây chằng: chân răng bên trái, xương bên phải. day = bề rộng khe dây chằng; ho = hõm tiêu xương; moi = lớp xương mới; xiu = vùng bị ép chết"""
    def f(o):
        x0, x1 = o.X(xa), o.X(xa + day); a = o.x - 9; y0, y1 = o.y - 9, o.y + o.h + 9; s = R(a, y0, o.w + 18, o.h + 18, 0, nen, K0, 0); r = random.Random(int(o.x + o.y))
        n = 7; ph = [(x1 + (6 if i % 2 else -4), y0 + (y1 - y0) * i / n) for i in range(n + 1)]; d = f'M{ph[0][0]:.0f},{ph[0][1]:.0f} '
        for i in range(n): k = o.w * .05 * ho if ho and i % 2 == 0 else 0; d += f'C{ph[i][0]+k*1.5:.0f},{ph[i][1]+8:.0f} {ph[i+1][0]+k*1.5:.0f},{ph[i+1][1]-8:.0f} {ph[i+1][0]:.0f},{ph[i+1][1]:.0f} '
        ds = []
        for _ in range(int(o.w * o.h / 5000)):
            x, y, q, t = x1 + 50 + (o.x + o.w - x1 - 50) * r.random(), o.Y(r.random()), 14 + 20 * r.random(), 9 + 12 * r.random()
            if len(ds) < o.w * o.h / 22000 and all(abs(x - u) > q + c + 14 or abs(y - v) > t + e_ + 12 for u, v, c, e_ in ds): ds.append((x, y, q, t))
        s += P(d + f'L{o.x+o.w+9},{y1} V{y0} Z', '#F1DFB2', '#B8955A', 6)
        if moi: s += P(d, K0, '#FBF2D6', 26) + P(d, K0, '#B8955A', 5)
        s += ''.join(P(f'M{x-q:.0f},{y:.0f} C{x-q:.0f},{y-t:.0f} {x+q*.8:.0f},{y-t*1.1:.0f} {x+q:.0f},{y-t*.1:.0f} C{x+q*1.1:.0f},{y+t:.0f} {x-q*.8:.0f},{y+t*1.1:.0f} {x-q:.0f},{y:.0f} Z', '#E3C98C', '#CDAE6B', 3) for x, y, q, t in ds)
        if soi:
            m = max(4, int(o.h / 54)); s += ''.join(P(f'M{x0-4:.0f},{o.y+o.h*(i+.7)/m:.0f} ' + (f'L{x1+4:.0f},{o.y+o.h*(i+.35)/m:.0f}' if day > .11 else f'q{(x1-x0)*.5:.0f},{16 if i%2 else -16} {x1-x0+6:.0f},0'), K0, '#C78A5A', 5) for i in range(m))
        if xiu: s += R(x0, o.Y(.3), x1 - x0, o.h * .4, 14, '#E9E4DC', '#A9A3A8', 4, 'opacity=".92"')
        s += P(f'M{a},{y0} H{x0:.0f} C{x0+8:.0f},{o.Y(.33):.0f} {x0-8:.0f},{o.Y(.66):.0f} {x0:.0f},{y1} H{a} Z', CREAM, INK, 6) + P(f'M{x0-22:.0f},{y0} C{x0-14:.0f},{o.Y(.33):.0f} {x0-30:.0f},{o.Y(.66):.0f} {x0-22:.0f},{y1}', K0, '#DCC58E', 5)
        s_ = G(f'translate({2*o.x+o.w},0) scale(-1,1)', s) if phai else s; return s_ + (sau(o) if sau else '')
    return f
def matrang(mc=True, dom=0, bam=0, nen='#FBFBF7', ax=0, sau=None):
    """mặt răng phóng lớn, bên trái là mắc cài khổng lồ; dom = đốm trắng; bam = mảng bám ở chân mắc cài"""
    def f(o):
        a, w = o.x - 9, o.w + 18; X, Y = o.X, o.Y; s = R(a, o.y - 9, w, o.h + 18, 0, '#F8E9E3', K0, 0) + P(f'M{a},{Y(.72):.0f} C{X(.3):.0f},{Y(.68):.0f} {X(.7):.0f},{Y(.75):.0f} {a+w},{Y(.7):.0f} V{o.y+o.h+9} H{a} Z', nen, INK, 6) + P(f'M{X(.34):.0f},{Y(.84):.0f} h{o.w*.14:.0f} M{X(.7):.0f},{Y(.88):.0f} h{o.w*.18:.0f}', K0, '#E3E9EC', 8)
        if dom: s += ''.join(P(f'M{X(x-w_):.0f},{Y(y):.0f} C{X(x-w_*.6):.0f},{Y(y-.05):.0f} {X(x+w_*.6):.0f},{Y(y-.04):.0f} {X(x+w_):.0f},{Y(y+.005):.0f} C{X(x+w_*.8):.0f},{Y(y+.06):.0f} {X(x-w_*.7):.0f},{Y(y+.07):.0f} {X(x-w_):.0f},{Y(y):.0f} Z', '#FFFFFF', '#CFC9BC', 5) + P(f'M{X(x-w_*.5):.0f},{Y(y+.005):.0f} h{o.w*w_*.4:.0f} M{X(x+.01):.0f},{Y(y+.03):.0f} h{o.w*w_*.5:.0f}', K0, '#DDD6C8', 4) for x, y, w_ in ((.42, .82, .1), (.66, .86, .08))[:dom])
        if mc:
            s += P(f'M{a},{Y(.18):.0f} H{X(.2):.0f} V{Y(.3):.0f} H{X(.12):.0f} V{Y(.44):.0f} H{X(.2):.0f} V{Y(.56):.0f} H{X(.24):.0f} V{Y(.71):.0f} H{a} Z', MC, INK, 7) + P(f'M{a},{Y(.37):.0f} H{X(1.02):.0f}', K0, INK, 26) + P(f'M{a},{Y(.37):.0f} H{X(1.02):.0f}', K0, '#C6D0DB', 18) + P(f'M{X(.03):.0f},{Y(.24):.0f} h{o.w*.08:.0f}', K0, '#EEF3F7', 8)
        if bam: s += P(f'M{X(.2):.0f},{Y(.71):.0f} C{X(.22):.0f},{Y(.6):.0f} {X(.28):.0f},{Y(.6):.0f} {X(.31):.0f},{Y(.64):.0f} C{X(.36):.0f},{Y(.58):.0f} {X(.42):.0f},{Y(.62):.0f} {X(.44):.0f},{Y(.66):.0f} C{X(.5):.0f},{Y(.64):.0f} {X(.54):.0f},{Y(.68):.0f} {X(.56):.0f},{Y(.725):.0f} C{X(.44):.0f},{Y(.74):.0f} {X(.3):.0f},{Y(.72):.0f} {X(.2):.0f},{Y(.71):.0f} Z', '#E6D27F', INK, 5)
        return s + (sau(o) if sau else '')
    return f
def hangr(lech=None, mc=True, y=.3, n=6, w=.075, h=.44, nuou=True, sau=None, x=None):
    """hàng răng cửa trên trong khung truyện"""
    def f(o):
        a, W_ = o.x - 9, o.w + 18; ww, hh = o.w * w, o.h * h; x0 = o.X(.5) - (2 * ww + 2) * n / 2 if x is None else o.X(x); L_ = {k: (v[0] * o.w, v[1] * o.h, v[2]) for k, v in (lech or {}).items()}
        s = R(a, o.y - 9, W_, o.h + 18, 0, '#7E3A48', K0, 0) + hangtruoc(x0, o.Y(y), ww, hh, n, 1, L_, mc, sw=5)
        if nuou: s = R(a, o.y - 9, W_, o.h + 18, 0, '#7E3A48', K0, 0) + P(f'M{a},{o.y-9} H{a+W_} V{o.Y(y+.02):.0f} ' + ' '.join(f'Q{x0+(2*ww+2)*(i+.5):.0f},{o.Y(y-.05):.0f} {x0+(2*ww+2)*i:.0f},{o.Y(y+.05):.0f}' for i in range(n, -2, -1)) + f' L{a},{o.Y(y+.03):.0f} Z', NUOU, INK, 6) + hangtruoc(x0, o.Y(y), ww, hh, n, 1, L_, mc, sw=5)
        return s + (sau(o) if sau else '')
    return f

# ---------- hình cho trang giải thích ----------
def chop(cx, yt, h, w, ngan=0, sw=5, mau='#FFFDF6', chan='#F3E2B8', tl=.4, q=0, gai=0):
    """răng cửa một chân nhìn thẳng, thân ở trên, chóp ở dưới. ngan = phần chân răng bị mất (0–1)"""
    yc = h * tl; r = h - yc; b = r * (1 - ngan); k = ngan
    def x(t): return w * .74 * (1 - .74 * t ** 1.5)
    n = 14; tt = [i / n * (1 - k) for i in range(n + 1)]; p = [(x(t), yc + r * t) for t in tt]; e_ = x(tt[-1]); day = [(e_ * .5, yc + b + (h * .03 if not gai else -h * .012)), (0, yc + b + (h * .045 if not gai else h * .02)), (-e_ * .5, yc + b + (h * .03 if not gai else -h * .015))]
    s = P(tr2([(w * .5, yc * .72)] + p + day + [(-a, y) for a, y in p[::-1]] + [(-w * .5, yc * .72)]) + ' Z', chan, INK, sw) + P(f'M{-w*.74:.1f},{yc:.1f} C{-w*.95:.1f},{yc*.6:.1f} {-w*1.02:.1f},{yc*.2:.1f} {-w*.94:.1f},0 H{w*.94:.1f} C{w*1.02:.1f},{yc*.2:.1f} {w*.95:.1f},{yc*.6:.1f} {w*.74:.1f},{yc:.1f} C{w*.3:.1f},{yc*.84:.1f} {-w*.3:.1f},{yc*.84:.1f} {-w*.74:.1f},{yc:.1f} Z', mau, INK, sw)
    return G(f'translate({cx:.1f},{yt:.1f}) rotate({q},0,{h*.62:.1f})', s)
def bong(cx, yt, h, w, tl=.4, q=0, mau='#8C8390', sw=4):   # bóng răng cũ, nét đứt
    yc = h * tl; r = h - yc; p = [(w * .74 * (1 - .74 * (i / 14) ** 1.5), yc + r * i / 14) for i in range(15)]
    return G(f'translate({cx:.1f},{yt:.1f}) rotate({q},0,{h*.62:.1f})', P(f'M{-w*.74:.1f},{yc:.1f} C{-w*.95:.1f},{yc*.6:.1f} {-w*1.02:.1f},{yc*.2:.1f} {-w*.94:.1f},0 H{w*.94:.1f} C{w*1.02:.1f},{yc*.2:.1f} {w*.95:.1f},{yc*.6:.1f} {w*.74:.1f},{yc:.1f}', K0, mau, sw, 'stroke-dasharray="9 7"') + P(tr2(p) + f' Q0,{h*1.04:.1f} ' + ' L'.join(f'{-a:.1f},{y:.1f}' for a, y in p[::-1]), K0, mau, sw, 'stroke-dasharray="9 7"'))
def cuaben(x, y, s=1, q=0, tren=1, mau='#FFFDF6', chan='#F3E2B8'):
    """răng cửa nhìn từ bên, mặt môi bên phải, rìa cắn ở (x,y)"""
    g = P('M20,-84 C20,-140 8,-190 -6,-214 C-22,-190 -30,-140 -30,-84 Z', chan, INK, 5 / s) + P('M-5,0 L7,0 C20,-28 25,-58 20,-88 C6,-80 -14,-80 -30,-88 C-28,-66 -12,-40 -5,0 Z', mau, INK, 5 / s)
    return G(f'translate({x},{y}) rotate({q}) scale({s},{s if tren else -s})', g)
def coi(x, y, w, h, tren=1, k=2, mau='#FFFDF6', sw=4.5):
    """thân răng sau nhìn từ má, x là mép trái, y là bờ nướu. k = số múi (1 nanh, 2 cối)"""
    if k == 1: d = f'M{w*.1:.1f},0 C{-w*.02:.1f},{h*.35:.1f} {w*.02:.1f},{h*.7:.1f} {w*.5:.1f},{h*1.06:.1f} C{w*.98:.1f},{h*.7:.1f} {w*1.02:.1f},{h*.35:.1f} {w*.9:.1f},0 C{w*.6:.1f},{-h*.14:.1f} {w*.4:.1f},{-h*.14:.1f} {w*.1:.1f},0 Z'
    elif k == 3: d = f'M{w*.12:.1f},0 C{-w*.02:.1f},{h*.35:.1f} {w*.0:.1f},{h*.62:.1f} {w*.1:.1f},{h*.76:.1f} L{w*.5:.1f},{h*.98:.1f} L{w*.9:.1f},{h*.76:.1f} C{w*1.0:.1f},{h*.62:.1f} {w*1.02:.1f},{h*.35:.1f} {w*.88:.1f},0 C{w*.6:.1f},{-h*.12:.1f} {w*.4:.1f},{-h*.12:.1f} {w*.12:.1f},0 Z'
    else: d = f'M{w*.1:.1f},0 C{-w*.02:.1f},{h*.3:.1f} {-w*.01:.1f},{h*.6:.1f} {w*.06:.1f},{h*.78:.1f} C{w*.12:.1f},{h*.96:.1f} {w*.3:.1f},{h*.98:.1f} {w*.5:.1f},{h*.78:.1f} C{w*.7:.1f},{h*.98:.1f} {w*.88:.1f},{h*.96:.1f} {w*.94:.1f},{h*.78:.1f} C{w*1.01:.1f},{h*.6:.1f} {w*1.02:.1f},{h*.3:.1f} {w*.9:.1f},0 C{w*.6:.1f},{-h*.1:.1f} {w*.4:.1f},{-h*.1:.1f} {w*.1:.1f},0 Z'
    return G(f'translate({x:.1f},{y:.1f})' + ('' if tren else ' scale(1,-1)'), P(d, mau, INK, sw) + (P(f'M{w*.5:.1f},{h*.76:.1f} V{h*.36:.1f}', K0, '#C9BFA8', sw * .7) if k == 2 else ''))
def nho_(x, y, r=26, mau='#C49AC9', chu=''):   # tế bào nhỏ trong hình giải thích
    return P(f'M{x-r:.0f},{y:.0f} C{x-r:.0f},{y-r:.0f} {x+r:.0f},{y-r:.0f} {x+r:.0f},{y:.0f} l{-r*.25:.0f},{r*.5:.0f} l{-r*.25:.0f},{-r*.34:.0f} l{-r*.25:.0f},{r*.4:.0f} l{-r*.25:.0f},{-r*.4:.0f} l{-r*.25:.0f},{r*.4:.0f} l{-r*.25:.0f},{-r*.4:.0f} l{-r*.25:.0f},{r*.34:.0f} Z', mau, INK, 4) + ''.join(C(x + a * r, y - r * .36, r * .13, '#7C5590', K0, 0) for a in (-.45, 0, .45))
def tcb_(x, y, r=17): return R(x - r, y - r, 2 * r, 2 * r, r * .5, '#6FBF9B', INK, 4) + C(x + r * .25, y - r * .1, r * .32, '#2F6F58', K0, 0)
def bez(p0, p1, p2, p3, n=20): return [tuple((1 - t) ** 3 * p0[k] + 3 * (1 - t) ** 2 * t * p1[k] + 3 * (1 - t) * t * t * p2[k] + t ** 3 * p3[k] for k in (0, 1)) for t in [i / n for i in range(n + 1)]]
def lom_(x, y0, y1, w, n, sg): h = (y1 - y0) / n; return ''.join(f' q{sg*w:.0f},{h*.5:.0f} 0,{h:.0f}' for _ in range(n))
