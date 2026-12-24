# Dùng chung cho số 7: hẻm, tủ đồ, ống tủy, dụng cụ, người ngồi ghế nhìn từ bên
import sys, os
_d = os.path.dirname(os.path.abspath(__file__)); sys.path += [_d + '/../so6', _d + '/../so5', _d + '/../so4', _d + '/../so3']
from ts import *
def nhacua(x, y, w, h, tuong, mai, mo=0, he=0):
    """một căn nhà trong hẻm: cửa đóng, mắt nhìn qua khe nếu he=1"""
    c = x + w / 2; s = R(x, y, w, h, 0, tuong, INK, 5) + P(f'M{x-12},{y} L{x+w*.1:.0f},{y-h*.2:.0f} H{x+w*.9:.0f} L{x+w+12},{y} Z', mai, INK, 5); dw, dh = w * .42, h * .62; dx = x + w * .1; dy = y + h - dh
    s += R(dx, dy, dw, dh, 4, '#8A5E3B' if not mo else '#3A2C33', INK, 5) + P(f'M{dx+dw/2:.0f},{dy+6:.0f} V{y+h}', K0, INK, 4) + C(dx + dw * .42, dy + dh * .55, 4, '#F7D98A', INK, 2)
    wx, wy, ww, wh = x + w * .6, y + h * .26, w * .3, h * .24; s += R(wx, wy, ww, wh, 4, '#BFE0EA' if not he else '#3A2C33', INK, 5)
    if he: s += ''.join(E(wx + ww * k, wy + wh * .5, ww * .13, wh * .22, '#fff', INK, 3) + C(wx + ww * k - ww * .04, wy + wh * .54, ww * .055, INK, K0, 0) for k in (.32, .68))
    else: s += P(f'M{wx+ww/2:.0f},{wy:.0f} v{wh:.0f} M{wx:.0f},{wy+wh/2:.0f} h{ww:.0f}', K0, INK, 3.4)
    return s
def hem(he=(0, 1, 0, 1), nen='#DDEBEE'):
    def f(o):
        n = len(he); w = o.w / n; s = R(o.x - 9, o.y - 9, o.w + 18, o.h + 18, 0, nen, K0, 0) + P(f'M{o.x-9},{o.Y(.16):.0f} C{o.X(.3):.0f},{o.Y(.2):.0f} {o.X(.6):.0f},{o.Y(.13):.0f} {o.x+o.w+9},{o.Y(.18):.0f}', K0, '#8E9BB0', 4)
        T_ = ('#F0DCC0', '#D9E6D6', '#F1D3CC', '#DAD9EC', '#F3E4B8'); M_ = ('#C98A6E', '#8FA9A0', '#B9806F', '#8F93B5', '#C2955E')
        for i in range(n): s += nhacua(o.x + i * w + 8, o.Y(.4), w - 16, o.h * .42, mix(T_[i % 5], '#ffffff', .25), mix(M_[i % 5], '#ffffff', .2), 0, he[i])
        return s + R(o.x - 9, o.Y(.82), o.w + 18, o.h * .2 + 9, 0, '#D8D0C4', INK, 5) + P(f'M{o.X(.1):.0f},{o.Y(.91):.0f} h{o.w*.16:.0f} M{o.X(.55):.0f},{o.Y(.94):.0f} h{o.w*.22:.0f}', K0, '#B9AFA2', 5)
    return f
def tudo(o):   # ngăn tủ dụng cụ, tối
    s = R(o.x - 9, o.y - 9, o.w + 18, o.h + 18, 0, '#5C6880', K0, 0) + R(o.X(.06), o.Y(.4), o.w * .88, o.h * .66, 14, '#3F4960', INK, 7) + P(f'M{o.X(.06):.0f},{o.Y(.86):.0f} H{o.X(.94):.0f}', K0, '#2C3446', 8)
    return s + R(o.x - 9, o.Y(.9), o.w + 18, o.h * .12 + 9, 0, '#7D8BA6', INK, 6) + R(o.X(.4), o.Y(.935), o.w * .2, o.h * .03, 8, '#D5DEE7', INK, 4)
