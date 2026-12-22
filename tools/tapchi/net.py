# Nét cọ tay: biến mọi đường hình học thành nét mực có run tay, chỗ dày chỗ mỏng; và làm dịu màu.
import math, re
PHA = [0.0]                     # pha run tay, đổi theo từng hình để không hình nào giống hệt hình nào
def dat(p): PHA[0] = p * 1.7
def run(x, y, a):
    p = PHA[0]
    return (x + a * (math.sin(.031 * x + .047 * y + p) + .55 * math.sin(.083 * x - .061 * y + 2.1 * p + 1) + .25 * math.sin(.19 * y + p)),
            y + a * (math.sin(.043 * x - .029 * y + 1.3 * p + 2) + .55 * math.sin(.071 * x + .089 * y + .7 * p) + .25 * math.sin(.17 * x + 2 * p)))
_num = re.compile(r'[MmLlHhVvCcSsQqTtAaZz]|-?(?:\d+\.\d*|\.\d+|\d+)(?:e-?\d+)?')
def _cung(x1, y1, rx, ry, phi, fa, fs, x2, y2):
    if rx == 0 or ry == 0 or (x1 == x2 and y1 == y2): return [(x2, y2)]
    ph = math.radians(phi); c, s = math.cos(ph), math.sin(ph); dx, dy = (x1 - x2) / 2, (y1 - y2) / 2; xp, yp = c * dx + s * dy, -s * dx + c * dy
    l = xp * xp / rx / rx + yp * yp / ry / ry
    if l > 1: rx *= math.sqrt(l); ry *= math.sqrt(l)
    q = max(0, (rx * rx * ry * ry - rx * rx * yp * yp - ry * ry * xp * xp) / (rx * rx * yp * yp + ry * ry * xp * xp)); q = math.sqrt(q) * (-1 if fa == fs else 1)
    cxp, cyp = q * rx * yp / ry, -q * ry * xp / rx; cx, cy = c * cxp - s * cyp + (x1 + x2) / 2, s * cxp + c * cyp + (y1 + y2) / 2
    t1 = math.atan2((yp - cyp) / ry, (xp - cxp) / rx); t2 = math.atan2((-yp - cyp) / ry, (-xp - cxp) / rx); d = t2 - t1
    if fs and d < 0: d += 2 * math.pi
    if not fs and d > 0: d -= 2 * math.pi
    n = max(6, int(abs(d) * max(rx, ry) / 5)); return [(cx + rx * math.cos(t1 + d * i / n) * c - ry * math.sin(t1 + d * i / n) * s, cy + rx * math.cos(t1 + d * i / n) * s + ry * math.sin(t1 + d * i / n) * c) for i in range(1, n + 1)]
