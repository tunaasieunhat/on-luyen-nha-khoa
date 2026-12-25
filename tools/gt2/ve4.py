# Truyện 4 khung cho giáo trình, dùng bộ vẽ đã duyệt của tạp chí "Vì Răng?" (../tapchi) + vài nhân vật tí hon mới.
#   python3 ve4.py <sách> [số bài…]  -> out/<sách>/tr/N.jpg   (lời truyện ở <sách>/truyen.py: TR = {bài: (tựa, [4 khung])})
import sys, os, math, importlib.util, subprocess
D = os.path.dirname(os.path.abspath(__file__)); TC = os.path.normpath(D + '/../tapchi'); sys.path[:0] = [TC]
import ve2, ve, net, khuonmau as k
from ve2 import *
from ve2 import _boi as _boi0
from ve import *
D = os.path.dirname(os.path.abspath(__file__))
_li = ve2.li
P, C, E, R, K0, INK, G = ve2.P, ve2.C, ve2.E, ve2.R, ve2.K0, ve2.INK, ve2.G
def than(ten, sw, mau, kw):
    """thân nhân vật mới: (hình, fy, fs, hộp, rộng tay, cao tay)"""
    if ten == 'lcau':   # lồi cầu xương hàm dưới
        return P('M-74,-22 C-80,-58 -34,-76 0,-76 C34,-76 80,-58 74,-22 C68,8 40,18 32,40 L34,92 C14,104 -14,104 -34,92 L-32,40 C-40,18 -68,8 -74,-22 Z', mau or '#F3E6C8', INK, sw) + P('M-56,-36 q16,-22 42,-24', K0, '#fff', 7), -22, .62, (-78, -78, 78, 98), 46, 34
    if ten == 'dia':    # đĩa khớp lõm hai mặt, đội trên lồi cầu
        return P('M-92,24 C-104,-8 -78,-34 -52,-26 C-26,-14 14,-16 44,-34 C74,-52 104,-26 96,8 C92,36 62,44 42,30 C18,18 -24,20 -48,34 C-66,46 -86,42 -92,24 Z', mau or '#9CC9D9', INK, sw) + P('M-78,0 q8,-16 24,-16', K0, '#E6F5FA', 7), 0, .5, (-98, -46, 100, 42), 84, 10
    if ten == 'co':     # bó cơ
        return P('M-30,-72 C-10,-82 10,-82 30,-72 C28,-52 58,-30 58,0 C58,30 28,52 30,72 C10,82 -10,82 -30,72 C-28,52 -58,30 -58,0 C-58,-30 -28,-52 -30,-72 Z', mau or '#D9695F', INK, sw) + P('M-34,-34 C-46,-14 -46,14 -34,34 M34,-34 C46,-14 46,14 34,34', K0, '#F2A69E', 5) + P('M-28,-70 H28 M-28,70 H28', K0, '#F7E7DC', 9), 0, .6, (-58, -78, 58, 78), 54, 6
    if ten == 'nanh':   # răng nanh
        return P('M-40,-44 C-34,-66 -14,-92 0,-98 C14,-92 34,-66 40,-44 C44,-14 38,6 28,24 C24,70 10,124 0,128 C-10,124 -24,70 -28,24 C-38,6 -44,-14 -40,-44 Z', mau or '#FFFDF4', INK, sw) + P('M-28,-44 q8,-20 18,-30', K0, '#DDE9F5', 7), -22, .54, (-42, -98, 42, 128), 38, -14
    if ten == 'cnho':   # răng cối nhỏ hai múi
        return P('M-52,-46 C-54,-76 -34,-90 -18,-78 C-8,-70 8,-70 18,-78 C34,-90 54,-76 52,-46 C52,-16 44,4 34,22 C28,66 12,112 0,114 C-12,112 -28,66 -34,22 C-44,4 -52,-16 -52,-46 Z', mau or '#FFFFFF', INK, sw) + P('M-40,-50 q2,-20 16,-20', K0, '#DDE9F5', 7), -20, .6, (-54, -90, 54, 114), 48, -10
    if ten == 'haichan':   # răng cối nhỏ 1 trên hai chân
        return P('M-52,-46 C-54,-76 -34,-90 -18,-78 C-8,-70 8,-70 18,-78 C34,-90 54,-76 52,-46 C52,-16 44,4 38,22 C38,66 30,112 20,114 C10,112 8,76 0,56 C-8,76 -10,112 -20,114 C-30,112 -38,66 -38,22 C-44,4 -52,-16 -52,-46 Z', mau or '#FFFFFF', INK, sw) + P('M-40,-50 q2,-20 16,-20', K0, '#DDE9F5', 7), -20, .6, (-54, -90, 54, 114), 48, -10
    if ten == 'mang':   # máng nhai ổn định
        return P('M-112,34 C-122,-30 -66,-60 0,-60 C66,-60 122,-30 112,34 C104,52 76,50 70,30 C64,2 36,-10 0,-10 C-36,-10 -64,2 -70,30 C-76,50 -104,52 -112,34 Z', mau or '#BFE3EE', INK, sw) + P('M-92,-8 C-78,-34 -44,-46 -14,-48', K0, '#F2FBFE', 8), -32, .44, (-116, -62, 116, 46), 100, 0
    if ten == 'gcan':   # tờ giấy cắn
        return P('M-70,-40 C-40,-52 40,-30 70,-42 L70,40 C40,52 -40,30 -70,42 Z', mau or '#D9675A', INK, sw) + P('M-56,-26 C-30,-34 0,-26 24,-24', K0, '#F2A69E', 7), 0, .6, (-72, -50, 72, 50), 64, 8
    if ten == 'cuato':   # răng cửa đắp quá to, vuông
        return P('M-66,-78 C-40,-88 40,-88 66,-78 C74,-40 72,4 56,26 C46,60 24,104 8,108 C0,110 -6,110 -12,106 C-28,96 -48,58 -56,26 C-72,4 -74,-40 -66,-78 Z', mau or '#FFFDF4', INK, sw) + P('M-52,-62 q8,-8 26,-10', K0, '#DDE9F5', 8), -28, .66, (-70, -86, 70, 110), 66, -10
    if ten == 'khuon':   # khuôn trám phẳng
        return P('M-84,-44 H84 V44 H-84 Z', mau or '#C9D3DC', INK, sw) + P('M-70,-30 L-30,-30 M-70,-18 L-50,-18', K0, '#fff', 6), 2, .6, (-86, -46, 86, 48), 76, 8
    if ten == 'gkh':    # giá khớp
        m = mau or '#B9C6D3'; return P('M-78,-62 H70 Q84,-62 84,-48 V52', K0, INK, 26) + P('M-78,-62 H70 Q84,-62 84,-48 V52', K0, m, 16) + P('M-78,62 H84', K0, INK, 26) + P('M-78,62 H84', K0, m, 16) + P('M-70,-60 V60', K0, INK, 17) + P('M-70,-60 V60', K0, '#E9EEF3', 8) + C(84, -44, 15, '#F0C75E', INK, sw) + R(-48, -44, 104, 86, 16, '#FFF4DE', INK, sw), 0, .6, (-92, -76, 98, 76), 86, 14
    if ten == 'mui':    # một múi răng
        return P('M-66,52 C-66,2 -26,-62 0,-66 C26,-62 66,2 66,52 C40,66 -40,66 -66,52 Z', mau or '#FFFDF4', INK, sw) + P('M-40,14 q8,-28 24,-44', K0, '#DDE9F5', 7), 14, .58, (-66, -66, 66, 60), 54, 24
    if ten == 'ongtuyr':   # ống tủy
        return P('M-34,-66 C-14,-76 14,-76 34,-66 C40,-20 26,40 8,92 Q0,104 -8,92 C-26,40 -40,-20 -34,-66 Z', mau or '#EE8E8E', INK, sw) + P('M-20,-54 q-2,24 4,44', K0, '#FBC9C9', 6), -28, .44, (-38, -74, 38, 98), 30, -18
