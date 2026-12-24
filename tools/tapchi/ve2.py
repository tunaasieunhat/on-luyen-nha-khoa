# Nhân vật li ti, bối cảnh, khung tranh và bong bóng thoại
import re
from ve import *
from ve import mix_, DEM, NHAT
SOBAO = os.environ.get('SO', '2')    # số báo đang dựng
def Ong(d, w, mau, sw): return P(net.ong(d, w), mau, INK, sw)

# ---------- nhân vật li ti ----------
GIOT = 'M0,-74 C22,-40 46,-14 46,18 C46,46 26,62 0,62 C-26,62 -46,46 -46,18 C-46,-14 -22,-40 0,-74 Z'
RANG = 'M-84,-46 C-88,-96 -44,-102 -20,-86 C-6,-78 6,-78 20,-86 C44,-102 88,-96 84,-46 C82,-14 72,10 66,34 C60,70 54,112 38,116 C22,118 22,60 0,56 C-22,60 -22,118 -38,116 C-54,112 -60,70 -66,34 C-72,10 -82,-14 -84,-46 Z'
def tayli(kieu, sw, a=44, y=14, k=INK):
    b = {'len': ((-a-26, y-46), (a+26, y-46)), 'xuong': ((-a-16, y+36), (a+16, y+36)), 'dang': ((-a-40, y), (a+40, y)), 'day': ((a+10, y-14), (a+48, y-8)), 'chong': ((-a+4, y+30), (a-4, y+30)),
         'chi': ((-a-16, y+36), (a+44, y-30)), 'chao': ((-a-16, y+36), (a+22, y-52)), 'keo': ((-a-46, y-4), (a+46, y-4)), 'om': ((-a+8, y-34), (a-8, y-34))}.get(kieu)
    if not b: return ''
    s = ''
    for i, (hx, hy) in zip((-1, 1), b):
        x0 = i * a * .92; mx, my = (x0 + hx) / 2 + i * (12 if kieu in ('chong', 'om') else 3), (y + hy) / 2 + (10 if kieu != 'chong' else -6)
        s += P(f'M{x0},{y} Q{mx},{my} {hx},{hy}', K0, k, sw * 1.35) + C(hx, hy, 8, '#fff', k, sw * .8)
    return s
