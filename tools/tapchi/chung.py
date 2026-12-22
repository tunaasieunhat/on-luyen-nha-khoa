# Hình khoa học dùng lại trong truyện
import sys, os
from ve2 import *
def menvanga(o, tach=.42):
    """Trái là men (trụ men đặc), phải là ngà (ống ngà có dịch)"""
    X = o.X(tach); s = R(o.x, o.y, o.w * tach, o.h, 0, '#F2F8FF', K0, 0) + R(X, o.y, o.w * (1 - tach) + 5, o.h, 0, '#F9DF9C', K0, 0)
    n = 8; a = o.h / n
    for i in range(n): s += P(f'M{o.x},{o.y+a*i+6:.0f} Q{o.x+o.w*tach*.5:.0f},{o.y+a*i-12:.0f} {X:.0f},{o.y+a*i+6:.0f}', K0, '#C6D9EE', 5)
    m = 4; b = o.h / m
    for i in range(m): y = o.y + b * (i + .5); s += P(f'M{X},{y-b*.2:.0f} L{o.x+o.w+10:.0f},{y-b*.3:.0f} V{y+b*.3:.0f} L{X},{y+b*.2:.0f} Z', '#CFEBFF', '#C99B3F', 5)
    return s + P(f'M{X},{o.y} q14,{o.h*.12} 0,{o.h*.25} t0,{o.h*.25} t0,{o.h*.25} t0,{o.h*.25}', K0, INK, 7)
def gio(x, y, n=3, dai=70, mau='#fff', huong=1, sw=7, cach=26):
    return ''.join(P(f'M{x},{y+i*cach} q{huong*dai*.3},-14 {huong*dai*.6},0 t{huong*dai*.4},-4', K0, mau, sw) for i in range(n))
def mui(x, y, dx, dy, mau='#E0322B', sw=11):
    a = math.atan2(dy, dx); X, Y = x + dx, y + dy; h = sw * 2.4
    return P(f'M{x:.0f},{y:.0f} L{X:.0f},{Y:.0f} M{X-h*math.cos(a-.6):.0f},{Y-h*math.sin(a-.6):.0f} L{X:.0f},{Y:.0f} L{X-h*math.cos(a+.6):.0f},{Y-h*math.sin(a+.6):.0f}', K0, INK, sw + 8) + P(f'M{x:.0f},{y:.0f} L{X:.0f},{Y:.0f} M{X-h*math.cos(a-.6):.0f},{Y-h*math.sin(a-.6):.0f} L{X:.0f},{Y:.0f} L{X-h*math.cos(a+.6):.0f},{Y-h*math.sin(a+.6):.0f}', K0, mau, sw)
def bando(x, y, s=1, mau='#fff'):  # bông tuyết
    return G(f'translate({x},{y}) scale({s})', ''.join(G(f'rotate({q})', P('M0,0 V-34 M-9,-26 L0,-17 L9,-26', K0, mau, 6)) for q in range(0, 360, 60)))

def banlab(o, y=.87, do=()):
    """bàn thực tập ở tiền cảnh; do = [(món, x)]"""
    Y = o.Y(y); s = P(f'M{o.x-9},{Y:.0f} C{o.X(.3):.0f},{Y-6:.0f} {o.X(.7):.0f},{Y+4:.0f} {o.x+o.w+9},{Y-3:.0f} L{o.x+o.w+9},{o.y+o.h+9} L{o.x-9},{o.y+o.h+9} Z', '#B9C7D3', INK, 5) + P(f'M{o.X(.06):.0f},{Y+22:.0f} q90,-6 170,2 M{o.X(.56):.0f},{Y+28:.0f} q100,7 210,-3', K0, '#8296A6', 3.2)
    for m, x in do:
        t = f'translate({o.X(x):.0f},{Y-26:.0f}) scale(.8)'
        s += {'rang': lambda: G(f'translate({o.X(x):.0f},{Y-34:.0f}) scale(.42)', P(RANG, '#FFF9EA', INK, 9) + P('M-40,-91 C-30,-60 30,-60 40,-91', K0, INK, 7)), 'lo': lambda: G(t, R(-20, -34, 40, 66, 8, '#7A5C86', INK, 5) + R(-14, -50, 28, 18, 4, '#F4F0E6', INK, 4.5) + R(-20, -14, 40, 22, 0, '#F4F0E6', K0, 0)), 'tube': lambda: G(t + ' rotate(80)', P('M-12,34 L12,34 L8,-30 L-8,-30 Z', '#E9F0F5', INK, 5) + R(-8, -44, 16, 14, 3, '#D9786A', INK, 4.5)), 'khay': lambda: G(t, R(-62, 6, 124, 22, 8, '#E9F0F5', INK, 5) + P('M-44,4 L-20,-22 M-14,4 L10,-24 M18,4 L42,-20', K0, INK, 5))}[m]()
    return s

def de_(o, x, y, s=1):  # tấm đê che miệng chú Bảy
    X, Y = o.X(x), o.Y(y); return G(f'translate({X:.0f},{Y:.0f}) scale({s})', R(-88, 14, 176, 112, 14, '#4FA98A', INK, 6) + C(-80, 22, 7, '#C8D3E0', INK, 4) + C(80, 22, 7, '#C8D3E0', INK, 4) + R(-20, 46, 40, 38, 9, '#fff', INK, 5) + P('M-30,84 h60', K0, '#8E9BB0', 9))
def ban8(o): y = o.Y(.88); return P(f'M{o.x-9},{y:.0f} C{o.X(.3):.0f},{y-8:.0f} {o.X(.7):.0f},{y+4:.0f} {o.x+o.w+9},{y-4:.0f} V{o.y+o.h+9} H{o.x-9} Z', '#C58F5E', INK, 5) + P(f'M{o.X(.05):.0f},{y+24:.0f} q90,-7 180,2 M{o.X(.5):.0f},{y+30:.0f} q110,8 240,-3', K0, '#8A5E3B', 3.4)
def trong(o): pass
def ghenam(o, x, y, s=1, mau='#8CC6CF'):
    """ghế nha khoa ngả phẳng, đầu bên trái"""
    return G(f'translate({o.X(x):.0f},{o.Y(y):.0f}) scale({s})', P('M-300,-26 C-310,-40 -290,-52 -262,-50 L250,-40 C290,-38 300,-14 268,-4 L-250,6 C-286,6 -298,-10 -300,-26 Z', mau, INK, 6) + R(-60, 6, 120, 70, 10, '#C8D3E0', INK, 6) + R(-130, 70, 260, 26, 12, '#8E9BB0', INK, 6))
def cua(o, x, ten, y=.12, w=150, mau='#C9A06A'):
    X, Y = o.X(x), o.Y(y); h = o.h * .98 - (Y - o.y); return R(X - w / 2, Y, w, h, 6, mau, INK, 6) + C(X + w * .36, Y + h * .55, 8, '#F1D27A', INK, 4) + R(X - 58, Y + 22, 116, 46, 8, '#fff', INK, 4.5) + T(ten, X, Y + 56, 30)