_nho = {}
def tach(d):
    """đường SVG -> [(điểm..., kín?, chỉ số góc nhọn)]"""
    if d in _nho: return _nho[d]
    tk = _num.findall(d); i = 0; ra = []; p = []; goc = set(); x = y = sx = sy = 0.0; cm = 'M'; lc = None; kin = False
    def dong(k):
        nonlocal p, goc
        if len(p) > 1: ra.append((p, k, goc))
        p = []; goc = set()
    def bez(a, b, c, e):
        L = math.dist(a, b) + math.dist(b, c) + math.dist(c, e); n = max(4, min(60, int(L / 6)))
        for j in range(1, n + 1):
            t = j / n; u = 1 - t; p.append((u**3 * a[0] + 3 * u * u * t * b[0] + 3 * u * t * t * c[0] + t**3 * e[0], u**3 * a[1] + 3 * u * u * t * b[1] + 3 * u * t * t * c[1] + t**3 * e[1]))
    def doan(X, Y):
        n = max(1, min(80, int(math.hypot(X - x, Y - y) / 9)))
        for j in range(1, n + 1): p.append((x + (X - x) * j / n, y + (Y - y) * j / n))
    def f():
        nonlocal i; v = float(tk[i]); i += 1; return v
    while i < len(tk):
        if tk[i].isalpha(): cm = tk[i]; i += 1
        c = cm.lower(); r = cm.islower()
        if c == 'z':
            if p and math.dist(p[-1], (sx, sy)) > .5: doan(sx, sy)
            dong(True); x, y = sx, sy; lc = None; p = []; continue
        if not p and c != 'm': p = [(x, y)]
        if c == 'm':
            dong(False); a, b = f(), f(); x, y = (x + a, y + b) if r else (a, b); sx, sy = x, y; p = [(x, y)]; cm = 'l' if r else 'L'; lc = None
        elif c in 'lhv':
            if c == 'l': a, b = f(), f(); X, Y = (x + a, y + b) if r else (a, b)
            elif c == 'h': a = f(); X, Y = (x + a if r else a), y
            else: a = f(); X, Y = x, (y + a if r else a)
            goc.add(len(p) - 1); doan(X, Y); goc.add(len(p) - 1); x, y = X, Y; lc = None
        elif c == 'c':
            v = [f() for _ in range(6)]; v = [v[k] + (x if k % 2 == 0 else y) for k in range(6)] if r else v; goc.add(len(p) - 1); bez((x, y), v[:2], v[2:4], v[4:]); lc = ('c', v[2], v[3]); x, y = v[4], v[5]
        elif c == 's':
            v = [f() for _ in range(4)]; v = [v[k] + (x if k % 2 == 0 else y) for k in range(4)] if r else v; q = (2 * x - lc[1], 2 * y - lc[2]) if lc and lc[0] == 'c' else (x, y); bez((x, y), q, v[:2], v[2:]); lc = ('c', v[0], v[1]); x, y = v[2], v[3]
        elif c in 'qt':
            if c == 'q': v = [f() for _ in range(4)]; v = [v[k] + (x if k % 2 == 0 else y) for k in range(4)] if r else v; q = v[:2]; e = v[2:]; goc.add(len(p) - 1)
            else: v = [f(), f()]; e = [v[0] + x, v[1] + y] if r else v; q = [2 * x - lc[1], 2 * y - lc[2]] if lc and lc[0] == 'q' else [x, y]
            bez((x, y), (x + 2 / 3 * (q[0] - x), y + 2 / 3 * (q[1] - y)), (e[0] + 2 / 3 * (q[0] - e[0]), e[1] + 2 / 3 * (q[1] - e[1])), e); lc = ('q', q[0], q[1]); x, y = e
        elif c == 'a':
            v = [f() for _ in range(7)]; X, Y = (x + v[5], y + v[6]) if r else (v[5], v[6]); p.extend(_cung(x, y, v[0], v[1], v[2], v[3], v[4], X, Y)); x, y = X, Y; lc = None
    dong(False)
    if len(_nho) < 20000: _nho[d] = ra
    return ra
def _s(p): return 'M' + 'L'.join(f'{a:.1f},{b:.1f}' for a, b in p)
def nen_(d, a):
    return ''.join(_s([run(*q, a) for q in p]) + ('Z' if k or True else '') for p, k, g in tach(d))
def giua(d, a): return ''.join(_s([run(*q, a) for q in p]) + ('Z' if k else '') for p, k, g in tach(d))
def muc(d, sw, a):
    """nét mực: đa giác có bề dày thay đổi"""
    ra = ''
    for p, kin, g in tach(d):
        q = [run(*v, a) for v in p]
        if kin and len(q) > 2 and math.dist(q[0], q[-1]) < 1: q = q[:-1]
        n = len(q)
        if n < 2: continue
        dai = [0.0]
        for i in range(1, n): dai.append(dai[-1] + math.dist(q[i - 1], q[i]))
        L = dai[-1] or 1; dt = sum(q[i - 1][0] * q[i][1] - q[i][0] * q[i - 1][1] for i in range(n)) if kin else 0; hg = 1 if dt > 0 else -1
        tr, ph = [], []; f1 = .021 + .006 * math.sin(PHA[0]); f2 = PHA[0] * 3
        for i in range(n):
            A = q[i - 1] if i or kin else q[0]; B = q[(i + 1) % n] if i < n - 1 or kin else q[-1]; tx, ty = B[0] - A[0], B[1] - A[1]; l = math.hypot(tx, ty) or 1; nx, ny = ty / l, -tx / l
            w = 1 + .2 * math.sin(f1 * dai[i] * 2.3 + f2) + .1 * math.sin(f1 * dai[i] * 6.1 + 2 * f2)
            if kin: w *= 1 + .3 * hg * (nx * .45 + ny * .9)          # mặt dưới, bên phải đậm hơn
            else:
                r = min(26, L * .42); w *= .34 + .66 * min(1, dai[i] / r, (L - dai[i]) / r) if L > 6 else .8; w *= 1.12
            w *= sw * .5; tr.append((q[i][0] + nx * w, q[i][1] + ny * w)); ph.append((q[i][0] - nx * w, q[i][1] - ny * w))
        if kin: ra += _s(tr) + 'Z' + _s(ph[::-1]) + 'Z'
        else: ra += _s(tr) + 'L' + _s(ph[::-1])[1:] + 'Z'
    return ra