def chanli(sw, y=60, a=18): return P(f'M{-a},{y} v22 q-2,8 -14,8 M{a},{y} v22 q2,8 14,8', K0, INK, sw * 1.35)
def li(ten, x, y, s=1.0, mat='thuong', mieng='cuoi', tay=None, lat=False, ngh=0, mau=None, chan=False, them=(), nhan=None, may=None, **kw):
    DEM[0] += 1; net.dat(DEM[0] * .37); ngh = ngh or round(4 * math.sin(DEM[0] * 1.9), 1); sw = 5.0 / max(s, .5); o = ''; hop = (-52, -78, 52, 66); mx, my, fs = 0, 34, .62; tren = ''
    if ten == 'giot': b = P(GIOT, mau or '#5EC1FF', INK, sw) + P('M-30,8 q0,26 16,38', K0, '#fff', 6, 'opacity=".75"'); fy = 8
    elif ten in ('ad', 'c'):
        cl = mau or (VANG if ten == 'ad' else '#A78BDB'); fy = 0
        b = Ong('M0,40 C-26,80 28,110 0,150 S 10,210 0,260', 26, cl, sw) + C(0, 0, 50, cl, INK, sw)
        if ten == 'ad': tren = P('M-49,-14 Q0,-34 49,-14 L48,-28 Q0,-48 -45,-27 Z', '#E0322B', INK, sw * .8) + P('M8,-92 L-14,-58 L2,-60 L-6,-36 L20,-72 L4,-70 Z', '#FFF07A', INK, sw * .8)
        else: tren = P('M-48,-18 Q-20,-74 24,-70 Q66,-62 74,-24 Q50,-48 44,-22 Q0,-40 -48,-18 Z', '#5B62A8', INK, sw) + C(74, -20, 9, '#fff', INK, sw * .8) + P('M-22,40 Q0,78 22,40 Q0,50 -22,40', '#fff', INK, sw * .7)
        hop = (-52, -80, 60, 60)
    elif ten == 'mono':
        b = C(0, 0, 44, mau or '#FF9F5A', INK, sw) + P('M-28,-14 q4,-14 18,-18', K0, '#fff', 6, 'opacity=".75"'); fy = 2; hop = (-46, -46, 46, 46)
    elif ten == 'goc':
        pts = ''.join(f'{"M" if i==0 else "L"}{(58 if i%2==0 else 40)*math.cos(i*math.pi/9-1.57):.1f},{(58 if i%2==0 else 40)*math.sin(i*math.pi/9-1.57):.1f}' for i in range(18)) + 'Z'
        b = P(pts, mau or '#E8382F', INK, sw); tren = P('M16,-54 q14,-18 26,-18', K0, INK, sw) + C(50, -72, 11, '#FFF07A', INK, sw * .8); fy = 4; hop = (-56, -80, 60, 56)
    elif ten == 'cola':
        h = kw.get('h', 150)
        d = f'M0,{h} C-26,{h*.72} 26,{h*.5} 0,{h*.3} S -10,30 0,0'
        b = Ong(d, 34, mau or '#F0CF9A', sw) + E(0, 0, 36, 34, mau or '#F0CF9A', INK, sw) + P(f'M-10,{h*.55} h18 M-6,{h*.72} h16 M-10,{h*.88} h16', K0, '#C99B5B', sw * .8); fy = 0; hop = (-40, -40, 40, 40)
    elif ten == 'vk':
        b = ''.join(P(f'M{44*math.cos(q):.1f},{38*math.sin(q):.1f} L{60*math.cos(q):.1f},{54*math.sin(q):.1f}', K0, INK, sw * 1.2) + C(60 * math.cos(q), 54 * math.sin(q), 5, mau or '#7BC950', INK, sw * .7) for q in [i * .785 + .3 for i in range(8)]) + E(0, 0, 50, 44, mau or '#7BC950', INK, sw)
        tren = P('M-26,-36 L-34,-60 L-10,-44 Z M26,-36 L34,-60 L10,-44 Z', mau or '#7BC950', INK, sw * .8); fy = 2; hop = (-56, -60, 56, 50)
    elif ten == 'bot':
        b = P('M-62,40 C-76,-10 -40,-60 0,-60 C40,-60 76,-10 62,40 C60,58 46,52 44,40 C40,60 24,72 16,48 C8,70 -12,70 -16,46 C-24,64 -40,60 -44,42 C-48,54 -60,54 -62,40 Z', mau or '#A9E4DE', INK, sw) + C(-34, -22, 9, '#fff', K0, 0) + C(-20, -36, 5, '#fff', K0, 0); fy = -4; hop = (-66, -62, 66, 60)
    elif ten == 'rang':
        b = P(RANG, mau or '#FFFFFF', INK, sw) + P('M-66,-52 C-64,-74 -44,-78 -34,-74', K0, '#DDE9F5', 8); fy = -16; hop = (-88, -100, 88, 118); fs = .8
        tr = kw.get('tram')
        if tr == 'com': b += P('M-40,-91 C-30,-60 30,-60 40,-91 C30,-94 24,-88 20,-86 C6,-78 -6,-78 -20,-86 C-26,-90 -32,-94 -40,-91 Z', '#A9D4FF', INK, sw * .8)
        if tr == 'cao': b += P('M-46,-88 C-44,-124 44,-124 46,-88 C30,-60 -30,-60 -46,-88 Z', '#A9D4FF', INK, sw * .8)
        if tr == 'ama': b += P('M-46,-90 C-34,-58 34,-58 46,-90 C30,-96 24,-88 20,-86 C6,-78 -6,-78 -20,-86 C-26,-90 -32,-94 -46,-90 Z', '#8D97A8', INK, sw * .8)
        if tr == 'mao': b = P(RANG, '#fff', INK, sw) + P('M-86,-46 C-90,-98 -44,-104 -20,-88 C-6,-80 6,-80 20,-88 C44,-104 90,-98 86,-46 C84,-14 74,8 70,24 Q0,40 -70,24 C-74,8 -84,-14 -86,-46 Z', '#F6C544', INK, sw) + P('M-64,-54 C-62,-74 -44,-78 -34,-74', K0, '#FFF1B8', 8)
        if kw.get('nguoc'): b = G('scale(1,-1)', b); fy = 18; hop = (-88, -118, 88, 100)
        if tr == 'nut': b += P('M2,-80 L-8,-62 L6,-46 L-6,-34', K0, '#C0392B', sw)
    elif ten == 'nbn':
        b = P('M-34,-50 C-34,-78 34,-78 34,-50 L38,40 C38,66 -38,66 -38,40 Z', mau or '#C79BEF', INK, sw) + Ong('M0,-68 C-6,-110 10,-130 0,-170', 15, mau or '#C79BEF', sw); fy = -14; hop = (-42, -76, 42, 62)
    elif ten == 'e':
        b = C(0, 0, 30, '#FFE45C', INK, sw) + P('M-9,-40 h18', K0, INK, sw * 1.4); fy = 2; fs = .5; hop = (-32, -46, 32, 32)
    elif ten == 'lx':
        b = Ong('M0,-4 C-44,2 -44,14 0,16 S 44,36 0,40 S -44,60 0,64 S 30,82 -4,92', 15, mau or '#FF9EAE', sw) + E(0, -34, 44, 36, mau or '#FF9EAE', INK, sw); fy = -34; hop = (-46, -72, 46, 8)
    elif ten == 'hat':
        b = P('M-40,-24 L-6,-48 L36,-30 L46,12 L16,46 L-30,38 L-50,6 Z', mau or '#B7C0CF', INK, sw) + P('M-30,-18 L-6,-34', K0, '#fff', 6); fy = 2; hop = (-50, -48, 46, 46)
    elif ten == 'moi':
        b = P(GIOT, mau or '#43D6A8', INK, sw) + P('M-30,8 q0,26 16,38', K0, '#fff', 6, 'opacity=".75"'); tren = P('M-32,-22 Q0,-48 32,-22 L50,-14 Q30,-20 -34,-10 Z', '#fff', INK, sw * .8); fy = 14
    elif ten == 'vl':
        b = P('M-62,60 C-76,-20 -44,-70 0,-70 C44,-70 76,-20 62,60 Z', mau or '#8FBF4D', INK, sw) + P('M-62,-4 Q0,-26 62,-4 L62,20 Q0,2 -62,20 Z', '#22243F', K0, 0); tren = P('M-58,-30 Q0,-92 58,-30 Q0,-48 -58,-30 Z', '#3B3F63', INK, sw) ; fy = 4; hop = (-68, -76, 68, 62)
    elif ten == 'sl':
        b = P('M-44,56 C-54,-20 -30,-54 0,-54 C30,-54 54,-20 44,56 Z', '#33386B', INK, sw) + R(-37, -16, 74, 34, 14, '#FFDDBE', INK, sw * .7); tren = P('M-44,-20 Q0,-36 44,-20 L43,-32 Q0,-48 -41,-32 Z', '#E0322B', INK, sw * .7) + P('M42,-26 l26,-14 l-6,16 l12,10 Z', '#E0322B', INK, sw * .7); fy = 2; hop = (-50, -56, 70, 58); mieng = ''
    elif ten == 'lot':
        b = R(-58, -46, 116, 96, 16, mau or '#E7DFC8', INK, sw); tren = P('M-58,30 Q0,54 58,30 L58,46 Q0,70 -58,46 Z', SAN, INK, sw * .8) + P('M30,48 l8,34 l16,-6 l-4,-34 Z', SAN, INK, sw * .8); fy = -10; hop = (-60, -48, 60, 66)
    elif ten == 'o2':
        b = C(-22, 0, 32, '#FF8F8F', INK, sw) + C(22, 0, 32, '#FF8F8F', INK, sw) + R(-20, -24, 40, 48, 0, '#FF8F8F', K0, 0); fy = 0; hop = (-56, -34, 56, 34)
    elif ten == 'khon':   # răng khôn đội mũ cử nhân
        b = P(RANG, mau or '#FFF1CC', INK, sw) + P('M-66,-52 C-64,-74 -44,-78 -34,-74', K0, '#FFFDF4', 8); fy = -10; hop = (-88, -134, 88, 118); fs = .8
        if kw.get('nguoc'): b = G('scale(1,-1)', b); fy = 18; hop = (-88, -118, 88, 134)
        q = -1 if kw.get('nguoc') else 1; mu = P('M-40,-94 L-40,-70 C-20,-58 20,-58 40,-70 L40,-94 Z', '#4A4F8E', INK, sw * .8) + P('M-76,-104 L0,-130 L76,-104 L0,-78 Z', '#33386B', INK, sw) + P('M2,-105 L54,-92 L56,-62', K0, INK, sw * 1.5) + P('M2,-105 L54,-92 L56,-62', K0, VANG, sw * .8) + C(56, -56, 7, VANG, INK, sw * .6)
        tren = '' if kw.get('khongmu') else mu if q > 0 else ''
    elif ten == 'cua':   # răng cửa
        b = P('M-36,-72 C-30,-84 30,-84 36,-72 C41,-32 36,0 25,20 C20,60 10,104 0,108 C-10,104 -20,60 -25,20 C-36,0 -41,-32 -36,-72 Z', mau or '#FFFFFF', INK, sw) + P('M-26,-62 q-3,22 2,40', K0, '#DDE9F5', 6); fy = -30; fs = .5; hop = (-38, -84, 38, 108)
    elif ten == 'mau':   # cục máu đông
        b = P('M-58,22 C-76,-6 -56,-44 -28,-46 C-12,-64 26,-62 38,-42 C64,-40 76,-4 58,24 C46,48 -44,50 -58,22 Z', mau or '#C2413A', INK, sw) + P('M-52,-14 C-30,-34 -10,-24 6,-42 M20,-44 C30,-28 48,-26 58,-10 M-50,20 C-30,32 -10,30 0,40 M18,40 C30,30 44,30 54,18', K0, '#EFA59E', sw * .8); fy = -4; hop = (-68, -60, 68, 46)
    elif ten == 'bc':   # bạch cầu
        n = 9; pt = [(math.cos(i * 6.2832 / n), math.sin(i * 6.2832 / n)) for i in range(n)]; b = P('M' + f'{pt[0][0]*48:.0f},{pt[0][1]*46:.0f} ' + ' '.join(f'Q{(pt[i][0]+pt[(i+1)%n][0])*32:.0f},{(pt[i][1]+pt[(i+1)%n][1])*31:.0f} {pt[(i+1)%n][0]*48:.0f},{pt[(i+1)%n][1]*46:.0f}' for i in range(n)) + ' Z', mau or '#E9E3F6', INK, sw) + ''.join(C(x, y, 9, '#9C88C9', K0, 0) for x, y in ((-17, -30), (0, -35), (17, -30))); fy = 8; hop = (-54, -54, 54, 54)
    elif ten == 'trum':   # lợi trùm
        b = P('M-88,32 C-96,-30 -42,-62 0,-62 C46,-62 98,-28 88,32 C72,24 60,46 40,34 C22,22 8,46 -12,34 C-30,22 -46,48 -64,34 C-72,28 -80,38 -88,32 Z', mau or '#EE9BA6', INK, sw) + P('M-58,-22 C-44,-40 -26,-48 -10,-50', K0, '#FBD3D8', 7); fy = -14; hop = (-90, -64, 90, 40)
    elif ten == 'xuong':   # xương ổ răng
        b = R(-62, -46, 124, 92, 22, mau or '#F1E0B4', INK, sw) + ''.join(E(x, y, a, q, '#D9BE82', K0, 0) for x, y, a, q in ((-44, -30, 7, 5), (44, -32, 8, 6), (-48, 30, 8, 6), (-14, 37, 6, 4), (46, 28, 7, 6), (18, -38, 6, 4))); fy = 0; hop = (-64, -48, 64, 48)
    elif ten == 'xg':   # xoang hàm
        b = P('M-74,30 C-98,-10 -60,-66 0,-64 C60,-66 98,-10 74,30 C52,54 -52,54 -74,30 Z', mau or '#CDE9F4', INK, sw) + P('M-54,-18 q14,-26 40,-28 M34,38 q22,-2 32,-18', K0, '#fff', 7); fy = -4; hop = (-84, -66, 84, 48)
    elif ten == 'mk':   # mũi khoan
        b = P('M-9,-36 L-9,-112 L9,-112 L9,-36 Z', '#D5DCE5', INK, sw) + C(0, 0, 46, mau or '#B9C4D2', INK, sw) + P('M-30,-32 C-14,-24 14,-24 30,-32 M-40,20 C-20,34 20,34 40,20', K0, '#8292A6', sw * .9); fy = 0; hop = (-48, -114, 48, 48)
    elif ten == 'voi':   # cục cao răng
        b = P('M-66,34 L-74,2 L-52,-14 L-56,-42 L-24,-46 L-8,-64 L18,-50 L46,-54 L52,-24 L74,-8 L66,22 L72,42 L30,54 L2,46 L-28,56 Z', mau or '#D8BC7A', INK, sw) + P('M-46,-30 L-30,-24 M34,-38 L44,-22 M-60,14 L-42,22 M50,14 L38,28 M-12,-48 L-2,-38', K0, '#A5854A', sw * .8) + P('M-40,-6 q-6,8 -4,18', K0, '#F2E2B4', 6); fy = 2; hop = (-74, -64, 74, 56)
    elif ten == 'nuou':   # nướu (nhú nướu)
        b = P('M-78,58 C-74,14 -44,-26 -26,-58 C-14,-76 14,-76 26,-58 C44,-26 74,14 78,58 C40,70 -40,70 -78,58 Z', mau or '#EE9BA6', INK, sw) + P('M-44,14 C-38,-8 -26,-26 -18,-42', K0, '#FBD3D8', 7); fy = 4; hop = (-78, -72, 78, 66)
    elif ten == 'dc':   # dây chằng nha chu: sợi thừng xoắn
        b = P('M-46,-52 C-22,-64 22,-64 46,-52 C38,-22 38,22 46,52 C22,64 -22,64 -46,52 C-38,22 -38,-22 -46,-52 Z', mau or '#F4DDBE', INK, sw) + P('M-43,-34 C-14,-52 18,-54 42,-60 M43,30 C16,52 -14,54 -40,60 M-40,38 q8,-2 14,-6 M40,-34 q-8,4 -14,6', K0, '#C89A6A', sw * .8); fy = -2; hop = (-48, -62, 48, 62)
    elif ten == 'hc':   # hồng cầu
        b = E(0, 0, 58, 46, mau or '#D9574E', INK, sw) + E(0, 2, 38, 27, '#EB8078', K0, 0) + P('M-44,-14 q8,-16 24,-20', K0, '#F6B9B3', 6); fy = -2; hop = (-58, -46, 58, 46)
    elif ten == 'khoi':   # khói thuốc, khí hôi
        b = P('M-58,34 C-84,30 -82,-8 -56,-10 C-58,-44 -20,-60 -2,-42 C16,-66 58,-52 52,-20 C80,-20 82,20 58,30 C52,52 22,50 12,38 C0,54 -30,54 -36,38 C-44,44 -54,42 -58,34 Z', mau or '#B9B5BD', INK, sw) + P('M-2,46 C-14,64 14,74 0,92 M-34,46 C-44,58 -28,66 -38,78', K0, INK, sw) + P('M-40,-12 q4,-16 18,-18', K0, '#fff', 6, 'opacity=".6"'); fy = -4; hop = (-76, -56, 76, 50)
    elif ten == 'duong':   # viên đường
        b = P('M-46,-34 L-26,-54 L54,-54 L54,28 L36,48 L-46,48 Z', '#E9E4EF', INK, sw) + P('M-46,-34 L36,-34 L36,48 L-46,48 Z', mau or '#FFFFFF', INK, sw) + P('M36,-34 L54,-54', K0, INK, sw) + ''.join(C(x, y, 3, '#CFC6DB', K0, 0) for x, y in ((-34, -22), (22, -24), (-36, 36), (26, 38), (44, -20), (46, 8), (0, -45))); fy = 4; hop = (-48, -56, 56, 50)
    elif ten == 'dcao':   # đầu cạo siêu âm
        b = Ong('M0,-40 C-2,-70 34,-78 34,-106 C34,-122 22,-128 12,-124', 9, '#D5DCE5', sw) + P('M-30,-44 C-20,-52 20,-52 30,-44 L36,46 C24,58 -24,58 -36,46 Z', mau or '#8CC3C9', INK, sw) + P('M-33,30 C-14,40 14,40 34,30 M-32,40 C-14,50 14,50 34,40', K0, '#5B8F96', sw * .8) + P('M52,-116 q12,6 10,18 M46,-134 q26,6 28,34', K0, '#6FA8D6', sw * .9); fy = -6; hop = (-36, -122, 38, 54)
    elif ten == 'bchai':   # bàn chải
        b = P('M-22,-30 C-26,-52 -24,-128 -14,-138 C-4,-144 12,-144 18,-134 C26,-118 24,-52 22,-30 C38,-16 38,50 26,72 C12,84 -12,84 -26,72 C-38,50 -38,-16 -22,-30 Z', mau or '#F2A65A', INK, sw) + P('M22,-132 h26 M23,-118 h27 M24,-104 h26 M24,-90 h27 M24,-76 h26 M24,-62 h26', K0, INK, sw * 2) + P('M24,-132 h23 M24,-118 h25 M24,-104 h24 M24,-90 h25 M24,-76 h24 M24,-62 h24', K0, '#CFE7F2', sw * 1.1); fy = 12; fs = .55; hop = (-36, -142, 52, 82)
    elif ten == 'rtren':   # răng hàm trên: chân ở trên, mặt nhai ở dưới
        b = G('scale(1,-1)', P(RANG, mau or '#FFFFFF', INK, sw)) + P('M-66,42 C-66,60 -52,72 -40,70', K0, '#DDE9F5', 8); fy = 16; hop = (-88, -118, 88, 100); fs = .8
    elif ten == 'imp':   # trụ implant titan
        ren = [(54, -34), (54, -14), (42, -6), (50, 6), (39, 14), (46, 26), (35, 34), (41, 46), (31, 54), (35, 66), (26, 74), (27, 84)]
        b = P('M-22,-78 L22,-78 L26,-58 L50,-58 L54,-34 ' + ' '.join(f'L{x},{y}' for x, y in ren[1:]) + ' Q0,112 -27,84 ' + ' '.join(f'L{-x},{y}' for x, y in ren[::-1][1:]) + ' L-50,-58 L-26,-58 Z', mau or '#B7C4D1', INK, sw) + P('M-26,-58 H26', K0, INK, sw * .7) + P('M-42,-46 V-20', K0, '#E9EFF4', 7) + P('M-39,14 C-14,22 16,20 45,8 M-35,34 C-10,42 14,40 41,28 M-31,54 C-8,62 12,60 36,48 M-26,74 C-8,80 8,78 30,68', K0, '#7F90A2', sw * .7); fy = -12; fs = .58; hop = (-56, -80, 56, 104)
    elif ten == 'mao':   # mão răng (chụp răng)
        b = P('M-80,44 C-92,10 -92,-42 -72,-60 C-54,-76 -34,-60 -18,-62 C-6,-64 6,-64 18,-62 C34,-60 54,-76 72,-60 C92,-42 92,10 80,44 C58,56 34,48 0,50 C-34,48 -58,56 -80,44 Z', mau or '#FFFFFF', INK, sw) + P('M-70,40 C-46,30 46,30 70,40', K0, '#B9C6D2', sw * .8) + P('M-68,-34 C-66,-50 -54,-54 -44,-52', K0, '#DDE9F5', 8) + P('M54,-50 l7,-13 l7,13 l13,7 l-13,7 l-7,13 l-7,-13 l-13,-7 Z', '#FFE27A', INK, sw * .6); fy = -8; fs = .74; hop = (-90, -76, 90, 54)
    elif ten == 'cau':   # cầu răng ba đơn vị
        o3 = 'M{a},36 C{b},8 {b},-34 {c},-48 C{d},-60 {e},-50 {f},-52 C{g},-50 {h},-60 {i},-48 C{j},-34 {j},8 {k},36 Z'
        rg = lambda q, m: P(f'M{q-46},40 C{q-56},10 {q-54},-38 {q-40},-50 C{q-26},-62 {q-14},-50 {q},-52 C{q+14},-50 {q+26},-62 {q+40},-50 C{q+54},-38 {q+56},10 {q+46},40 C{q+26},50 {q-26},50 {q-46},40 Z', m, INK, sw)
        b = rg(-94, mau or '#FFFFFF') + rg(94, mau or '#FFFFFF') + R(-54, -16, 108, 30, 6, mau or '#FFFFFF', K0, 0) + rg(0, '#FFF6DF') + P('M-126,-28 q2,-10 12,-12 M62,-28 q2,-10 12,-12', K0, '#DDE9F5', 7); fy = -6; fs = .66; hop = (-148, -62, 148, 50)
    elif ten == 'hg':   # hàm giả tháo lắp
        n = 8; zz = lambda i: (-98 + i * 24.5, 18 - 22 * math.sin((i + .5) * math.pi / n))
        b = ''.join(P(f'M{zz(i)[0]:.0f},{zz(i)[1]-8:.0f} v{26 if 1 < i < 6 else 20} q12,13 24.5,0 v{-26 if 1 < i < 6 else -20} Z', '#FFFDF6', INK, sw * .8) for i in range(n)) + P('M-104,26 C-116,-34 -66,-74 0,-74 C66,-74 116,-34 104,26 C96,10 84,6 74,8 C52,-4 28,-8 0,-8 C-28,-8 -52,-4 -74,8 C-84,6 -96,10 -104,26 Z', mau or '#E98B96', INK, sw) + P('M-78,-24 C-66,-46 -44,-56 -22,-60', K0, '#F8C4C9', 8); fy = -36; fs = .56; hop = (-108, -76, 108, 58)
    elif ten == 'tcb':   # tạo cốt bào: thợ xây đội nón bảo hộ
        b = P('M-50,-26 C-52,-40 -34,-44 0,-44 C34,-44 52,-40 50,-26 C56,0 56,28 48,46 C30,56 -30,56 -48,46 C-56,28 -56,0 -50,-26 Z', mau or '#8FC3B4', INK, sw) + C(30, 34, 13, '#5B9E8D', K0, 0)
        tren = P('M-56,-26 C-56,-66 -30,-82 0,-82 C30,-82 56,-66 56,-26 C30,-36 -30,-36 -56,-26 Z', '#F2C14E', INK, sw) + P('M-66,-24 C-30,-38 30,-38 66,-24 C62,-16 -62,-16 -66,-24 Z', '#F2C14E', INK, sw) + P('M-9,-81 V-42 M9,-81 V-42', K0, '#B98A24', sw * .7); fy = 4; hop = (-66, -84, 66, 56)
    elif ten == 'hcb':   # hủy cốt bào: tế bào to, nhiều nhân, mép răng cưa
        b = P('M-74,24 C-90,-16 -64,-60 -16,-62 C6,-74 34,-64 44,-52 C78,-46 90,-4 74,26 L62,46 L50,26 L38,50 L25,28 L12,52 L0,29 L-12,52 L-25,28 L-38,50 L-50,26 L-62,46 Z', mau or '#C9A0C8', INK, sw) + ''.join(E(x, y, 10, 8, '#8F6496', K0, 0) for x, y in ((-46, -36), (-24, -46), (2, -50), (28, -44), (50, -30))); fy = 2; hop = (-84, -68, 84, 54)
    elif ten == 'oc':   # con ốc vặn trong implant
        b = P('M-46,-52 C-46,-66 46,-66 46,-52 L46,-4 C46,6 30,10 22,12 L20,24 L26,32 L18,40 L23,49 L15,56 L19,66 L10,74 L0,86 L-10,74 L-19,66 L-15,56 L-23,49 L-18,40 L-26,32 L-20,24 L-22,12 C-30,10 -46,6 -46,-4 Z', mau or '#E6C15C', INK, sw) + P('M-12,-62 l12,-8 l12,8 l0,7 l-12,6 l-12,-6 Z', '#7A6126', INK, sw * .6) + P('M-34,-44 V-14', K0, '#FBEBB4', 6); fy = -26; fs = .54; hop = (-48, -72, 48, 88)
    elif ten == 'moc':   # móc hàm khung: vòng kim loại ôm răng
        b = P('M-60,30 C-76,-30 -36,-62 4,-60 C46,-58 72,-26 58,22', K0, INK, 24 + sw) + P('M-60,30 C-76,-30 -36,-62 4,-60 C46,-58 72,-26 58,22', K0, mau or '#C6D0DB', 22) + E(0, 0, 40, 36, mau or '#C6D0DB', INK, sw); fy = 0; hop = (-74, -72, 74, 44)
    elif ten == 'tk2':   # dây thần kinh răng dưới
        b = P('M-84,16 C-60,-14 -34,-22 0,-20 C36,-20 62,-10 86,20', K0, INK, 58 + sw * 2) + P('M-84,16 C-60,-14 -34,-22 0,-20 C36,-20 62,-10 86,20', K0, mau or '#F3C95B', 58) + P('M-80,2 C-56,-22 -30,-34 0,-34', K0, '#FBE7A6', 8); fy = -20; fs = .56; hop = (-100, -52, 100, 48)
    elif ten == 'mc':   # mắc cài kim loại
        m = mau or '#AFC0CF'; b = ''.join(P(f'M{x-15},{y} V{y+e_*24} Q{x},{y+e_*34} {x+15},{y+e_*24} V{y} Z', m, INK, sw) for x in (-28, 28) for y, e_ in ((-34, -1), (34, 1))) + P('M-118,-9 H118 V9 H-118 Z', '#D9E2EA', INK, sw * .9) + R(-50, -42, 100, 84, 14, m, INK, sw) + P('M-36,-24 q2,-9 14,-9', K0, '#EEF3F7', 7); fy = 0; hop = (-70, -72, 70, 72)
    elif ten == 'day':   # dây cung
        d = 'M-104,46 C-100,-30 -50,-62 0,-62 C50,-62 100,-30 104,46'; b = P(d, K0, INK, 30 + sw) + P(d, K0, mau or '#C6D0DB', 28) + P('M-84,-2 C-72,-34 -44,-50 -14,-54', K0, '#EEF3F7', 6); fy = -30; fs = .52; hop = (-116, -80, 116, 60)
        b = b + E(0, -36, 46, 38, mau or '#C6D0DB', INK, sw)
    elif ten == 'thun':   # vòng thun
        b = C(0, 0, 56, mau or '#F08FA6', INK, sw) + C(0, 0, 40, mix(mau or '#F08FA6', '#ffffff', .55), INK, sw * .7) + P('M-44,-20 q6,-18 22,-24', K0, '#fff', 6, 'opacity=".8"'); fy = -2; fs = .64; hop = (-58, -58, 58, 58)
    elif ten == 'khay':   # khay niềng trong suốt
        m = mau or '#CFEAF4'; b = P('M-112,40 C-122,-30 -66,-64 0,-64 C66,-64 122,-30 112,40 C104,58 84,58 76,40 C68,60 44,60 38,38 C30,58 -30,58 -38,38 C-44,60 -68,60 -76,40 C-84,58 -104,58 -112,40 Z', m, INK, sw) + P('M-76,40 C-77,22 -74,6 -68,-2 M76,40 C77,22 74,6 68,-2 M-38,38 V24 M38,38 V24', K0, '#7FB5CF', sw * .8) + P('M-86,-12 C-74,-34 -52,-46 -28,-50', K0, '#fff', 9); fy = -18; fs = .66; hop = (-116, -66, 116, 58)
    elif ten == 'hdt':   # hàm duy trì tháo lắp (Hawley)
        b = P('M-96,56 C-108,-24 -58,-66 0,-66 C58,-66 108,-24 96,56 C84,66 66,62 60,50 C52,16 30,4 0,4 C-30,4 -52,16 -60,50 C-66,62 -84,66 -96,56 Z', mau or '#8FCBB4', INK, sw) + P('M-96,20 C-124,8 -124,-26 -100,-26 C-70,-92 70,-92 100,-26 C124,-26 124,8 96,20', K0, INK, 13) + P('M-96,20 C-124,8 -124,-26 -100,-26 C-70,-92 70,-92 100,-26 C124,-26 124,8 96,20', K0, '#D5DCE5', 6.5); fy = -26; fs = .56; hop = (-122, -90, 122, 62)
    elif ten == 'cuacut':   # răng cửa bị tiêu chóp, chân răng ngắn
        b = P('M-36,-72 C-30,-84 30,-84 36,-72 C41,-32 36,0 27,16 C24,36 20,50 15,56 L8,50 L1,60 L-7,51 L-15,57 C-20,50 -24,36 -27,16 C-36,0 -41,-32 -36,-72 Z', mau or '#FFFFFF', INK, sw) + P('M-26,-62 q-3,22 2,40', K0, '#DDE9F5', 6) + P('M-12,70 l-3,10 M2,74 v11 M14,69 l5,9', K0, '#B8955A', sw * .9); fy = -30; fs = .5; hop = (-38, -84, 38, 84)
    elif ten == 'sct':   # sổ chỉ tiêu
        m = mau or '#E8A765'; b = R(-62, -70, 124, 140, 12, m, INK, sw) + R(-62, -70, 22, 140, 9, mix(m, INK, .22), INK, sw * .7) + ''.join(C(-51, y, 4, '#fff', INK, sw * .4) for y in (-48, -16, 16, 48)) + ''.join(R(-26 + i * 27, 38, 18, 18, 3, '#fff', INK, sw * .6) for i in range(3)) + P('M-23,46 l5,6 l9,-13', K0, '#3F9A6C', 5); fy = -22; hop = (-64, -72, 64, 72); mx = 10
    elif ten == 'gk':   # gương khám
        b = P('M-2,26 L-10,104', K0, INK, 15 + sw) + P('M-2,26 L-10,104', K0, '#C8D3E0', 14) + C(0, -18, 54, '#C8D3E0', INK, sw) + C(0, -18, 43, '#DDF1FA', INK, sw * .7) + P('M-28,-34 q6,-16 22,-18', K0, '#fff', 7); fy = -18; hop = (-56, -74, 56, 106)
    elif ten == 'tt':   # thám trâm
        m = mau or '#C8D3E0'; b = P('M10,-60 C14,-92 -8,-112 -30,-104 C-46,-98 -50,-84 -42,-72', K0, INK, 8 + sw) + P('M10,-60 C14,-92 -8,-112 -30,-104 C-46,-98 -50,-84 -42,-72', K0, m, 7) + P('M-22,-46 C-20,-64 26,-64 28,-46 L24,84 Q3,98 -18,84 Z', m, INK, sw) + P('M-18,52 H26 M-18,64 H26', K0, '#8296A6', sw * .8); fy = -2; fs = .46; hop = (-46, -108, 30, 92)
    elif ten == 'kdc':   # khay dụng cụ
        b = P('M-118,-22 H118 L98,44 H-98 Z', mau or '#D5DEE7', INK, sw) + P('M-104,-10 H104', K0, '#fff', 6) + P('M-130,-22 H130', K0, INK, 13) + P('M-130,-22 H130', K0, '#EEF3F8', 6); fy = 6; fs = .5; hop = (-130, -30, 130, 46)
    elif ten == 'ba':   # tờ bệnh án
        b = P('M-56,-74 H30 L58,-46 V74 H-56 Z', mau or '#FFFFFF', INK, sw) + P('M30,-74 V-46 H58', '#E3EAF0', INK, sw * .8) + P('M-42,38 H44 M-42,50 H44 M-42,62 H12', K0, '#9AA7BB', 4) + R(-44, -62, 26, 13, 3, '#E0897A', K0, 0); fy = -14; hop = (-58, -76, 60, 76)
    elif ten == 'dh':   # đồng hồ báo thức
        m = mau or '#E6897B'; b = P('M-30,48 l-14,22 M30,48 l14,22', K0, INK, 11) + ''.join(P(f'M{x-22*g_},-46 C{x-20*g_},-74 {x+16*g_},-78 {x+24*g_},-52 Z', m, INK, sw) for x, g_ in ((-34, 1), (34, -1))) + C(0, 4, 58, m, INK, sw) + C(0, 4, 46, '#FFFDF4', INK, sw * .7) + ''.join(P(f'M{39*math.cos(t):.0f},{4+39*math.sin(t):.0f} L{33*math.cos(t):.0f},{4+33*math.sin(t):.0f}', K0, INK, 4) for t in (0, math.pi / 2, math.pi, -math.pi / 2)); fy = 2; fs = .54; hop = (-62, -78, 62, 72)
    elif ten == 'lichc':   # tờ lịch
        b = R(-62, -60, 124, 130, 10, '#fff', INK, sw) + P('M-62,-30 V-50 Q-62,-60 -52,-60 H52 Q62,-60 62,-50 V-30 Z', mau or '#D9675A', INK, sw) + ''.join(P(f'M{x},-72 V-46', K0, INK, 9) for x in (-30, 30)) + ''.join(R(-48 + i * 26, 42, 17, 15, 2, '#F7D98A' if i == 2 else '#E6ECF2', INK, sw * .5) for i in range(4)); fy = -2; fs = .58; hop = (-64, -76, 64, 72)
    elif ten == 'trg':   # đầu trâm gãy
        b = P('M-20,-62 L-6,-54 L4,-66 L20,-58 L16,30 L2,74 L-14,30 Z', mau or '#D3DCE6', INK, sw) + P('M-17,34 L15,22 M-12,50 L12,38 M-19,-40 L18,-50', K0, '#7C8CA0', sw * .9); fy = -14; fs = .4; hop = (-22, -68, 22, 76)
    elif ten == 'dot':   # đốt sống
        b = P('M-44,-26 C-46,-46 46,-46 44,-26 L64,-34 C82,-38 88,-14 70,-8 L48,2 C50,20 48,34 42,40 C30,52 -30,52 -42,40 C-48,34 -50,20 -48,2 L-70,-8 C-88,-14 -82,-38 -64,-34 Z', mau or '#F3E6C8', INK, sw) + P('M-30,-30 q12,-7 26,-6', K0, '#fff', 6); fy = 2; fs = .6; hop = (-84, -46, 84, 50)
    else: raise KeyError(ten)
    if chan: b = chanli(sw, 54 if ten not in ('mono', 'goc', 'e') else 38 if ten != 'e' else 26) + b
    if ten in ('ad', 'c') and tay is None: tay = 'xuong'
    aa = {'mono': 42, 'e': 28, 'rang': 74, 'cola': 34, 'nbn': 36, 'hat': 44, 'bot': 60, 'vl': 62, 'lot': 56, 'ad': 48, 'c': 48, 'lx': 42, 'khon': 74, 'cua': 34, 'mau': 60, 'trum': 80, 'xuong': 58, 'xg': 76, 'voi': 66, 'nuou': 58, 'dc': 40, 'hc': 54, 'khoi': 66, 'duong': 44, 'dcao': 34, 'bchai': 32, 'sct': 62, 'gk': 52, 'tt': 26, 'kdc': 112, 'ba': 56, 'dh': 58, 'lichc': 62, 'trg': 18, 'dot': 72, 'mc': 48, 'day': 100, 'thun': 52, 'khay': 108, 'hdt': 96, 'cuacut': 34, 'imp': 44, 'rtren': 74, 'mao': 82, 'cau': 140, 'hg': 98, 'tcb': 50, 'hcb': 76, 'oc': 42, 'moc': 60, 'tk2': 92}.get(ten, 44)
    ya = {'rang': -4, 'khon': -4, 'cua': -20, 'cuacut': -20, 'day': 10, 'lx': -28, 'ad': 24, 'c': 24, 'nbn': 10, 'giot': 24, 'moi': 26}.get(ten, 12)
    o += tayli(tay, sw, aa, ya) + b
    cd = '#fff' if ten in ('vl',) else INK
    o += G(f'translate(0,{fy}) scale({fs})', mat_ve(mat, sw / fs, '#ffffff66', 26, -2, may, INK) + (mieng_ve(mieng, sw / fs, 30, 1) if mieng else '') + them_ve(them, sw / fs))
    o += tren
    f = -1 if lat else 1
    sv = G(f'translate({x:.1f},{y:.1f}) rotate({ngh}) scale({f*s:.3f},{s:.3f})', vien(o, sw, .3, 5.5 / s))
    if nhan:
        nw = TAY.w(nhan, 25) + 18; yy = y + (hop[3] + (30 if chan else 8)) * s + 6
        if ten in ('ad', 'c', 'cola'): yy = y + 56 * s
        sv += R(x - nw / 2, yy, nw, 32, 9, '#fff', INK, 3) + T(nhan, x, yy + 24, 25)
    return sv, dict(dau=(x + hop[0] * s, y + hop[1] * s, x + hop[2] * s, y + hop[3] * s), mieng=(x, y + (fy + 24) * s))

