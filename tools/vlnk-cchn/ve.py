# Bộ vẽ truyện 4 khung cho giáo trình Vật Liệu Nha Khoa (nhân vật tự thiết kế; mặt/tay dùng chung ../truyen/nhanvat.py).
#   Mỗi khung: (lời dẫn, nền, [(nhân vật, x, mắt, miệng)], [(số thứ tự nhân vật, lời thoại)], [đồ vật])
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(D + '/../truyen'))
from nhanvat import K, SW, face, arm
W, H, CAP = 561, 338, 50
S = f'stroke="{K}" stroke-width="{SW}" stroke-linejoin="round" stroke-linecap="round"'
def chu(x, y, t, c=K, z=15): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="{z}" fill="{c}">{t}</text>'
# --- hình khối: trả về (svg thân, y mặt, cao, nửa bề ngang tay)
def khoi(x, b, c, t, z=15): return f'<rect x="{x-44}" y="{b-112}" width="88" height="112" rx="20" fill="{c}" {S}/>' + chu(x, b-18, t, z=z), b-74, 112, 44
def hat(x, b, c, t, z=15):
    s, f, h, w = khoi(x, b, c, t, z); d = ''.join(f'<circle cx="{x+i}" cy="{b+j}" r="{r}" fill="#fff" stroke="#8a7a5c" stroke-width="1.6"/>' for i, j, r in ((-32,-100,5),(-14,-103,3.5),(6,-101,5),(26,-99,4),(-35,-50,4),(35,-48,4.5),(-24,-6,3.5),(-4,-7,4),(20,-6,3.5)))
    return s + d, f, h, w
def chai(x, b, c, t, z=15): return (f'<rect x="{x-14}" y="{b-128}" width="28" height="20" rx="4" fill="#fff" {S}/><path d="M{x-20} {b-110} H{x+20} Q{x+42} {b-104} {x+42} {b-80} V{b-12} Q{x+42} {b} {x+30} {b} H{x-30} Q{x-42} {b} {x-42} {b-12} V{b-80} Q{x-42} {b-104} {x-20} {b-110}Z" fill="{c}" {S}/><rect x="{x-36}" y="{b-36}" width="72" height="24" rx="4" fill="#fff" stroke="{K}" stroke-width="2"/>' + chu(x, b-18, t, z=z)), b-72, 128, 42
def giot(x, b, c, t, z=15): return f'<path d="M{x} {b-126} C{x+16} {b-98} {x+48} {b-78} {x+48} {b-44} A48 44 0 0 1 {x-48} {b-44} C{x-48} {b-78} {x-16} {b-98} {x} {b-126}Z" fill="{c}" {S}/><path d="M{x-32} {b-52} q3 -18 14 -28" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".8"/>' + chu(x, b-12, t, z=z), b-58, 126, 46
def rang(x, b, c, t, z=15): return f'<path d="M{x-46} {b-86} C{x-50} {b-122} {x-22} {b-124} {x} {b-112} C{x+22} {b-124} {x+50} {b-122} {x+46} {b-86} C{x+44} {b-52} {x+36} {b} {x+22} {b} C{x+10} {b} {x+14} {b-32} {x} {b-32} C{x-14} {b-32} {x-10} {b} {x-22} {b} C{x-36} {b} {x-44} {b-52} {x-46} {b-86}Z" fill="{c}" {S}/>' + (chu(x, b-40, t, z=z) if t else ''), b-82, 120, 44
def bacsi(x, b, c, t, z=15):
    s, f, h, w = rang(x, b, '#fff', '')
    return s + f'<path d="M{x-46} {b-94} Q{x} {b-108} {x+46} {b-94}" fill="none" stroke="#3b82b8" stroke-width="8"/><circle cx="{x}" cy="{b-108}" r="13" fill="#dbeafe" {S}/><circle cx="{x}" cy="{b-108}" r="4" fill="{K}"/><path d="M{x-35} {b-48} Q{x} {b-34} {x+35} {b-48}" fill="none" stroke="#3b82b8" stroke-width="6"/>', b-74, 124, 44
