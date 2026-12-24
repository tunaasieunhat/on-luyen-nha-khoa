# Dùng chung cho số 5: trụ implant, mão răng, cầu răng, hàm giả, xương quanh implant
import sys, os, re
_d = os.path.dirname(os.path.abspath(__file__)); sys.path += [_d + '/../so4', _d + '/../so3']
from nc import *
import nc, rk
TITAN, SU, SUV = '#B7C4D1', '#FFFFFF', '#FFF3D6'
def tr2(p): return 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in p)
def fix(cx, y, h, a, sw=4, mau=TITAN, q=0, n=None):
    """thân implant: đỉnh ở y, dài h, nửa bề rộng a"""
    n = n or max(5, round(h / (a * .62))); c = h * .84 / n; p = [(a * .94, 0), (a * .94, h * .07)]
    for i in range(n): r = a * (1 - .34 * (i / n) ** 1.7); p += [(r * 1.06, h * .07 + c * (i + .42)), (r * .8, h * .07 + c * (i + 1))]
    p += [(a * .46, h * .96)]; ph = p + [(-x, t) for x, t in p[::-1]]
    d = tr2(p) + f' Q0,{h*1.04:.1f} {-a*.46:.1f},{h*.96:.1f} L' + ' L'.join(f'{-x:.1f},{t:.1f}' for x, t in p[::-1][1:]) + ' Z'
    s = P(d, mau, INK, sw) + P(' '.join(f'M{-a*(1-.34*(i/n)**1.7)*1.0:.1f},{h*.07+c*(i+.42):.1f} L{a*(1-.34*(i/n)**1.7)*1.0:.1f},{h*.07+c*(i+.42)-c*.3:.1f}' for i in range(1, n)), K0, '#7F90A2', sw * .6) + P(f'M{-a*.5:.1f},{h*.12:.1f} V{h*.7:.1f}', K0, '#E9EFF4', sw * 1.2)
    return G(f'translate({cx:.1f},{y:.1f}) rotate({q})', s)
def tru(cx, y, a, h, sw=4, mau='#D5DCE5'): return P(f'M{cx-a*.62:.1f},{y:.1f} L{cx-a*.78:.1f},{y-h*.25:.1f} L{cx-a*.5:.1f},{y-h:.1f} H{cx+a*.5:.1f} L{cx+a*.78:.1f},{y-h*.25:.1f} L{cx+a*.62:.1f},{y:.1f} Z', mau, INK, sw)
def mao_(cx, y, w, h, sw=4, mau=SU):
    """mão răng cối nhìn ngang: bờ dưới ở y, nửa bề rộng w"""
    return P(f'M{cx-w*.72:.1f},{y:.1f} C{cx-w*1.04:.1f},{y-h*.3:.1f} {cx-w*1.06:.1f},{y-h*.8:.1f} {cx-w*.82:.1f},{y-h*.97:.1f} C{cx-w*.6:.1f},{y-h*1.1:.1f} {cx-w*.24:.1f},{y-h*.94:.1f} {cx:.1f},{y-h*.93:.1f} C{cx+w*.24:.1f},{y-h*.94:.1f} {cx+w*.6:.1f},{y-h*1.1:.1f} {cx+w*.82:.1f},{y-h*.97:.1f} C{cx+w*1.06:.1f},{y-h*.8:.1f} {cx+w*1.04:.1f},{y-h*.3:.1f} {cx+w*.72:.1f},{y:.1f} C{cx+w*.3:.1f},{y+h*.09:.1f} {cx-w*.3:.1f},{y+h*.09:.1f} {cx-w*.72:.1f},{y:.1f} Z', mau, INK, sw) + P(f'M{cx-w*.78:.1f},{y-h*.72:.1f} q{-w*.06:.1f},{h*.2:.1f} 0,{h*.34:.1f}', K0, '#DDE7EF', sw * 1.4)
def cuarang(cx, y, w, h, sw=4, mau=SU): return P(f'M{cx-w*.66:.1f},{y:.1f} C{cx-w*.9:.1f},{y-h*.5:.1f} {cx-w*1.02:.1f},{y-h*.8:.1f} {cx-w*.94:.1f},{y-h:.1f} H{cx+w*.94:.1f} C{cx+w*1.02:.1f},{y-h*.8:.1f} {cx+w*.9:.1f},{y-h*.5:.1f} {cx+w*.66:.1f},{y:.1f} C{cx+w*.3:.1f},{y+h*.14:.1f} {cx-w*.3:.1f},{y+h*.14:.1f} {cx-w*.66:.1f},{y:.1f} Z', mau, INK, sw)
def rangimp(cx, ym, yx, a, h, w=None, hm=None, sw=4, mau=SU, cat=False):
    """cả bộ: implant ở mức xương yx, trụ nối, mão tới bờ nướu ym"""
    w = w or a * 2.1; hm = hm or a * 3.1; s = tru(cx, yx + 2, a, yx - ym + hm * .55, sw) + fix(cx, yx, h, a, sw)
    m = mao_(cx, ym + 4, w, hm, sw, mau)
    if cat: m = trong(m, .62)
    return s + m + (P(f'M{cx-a*.2:.1f},{ym-hm*.9:.1f} V{yx+h*.34:.1f} M{cx+a*.2:.1f},{ym-hm*.9:.1f} V{yx+h*.34:.1f}', K0, '#6B7C8F', sw * .7, 'stroke-dasharray="7 5"') if cat else '')