# ---------- bối cảnh ----------
def mix(a, b, t):
    A = [int(a[i:i+2], 16) for i in (1, 3, 5)]; B = [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(p+(q-p)*t):02x}' for p, q in zip(A, B))
def cham(x, y, w, h, mau, n=9, goc='br', r=11):
    return ''
    s = ''; b = 26
    for i in range(n * 2):
        for j in range(n * 2 - i):
            q = 1 - (i + j) / (n * 2); X = x + w - i * b - (j % 2) * b / 2 if 'r' in goc else x + i * b + (j % 2) * b / 2; Y = y + h - j * b * .87 if 'b' in goc else y + j * b * .87
            if x - 20 < X < x + w + 20 and y - 20 < Y < y + h + 20 and q > .08: s += f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="{r*q:.1f}"/>'
    return f'<g fill="{mau}">{s}</g>'
def tia(x, y, w, h, a, b, cx=.5, cy=.55, n=30):
    a, b = mix(a, '#ffffff', .52), mix(b, '#ffffff', .62)
    X, Y = x + w * cx, y + h * cy; L = w + h; s = R(x, y, w, h, 0, a, K0, 0)
    for i in range(n):
        t = i * 2 * math.pi / n; u = t + math.pi / n
        s += P(f'M{X:.0f},{Y:.0f} L{X+L*math.cos(t):.0f},{Y+L*math.sin(t):.0f} L{X+L*math.cos(u):.0f},{Y+L*math.sin(u):.0f} Z', b, K0, 0)
    return s