def mao(x, b, c, t, z=15): return f'<path d="M{x-48} {b-78} C{x-54} {b-116} {x-24} {b-122} {x} {b-106} C{x+24} {b-122} {x+54} {b-116} {x+48} {b-78} L{x+38} {b-6} Q{x} {b+8} {x-38} {b-6}Z" fill="{c}" {S}/><path d="M{x-36} {b-88} q4 -14 14 -16" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".9"/>' + chu(x, b-16, t, z=z), b-70, 118, 46
def tinhthe(x, b, c, t, z=15):
    s, f, h, w = mao(x, b, c, t, z); return s + ''.join(f'<path d="M{x+i} {b+j} l9 -5 l9 5 l-4 9 h-10Z" fill="#fff" stroke="{K}" stroke-width="1.5"/>' for i, j in ((-42,-44),(24,-44),(-36,-24),(20,-24),(-6,-98))), f, h, w
def con(x, b, c, t, z=15): return f'<path d="M{x-34} {b-128} H{x+34} Q{x+40} {b-128} {x+38} {b-116} L{x+9} {b-4} Q{x} {b+4} {x-9} {b-4} L{x-38} {b-116} Q{x-40} {b-128} {x-34} {b-128}Z" fill="{c}" {S}/>' + chu(x, b-48, t, z=z), b-100, 128, 28
def vit(x, b, c, t, z=15): return f'<rect x="{x-22}" y="{b-150}" width="44" height="16" rx="4" fill="#e5e7eb" {S}/><path d="M{x-40} {b-134} H{x+40} V{b-24} L{x+16} {b} H{x-16} L{x-40} {b-24}Z" fill="{c}" {S}/>' + ''.join(f'<path d="M{x-46+i} {b-y} L{x+46-i} {b-y+7}" stroke="{K}" stroke-width="3.4" stroke-linecap="round"/>' for i, y in ((0, 50), (0, 37), (6, 24))) + chu(x, b-60, t, z=z), b-104, 150, 40
def ong(x, b, c, t, z=15): return f'<path d="M{x-46} {b-118} H{x+46} L{x+22} {b-18} H{x-22}Z" fill="{c}" {S}/><rect x="{x-14}" y="{b-18}" width="28" height="18" rx="3" fill="#fff" {S}/>' + chu(x, b-36, t, z=z), b-84, 118, 38
def den(x, b, c, t, z=15): return f'<path d="M{x-34} {b-112} H{x+16} L{x+62} {b-122} V{b-88} L{x+18} {b-70} V{b-10} Q{x+18} {b} {x+6} {b} H{x-22} Q{x-34} {b} {x-34} {b-12}Z" fill="{c}" {S}/><rect x="{x+58}" y="{b-126}" width="15" height="42" rx="5" fill="#4aa3ff" {S}/>', b-86, 118, 30
def khay(x, b, c, t, z=15): return f'<path d="M{x-52} {b-20} H{x+52} V{b-2} H{x-52}Z M{x+52} {b-14} h26 v8 h-26Z" fill="#b8c2cc" {S}/><path d="M{x-46} {b-20} C{x-56} {b-70} {x-46} {b-104} {x-24} {b-102} C{x-10} {b-118} {x+16} {b-116} {x+26} {b-102} C{x+50} {b-100} {x+54} {b-64} {x+46} {b-20}Z" fill="{c}" {S}/>' + chu(x, b-27, t, z=z), b-72, 112, 46
def vikhuan(x, b, c, t, z=15): return ''.join(f'<path d="M{x+i} {b-48+j} q{dx} {dy} {2*dx} 0" fill="none" stroke="{K}" stroke-width="3"/>' for i, j, dx, dy in ((46, -14, 9, -10), (46, 10, 9, 10), (-46, -14, -9, -10), (-46, 10, -9, 10))) + f'<rect x="{x-50}" y="{b-88}" width="100" height="80" rx="40" fill="{c}" {S}/>' + chu(x, b-15, t, z=z), b-58, 90, 44
def soi(x, b, c, t, z=15):
    g = ''.join(f'<path d="M{x-34+i*17} {b-78} q{-10+i*5} -24 {-6+i*3} -44" fill="none" stroke="{K}" stroke-width="10" stroke-linecap="round"/><path d="M{x-34+i*17} {b-78} q{-10+i*5} -24 {-6+i*3} -44" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"/>' for i in range(5))
    return g + f'<rect x="{x-46}" y="{b-90}" width="92" height="90" rx="22" fill="{c}" {S}/>' + chu(x, b-14, t, z=z), b-60, 124, 44