def ongtuy(o):   # trong lòng ống tủy: ngà hai bên, ống hẹp dần
    a, b = o.x - 9, o.x + o.w + 9; y0, y1 = o.y - 9, o.y + o.h + 9; X, Y = o.X, o.Y
    s = R(a, y0, b - a, y1 - y0, 0, '#F1DFA6', K0, 0) + P(f'M{X(.2):.0f},{y0} C{X(.24):.0f},{Y(.4):.0f} {X(.3):.0f},{Y(.7):.0f} {X(.4):.0f},{y1} H{X(.62):.0f} C{X(.72):.0f},{Y(.7):.0f} {X(.78):.0f},{Y(.4):.0f} {X(.82):.0f},{y0} Z', '#C9737B', INK, 7) + P(f'M{X(.26):.0f},{y0} C{X(.3):.0f},{Y(.4):.0f} {X(.35):.0f},{Y(.7):.0f} {X(.45):.0f},{y1} H{X(.57):.0f} C{X(.66):.0f},{Y(.7):.0f} {X(.72):.0f},{Y(.4):.0f} {X(.76):.0f},{y0} Z', '#8E434E', K0, 0)
    return s + P(' '.join(f'M{X(.03+.02*(i%2)):.0f},{Y(.1+.1*i):.0f} h{o.w*.1:.0f} M{X(.87):.0f},{Y(.14+.1*i):.0f} h{o.w*.09:.0f}' for i in range(9)), K0, '#DCC58E', 5)
def oso(o):   # trang sổ phóng to: hàng ô trống
    s = R(o.x - 9, o.y - 9, o.w + 18, o.h + 18, 0, '#FBF1DC', K0, 0); a = o.w / 9
    return s + ''.join(R(o.X(0) + a * (i + .35), o.Y(.62) + j * a * .8, a * .56, a * .56, 5, '#fff', '#C9B48E', 5) + (P(f'M{o.X(0)+a*(i+.45):.0f},{o.Y(.62)+j*a*.8+a*.3:.0f} l{a*.13:.0f},{a*.14:.0f} l{a*.24:.0f},{-a*.3:.0f}', K0, '#7DB396', 8) if (i + j * 9) < 3 else '') for i in range(9) for j in range(3))
def gheban(o):   # ghế nha trống
    return ghe(o.X(.5), o.Y(.66), o.h / 420) + denrang(o.X(.78), o.Y(.42), o.h / 480, -1)

# ---------- hình cho trang giải thích ----------
def hop(x, y, w, h, t, m='#fff', size=23, sub='', r=14, chu=INK):
    """hộp chữ tự xuống dòng"""
    ws, ds, l = t.split(' '), [], ''
    for q in ws:
        if len(l) + len(q) + 1 > (w - 20) / (size * .56) and l: ds.append(l); l = q
        else: l = (l + ' ' + q).strip()
    ds.append(l); n = len(ds) + (.95 if sub else 0); y0 = y + h / 2 - (n - 1) * size * .6 + size * .34
    return R(x, y, w, h, r, m, INK, 4.5) + ''.join(L(d, x + w / 2, y0 + i * size * 1.2, size, 'middle', chu, 800) for i, d in enumerate(ds)) + (L(sub, x + w / 2, y0 + len(ds) * size * 1.16, size * .86, 'middle', chu, 600) if sub else '')
def dcu(ten, x, y, s=1, q=0):
    """dụng cụ vẽ gọn, dựng đứng, đầu làm việc ở trên, (x,y) là giữa cán"""
    ca = lambda m='#D5DEE7', y1=70: R(-7, -40, 14, y1 + 40, 6, m, INK, 4) + P('M-7,20 h14 M-7,30 h14 M-7,40 h14', K0, '#8296A6', 3)
    d = {'guong': ca() + P('M0,-40 L6,-66', K0, INK, 7) + C(9, -84, 21, '#D7F1FF', INK, 4.5) + P('M0,-92 q5,-7 13,-6', K0, '#fff', 4), 'tham': ca() + P('M0,-40 L2,-72 C2,-96 -24,-100 -26,-82', K0, INK, 5), 'gap': P('M-9,70 L-5,-52 L-22,-92 M9,70 L5,-52 L-14,-94', K0, INK, 9) + P('M-9,70 L-5,-52 L-22,-92 M9,70 L5,-52 L-14,-94', K0, '#D5DEE7', 4),
         'cao': ca() + P('M0,-40 L4,-62 L-10,-78 L6,-100', K0, INK, 6), 'bay': ca('#F2B84F') + P('M0,-40 L3,-64', K0, INK, 6) + P('M-7,-64 H13 L10,-98 H-4 Z', '#D5DEE7', INK, 4), 'nhoi': ca('#8CC6AE') + P('M0,-40 L3,-70', K0, INK, 6) + R(-6, -92, 18, 24, 5, '#D5DEE7', INK, 4), 'dodoc': ca('#9CC4E0') + P('M0,-40 L6,-60 L2,-100', K0, INK, 5) + P('M0,-72 h8 M0,-84 h8', K0, D0, 4),
         'chich': R(-14, -36, 28, 84, 5, '#EAF4F8', INK, 4) + P('M0,48 V72 M-16,72 H16 M-20,-6 H20', K0, INK, 6) + P('M0,-36 V-98', K0, INK, 4) + R(-7, -14, 14, 44, 3, '#F7E3A0', INK, 3), 'kem': P('M-26,72 C-34,30 -18,4 -4,-24 L-14,-62 C-16,-84 -4,-90 -2,-74 M26,72 C34,30 18,4 4,-24 L14,-62 C16,-84 4,-90 2,-74', K0, INK, 11) + P('M-26,72 C-34,30 -18,4 -4,-24 L-14,-62 M26,72 C34,30 18,4 4,-24 L14,-62', K0, '#D5DEE7', 5) + C(0, -24, 7, '#8E9BB0', INK, 4), 'nay': ca('#C98A6E', 60) + P('M0,-40 V-64', K0, INK, 8) + P('M-9,-62 H9 L6,-100 Q0,-106 -6,-100 Z', '#D5DEE7', INK, 4)}[ten]
    return G(f'translate({x},{y}) rotate({q}) scale({s})', d)