MOI = ('lcau', 'dia', 'co', 'nanh', 'cnho', 'haichan', 'mang', 'gcan', 'gkh', 'mui', 'ongtuyr', 'cuato', 'khuon')
def li(ten, x, y, s=1.0, mat='thuong', mieng='cuoi', tay=None, lat=False, ngh=0, mau=None, chan=False, them=(), nhan=None, may=None, **kw):
    if ten not in MOI: return _li(ten, x, y, s, mat, mieng, tay, lat, ngh, mau, chan, them, nhan, may, **kw)
    ve2.DEM[0] += 1; net.dat(ve2.DEM[0] * .37); ngh = ngh or round(4 * math.sin(ve2.DEM[0] * 1.9), 1); sw = 5.0 / max(s, .5)
    b, fy, fs, hop, aa, ya = than(ten, sw, mau, kw)
    if chan: b = ve2.chanli(sw, 54) + b
    o = ve2.tayli(tay, sw, aa, ya) + b + G(f'translate(0,{fy}) scale({fs})', mat_ve(mat, sw / fs, '#ffffff66', 26, -2, may, INK) + (mieng_ve(mieng, sw / fs, 30, 1) if mieng else '') + them_ve(them, sw / fs))
    sv = G(f'translate({x:.1f},{y:.1f}) rotate({ngh}) scale({-s if lat else s:.3f},{s:.3f})', vien(o, sw, .3, 5.5 / s))
    if nhan: nw = TAY.w(nhan, 25) + 18; yy = y + hop[3] * s + 6; sv += R(x - nw / 2, yy, nw, 32, 9, '#fff', INK, 3) + T(nhan, x, yy + 24, 25)
    return sv, dict(dau=(x + hop[0] * s, y + hop[1] * s, x + hop[2] * s, y + hop[3] * s), mieng=(x, y + (fy + 24) * s))