def soix(x, b, c, t, z=15):
    g = ''.join(f'<path d="M{x-34+i*17} {b-82} q{sg*8} -18 {sg*30} -6" fill="none" stroke="{K}" stroke-width="10" stroke-linecap="round"/><path d="M{x-34+i*17} {b-82} q{sg*8} -18 {sg*30} -6" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"/>' for i, sg in ((0,-1),(1,-1),(2,1),(3,1),(4,1)))
    return g + f'<rect x="{x-50}" y="{b-84}" width="100" height="84" rx="20" fill="{c}" {S}/>' + chu(x, b-12, t, z=z), b-56, 104, 48
def tuyr(x, b, c, t, z=15): return f'<path d="M{x-36} {b-20} C{x-54} {b-66} {x-46} {b-112} {x-26} {b-116} C{x-14} {b-118} {x-10} {b-98} {x} {b-98} C{x+10} {b-98} {x+14} {b-118} {x+26} {b-116} C{x+46} {b-112} {x+54} {b-66} {x+36} {b-20} C{x+26} {b+4} {x-26} {b+4} {x-36} {b-20}Z" fill="{c}" {S}/><path d="M{x-24} {b-8} q-8 -14 2 -22 M{x+24} {b-8} q8 -14 -2 -22" stroke="#b91c3c" stroke-width="3" fill="none"/>' + chu(x, b-14, t, z=z), b-68, 116, 42
def nguoi(x, b, c, t, z=15): return f'<path d="M{x-56} {b} Q{x-52} {b-34} {x} {b-34} Q{x+52} {b-34} {x+56} {b}Z" fill="{c}" {S}/><circle cx="{x}" cy="{b-78}" r="46" fill="#ffe0c2" {S}/><path d="M{x-47} {b-80} C{x-52} {b-134} {x+52} {b-134} {x+47} {b-80} C{x+32} {b-104} {x-22} {b-100} {x-47} {b-80}Z" fill="#4b3621" {S}/>' + chu(x, b-8, t, '#fff', z), b-74, 126, 0
NV = {'bs': (bacsi, '#fff', ''), 'bn': (nguoi, '#5b8def', 'bệnh nhân', 14), 'kt': (nguoi, '#3f9c74', 'labo'), 'rang': (rang, '#fffdf2', ''), 'men': (rang, '#eaf5ff', 'men'), 'nga': (rang, '#ffe08a', 'ngà'), 'tuy': (tuyr, '#ff9aa8', 'tủy'),
 'com': (hat, '#f3dcae', 'composite', 14), 'gic': (khoi, '#d9ecc0', 'GIC', 18), 'rmgic': (khoi, '#b9dca0', 'GIC lai', 17), 'axit': (giot, '#5aa9f0', 'axit 37%'), 'keo': (chai, '#e8a33d', 'keo dán'), 'primer': (chai, '#f6c667', 'primer'), 'nuoc': (giot, '#a9dcf7', 'nước'),
 'den': (den, '#eef2f7', ''), 'ama': (khoi, '#b4bdc8', 'amalgam'), 'hg': (giot, '#d5dbe2', 'Hg', 18), 'ch': (ong, '#f7f7f0', 'Ca(OH)₂', 13), 'mta': (khoi, '#cfd3d6', 'MTA', 18), 'zoe': (chai, '#c98a5a', 'ZOE'), 'zir': (mao, '#ffffff', 'zirconia'), 'ls2': (tinhthe, '#e3f3ff', 'LS₂', 17),
 'fel': (mao, '#fff1f4', 'feldspar'), 'pfm': (mao, '#fff3d6', 'sứ–KL'), 'hk': (mao, '#c3ccd6', 'hợp kim'), 'vang': (mao, '#ffd257', 'vàng'), 'nhua': (khoi, '#f8a9b8', 'PMMA', 18), 'alg': (khay, '#9be0c4', 'alginate'), 'sil': (khay, '#c5a8ee', 'PVS', 18), 'pe': (khay, '#f5b36b', 'polyether'),
 'tc': (khoi, '#f4d77e', 'thạch cao', 14), 'sap': (khoi, '#f27d72', 'sáp', 18), 'gp': (con, '#ff9d6b', 'GP', 17), 'na': (chai, '#8ed3f2', 'NaOCl'), 'chx': (chai, '#f7a8c4', 'CHX', 17), 'edta': (chai, '#c7e59a', 'EDTA'), 'imp': (vit, '#b9c4d0', 'implant', 13), 'f': (giot, '#8fe0a2', 'F⁻', 20),
 'sdf': (giot, '#c9ced4', 'SDF', 18), 'vk': (vikhuan, '#b6d957', 'vi khuẩn', 14), 'col': (soi, '#f9c9b5', 'collagen'), 'colx': (soix, '#eeb9a4', 'collagen'), 'xmn': (ong, '#f3dcae', 'XM nhựa', 13), 'znp': (khoi, '#f1f1ee', 'ZnPO₄', 15), 'sln': (chai, '#d9c9f5', 'silane'), 'mdp': (chai, '#f7d0a0', 'MDP', 17), 'hf': (giot, '#ffb38a', 'HF', 19),
 'chot': (con, '#e9e2cf', 'chốt sợi', 13), 'chotkl': (con, '#aab4bf', 'chốt KL', 13), 'xuong': (khoi, '#f7ecd2', 'xương', 17), 'mang': (khoi, '#f6d6de', 'màng', 17), 'bm': (khoi, '#f7b7a3', 'biểu mô'), 'seal': (giot, '#ffd9ec', 'sealant'), 'ni': (giot, '#a8c49a', 'Ni²⁺', 18), 'gg': (khoi, '#e8f0ff', 'găng latex', 14)}