def ong(d, w):
    """ống mềm (sợi collagen, dây thần kinh): đa giác bao quanh đường giữa, đầu tròn"""
    p = tach(d)[0][0]; n = len(p); tr, ph = [], []
    for i in range(n):
        A, B = p[max(0, i - 1)], p[min(n - 1, i + 1)]; l = math.dist(A, B) or 1; nx, ny = (B[1] - A[1]) / l, -(B[0] - A[0]) / l; r = w / 2 * (1 + .07 * math.sin(i * .5)); tr.append((p[i][0] + nx * r, p[i][1] + ny * r)); ph.append((p[i][0] - nx * r, p[i][1] - ny * r))
    A, B = p[-2], p[-1]; l = math.dist(A, B) or 1; t = (B[0] + (B[0] - A[0]) / l * w * .5, B[1] + (B[1] - A[1]) / l * w * .5)
    return _s(tr) + f'Q{t[0]+(tr[-1][0]-B[0])*.7:.1f},{t[1]+(tr[-1][1]-B[1])*.7:.1f} {t[0]:.1f},{t[1]:.1f} Q{t[0]+(ph[-1][0]-B[0])*.7:.1f},{t[1]+(ph[-1][1]-B[1])*.7:.1f} {ph[-1][0]:.1f},{ph[-1][1]:.1f} L' + 'L'.join(f'{a:.1f},{b:.1f}' for a, b in ph[::-1]) + 'Z'
# ---------- làm dịu màu (OKLab) ----------
def _lin(c): c /= 255; return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
def _gam(c): c = max(0, min(1, c)); return round(255 * (12.92 * c if c <= .0031308 else 1.055 * c ** (1 / 2.4) - .055))
_dm = {}
def diu(h, manh=.62):
    if not isinstance(h, str) or not re.fullmatch(r'#[0-9a-fA-F]{6}|#[0-9a-fA-F]{3}', h): return h
    if (h, manh) in _dm: return _dm[h, manh]
    v = h[1:] if len(h) == 7 else ''.join(c * 2 for c in h[1:]); r, g, b = (_lin(int(v[i:i + 2], 16)) for i in (0, 2, 4))
    l, m, s = (.4122214708 * r + .5363325363 * g + .0514459929 * b) ** (1/3), (.2119034982 * r + .6806995451 * g + .1073969566 * b) ** (1/3), (.0883024619 * r + .2817188376 * g + .6299787005 * b) ** (1/3)
    L, A, B = .2104542553 * l + .793617785 * m - .0040720468 * s, 1.9779984951 * l - 2.428592205 * m + .4505937099 * s, .0259040371 * l + .7827717662 * m - .808675766 * s
    C = math.hypot(A, B)
    k = 1 - manh * (.08 + .34 * min(1, C / .22)); A, B = A * k + .003 * manh, B * k + .007 * manh       # càng rực càng giảm nhiều, ngả ấm
    if .3 < L < .97: L += manh * .16 * (.80 - L) * min(1, C / .12)
    l, m, s = (L + .3963377774 * A + .2158037573 * B) ** 3, (L - .1055613458 * A - .0638541728 * B) ** 3, (L - .0894841775 * A - 1.291485548 * B) ** 3
    o = '#%02x%02x%02x' % (_gam(4.0767416621 * l - 3.3077115913 * m + .2309699292 * s), _gam(-1.2684380046 * l + 2.6097574011 * m - .3413193965 * s), _gam(-.0041960863 * l - .7034186147 * m + 1.707614701 * s))
    _dm[h, manh] = o; return o
