# Khuôn trang: phông chữ, trang mở, trang truyện
import os
from ve2 import *
UR = {'vietnamese': 'U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB', 'latin-ext': 'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+2113', 'latin': 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215'}
def _p():
    s = ''
    for ho, f, w, st in [('To', 'bungee', 400, 'normal'), ('Tua', 'paytone-one', 400, 'normal'), ('Tay', 'patrick-hand', 400, 'normal')] + [('Than', 'be-vietnam-pro', w, 'normal') for w in (400, 500, 700, 800)] + [('Than', 'be-vietnam-pro', 400, 'italic')]:
        for t in ('latin-ext', 'vietnamese', 'latin'):
            q = f'{D}/font/{f}-{t}-{w}-{st}.woff2'
            if os.path.exists(q): s += f"@font-face{{font-family:{ho};font-weight:{w};font-style:{st};src:url(file://{q}) format('woff2');unicode-range:{UR[t]}}}"
    return s
PHONG = _p()
CHU = '.tay{font-family:Tay}.to{font-family:To}.tua{font-family:Tua}.than{font-family:Than}'
def svg(s): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{s}</svg>'
TUAF = Do('paytone-one-*-400-normal.woff2')
def chuto(ds, x, y, size, mau='#FFFDF6', nhan='#F6DC8E', lh=1.12, neo='start', vien=INK, vsw=.15, bong=True):
    """chữ tựa nhiều dòng có viền mực; *từ* tô màu nhấn"""
    s = ''
    for i, d in enumerate(ds):
        ws = tu(d); yy = y + i * size * lh; tg = ''.join(f'<tspan fill="{nhan if k else mau}">{e((" " if j else "") + w)}</tspan>' for j, (w, k) in enumerate(ws)); tr = ''.join(e((" " if j else "") + w) for j, (w, k) in enumerate(ws))
        at = f'class="tua" font-size="{size}" text-anchor="{neo}" xml:space="preserve" word-spacing="{size*.1:.1f}"'
        if vien: s += (f'<text {at} x="{x+size*.06:.0f}" y="{yy+size*.07:.0f}" fill="{vien}" stroke="{vien}" stroke-width="{size*vsw:.1f}" stroke-linejoin="round">{tr}</text>' if bong else '') + f'<text {at} x="{x}" y="{yy:.0f}" fill="{vien}" stroke="{vien}" stroke-width="{size*vsw:.1f}" stroke-linejoin="round">{tr}</text>'
        s += f'<text {at} x="{x}" y="{yy:.0f}">{tg}</text>'
    return s
def trangmo(m):
    dg = [(-10, -10), (W + 10, -10), (W + 10, H + 10), (-10, H + 10)]
    s = khung(dg, m.MO, f'mở {m.SO}')
    size = getattr(m, 'COCHU', 0) or min(104, *[104 * 900 / max(1, TUAF.w(d.replace('*', ''), 104) + 10.4 * d.count(' ')) for d in m.HOI])
    s += R(54, 50, 236, 62, 31, INK, K0, 0) + T(f'CÂU HỎI {m.SO}', 172, 93, 34, '#fff', 'to')
    s += chuto(m.HOI, 54, 118 + size, size)
    tw = TO.w(m.TUA.upper(), 40) + 60; cw = min(tw, 880)
    s += G(f'translate(500,1322) rotate(-1.5)', R(-cw / 2 + 8, -34, cw, 82, 0, INK, K0, 0) + R(-cw / 2, -42, cw, 82, 0, '#FFE27A', INK, 6) + f'<text class="to" font-size="{40*min(1, 820/ (tw-60)):.0f}" text-anchor="middle" y="14" fill="{INK}">{e(m.TUA.upper())}</text>') + R(500 - 92, 1240, 184, 42, 21, '#fff', INK, 5) + T('truyện tranh', 500, 1270, 28)
    return s
def logo(x, y, a, vien=2.4):
    IDC[0] += 1; i = f'lg{IDC[0]}'; return f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{a}" height="{a}" rx="{a*.25}"/></clipPath><image href="file://{os.path.normpath(D + "/../../icon-" + ("512" if a > 60 else "192") + ".png")}" x="{x}" y="{y}" width="{a}" height="{a}" clip-path="url(#{i})"/>' + R(x, y, a, a, a * .25, K0, INK, vien)
def chantrang(so, mau=INK, chu='VÌ RĂNG?'):
    if not so: return ''
    return (T(f'{chu}', 966 if so % 2 else 34, 1394, 22, mau, 'to', 'end' if so % 2 else 'start') if 0 else '') + T(str(so), 966 if so % 2 else 34, 1394, 26, mau, 'to', 'end' if so % 2 else 'start') + T('Vì Răng? · số 1', 912 if so % 2 else 124, 1393, 24, mau, 'tay', 'end' if so % 2 else 'start') + logo(912 - 172 if so % 2 else 88, 1370, 29)
def batrang(m, so=None):
    return [svg(trangmo(m)), svg(trangtruyen(*m.T1, f'{m.__name__} tr1', '#fff') + chantrang(so and so + 1)), svg(trangtruyen(*m.T2, f'{m.__name__} tr2', '#fff') + chantrang(so and so + 2))]
def trangca(c, n):
    """trang truyện có dải tên 'Ca khó đoán' ở trên"""
    hang, ds = c; dg = luoi(hang, tren=138); s = R(0, 0, W, H, 0, '#1B1B3A', K0, 0) + R(0, 1366, W, 60, 0, '#fff', K0, 0)
    s += chuto([f'Ca khó đoán *số {n}*'], 34, 98, 68, vien=None) + T('đọc truyện, xem hồ sơ, đoán bệnh', 966, 96, 28, '#FFE27A', neo='end')
    return s + ''.join(khung(a, q, f'ca {n} khung {i+1}', 1.2) for i, (a, q) in enumerate(zip(dg, ds)))
def trangdau(m, hang, ds, so=None):
    """trang đầu của một câu: khối tên câu hỏi dịu màu ở trên, truyện bắt đầu ngay bên dưới"""
    dm = mix(diu(m.MAU), '#6B2A10' if m.MAU == CAM else INK, .24); H0 = 352; dg = luoi(hang, tren=H0)
    s = R(0, 0, W, H, 0, '#FFFFFF', K0, 0) + f'<rect x="-5" y="-5" width="1010" height="{H0-16}" fill="{mix(diu(m.MAU), "#FFFDF8", .72)}"/>' + loang(0, 0, W, H0 - 40, m.MAU, 6, .14, 3)
    size = min(92, *[92 * 880 / (TUAF.w(d.replace('*', ''), 92) + 9 * d.count(' ')) for d in m.HOI])
    s += T(f'Câu hỏi {m.SO}', 40, 74, 42, dm, neo='start')
    for i, d in enumerate(m.HOI):
        s += f'<text class="tua" x="38" y="{100+size*(.86+i*1.1):.0f}" font-size="{size:.0f}" word-spacing="{size*.08:.0f}" xml:space="preserve">' + ''.join(f'<tspan fill="{dm if n else INK}">{e((" " if j else "") + w)}</tspan>' for j, (w, n) in enumerate(tu(d))) + '</text>'
    y = 100 + size * (.86 + (len(m.HOI) - 1) * 1.1) + 48
    s += T(f'Truyện: {m.TUA}', 40, y, 36, INK, neo='start')
    return s + ''.join(khung(a, q, f'{m.__name__} đầu khung {i+1}', 1.2) for i, (a, q) in enumerate(zip(dg, ds)))