def nen(k):
    if k == 'phong': return f'<rect width="{W}" height="{H}" fill="#e4f3fb"/><rect y="{H-62}" width="{W}" height="62" fill="#cfe3ea"/><rect x="24" y="74" width="86" height="64" rx="6" fill="#fff" stroke="#b9dbec" stroke-width="3"/><path d="M67 74 V138 M24 106 H110" stroke="#b9dbec" stroke-width="3"/><path d="M470 60 V92 M440 92 H500 L488 112 H452Z" fill="#fff" stroke="#b9dbec" stroke-width="3"/>'
    if k == 'mieng': return f'<rect width="{W}" height="{H}" fill="#f9d2cf"/><path d="M0 {H-66} Q{W/2} {H-92} {W} {H-66} V{H} H0Z" fill="#ee9c9c"/>' + ''.join(f'<path d="M{x} 50 v26 q0 18 22 18 q22 0 22 -18 v-26Z" fill="#fff" stroke="#e6b9b5" stroke-width="2.4"/>' for x in range(8, W, 50))
    if k == 'xoang': return f'<rect width="{W}" height="{H}" fill="#eaf5ff"/><path d="M0 {H-54} H{W} V{H} H0Z" fill="#ffe08a"/><path d="M0 {H-54} H{W}" stroke="#c99a2e" stroke-width="3"/>' + ''.join(f'<path d="M{x} {H-50} V{H}" stroke="#d9ab3e" stroke-width="3" opacity=".6"/>' for x in range(14, W, 26))
    if k == 'labo': return f'<rect width="{W}" height="{H}" fill="#fbf1e2"/><rect y="{H-58}" width="{W}" height="58" fill="#d9a873"/><path d="M0 {H-58} H{W}" stroke="#a9713f" stroke-width="4"/><path d="M30 128 H190" stroke="#c79a68" stroke-width="7"/>' + ''.join(f'<rect x="{x}" y="{96-h+30}" width="22" height="{h}" rx="4" fill="{c}"/>' for x, h, c in ((42, 30, '#f2c9a0'), (72, 38, '#cfe0ee'), (102, 26, '#f2b8c0'), (136, 34, '#d5e8c4')))
    if k == 'ong': return f'<rect width="{W}" height="{H}" fill="#ffe9ae"/><path d="M96 50 Q60 {H/2} 90 {H} H{W-90} Q{W-60} {H/2} {W-96} 50Z" fill="#ffd3d3" stroke="#d99a9a" stroke-width="4"/>'
    if k == 'toi': return f'<rect width="{W}" height="{H}" fill="#3d4663"/><rect y="{H-60}" width="{W}" height="60" fill="#2b3350"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#ffe9a8"/>' for x, y in ((40, 90), (120, 130), (230, 76), (330, 120), (430, 84), (520, 140)))
    if k == 'nong': return f'<rect width="{W}" height="{H}" fill="#ffd9b8"/><rect y="{H-58}" width="{W}" height="58" fill="#f3b68a"/>'