def nguoingoi(x, y, s=1, cong=0, mau='#6FAE8E', da='#EDBE97'):
    """bác sĩ ngồi nhìn từ bên phải sang, mặt quay về bên phải. cong=0 thẳng lưng, 1 gù. (x,y) = mặt ghế"""
    if cong: vai, dau, kh = (52, -150), (104, -196), (112, -92)
    else: vai, dau, kh = (4, -168), (26, -236), (34, -84)
    tay = (150, -96) if not cong else (170, -70); ch = lambda d, w, m: P(d, K0, INK, w + 9) + P(d, K0, m, w)
    g = R(-58, 6, 116, 20, 9, '#5E6E8C', INK, 5) + P('M0,26 V104 M-46,112 L0,98 L46,112', K0, INK, 12) + R(-66, -96, 16, 74, 8, '#5E6E8C', INK, 5) + P('M-54,-26 V8', K0, INK, 9)
    g += ch('M0,-14 L96,-12 L100,96', 40, '#56729A') + P('M82,96 h58 q8,16 -4,18 h-54 Z', '#F4F7FA', INK, 5)
    lung = f'M-6,0 C-26,-60 {vai[0]-34},{vai[1]+50} {vai[0]},{vai[1]}' if not cong else f'M-6,0 C-52,-66 -36,-140 {vai[0]},{vai[1]}'
    g += ch(lung, 62, mau) + ch(f'M{vai[0]+4},{vai[1]+4} L{kh[0]},{kh[1]} L{tay[0]},{tay[1]}', 24, mau) + C(tay[0] + 8, tay[1] + 2, 13, da, INK, 5)
    g += P(f'M{vai[0]+4},{vai[1]-12} L{dau[0]-10},{dau[1]+26}', K0, INK, 33) + P(f'M{vai[0]+4},{vai[1]-12} L{dau[0]-10},{dau[1]+26}', K0, da, 24)
    q = 34 if cong else 12; d = C(0, 0, 40, da, INK, 5) + P('M-40,6 C-52,-42 -8,-62 30,-36 C10,-34 -6,-24 -12,-6 C-18,8 -28,14 -40,6 Z', '#2B3550', INK, 5) + P('M20,-6 q5,-5 10,0', K0, INK, 4) + P('M8,14 L40,8 L36,32 C22,38 8,30 8,14 Z', '#CFE7EE', INK, 4) + E(-10, 6, 7, 10, da, INK, 4)
    return G(f'translate({x},{y}) scale({s})', g + G(f'translate({dau[0]},{dau[1]}) rotate({q})', d))
def benhnhannam(x, y, s=1):   # bệnh nhân nằm trên ghế, đầu ở bên trái
    g = P('M-60,20 L250,20 C268,20 268,48 250,48 L-50,48 C-76,48 -80,24 -60,20 Z', '#8CC6CF', INK, 5) + R(70, 48, 40, 92, 5, '#C8D3E0', INK, 5) + R(26, 138, 130, 16, 8, '#8E9BB0', INK, 5) + P('M10,18 C16,-26 70,-34 130,-24 L250,-10 V20 H10 Z', '#E9C98A', INK, 5) + C(-26, -6, 32, '#EDBE97', INK, 5) + P('M-54,8 C-66,-18 -52,-40 -26,-38 C-38,-28 -44,-8 -40,14 Z', '#4A3A3A', INK, 5) + P('M-14,-36 q8,2 12,8', K0, INK, 4)
    return G(f'translate({x},{y}) scale({s})', g)