def ghe(x, y, s=1, mau='#4FB6C9'):
    return G(f'translate({x},{y}) scale({s})', P('M-150,-150 C-176,-160 -190,-120 -170,-96 L-70,66 L150,66 L150,26 L-34,20 Z', mau, INK, 6) + P('M-172,-150 q-26,-44 14,-52 q40,2 34,40 Z', mau, INK, 6) + R(-20, 66, 60, 76, 6, '#C8D3E0', INK, 6) + R(-80, 138, 180, 24, 10, '#8E9BB0', INK, 6))
def denrang(x, y, s=1, lat=1):
    return G(f'translate({x},{y}) scale({lat*s},{s})', P('M0,-400 L0,-90 L70,-50', K0, INK, 20) + P('M0,-400 L0,-90 L70,-50', K0, '#EEF3F8', 10) + P('M34,-60 L122,-22 L104,24 L10,-10 Z', '#fff', INK, 6) + P('M12,-10 L104,24 L100,36 L6,2 Z', '#FFF3A6', INK, 5))
def loang(x, y, w, h, mau, n=5, dam=.16, hat=1):
    r = random.Random(int(x * 7 + y * 13 + hat)); s = ''
    for _ in range(n):
        a, b, c, d = x + r.random() * w, y + r.random() * h, (.18 + .3 * r.random()) * w, (.14 + .26 * r.random()) * h; m = 9; pt = [(a + c * math.cos(i * 6.283 / m) * (.7 + .5 * r.random()), b + d * math.sin(i * 6.283 / m) * (.7 + .5 * r.random())) for i in range(m)]
        g = [((pt[i][0] + pt[(i + 1) % m][0]) / 2, (pt[i][1] + pt[(i + 1) % m][1]) / 2) for i in range(m)]
        s += f'<path d="M{g[-1][0]:.0f},{g[-1][1]:.0f} ' + ' '.join(f'Q{pt[i][0]:.0f},{pt[i][1]:.0f} {g[i][0]:.0f},{g[i][1]:.0f}' for i in range(m)) + f'Z" fill="{diu(mau)}" opacity="{dam*(.6+.7*r.random()):.2f}"/>'
    return s