def dovat(k, x, y, t=''):
    if k == 'dh': return f'<circle cx="{x}" cy="{y}" r="27" fill="#fff" {S}/><path d="M{x} {y} V{y-16} M{x} {y} L{x+11} {y+6}" {S}/>' + chu(x, y+46, t, '#c0392b', 17)
    if k == 'bien': 
        w = 11 * len(t) + 22; return f'<rect x="{x-5}" y="{y}" width="10" height="{H-y-30}" fill="#a9713f" stroke="{K}" stroke-width="2.4"/><rect x="{x-w/2}" y="{y-18}" width="{w}" height="36" rx="7" fill="#fff6dc" {S}/>' + chu(x, y+7, t, '#c0392b', 19)
    if k == 'set': return f'<path d="M{x} {y-26} L{x-15} {y+6} H{x-2} L{x-8} {y+30} L{x+16} {y-6} H{x+3} L{x+10} {y-26}Z" fill="#ffd23f" {S}/>'
    if k == 'sao': return ''.join(f'<path d="M{x+i} {y+j} l6 -13 l6 13 l13 6 l-13 6 l-6 13 l-6 -13 l-13 -6Z" fill="#ffc531" stroke="{K}" stroke-width="2"/>' for i, j in ((-26, 0), (16, -24)))
    if k == 'nut': return f'<path d="M{x} {y-34} l9 18 l-13 12 l14 16 l-10 20" fill="none" stroke="#c0392b" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>'
    if k == 'giot': return ''.join(f'<path d="M{x+i} {y+j} q11 16 0 21 q-11 -5 0 -21Z" fill="#7cc3ea" stroke="{K}" stroke-width="2"/>' for i, j in ((-18, 0), (4, -16), (24, 4)))
    if k == 'lua': return f'<path d="M{x} {y+22} C{x-26} {y+14} {x-16} {y-12} {x-2} {y-30} C{x} {y-14} {x+20} {y-8} {x+16} {y+8} C{x+14} {y+18} {x+8} {y+22} {x} {y+22}Z" fill="#ff8a3d" {S}/>'
    if k == 'khi': return ''.join(f'<circle cx="{x+i}" cy="{y+j}" r="{r}" fill="#fff" stroke="{K}" stroke-width="2.2"/>' for i, j, r in ((-18, 6, 9), (2, -10, 12), (22, 6, 8), (8, 16, 6)))
    if k == 'x': return f'<path d="M{x-16} {y-16} L{x+16} {y+16} M{x+16} {y-16} L{x-16} {y+16}" stroke="#d62839" stroke-width="8" stroke-linecap="round"/>'
    if k == 'chu': return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="21" fill="#c0392b" stroke="#fff" stroke-width="5" paint-order="stroke">{t}</text>'
    if k == 'zz': return chu(x, y, 'z Z', '#5b6b7b', 24)
    if k == 'tuong': return f'<rect x="{x-9}" y="{y-60}" width="18" height="{H-y+60}" fill="#c97b4a" {S}/>'
    raise SystemExit('đồ vật lạ ' + k)
def khung(i, sp):
    cap, bg, nv, loi = sp[:4]; dv = sp[4] if len(sp) > 4 else []; base = H - 14; art = nen(bg); tip = []
    art += ''.join(dovat(d[0], d[1], d[2]-2, *d[3:]) for d in dv if d[0] in ('dh', 'bien', 'tuong'))
    for n, x, e, m in nv:
        r = NV[n]; sv, fy, h, hw = r[0](x, base, *r[1:]); up = m in ('laugh', 'o'); c = r[1]
        a = ''.join(arm(x + s*(hw-4), base-50, x + s*(hw+20), base-(46 if not up else 58), x + s*(hw+(22 if up else 18)), base-(92 if up else 22), c) for s in (-1, 1)) if hw else ''
        art += a + sv + face(x, fy, e, m, .95); tip.append((x, base-h-3))
    art += ''.join(dovat(d[0], d[1], d[2]-2, *d[3:]) for d in dv if d[0] not in ('dh', 'bien', 'tuong'))
    n = len(loi); b = ''
    for j, (k, t) in enumerate(loi):
        w = 420 if n == 1 else (292 if n == 2 and j == 0 else 270); b += f'<div class="b" data-j="{j}" data-n="{n}" data-tx="{tip[k][0]}" data-ty="{tip[k][1]}" style="max-width:{w}px">{t}</div>'
    return f'<section class="k"><svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{art}</svg><p class="cap"><i>{i}</i><span>{cap}</span></p>{b}</section>'
F = os.path.abspath(D + '/../gpr')
def trang(ten, P):
    return f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><style>