def rmol(x, ym, s=.7, q=0, mau='#FFFDF6', chu=''):
    """răng cối thật, cổ răng ở đúng bờ nướu ym"""
    return rs(x, ym - 2 * s, s, q, mau, chu)
def rtrenv(x, ym, s=.7, q=0, mau='#FFFDF6'): return G(f'translate({x},{ym}) scale(1,-1)', rg(0, -2 * s, s, q, mau, 6 / s))
def hamduoi(x, ym, w, h, yx=26): return xh(x, ym, w, h, yx, )
def hamtren(x, ym, w, h, yx=26, lom=None):   # lật ngược: nướu ở dưới, xương ở trên
    return G(f'translate(0,{ym}) scale(1,-1)', xh(x, 0, w, h, yx))
def hamgiav(cx, y, w, s=1, sw=4, n=8):
    """hàm giả nhìn trước, nền hồng, răng quay xuống"""
    z = w / 208; return G(f'translate({cx},{y}) scale({z:.3f})', ''.join(P(f'M{-98+i*24.5:.0f},{10-22*math.sin((i+.5)*math.pi/n):.0f} v{26 if 1 < i < 6 else 20} q12,13 24.5,0 v{-26 if 1 < i < 6 else -20} Z', '#FFFDF6', INK, sw / z * .8) for i in range(n)) + P('M-104,26 C-116,-34 -66,-74 0,-74 C66,-74 116,-34 104,26 C96,10 84,6 74,8 C52,-4 28,-8 0,-8 C-28,-8 -52,-4 -74,8 C-84,6 -96,10 -104,26 Z', '#E98B96', INK, sw / z))
def trong(s, op=.6): return re.sub(r'fill="(#[^"]+)"', lambda m: f'fill="{m[1]}" fill-opacity="{op}"', s, count=1)   # tô trong suốt hình đầu tiên
def nh(t, x, y, w, size=21, dam=800, nen_='#fff', neo='middle'):
    w = max(w, len(t) * size * .56 + 18); return R(x - w / 2, y - size * .98, w, size * 1.42, 8, nen_, INK, 3) + L(t, x, y + size * .12, size, 'middle', dam=dam)

# ---------- bối cảnh truyện ----------
def _ren(o, x, bien, n=5, tren=None):   # mép ren implant dọc bên trái khung, trả về các điểm
    y0 = tren if tren is not None else o.y - 12; y1 = o.y + o.h + 12; c = (y1 - y0) / n; p = []
    for i in range(n): p += [(x, y0 + c * i), (x + bien, y0 + c * (i + .38)), (x + bien, y0 + c * (i + .5)), (x, y0 + c * (i + .88))]
    return p + [(x, y1)]
def trongxuong(ren=.13, khe=0, nen='#F4E4BA', phai=False, moi=None, sau=None):
    """trong xương hàm, sát mặt ren implant. khe = khoảng hở (tỷ lệ bề rộng)"""
    def f(o):
        a, w = o.x - 9, o.w + 18; s = R(a, o.y - 9, w, o.h + 18, 0, nen, K0, 0); r = random.Random(int(o.x * 3 + o.y))
        ds = []
        for _ in range(int(o.w * o.h / 5000)):
            x, y, q, t = o.X(.2 + .8 * r.random()), o.Y(r.random()), 16 + 22 * r.random(), 10 + 14 * r.random()
            if len(ds) < o.w * o.h / 15000 and all(abs(x - u) > q + c + 14 or abs(y - v) > t + d + 12 for u, v, c, d in ds): ds.append((x, y, q, t))
        s += ''.join(P(f'M{x-q:.0f},{y:.0f} C{x-q:.0f},{y-t:.0f} {x+q*.8:.0f},{y-t*1.1:.0f} {x+q:.0f},{y-t*.1:.0f} C{x+q*1.1:.0f},{y+t:.0f} {x-q*.8:.0f},{y+t*1.1:.0f} {x-q:.0f},{y:.0f} Z', '#E9D29A', '#D5B87A', 3) for x, y, q, t in ds)
        if ren:
            k = o.w * khe; p = _ren(o, o.X(ren), o.w * .055)
            if khe or moi: s += P(tr2([(x + max(k, 16), y) for x, y in p]) + f' L{a},{p[-1][1]:.0f} L{a},{p[0][1]:.0f} Z', moi or '#F6D9D2', '#CDAE6B', 4)
            s += P(tr2(p) + f' L{a},{p[-1][1]:.0f} L{a},{p[0][1]:.0f} Z', TITAN, INK, 6) + P(tr2([(x - o.w * .045, y) for x, y in p[1:-1]]), K0, '#E4EBF1', 6)
        s_ = G(f'translate({2*o.x+o.w},0) scale(-1,1)', s) if phai else s
        return s_ + (sau(o) if sau else '')
    return f