def boi(ten, x, y, w, h):
    t = ten.split(':')[0]; NHAT[0] = {'pk1': .46, 'pk2': .46, 'pk3': .46, 'quan': .42, 'lab': .4, 'lop': .3, 'tia': .3, 'mau': .3, 'dem': .001, 'mieng': .12}.get(t, .2); net.dat(x * .01 + y * .013)
    try: s = _boi(ten, x, y, w, h)
    finally: NHAT[0] = 0
    if t == 'tia': return s
    tr = {'dem': '#8A92D8', 'tuy': '#FFE0DE', 'mieng': '#E48A92'}.get(t, '#FFFFFF')
    return s + loang(x, y, w, h, tr, 4, .3) + (loang(x, y + h * .4, w, h * .6, {'quan': '#D79A62', 'pk1': '#7FB3A6', 'pk2': '#7FB3A6', 'pk3': '#7FB3A6', 'mau': mix(ten[4:11], INK, .3) if t == 'mau' else ''}.get(t, '#8A7F92'), 3, .10 if t in ('pk1', 'pk2', 'pk3', 'quan') else .05, 5))
def _boi(ten, x, y, w, h):
    t, *q = ten.split(':'); q = q[0].split(',') if q else []
    if t == 'mau': return R(x, y, w, h, 0, q[0], K0, 0) + cham(x, y, w, h, mix(q[0], '#ffffff' if len(q) > 1 else INK, .16 if len(q) < 2 else .4))
    if t == 'tia': return tia(x, y, w, h, q[0], q[1], float(q[2]) if len(q) > 2 else .5, float(q[3]) if len(q) > 3 else .55)
    if t in ('pk1', 'pk2', 'pk3'):
        nen = '#E3F4F1'; s = R(x, y, w, h, 0, nen, K0, 0) + R(x, y + h * .74, w, h * .26, 0, '#BFE3DC', K0, 0) + P(f'M{x},{y+h*.74} h{w}', K0, '#9ECFC6', 6)
        if t == 'pk1':
            a, b = min(230, w * .34), min(200, h * .42); X, Y = x + w - a - 34, y + 30
            s += R(X, Y, a, b, 8, '#BDE6FF', INK, 5) + E(X + a * .35, Y + b * .62, a * .2, b * .11, '#fff', K0, 0) + E(X + a * .55, Y + b * .52, a * .16, b * .12, '#fff', K0, 0) + P(f'M{X+a/2},{Y} v{b} M{X},{Y+b/2} h{a}', K0, INK, 5)
            X = x + 26; s += R(X, y + h * .5, min(170, w * .26), h * .34, 8, '#fff', INK, 5) + P(f'M{X+10},{y+h*.61} h{min(150,w*.26-20)} M{X+10},{y+h*.72} h{min(150,w*.26-20)}', K0, INK, 4)
        if t == 'pk2': s += denrang(x + w * .52, y + min(130, h * .3), .8) + ghe(x + w * .5, y + h * .8, min(1.1, h / 420))
        if t == 'pk3':
            X, Y, a = x + w * .5 - 70, y + 24, 140
            s += R(x + w - 176, y + 26, 140, 168, 6, '#fff', INK, 5) + G(f'translate({x+w-106},{y+106}) scale(.62)', P(RANG, '#FFF7E0', INK, 7)) + P(f'M{x+w-160},{y+178} h108', K0, SAN, 6)
            s += P(f'M{x+20},{y+h*.32} h{min(200,w*.3)}', K0, INK, 12) + ''.join(R(x + 34 + i * 38, y + h * .32 - 52 - (i % 2) * 12, 26, 48 + (i % 2) * 12, 5, c, INK, 4) for i, c in enumerate((SAN, VANG, BACHA, XANH)[:max(2, int(w * .3 / 42))]))
        return s
    if t == 'dem':
        s = R(x, y, w, h, 0, '#2A2F66', K0, 0) + R(x, y + h * .78, w, h * .22, 0, '#1F2350', K0, 0); X, Y, a, b = x + w - min(240, w * .36) - 26, y + 28, min(240, w * .36), min(210, h * .46)
        return s + R(X, Y, a, b, 8, '#4C57B0', INK, 5) + C(X + a * .68, Y + b * .34, 24, '#FFF3B0', K0, 0) + C(X + a * .62, Y + b * .3, 20, '#4C57B0', K0, 0) + ''.join(C(X + a * u, Y + b * v, 3, '#fff', K0, 0) for u, v in ((.2, .2), (.35, .5), (.16, .7), (.8, .75))) + P(f'M{X+a/2},{Y} v{b} M{X},{Y+b/2} h{a}', K0, INK, 5)
    if t == 'quan':
        s = R(x, y, w, h, 0, '#FFE9C7', K0, 0) + R(x, y + h * .72, w, h * .28, 0, '#E8B98A', K0, 0); n = max(4, int(w / 90)); a = w / n
        s += ''.join(P(f'M{x+i*a:.0f},{y} h{a:.0f} v52 q{-a/2:.0f},34 {-a:.0f},0 Z', (SAN, '#fff')[i % 2], INK, 5) for i in range(n))
        return s + R(x + w * .06, y + h * .56, min(170, w * .28), h * .3, 6, '#7FB5E6', INK, 5) + ''.join(R(x + w * .06 + 16 + i * 44, y + h * .56 - 44, 26, 44, 5, c, INK, 4) for i, c in enumerate(('#D98A3A', '#FFC145', '#B7E1A1')))
    if t == 'lab':
        s = R(x, y, w, h, 0, '#EFEAFB', K0, 0) + R(x, y + h * .7, w, h * .3, 0, '#D3C8F2', K0, 0)
        s += R(x + 24, y + 26, w - 48, 14, 4, '#8D7BC7', INK, 4) + ''.join(G(f'translate({x+70+i*110:.0f},{y+96}) scale(.42)', P(RANG, ('#fff', '#FFF1C9', '#DDF3F0')[i % 3], INK, 9)) for i in range(int((w - 60) / 110)))
        return s
    if t == 'lop':
        return R(x, y, w, h, 0, '#FFF6DF', K0, 0) + R(x, y + h * .78, w, h * .22, 0, '#EBD6A5', K0, 0) + R(x + w * .1, y + 22, w * .8, h * .5, 8, '#1F6B57', INK, 7) + R(x + w * .1, y + 22 + h * .5, w * .8, 12, 3, '#C99B5B', INK, 4)
    if t == 'ongnga':  # các ống ngà chạy dọc, dịch bên trong
        s = R(x, y, w, h, 0, '#F9DF9C', K0, 0); n = max(2, round(w / 210)); a = w / n
        for i in range(n):
            X = x + a * (i + .5); r1, r2 = a * .2, a * .3
            s += P(f'M{X-r1:.0f},{y-8} L{X-r2:.0f},{y+h+8} L{X+r2:.0f},{y+h+8} L{X+r1:.0f},{y-8} Z', '#CFEBFF', '#C99B3F', 7)
        return s + ''.join(C(x + a * i + (9 if j % 2 else -9), y + 40 + j * 64, 4, '#E3B95C', K0, 0) for i in range(n + 1) for j in range(int(h / 64) + 1))
    if t == 'ong1':  # một ống ngà lớn nằm ngang
        return R(x, y, w, h, 0, '#F9DF9C', K0, 0) + P(f'M{x-10},{y+h*.26} Q{x+w*.5},{y+h*.2} {x+w+10},{y+h*.14} L{x+w+10},{y+h*.94} Q{x+w*.5},{y+h*.88} {x-10},{y+h*.82} Z', '#CFEBFF', '#C99B3F', 8) + ''.join(C(x + 40 + i * 78, y + h * (.1 if i % 2 else .06), 5, '#E3B95C', K0, 0) for i in range(int(w / 78)))
    if t == 'tuy':
        s = R(x, y, w, h, 0, '#FFB3B8', K0, 0) + cham(x, y, w, h, '#F58F98')
        return s + P(f'M{x-10},{y+h*.86} C{x+w*.3},{y+h*.7} {x+w*.5},{y+h*1.02} {x+w+10},{y+h*.8}', K0, '#D9414E', 18) + P(f'M{x-10},{y+h*.94} C{x+w*.3},{y+h*.8} {x+w*.6},{y+h*1.08} {x+w+10},{y+h*.9}', K0, '#5877D6', 12)
    if t == 'xoang':  # lòng xoang trám: hai vách và đáy
        s = R(x, y, w, h, 0, '#FDF3D9', K0, 0); a = w * .13; d = h * .8
        return s + P(f'M{x-8},{y-8} H{x+a:.0f} L{x+a+20:.0f},{y+d-26:.0f} Q{x+a+24:.0f},{y+d:.0f} {x+a+56:.0f},{y+d:.0f} H{x+w-a-56:.0f} Q{x+w-a-24:.0f},{y+d:.0f} {x+w-a-20:.0f},{y+d-26:.0f} L{x+w-a:.0f},{y-8} H{x+w+8} V{y+h+8} H{x-8} Z', '#F4C95D', INK, 6) + P(f'M{x-8},{y+h*.2} H{x+a+3:.0f} L{x+a:.0f},{y-8} H{x-8} Z M{x+w+8},{y+h*.2} H{x+w-a-3:.0f} L{x+w-a:.0f},{y-8} H{x+w+8} Z', '#fff', INK, 5)
    if t == 'lai':  # vùng ngà đã xoi mòn
        return R(x, y, w, h, 0, '#E8F6FF', K0, 0) + R(x, y + h * .84, w, h * .16 + 8, 0, '#F4C95D', INK, 6) + ''.join(P(f'M{x+w*(i+.5)/7:.0f},{y+h*.84:.0f} v{h*.17:.0f}', K0, '#C99B3F', 5) for i in range(7))
    if t == 'mieng':
        return R(x, y, w, h, 0, '#B9364B', K0, 0) + P(f'M{x-10},{y+h+10} V{y+h*.7} Q{x+w*.5},{y+h*.52} {x+w+10},{y+h*.7} V{y+h+10} Z', '#FF8A97', INK, 6) + ''.join(R(x + w * i / 7 + 5, y - 30, w / 7 - 10, 84, 20, '#fff', INK, 5) for i in range(7))
    raise KeyError(ten)