@font-face{{font-family:Baloo;src:url("file://{F}/baloo2.ttf");font-weight:400 800}}@font-face{{font-family:BV;src:url("file://{F}/BeVietnamPro-Medium.ttf");font-weight:500}}@font-face{{font-family:BV;src:url("file://{F}/BeVietnamPro-Bold.ttf");font-weight:700}}
*{{box-sizing:border-box}}body{{margin:0;width:1160px;background:#fff;color:{K};font:500 18px/1.35 BV}}#t{{width:1160px;padding:4px 10px 10px}}h1{{font:800 34px/1.15 Baloo;margin:0 0 6px;color:#1f5f8b}}h1 small{{font:700 17px BV;color:#5b6b7b;margin-right:10px}}
main{{display:grid;grid-template-columns:{W}px {W}px;gap:16px}}.k{{position:relative;width:{W}px;height:{H}px;overflow:hidden;border-radius:10px;box-shadow:0 0 0 4px {K}}}.k svg{{position:absolute;inset:0;display:block}}
.cap{{position:absolute;left:0;right:0;top:0;margin:0;background:#fff2b8;border-bottom:3px solid {K};padding:4px 12px 5px 9px;font-size:17px;line-height:1.2;display:flex;gap:9px;align-items:center;height:{CAP}px}}.cap i{{flex:none;font:800 20px/28px Baloo;width:28px;height:28px;text-align:center;border-radius:50%;background:{K};color:#fff}}
.b{{position:absolute;background:#fff;border:3px solid {K};border-radius:20px;padding:4px 14px 5px;font:700 21px/1.14 Baloo;text-align:center;width:max-content;text-wrap:balance}}.b b{{color:#b03060}}</style></head><body><div id="t"><h1><small>Truyện vui</small>{ten}</h1><main>{''.join(khung(i+1, p) for i, p in enumerate(P))}</main></div><script>
const chong=k=>{{const[a,b]=[...k.querySelectorAll('.b')],ax=Math.max(8,Math.min({W}-8-a.offsetWidth,a.dataset.tx-a.offsetWidth/2)),bx=Math.max(8,Math.min({W}-8-b.offsetWidth,b.dataset.tx-b.offsetWidth/2));return Math.max(bx,ax+a.offsetWidth+8)+b.offsetWidth>{W}-8}};
document.fonts.ready.then(()=>{{const loi=[];document.querySelectorAll('.k').forEach((k,ki)=>{{let truoc=null;[...k.querySelectorAll('.b')].forEach(b=>{{const j=+b.dataset.j,n=+b.dataset.n,tx=+b.dataset.tx,ty=+b.dataset.ty,w=b.offsetWidth,h=b.offsetHeight;
let x=Math.max(8,Math.min({W}-8-w,tx-w/2)),y={CAP}+7;if(n==2){{x=j?Math.max(x,truoc.x+truoc.w+8):Math.min(x,{W}-300);if(x+w>{W}-8){{x={W}-8-w;if(x<truoc.x+truoc.w+4)y=truoc.y+truoc.h+4}}else if(j)y+=8}}
if(n==1||(n==2&&!chong(k)))y=Math.max(y,ty-h-(j?26:34));
b.style.left=x+'px';b.style.top=y+'px';truoc={{x,y,w,h}};if(y+h>ty+3)loi.push((ki+1)+':'+j+' chạm đầu '+Math.round(y+h-ty));
const bx=Math.max(x+24,Math.min(x+w-24,tx)),by=y+h-2,ey=Math.max(by+10,ty-2);b.insertAdjacentHTML('beforebegin',`<svg width="{W}" height="{H}"><path d="M${{bx-10}} ${{by-3}} L${{bx+(tx-bx)*.7}} ${{ey}} L${{bx+10}} ${{by-3}}Z" fill="#fff" stroke="{K}" stroke-width="3" stroke-linejoin="round"/></svg>`);b.insertAdjacentHTML('afterend',`<svg width="{W}" height="{H}"><path d="M${{bx-8}} ${{by-.6}} H${{bx+8}}" stroke="#fff" stroke-width="4.4"/></svg>`)}});const c=k.querySelector('.cap');if(c.scrollHeight>c.clientHeight+1)loi.push((ki+1)+': lời dẫn tràn')}});document.body.dataset.ok=loi.join(' ; ')||'ổn'}})</script></body></html>'''