def nhaxoang(y=.62, day=.1, ghep=0, nuou=.86, sau=None):
    """hàm trên vùng răng cối: phía trên là xoang hàm, sàn xoang ở y, xương dày 'day', ghep = khối ghép đội sàn lên"""
    def f(o):
        a, w = o.x - 9, o.w + 18; Y = o.Y; s = R(a, o.y - 9, w, o.h + 18, 0, '#CDE6F1', K0, 0) + P(f'M{o.X(.1):.0f},{Y(.16):.0f} q{o.w*.1:.0f},{-o.h*.08:.0f} {o.w*.2:.0f},0 M{o.X(.62):.0f},{Y(.12):.0f} q{o.w*.1:.0f},{-o.h*.06:.0f} {o.w*.22:.0f},{o.h*.02:.0f}', K0, '#FFFFFF', 8)
        fl = f'M{a},{Y(y-.24):.0f} C{o.X(.1):.0f},{Y(y-.04):.0f} {o.X(.24):.0f},{Y(y):.0f} {o.X(.5):.0f},{Y(y):.0f} C{o.X(.76):.0f},{Y(y):.0f} {o.X(.9):.0f},{Y(y-.04):.0f} {a+w},{Y(y-.24):.0f}'
        s += P(fl + f' V{Y(y+day):.0f} C{o.X(.7):.0f},{Y(y+day)+8:.0f} {o.X(.3):.0f},{Y(y+day)-8:.0f} {a},{Y(y+day):.0f} Z', XUONG, '#B8955A', 6)
        r = random.Random(7); s += ''.join(E(o.X(.08 + .84 * r.random()), Y(y + day * (.3 + .5 * r.random())), 9, 5, '#D9BE82', K0, 0) for _ in range(9))
        if ghep: s += P(f'M{o.X(.2):.0f},{Y(y-.006):.0f} C{o.X(.24):.0f},{Y(y-ghep):.0f} {o.X(.38):.0f},{Y(y-ghep*1.15):.0f} {o.X(.5):.0f},{Y(y-ghep*1.12):.0f} C{o.X(.64):.0f},{Y(y-ghep*1.15):.0f} {o.X(.78):.0f},{Y(y-ghep):.0f} {o.X(.82):.0f},{Y(y-.006):.0f} Z', '#F6EBCB', '#C98C86', 6) + ''.join(R(o.X(.28 + .46 * r.random()), Y(y - ghep * (.12 + .7 * r.random())), 17, 13, 4, '#E8D29A', '#B8955A', 2.6) for _ in range(20))
        s += P(f'M{a},{Y(y+day):.0f} C{o.X(.3):.0f},{Y(y+day)-8:.0f} {o.X(.7):.0f},{Y(y+day)+8:.0f} {a+w},{Y(y+day):.0f} V{Y(nuou+.12):.0f} C{o.X(.7):.0f},{Y(nuou+.12)+10:.0f} {o.X(.3):.0f},{Y(nuou+.12)-8:.0f} {a},{Y(nuou+.12):.0f} Z', NUOU, INK, 6) + R(a, Y(nuou + .125), w, o.h * .3, 0, '#7E3A48', K0, 0)
        return s + (sau(o) if sau else '')
    return f