# ---------- khung tranh ----------
def luoi(hang, tren=34, duoi=1352, trai=34, phai=966, g=16):
    """hang = [(độ cao tương đối, [bề rộng tương đối...], độ xiên)] -> các đa giác"""
    tong = sum(h[0] for h in hang); cao = duoi - tren - g * (len(hang) - 1); y = tren; ra = []
    for hg in hang:
        hh = cao * hg[0] / tong; cot = hg[1]; xi = hg[2] if len(hg) > 2 else 0; rong = phai - trai - g * (len(cot) - 1); x = trai; tc = sum(cot)
        for i, c in enumerate(cot):
            w = rong * c / tc; k0 = xi if i else 0; k1 = xi if i < len(cot) - 1 else 0; sg = 1 if i % 2 == 0 else -1
            a = k1 * (1 if i % 2 == 0 else -1); b = k0 * (1 if (i - 1) % 2 == 0 else -1)
            ra.append([(x + b, y), (x + w + a, y), (x + w - a, y + hh), (x - b, y + hh)]); x += w + g
        y += hh + g
    return ra
class O:
    def __init__(s, dg):
        s.dg = dg; xs = [p[0] for p in dg]; ys = [p[1] for p in dg]; s.x, s.y = min(xs), min(ys); s.w, s.h = max(xs) - s.x, max(ys) - s.y
        s.ix0 = max(dg[0][0], dg[3][0]); s.ix1 = min(dg[1][0], dg[2][0])
    def X(s, f): return s.x + s.w * f
    def Y(s, f): return s.y + s.h * f

