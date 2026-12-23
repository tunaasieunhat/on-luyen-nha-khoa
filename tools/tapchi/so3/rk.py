# Dùng chung cho số 3: hàm răng cắt dọc, răng nghiêng, ống thần kinh, bối cảnh riêng
from chung import *
from giai import L, dan
XANHN, HONG, KEM, TIMN, LAMN, LAN = 'mau:#CFE3E6', 'mau:#F3D6CF', 'mau:#F3DDB8', 'mau:#EFE0EC', 'mau:#CFDCEB', 'mau:#BFDDE0'
D0, X0, V0 = '#C8402F', '#2F6C96', '#A8682E'
def ham(y=.4, kenh=None, nuou='#F2AAB1', nen='#F8E9E3', sau=None):
    """trong miệng: nướu, xương; kenh = độ cao ống thần kinh"""
    def f(o):
        Y = o.Y(y); b = o.h * .085; a, w = o.x - 9, o.w + 18
        s = R(a, o.y - 9, w, o.h + 18, 0, nen, K0, 0) + P(f'M{a},{Y:.0f} C{o.X(.25):.0f},{Y-12:.0f} {o.X(.5):.0f},{Y+10:.0f} {o.X(.75):.0f},{Y-6:.0f} L{a+w},{Y:.0f} V{o.y+o.h+9} H{a} Z', nuou, INK, 5)
        s += P(f'M{a},{Y+b:.0f} C{o.X(.3):.0f},{Y+b-10:.0f} {o.X(.6):.0f},{Y+b+10:.0f} {a+w},{Y+b:.0f} V{o.y+o.h+9} H{a} Z', '#F1DFB2', '#C9A96A', 5); r = random.Random(int(o.x + o.y * 3))
        n = int(o.w * o.h / 9000)
        s += ''.join(E(o.x + r.random() * o.w, Y + b + 24 + r.random() * max(1, o.y + o.h - Y - b - 24), 6 + 8 * r.random(), 4 + 5 * r.random(), '#DDC48A', K0, 0) for _ in range(n))
        if kenh: s += ong(o, kenh)
        return s + (sau(o) if sau else '')
    return f
def ong(o, y, h=.1):
    a, w, Y, q = o.x - 9, o.w + 18, o.Y(y), o.h * h; d = f'M{a},{Y+q*.4:.0f} C{o.X(.3):.0f},{Y-q*.3:.0f} {o.X(.65):.0f},{Y+q*.5:.0f} {a+w},{Y-q*.2:.0f}'
    return P(d, K0, INK, q + 10) + P(d, K0, '#FFFDF4', q + 4) + P(d, K0, '#F3C95B', q * .56) + P(d, K0, '#D9574E', q * .12)
def rg(x, y, s=1, q=0, mau='#FFFDF6', sw=7, them=''): return G(f'translate({x:.0f},{y:.0f}) rotate({q}) scale({s})', P(RANG, mau, INK, sw) + P('M-66,-52 C-64,-74 -44,-78 -34,-74', K0, '#E8EDF2', 7) + them)
def lo_sau(x, y, r=1): return G(f'translate({x},{y}) scale({r})', P('M-16,-12 C-4,-24 18,-18 18,0 C20,16 -2,24 -14,14 C-24,8 -24,-4 -16,-12 Z', '#5B3A2E', INK, 5))
def bantoa(o, y=.7):
    Y = o.Y(y); a, w = o.x - 9, o.w + 18; return P(f'M{a},{Y:.0f} H{a+w} V{o.y+o.h+9} H{a} Z', '#A9744A', INK, 6) + P(f'M{a},{Y+20:.0f} H{a+w}', K0, '#7C5031', 5) + ''.join(R(o.X(.06 + i * .24), Y + 40, o.w * .18, o.h, 6, '#B98458', '#7C5031', 5) for i in range(4))
def bua(o, x, y, s=1): return G(f'translate({o.X(x):.0f},{o.Y(y):.0f}) scale({s}) rotate(-22)', P('M-6,-6 L-6,74 L8,74 L8,-6 Z', '#8A5E3B', INK, 5) + R(-46, -46, 94, 44, 10, '#A9744A', INK, 6) + P('M-28,-46 V-2 M30,-46 V-2', K0, INK, 4))
def cot(ds):  # nhiều hàm vẽ thành một
    return lambda o: ''.join(d(o) for d in ds)

# ---------- hình cho trang giải thích ----------
def nen(h, m='#FFF9EA'): return R(0, 0, 1000, h, 0, m, K0, 0)
def xh(x, y, w, h, yx=None, id_='x'):
    """ô nướu + xương; y = mặt nướu"""
    yx = yx or 24; return P(f'M{x},{y} C{x+w*.3:.0f},{y-7} {x+w*.6:.0f},{y+7} {x+w},{y} V{y+h} H{x} Z', '#F2AAB1', INK, 4.5) + P(f'M{x},{y+yx} C{x+w*.3:.0f},{y+yx-6} {x+w*.6:.0f},{y+yx+6} {x+w},{y+yx} V{y+h} H{x} Z', '#F1DFB2', '#C9A96A', 4)
def rs(x, y, s, q=0, mau='#FFFDF6', chu='', them=''): return rg(x, y, s, q, mau, 6 / s if s < 1 else 6, them) + (L(chu, x, y + 8, 26, 'middle', dam=800) if chu else '')
def onghk(x, y, w, h=26): d = f'M{x},{y} C{x+w*.3:.0f},{y-8} {x+w*.6:.0f},{y+8} {x+w},{y}'; return P(d, K0, INK, h + 8) + P(d, K0, '#FFFDF4', h + 2) + P(d, K0, '#F3C95B', h * .55) + P(d, K0, '#D9574E', h * .14)
VANGR = '#FFF1CC'
