# Hình khoa học dùng lại trong truyện
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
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