def giao(a, b): return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
def catqua(p, q, r):
    for i in range(1, 12):
        t = i / 12; x, y = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t
        if r[0] < x < r[2] and r[1] < y < r[3]: return True
    return False
CB = []  # cảnh báo xếp chữ
def xep(o, thoai, dau, vatcan, ten):
    """thoai: [(chữ, miệng|None, đầu của người nói|None, dict)] -> vị trí tốt nhất cho từng bong bóng"""
    beam = [(0, [])]
    for i, (chu, mg, dn, tc) in enumerate(thoai):
        size = tc.get('co', 33); ws = tu(chu); ung = []; seen = set()
        for n in ([tc['n']] if 'n' in tc else range(1, 8)):
            ds = can(ws, size, n)
            if len(ds) in seen: continue
            seen.add(len(ds)); bw = max(d[1] for d in ds) + (46 if tc.get('k') != 'het' else 78); bh = len(ds) * size * 1.12 + (30 if tc.get('k') != 'het' else 62)
            if bw > min(o.w - 18, 520): continue
            ung.append((ds, bw, bh))
        if not ung: ds = can(ws, size, 8); ung = [(ds, max(d[1] for d in ds) + 46, len(ds) * size * 1.12 + 30)]
        ks = []
        for ds, bw, bh in ung:
            r0 = abs(math.log((bw / bh) / 2.2)) * 40 + max(0, len(ds) - 3) * 45; goc_ = None
            if 'o' in tc:   # chỗ gợi ý, được nhích quanh đó để khỏi đè chữ khác
                goc_ = (o.X(tc['o'][0]) - bw / 2, o.Y(tc['o'][1]) - bh / 2); a0, a1, b0, b1 = o.ix0 + 8, o.ix1 - 8 - bw, o.y + 9, o.y + o.h - 9 - bh
                vt = list({(min(max(goc_[0] + a * 18, a0), max(a0, a1)), min(max(goc_[1] + b * 14, b0), max(b0, b1))) for a in range(-7, 8) for b in range(-5, 6)})
            else:
                x0, x1, y0, y1 = o.ix0 + 9, o.ix1 - 9 - bw, o.y + 9, o.y + o.h - 9 - bh
                vt = [(x0 + (x1 - x0) * a / 13, y0 + (y1 - y0) * b / 17) for a in range(14) for b in range(18)] if x1 >= x0 and y1 >= y0 else [(max(x0, (x0 + x1) / 2), y0)]
            for bx, by in vt:
                B = (bx, by, bx + bw, by + bh); c = r0 + (by - o.y) * .05 + (math.hypot(bx - goc_[0], by - goc_[1]) * .5 if goc_ else 0)
                for h in dau: c += giao(B, h) / 90 * (1.0)
                for v in vatcan: c += giao(B, v) / 60
                if mg:
                    ex, ey = min(max(mg[0], B[0]), B[2]), min(max(mg[1], B[1]), B[3]); c += math.hypot(ex - mg[0], ey - mg[1]) * .42
                    if by + bh > mg[1] - 10: c += 60
                    if dn and by + bh > dn[1] + 14 and not goc_: c += 55
                    if by > mg[1]: c += 90
                    ct = ((B[0] + B[2]) / 2, (B[1] + B[3]) / 2)
                    for h in dau:
                        if h is not dn and catqua(ct, mg, h): c += 170
                ks.append((c, B, ds, tc, mg))
        ks.sort(key=lambda k: k[0]); ks = ks[:420]; moi = []
        for cb, dt in beam:
            for c, B, ds, tc2, mg2 in ks:
                cc = cb + c
                for (_, A, _, _, ma) in dt:
                    A2 = (A[0] - 7, A[1] - 7, A[2] + 7, A[3] + 7); cc += giao(A2, B) / 25
                    if B[1] < A[1] - 24 and B[0] < A[2] - 20: cc += 420
                    if B[1] < A[1] + 30 and B[2] < A[0] + 40: cc += 420
                    elif B[2] < A[0] + 40 and B[1] < A[3] - 20: cc += 160
                    if mg2 and catqua(((B[0] + B[2]) / 2, (B[1] + B[3]) / 2), mg2, A): cc += 260
                    if ma and catqua(((A[0] + A[2]) / 2, (A[1] + A[3]) / 2), ma, B): cc += 260
                moi.append((cc, dt + [(c, B, ds, tc2, mg2)]))
        moi.sort(key=lambda k: k[0]); beam = moi[:36]
    kq = beam[0][1]
    for j, (_, B, _, _, _) in enumerate(kq):
        for h in dau:
            if giao(B, h) > .07 * (h[2] - h[0]) * (h[3] - h[1]): CB.append(f'{ten}: bong bóng {j+1} che mặt {giao(B,h)/((h[2]-h[0])*(h[3]-h[1])):.0%}')
        for v in vatcan:
            if giao(B, v) > 250: CB.append(f'{ten}: bong bóng {j+1} đè chữ khác')
        for A in [k[1] for k in kq[:j]]:
            if giao(A, B) > 120: CB.append(f'{ten}: bong bóng {j+1} đè bong bóng trước')
        if B[0] < o.x - 2 or B[2] > o.x + o.w + 2 or B[1] < o.y - 2 or B[3] > o.y + o.h + 2: CB.append(f'{ten}: bong bóng {j+1} tràn khung')
    return kq