def quanhimp(ym=.4, yx=.66, viem=0, bam=0, nen='#F8E9E3', sau=None):
    """cổ implant bên trái: mão, trụ nối, ren; nướu và xương bên phải"""
    def f(o):
        a, w = o.x - 9, o.w + 18; X, Y = o.X, o.Y; y1 = o.y + o.h + 12; s = R(a, o.y - 9, w, o.h + 18, 0, nen, K0, 0); m = mix(NUOU, NVIEM, viem); g = o.w * (.012 + .03 * viem); xr = X(.2)
        s += P(f'M{xr+g:.0f},{Y(ym+.02):.0f} C{X(.27):.0f},{Y(ym-.06-.04*viem):.0f} {X(.36):.0f},{Y(ym-.04-.04*viem):.0f} {X(.48):.0f},{Y(ym+.02):.0f} S{X(.85):.0f},{Y(ym+.08):.0f} {a+w},{Y(ym+.07):.0f} V{y1:.0f} H{X(.1):.0f} V{Y(yx):.0f} L{xr+g:.0f},{Y(yx-.02):.0f} Z', m, INK, 6) + P(f'M{X(.29):.0f},{Y(ym+.03):.0f} C{X(.38):.0f},{Y(ym+.01):.0f} {X(.46):.0f},{Y(ym+.06):.0f} {X(.56):.0f},{Y(ym+.09):.0f}', K0, mix(m, '#ffffff', .5), 6)
        if yx < 1: s += P(f'M{X(.1):.0f},{y1:.0f} V{Y(yx+.05*viem):.0f} H{X(.24):.0f} C{X(.34):.0f},{Y(yx-.05):.0f} {X(.5):.0f},{Y(yx-.03-.06*viem):.0f} {X(.66):.0f},{Y(yx-.01-.08*viem):.0f} S{a+w-20:.0f},{Y(yx+.03-.08*viem):.0f} {a+w},{Y(yx+.02-.08*viem):.0f} V{y1:.0f} Z', XUONG, '#B8955A', 5) + ''.join(E(X(q), Y(yx + .1 + t), 9, 5, '#D9BE82', K0, 0) for q, t in ((.4, .02), (.55, .08), (.72, .03), (.86, .09), (.48, .16), (.66, .18)))
        yv = o.Y(ym + .2); p = _ren(o, X(.17), o.w * .05, 4, yv); s += P(tr2(p) + f' L{a},{y1:.0f} L{a},{yv:.0f} Z', TITAN, INK, 6) + P(f'M{a},{yv:.0f} H{X(.19):.0f} L{X(.165):.0f},{Y(ym+.02):.0f} H{a} Z', '#D5DCE5', INK, 6) + P(f'M{a},{o.y-12} H{X(.25):.0f} C{X(.27):.0f},{Y(ym*.5):.0f} {X(.24):.0f},{Y(ym-.08):.0f} {X(.18):.0f},{Y(ym+.05):.0f} C{X(.1):.0f},{Y(ym+.075):.0f} {X(.05):.0f},{Y(ym+.075):.0f} {a},{Y(ym+.07):.0f} Z', '#FFFFFF', INK, 6) + P(f'M{X(.2):.0f},{o.y+8} C{X(.215):.0f},{Y(ym*.4):.0f} {X(.2):.0f},{Y(ym-.12):.0f} {X(.17):.0f},{Y(ym-.06):.0f}', K0, '#DDE7EF', 8)
        if bam: s += P(f'M{X(.245):.0f},{Y(ym-.18):.0f} C{X(.285):.0f},{Y(ym-.16):.0f} {X(.27):.0f},{Y(ym-.08):.0f} {X(.262):.0f},{Y(ym-.03):.0f} C{X(.25):.0f},{Y(ym+.05):.0f} {X(.24):.0f},{Y(ym+.12):.0f} {X(.2):.0f},{Y(ym+.16):.0f} L{X(.17):.0f},{Y(ym+.07):.0f} C{X(.21):.0f},{Y(ym):.0f} {X(.24):.0f},{Y(ym-.08):.0f} {X(.245):.0f},{Y(ym-.18):.0f} Z', '#E6D27F', INK, 5)
        return s + (sau(o) if sau else '')
    return f
def duoiham(yr=.62, hope=.03, nen='#8A4452', sau=None):
    """dưới nền hàm giả: tấm nhựa hồng ở trên, sống hàm ở dưới, màng nước bọt ở giữa; hope = khe hở"""
    def f(o):
        a, w = o.x - 9, o.w + 18; X, Y = o.X, o.Y; s = R(a, o.y - 9, w, o.h + 18, 0, '#BFE3F2' if hope < .06 else nen, K0, 0)
        c = lambda q: f'M{a},{Y(q+.16):.0f} C{X(.16):.0f},{Y(q+.12):.0f} {X(.24):.0f},{Y(q):.0f} {X(.5):.0f},{Y(q):.0f} C{X(.76):.0f},{Y(q):.0f} {X(.84):.0f},{Y(q+.12):.0f} {a+w},{Y(q+.16):.0f}'
        s += P(c(yr - hope) + f' V{o.y-12} H{a} Z', '#E98B96', INK, 6) + P(c(yr) + f' V{o.y+o.h+12} H{a} Z', NUOU, INK, 6) + P(c(yr + .09) + f' V{o.y+o.h+12} H{a} Z', XUONG, '#B8955A', 5)
        return s + (sau(o) if sau else '')
    return f
def hoisang(o): return R(o.x - 9, o.y - 9, o.w + 18, o.h + 18, 0, '#2A2F66', K0, 0)