def _boi(ten, x, y, w, h):
    t = ten.split(':')[0]
    if t == 'khop':     # bên trong khớp: hõm khớp và lồi khớp ở trên
        return R(x, y, w, h, 0, '#F9DCD6', K0, 0) + P(f'M{x-10},{y-10} H{x+w+10} V{y+h*.2} C{x+w*.86},{y+h*.2} {x+w*.8},{y+h*.46} {x+w*.68},{y+h*.44} C{x+w*.56},{y+h*.42} {x+w*.56},{y+h*.1} {x+w*.36},{y+h*.1} C{x+w*.16},{y+h*.1} {x+w*.14},{y+h*.3} {x-10},{y+h*.3} Z', '#F1E0B4', INK, 6)
    if t == 'cung':     # trên cung răng: hàng răng mờ phía sau
        return R(x, y, w, h, 0, '#F9D9D4', K0, 0) + ''.join(R(x + w * i / 7 + 6, y + h * .5, w / 7 - 12, h * .32, 22, '#FFFDF6', '#C9A9A4', 5) for i in range(7)) + P(f'M{x-10},{y+h*.8} H{x+w+10} V{y+h+10} H{x-10} Z', '#EE9BA6', '#B9737E', 5)
    if t == 'ban':      # bàn thực hành
        return R(x, y, w, h, 0, '#EAF1EE', K0, 0) + R(x, y + h * .7, w, h * .4, 0, '#D9B98F', '#8C6B4A', 5) + R(x + w * .06, y + h * .1, w * .3, h * .3, 8, '#fff', '#9DB3AB', 5) + P(f'M{x+w*.1},{y+h*.18} h{w*.2} M{x+w*.1},{y+h*.26} h{w*.16}', K0, '#B7C8C1', 5)
    return _boi0(ten, x, y, w, h)
ve2.li, ve2._boi = li, _boi
XANHN, HONG, KEM, TIMN, LAMN, LAN = 'mau:#DDEFE8', 'mau:#F8DDD8', 'mau:#FBEFD2', 'mau:#E6DFF2', 'mau:#DCE9F4', 'mau:#E5EDDA'
CAO = 700
def chia(noi, nv, rong=482, co=27):
    """hai bong bóng trong một khung: tự chọn số dòng để mỗi cái nằm gọn một nửa khung, cái của người bên trái nằm trái"""
    ra = []; ha = len(noi) == 2 and noi[0][0] != noi[1][0]
    for j, t, *z in noi:
        z = {'co': co, **(z[0] if z else {})}
        if ha:
            trai = nv[j][1] < nv[1 - j if len(nv) == 2 else noi[1][0] if j == noi[0][0] else noi[0][0]][1]; kia = len(noi[1][1] if t is noi[0][1] else noi[0][1]); p = min(.6, max(.4, .5 + (len(t) - kia) / 200)) - .035
            for m in range(1, 6):
                d = ve.can(ve.tu(t), z['co'], m); w = max(q[1] for q in d) + 44
                if w <= rong * p: break
            z.update(n=m, o=((w / 2 / rong + .02) if trai else 1 - w / 2 / rong - .02, (24 + m * 15) / 300))
        ra.append((j, t, z))
    return ra
def trang(n, tua, ds, mau):
    ve2.DEM[0] = n * 40; dg = luoi([(1, [1, 1]), (1, [1, 1])], tren=66, duoi=CAO - 6, trai=6, phai=994, g=12); assert len(ds) == 4, n
    s = R(-9, -9, 1018, CAO + 18, 0, '#fff', K0, 0) + T('Truyện vui', 10, 44, 30, '#5B5560', neo='start') + f'<text class="tua" x="146" y="46" font-size="39" fill="{mau}">{ve.e(tua)}</text>'
    for i, (a, q) in enumerate(zip(dg, ds)):
        s += khung(a, {'phong': .94, 'rchu': .8, **q, 'noi': chia(q.get('noi', []), q.get('nv', []))}, f'bài {n} khung {i+1}')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{CAO}" viewBox="0 0 1000 {CAO}">{s}</svg>'
if __name__ == '__main__':
    S = sys.argv[1]; sp = importlib.util.spec_from_file_location('tr', f'{D}/{S}/truyen.py'); m = importlib.util.module_from_spec(sp); m.__dict__.update({a: globals()[a] for a in ('XANHN', 'HONG', 'KEM', 'TIMN', 'LAMN', 'LAN')}); sp.loader.exec_module(m)
    ch = [int(x) for x in sys.argv[2:]] or list(m.TR); ra = f'{D}/out/{S}/tr'; os.makedirs(ra, exist_ok=True); from PIL import Image
    for n in ch:
        tua, ds = m.TR[n]; open('/tmp/v4.html', 'w').write(f'<meta charset=utf-8><style>{k.PHONG}{k.CHU}body{{margin:0}}</style>' + trang(n, tua, ds, m.MAU))
        subprocess.run(['node', 'chup.js', '/tmp/v4.html', '/tmp/v4.png', '1000', str(CAO), '1.74'], cwd='/home/claude/work261', env={**os.environ, 'PLAYWRIGHT_BROWSERS_PATH': '/opt/pw-browsers'}, check=True); Image.open('/tmp/v4.png').convert('RGB').save(f'{ra}/{n}.jpg', quality=88)
    print('\n'.join(ve2.CB) or 'thoại ổn')