def bongbong(B, ds, mg, tc):
    x0, y0, x1, y1 = B; cx, cy, w, h = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0; k = tc.get('k', ''); size = tc.get('co', 33); nen = tc.get('nen', '#fff'); s = ''
    if k == 'nghi':
        n = max(10, int((w + h) / 40)); pt = []
        for i in range(n):
            a = i * 6.283 / n; c, q = math.cos(a), math.sin(a); u = (abs(c) ** 4 + abs(q) ** 4) ** -.25; pt.append((cx + (w / 2 - 4) * c * u, cy + (h / 2 - 2) * q * u))
        s = ''.join(C(a, b, 27, nen, INK, 5) for a, b in pt) + ''.join(C(a, b, 23, nen, K0, 0) for a, b in pt) + R(x0 + 4, y0 + 4, w - 8, h - 8, 24, nen, K0, 0)
        if mg:
            for t, r in ((.62, 11), (.82, 7)): s = C(cx + (mg[0] - cx) * t, max(y1 + 8, cy + (mg[1] - cy) * t) if mg[1] > y1 else cy + (mg[1] - cy) * t, r, nen, INK, 4.5) + s
    else:
        duoi = duoi2 = ''
        if mg:
            tx, ty = mg[0], mg[1]; dx, dy = tx - cx, ty - cy; d = math.hypot(dx, dy) or 1
            # điểm ra khỏi hộp
            q = min((w / 2) / abs(dx) if dx else 9e9, (h / 2) / abs(dy) if dy else 9e9); q = min(q, 1); ex, ey = cx + dx * q, cy + dy * q; con = math.hypot(tx - ex, ty - ey)
            L = max(16, min(con - 34, 74)); px, py = ex + dx / d * L, ey + dy / d * L; bx, by = ex - dx / d * 16, ey - dy / d * 16; nx, ny = -dy / d, dx / d; rr = min(17, w * .16, h * .4)
            cg = 8 if dx * dy > 0 else -8
            duoi = P(f'M{bx+nx*rr:.1f},{by+ny*rr:.1f} Q{(bx+px)/2+nx*cg:.1f},{(by+py)/2+ny*cg:.1f} {px:.1f},{py:.1f} Q{(bx+px)/2-nx*(rr*.6-cg):.1f},{(by+py)/2-ny*(rr*.6-cg):.1f} {bx-nx*rr:.1f},{by-ny*rr:.1f}', nen, INK, 3.9)
            r2 = rr - 2.6; p2, q2 = ex + dx / d * (L - 7), ey + dy / d * (L - 7)
            duoi2 = P(f'M{bx+nx*r2:.1f},{by+ny*r2:.1f} Q{(bx+p2)/2+nx*cg*.8:.1f},{(by+q2)/2+ny*cg*.8:.1f} {p2:.1f},{q2:.1f} Q{(bx+p2)/2-nx*(r2*.55-cg*.8):.1f},{(by+q2)/2-ny*(r2*.55-cg*.8):.1f} {bx-nx*r2:.1f},{by-ny*r2:.1f} Z', nen, K0, 0)
        if k == 'het':
            n = max(16, int((w + h) / 26)) // 2 * 2; pt = ''
            for i in range(n):
                t = i * 6.28318 / n; f = 1.0 if i % 2 == 0 else .84; c, sn = math.cos(t), math.sin(t); u = (abs(c) ** 2.8 + abs(sn) ** 2.8) ** (-1 / 2.8)
                pt += f'{"M" if i == 0 else "L"}{cx+w/2*c*u*f:.1f},{cy+h/2*sn*u*f:.1f} '
            than = P(pt + 'Z', nen, INK, 6)
        else: than = R(x0, y0, w, h, min(h / 2, 46), nen, INK, 3.9, 'stroke-dasharray="13 9"' if k == 'thi' else '')
        s = duoi + than + (duoi2 if k != 'het' else '')
        if k == 'het': s = duoi + than + (P(f'M{cx+(px-cx)*.3+nx*(rr-5):.1f},{cy+(py-cy)*.3+ny*(rr-5):.1f} L{px-dx/d*20:.1f},{py-dy/d*20:.1f} L{cx+(px-cx)*.3-nx*(rr-5):.1f},{cy+(py-cy)*.3-ny*(rr-5):.1f} Z', nen, K0, 0) if mg else '')
    return s + dong(ds, cx, cy - (len(ds) - 1) * size * 1.12 / 2 + size * .33, size, tc.get('mau', INK))
PAY = Do('paytone-one-*-400-normal.woff2')
def sfx(t, x, y, size, mau, ngh=0):
    """tiếng động viết tay: chữ màu dịu, viền kem mảnh, mỗi chữ nghiêng một chút"""
    size *= 1.0; w = PAY.w(t, size) * 1.04; a = math.radians(ngh); s = ''; X = -w / 2; mau = diu(mau)
    if mau in ('#fffefa', '#ffffff'): mau = '#FFFDF6'
    sang = sum(int(mau[i:i+2], 16) for i in (1, 3, 5)) > 560; vien = INK if sang else '#FFFDF6'
    for i, c in enumerate(t):
        cw = PAY.w(c, size) * 1.04; k = 5 * math.sin(i * 2.3 + x); z = 1 + .07 * math.sin(i * 1.7 + y); at = f'class="tua" font-size="{size*z:.0f}" text-anchor="middle" transform="translate({X+cw/2:.1f},{size*.34+4*math.sin(i*1.9):.1f}) rotate({k:.1f})"'
        s += f'<text {at} fill="{vien}" stroke="{vien}" stroke-width="{size*(.13 if sang else .16):.1f}" stroke-linejoin="round">{e(c)}</text>@@<text {at} fill="{mau}">{e(c)}</text>'; X += cw
    q = s.split('@@'); s = ''.join(re.findall(r'<text[^>]*stroke=.*?</text>', s)) + ''.join(re.findall(r'<text(?![^>]*stroke=).*?</text>', s))
    ww, hh = abs(w * math.cos(a)) + abs(size * math.sin(a)), abs(w * math.sin(a)) + abs(size * .9 * math.cos(a))
    return f'<g transform="translate({x:.0f},{y:.0f}) rotate({ngh})">{s}</g>', (x - ww / 2, y - hh / 2, x + ww / 2, y + hh / 2)
def nhanve(t, x, y, toi=None, size=26, nen='#fff', mau=INK):
    w = TAY.w(t, size) + 22; h = size * 1.32; s = ''
    if toi: s += P(f'M{x:.0f},{y:.0f} L{toi[0]:.0f},{toi[1]:.0f}', K0, INK, 3.5) + C(toi[0], toi[1], 5.5, INK, K0, 0)
    return s + R(x - w / 2, y - h / 2, w, h, 9, nen, INK, 3.5) + T(t, x, y + size * .33, size, mau), (x - w / 2, y - h / 2, x + w / 2, y + h / 2)

NGUOI = ('nga', 'men', 'tuy', 'bay', 'tu', 'ship', 'be', 'tam')
IDC = [0]
def khung(dg, kh, ten='', phong=1.0):
    o = O(dg); IDC[0] += 1; cid = f'k{IDC[0]}'; d = 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in dg) + ' Z'
    s = boi(kh.get('boi', 'mau:#ffffff'), o.x, o.y, o.w, o.h)
    if kh.get('duoi'): s += kh['duoi'](o)
    tt = []; can_ = []
    for nv in kh.get('nv', []):
        t, fx, fy, sc = nv[:4]; kw = dict(nv[4]) if len(nv) > 4 else {}
        if t in NGUOI and 'lat' not in kw: kw['lat'] = (fx > .5 and len(kh['nv']) > 1) or (len(kh['nv']) == 1 and fx > .56)
        a = nv[5] if len(nv) > 5 else None
        g, i = (nguoi if t in NGUOI else li)(t, o.X(fx), o.Y(fy), sc * (1 if t in NGUOI else kh.get('phong', phong)), **kw); s += g; tt.append(i)
    if kh.get('tren'): s += kh['tren'](o)
    ng = ''
    if kh.get('chu'):
        t = kh['chu']; vt = kh.get('vtchu', 'tl'); ds = None
        for n in range(1, 6):
            ds = can(tu(t), 28, n); bw = max(x[1] for x in ds) + 30
            if bw < (o.ix1 - o.ix0) * kh.get('rchu', .62): break
        bh = len(ds) * 31 + 20; bx = o.ix0 + 0 if 'l' in vt else o.ix1 - bw if 'r' in vt else (o.ix0 + o.ix1 - bw) / 2; by = o.y if 't' in vt else o.y + o.h - bh
        ng += R(bx, by, bw, bh, 0, '#FFE27A', INK, 5) + dong(ds, bx + bw / 2, by + 32, 28); can_.append((bx - 4, by - 4, bx + bw + 4, by + bh + 4))
    for q in kh.get('nhan', []):
        g, b = nhanve(q[0], o.X(q[1]), o.Y(q[2]), (o.X(q[3]), o.Y(q[4])) if len(q) > 3 else None); ng += g; can_.append(b)
    for q in kh.get('sfx', []):
        g, b = sfx(q[0], o.X(q[1]), o.Y(q[2]), q[3], q[4], q[5] if len(q) > 5 else 0); ng += g; can_.append(b)
    for v in kh.get('can', []): can_.append((o.X(v[0]), o.Y(v[1]), o.X(v[2]), o.Y(v[3])))
    th = []
    for q in kh.get('noi', []):
        a, t = q[0], q[1]; tc = q[2] if len(q) > 2 else {}
        th.append((t, tt[a]['mieng'] if a is not None else tc.get('toi') and (o.X(tc['toi'][0]), o.Y(tc['toi'][1])), tt[a]['dau'] if a is not None else None, tc))
    bb = ''.join(bongbong(B, ds, mg, tc) for _, B, ds, tc, mg in xep(o, th, [i['dau'] for i in tt], can_, ten)) if th else ''
    return f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">{s}</g>' + P(d, K0, INK, 7) + ng + bb
def trangtruyen(hang, ds, ten, nen='#fff', **kw):
    dg = luoi(hang, **kw); assert len(dg) == len(ds), (ten, len(dg), len(ds))
    return R(0, 0, W, H, 0, nen, K0, 0) + ''.join(khung(a, k, f'{ten} khung {i+1}', 1.2) for i, (a, k) in enumerate(zip(dg, ds)))
