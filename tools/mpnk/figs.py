# Vẽ các hình mới (SVG) cho giáo trình Mô Phỏng Nha Khoa -> fig/<ten>.html
#   python3 -I figs.py
import os, math
D = os.path.dirname(os.path.abspath(__file__)); os.makedirs(D + '/fig', exist_ok=True)
INK = '#1E2A30'; AC = '#0E5E6F'; RED = '#C0392B'


def fig(name, w, h, body, cap):
    svg = (f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="display:block;max-width:100%;height:auto;margin:0 auto;background:#fff" '
           f'font-family="Times New Roman, serif" font-size="14" fill="{INK}">{body}</svg>')
    open(f'{D}/fig/{name}.html', 'w', encoding='utf8').write(f'<figure class="th-fig">{svg}<figcaption><b>Hình 0.0.</b> {cap}</figcaption></figure>\n')


def lead(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="1"/>'


# ---------- vị trí theo giờ ----------
cx, cy, R = 220, 210, 160
P = lambda hr, r: (cx + r * math.sin(math.radians(hr * 30)), cy - r * math.cos(math.radians(hr * 30)))
def sector(h1, h2, col):
    x1, y1 = P(h1, R); x2, y2 = P(h2, R); large = 1 if (h2 - h1) % 12 > 6 else 0
    return f'<path d="M{cx} {cy}L{x1:.1f} {y1:.1f}A{R} {R} 0 {large} 1 {x2:.1f} {y2:.1f}Z" fill="{col}" stroke="#fff" stroke-width="2"/>'
b = sector(7, 12, '#CFE7EA') + sector(12, 14, '#E3E3E3') + sector(14, 16, '#FFE9B0') + sector(16, 19, '#F8D7DA')
b += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{AC}" stroke-width="1.5"/>'
for hr in range(1, 13):
    x, y = P(hr, R + 16); b += f'<text x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle" font-weight="700">{hr}</text>'
# người bệnh nhìn từ trên: đầu ở tâm, thân hướng về 6 giờ
b += (f'<g stroke="{INK}" stroke-width="2"><rect x="{cx - 52}" y="{cy + 34}" width="104" height="118" rx="36" fill="#F6D5C3"/>'
      f'<ellipse cx="{cx}" cy="{cy}" rx="40" ry="50" fill="#F6D5C3"/><path d="M{cx - 40} {cy - 6}q40 -70 80 0" fill="#5B4636"/>'
      f'<ellipse cx="{cx}" cy="{cy + 30}" rx="10" ry="5" fill="#E07B7B"/></g>')
b += f'<text x="{cx}" y="{cy + 104}" text-anchor="middle" font-size="12.5">người bệnh</text>'
lg = [('#CFE7EA', 'Vùng người khám: 7–12 giờ'), ('#E3E3E3', 'Vùng tĩnh: 12–2 giờ (xe dụng cụ, máy)'),
      ('#FFE9B0', 'Vùng trợ thủ: 2–4 giờ'), ('#F8D7DA', 'Vùng chuyển dụng cụ: 4–7 giờ')]
for i, (c, t) in enumerate(lg):
    y = 90 + i * 40; b += f'<rect x="420" y="{y - 14}" width="22" height="18" fill="{c}" stroke="{INK}" stroke-width="1"/><text x="450" y="{y}">{t}</text>'
b += '<text x="420" y="270" font-size="12.5">Áp dụng cho người khám thuận tay phải.</text><text x="420" y="290" font-size="12.5">Thuận tay trái: lấy đối xứng qua trục 12–6 giờ.</text>'
fig('clock', 720, 410, b, 'Vị trí làm việc theo giờ quanh đầu người bệnh (nhìn từ trên xuống, đỉnh đầu chỉ 12 giờ).')

# ---------- mức hạch cổ ----------
b = (f'<path d="M240 30C320 26 372 80 366 150Q362 176 380 196Q420 300 452 420L112 420L112 262Q114 252 122 250Q104 246 96 238Q86 228 90 214'
     f'Q96 206 92 200Q84 196 92 190Q96 186 90 182L68 166Q66 160 74 156L100 140Q96 120 104 98Q120 34 240 30Z" fill="#F6E3D6" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
b += f'<path d="M100 240Q180 248 252 232Q262 206 262 176" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="1 0"/>'
b += f'<ellipse cx="300" cy="150" rx="14" ry="24" fill="#EFD0BE" stroke="{INK}" stroke-width="1.6"/>'
b += f'<path d="M112 262Q114 252 122 250" fill="none" stroke="{INK}" stroke-width="2"/>'
b += '<path d="M300 186L330 196L190 420L150 420Z" fill="#D9D9D9" fill-opacity=".85" stroke="#9A9A9A" stroke-width="1.5"/>'
b += '<text x="478" y="196" font-size="12.5">cơ ức đòn chũm (dải xám)</text>' + lead(476, 192, 320, 204)
# mốc ngang
for y, t in [(290, 'xương móng'), (345, 'bờ dưới sụn nhẫn'), (412, 'xương đòn')]:
    b += f'<line x1="118" y1="{y}" x2="470" y2="{y}" stroke="{AC}" stroke-width="1.3" stroke-dasharray="6 4"/><text x="478" y="{y + 4}" font-size="12.5" fill="{AC}">{t}</text>'
b += f'<text x="478" y="240" font-size="12.5" fill="{INK}">bờ dưới xương hàm dưới</text>' + lead(476, 236, 256, 230)
def lv(x, y, t, r=17):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{AC}"/><text x="{x}" y="{y + 5}" text-anchor="middle" fill="#fff" font-weight="700" font-size="14">{t}</text>'
b += lv(128, 272, 'IA') + lv(190, 266, 'IB') + lv(296, 252, 'II') + lv(254, 318, 'III') + lv(216, 380, 'IV') + lv(380, 300, 'V') + lv(150, 370, 'VI')
b += '<text x="40" y="460" font-size="12.5">IA dưới cằm · IB dưới hàm · II cảnh trên · III cảnh giữa · IV cảnh dưới · V tam giác cổ sau · VI khoang trung tâm</text>'
fig('levels', 720, 475, b, 'Sơ đồ các mức hạch cổ I–VI (nhìn nghiêng, mặt quay sang trái). Đường nét đứt là các mốc chia mức.')

# ---------- hành lang miệng (cắt dọc qua môi dưới – răng cửa dưới) ----------
b = f'<g stroke="{INK}" stroke-width="2" stroke-linejoin="round">'
b += '<path d="M120 330L122 160Q124 110 160 86Q196 64 236 74Q262 84 258 120Q244 200 262 290L268 300Q240 330 120 330Z" fill="#F6D5C3"/>'
b += '<path d="M236 74Q262 84 258 120Q244 200 262 290" fill="none" stroke="#D96464" stroke-width="5"/>'
b += '<path d="M160 86Q196 64 236 74Q256 80 259 100" fill="none" stroke="#C0392B" stroke-width="7"/>'
b += '<path d="M268 300Q275 310 285 300Q292 260 296 236L300 180L306 168L384 168L392 180L400 330L268 330Z" fill="#F3B0B0"/>'
b += '<path d="M282 300Q290 260 300 232L304 190L384 190L392 330L282 330Z" fill="#EFE6D2" stroke="#9A8A6A" stroke-width="1.5"/>'
b += '<path d="M306 170L312 44Q340 26 368 44L382 170L376 320Q344 336 314 320Z" fill="#FFFDF5"/>'
b += '<path d="M312 44Q340 26 368 44L380 150L304 150Z" fill="#FFFFFF" stroke="none"/>'
b += '</g>'
b += f'<line x1="304" y1="150" x2="382" y2="150" stroke="#9A9A9A" stroke-dasharray="3 3"/>'
b += f'<line x1="290" y1="236" x2="302" y2="232" stroke="{AC}" stroke-width="3"/>'
labs = [(60, 60, 'Viền môi đỏ', 175, 76), (40, 210, 'Da môi', 124, 210), (150, 360, 'Niêm mạc môi', 252, 200),
        (420, 60, 'Răng cửa dưới', 350, 80), (420, 150, 'Đường nối men – xê măng', 380, 150), (420, 180, 'Lợi tự do, rãnh lợi', 306, 172),
        (420, 214, 'Lợi dính', 300, 205), (420, 244, 'Đường nối niêm mạc – lợi', 300, 234), (420, 276, 'Niêm mạc xương ổ răng (di động)', 290, 272),
        (420, 306, 'Xương ổ răng', 360, 300), (150, 392, 'Ngách hành lang', 272, 304)]
for tx, ty, t, ax, ay in labs:
    b += f'<text x="{tx}" y="{ty}" font-size="13">{t}</text>' + lead(tx - 2 if tx > ax else tx + len(t) * 6.2, ty - 4, ax, ay)
b += f'<text x="262" y="140" font-size="12.5" fill="{AC}" font-style="italic" transform="rotate(-86 266 140)">hành lang miệng</text>'
fig('vest', 720, 410, b, 'Sơ đồ cắt dọc qua môi dưới và răng cửa dưới: hành lang miệng, ngách hành lang và các vùng của lợi.')

# ---------- khẩu cái ----------
b = ''
pts = []
for i in range(8):  # răng nửa phải người bệnh (bên trái hình)
    t = i / 7; x = 300 - (40 + 160 * math.sin(t * 1.25)); y = 60 + 250 * t ** 1.3; pts.append((x, y))
b += f'<path d="M120 330Q100 120 300 46Q500 120 480 330L470 360Q300 400 130 360Z" fill="#F4C7C7" stroke="{INK}" stroke-width="2"/>'
b += f'<path d="M160 330Q148 150 300 90Q452 150 440 330Q300 352 160 330Z" fill="#F8DCDC" stroke="#C47A7A" stroke-width="1.4"/>'
b += f'<path d="M150 330Q300 360 450 330L462 380Q300 420 138 380Z" fill="#E59A9A" stroke="{INK}" stroke-width="2"/>'
b += f'<path d="M290 395Q300 430 310 395" fill="#D98282" stroke="{INK}" stroke-width="2"/>'
for k, (x, y) in enumerate(pts):
    r = 13 if k < 3 else (15 if k < 5 else 20)
    for xx in (x, 600 - x):
        b += f'<ellipse cx="{xx:.0f}" cy="{y:.0f}" rx="{r}" ry="{r * 0.8:.0f}" fill="#FFFDF5" stroke="{INK}" stroke-width="1.6"/>'
b += f'<ellipse cx="300" cy="104" rx="9" ry="12" fill="#E89090" stroke="#B05A5A"/>'
for i, y in enumerate([130, 150, 170]):
    w = 70 - i * 10
    b += f'<path d="M{300 - w} {y}q{w / 4} -10 {w / 2} 0t{w / 2} 0" fill="none" stroke="#B05A5A" stroke-width="2"/><path d="M{300 + w} {y}q-{w / 4} -10 -{w / 2} 0t-{w / 2} 0" fill="none" stroke="#B05A5A" stroke-width="2"/>'
b += f'<line x1="300" y1="118" x2="300" y2="330" stroke="#FFFFFF" stroke-width="3"/>'
b += f'<line x1="160" y1="332" x2="440" y2="332" stroke="{AC}" stroke-width="1.5" stroke-dasharray="6 4"/>'
b += '<circle cx="286" cy="338" r="4" fill="#8A4A4A"/><circle cx="314" cy="338" r="4" fill="#8A4A4A"/>'
b += '<circle cx="200" cy="300" r="5" fill="#8A4A4A"/><circle cx="400" cy="300" r="5" fill="#8A4A4A"/>'
L = [(520, 104, 'Nhú cửa', 309, 104), (520, 150, 'Nếp ngang khẩu cái', 352, 150), (520, 215, 'Đường đan giữa', 303, 215),
     (520, 290, 'Lỗ khẩu cái lớn (ngang răng 7–8)', 405, 300), (520, 335, 'Đường rung, hố khẩu cái', 318, 338),
     (520, 370, 'Khẩu cái mềm', 440, 365), (520, 410, 'Lưỡi gà', 310, 405), (520, 250, 'Khẩu cái cứng', 420, 250)]
for tx, ty, t, ax, ay in L:
    b += f'<text x="{tx}" y="{ty + 4}" font-size="13">{t}</text>' + lead(tx - 3, ty, ax, ay)
fig('palate', 790, 440, b, 'Các mốc giải phẫu bề mặt của khẩu cái (nhìn từ dưới lên, người bệnh há miệng, ngửa đầu).')

# ---------- gõ răng và thử điện ----------
def tooth(x, y, s=1):
    return (f'<path d="M{x - 28 * s} {y}Q{x - 30 * s} {y - 60 * s} {x} {y - 70 * s}Q{x + 30 * s} {y - 60 * s} {x + 28 * s} {y}'
            f'L{x + 18 * s} {y + 120 * s}Q{x} {y + 136 * s} {x - 18 * s} {y + 120 * s}Z" fill="#FFFDF5" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M{x - 30 * s} {y + 2}Q{x} {y + 14 * s} {x + 30 * s} {y + 2}" fill="none" stroke="#C47A7A" stroke-width="5"/>'
            f'<path d="M{x - 9 * s} {y - 30 * s}Q{x} {y - 42 * s} {x + 9 * s} {y - 30 * s}L{x + 6 * s} {y + 100 * s}L{x - 6 * s} {y + 100 * s}Z" fill="#F6B9B9" stroke="#B05A5A" stroke-width="1.2"/>')
b = f'<defs><marker id="pa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="{RED}"/></marker></defs>'
b += tooth(150, 150) + f'<line x1="150" y1="30" x2="150" y2="72" stroke="{RED}" stroke-width="3" marker-end="url(#pa)"/>'
b += f'<line x1="60" y1="118" x2="116" y2="118" stroke="{RED}" stroke-width="3" marker-end="url(#pa)"/>'
b += '<text x="160" y="42" font-size="13">gõ dọc</text><text x="30" y="108" font-size="13">gõ ngang</text>'
b += '<text x="150" y="320" text-anchor="middle" font-weight="700">Gõ răng bằng cán gương</text>'
b += '<text x="150" y="340" text-anchor="middle" font-size="12.5">dọc: lên rìa cắn, mặt nhai · ngang: vào mặt ngoài</text>'
b += tooth(470, 150)
b += f'<path d="M560 40L500 100" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><circle cx="498" cy="102" r="6" fill="#7FB3D5" stroke="{INK}"/>'
b += f'<rect x="555" y="20" width="110" height="34" rx="8" fill="#DDE8EE" stroke="{INK}" stroke-width="1.6"/><text x="610" y="42" text-anchor="middle" font-size="12.5">máy thử điện</text>'
b += f'<path d="M640 54Q700 160 640 250" fill="none" stroke="{AC}" stroke-width="2" stroke-dasharray="5 4"/>'
b += f'<ellipse cx="620" cy="270" rx="36" ry="18" fill="#F6D5C3" stroke="{INK}" stroke-width="1.6"/><text x="620" y="300" text-anchor="middle" font-size="12.5">tay người bệnh cầm cán</text>'
b += f'<rect x="400" y="150" width="36" height="22" rx="10" fill="#FFFFFF" stroke="{INK}" stroke-width="1.4"/><text x="418" y="192" font-size="12" text-anchor="middle">cuộn gòn</text>'
b += f'<text x="512" y="124" font-size="12.5">đầu thử + chất dẫn điện</text><text x="512" y="140" font-size="12.5">trên men lành</text>'
b += f'<text x="650" y="160" font-size="12.5" fill="{AC}" text-anchor="end">mạch kín</text>'
b += '<text x="500" y="340" text-anchor="middle" font-weight="700">Thử nghiệm điện</text>'
fig('percuss', 730, 355, b, 'Trái: hướng gõ dọc và gõ ngang. Phải: thử nghiệm điện – đầu thử đặt trên men lành của răng đã cách ly, thổi khô; người bệnh cầm cán máy để đóng mạch, buông tay khi có cảm giác.')

# ---------- sơ đồ răng ----------
def cell(x, y, n, marks):
    s = 34; i = 10; g = f'<g stroke="{INK}" stroke-width="1.2">'
    faces = {'B': f'M{x} {y}L{x + s} {y}L{x + s - i} {y + i}L{x + i} {y + i}Z', 'L': f'M{x} {y + s}L{x + s} {y + s}L{x + s - i} {y + s - i}L{x + i} {y + s - i}Z',
             'M': f'M{x} {y}L{x + i} {y + i}L{x + i} {y + s - i}L{x} {y + s}Z', 'D': f'M{x + s} {y}L{x + s - i} {y + i}L{x + s - i} {y + s - i}L{x + s} {y + s}Z'}
    for k, d in faces.items():
        g += f'<path d="{d}" fill="{marks.get(k, "#fff")}"/>'
    g += f'<rect x="{x + i}" y="{y + i}" width="{s - 2 * i}" height="{s - 2 * i}" fill="{marks.get("O", "#fff")}"/></g>'
    if marks.get('X'): g += f'<path d="M{x - 2} {y - 2}L{x + s + 2} {y + s + 2}M{x + s + 2} {y - 2}L{x - 2} {y + s + 2}" stroke="{INK}" stroke-width="2.2"/>'
    if marks.get('ring'): g += f'<circle cx="{x + s / 2}" cy="{y + s / 2}" r="{s / 2 + 5}" fill="none" stroke="{AC}" stroke-width="2.2"/>'
    return g
print('đã vẽ', sorted(os.listdir(D + '/fig')))


# ================= Bài 13: vẽ sơ đồ răng =================
def num(x, y, t, size=19, col=INK):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="700" font-style="italic" font-family="Arial, sans-serif" fill="{col}">{t}</text>'
PEN = '#1F5FB4'   # nét "bút" ghi ký hiệu

def chart13(name, EX, cap, n=8, braces=(), h=290, labels=('1', '2', '3', '4'), W=48):
    X0 = 24; MID = X0 + n * W + 10; YL = h // 2; pos = {}
    b = f'<line x1="{MID}" y1="34" x2="{MID}" y2="{h - 34}" stroke="{INK}" stroke-width="3"/><line x1="16" y1="{YL}" x2="{2 * MID - 16}" y2="{YL}" stroke="{INK}" stroke-width="3"/>'
    b += f'<text x="20" y="20" font-size="13" font-weight="700">Bên phải</text><text x="{2 * MID - 20}" y="20" font-size="13" font-weight="700" text-anchor="end">Bên trái</text>'
    for qi, q in enumerate((1, 2, 3, 4)):
        up = q in (1, 2)
        for t in range(1, n + 1):
            x = MID - 10 - (t - 0.5) * W if q in (1, 4) else MID + 10 + (t - 0.5) * W
            y = YL - 16 if up else YL + 32; cy = y - 7; pos[(q, t)] = (x, cy)
            m = EX.get((q, t), {}); b += num(x, y, t, 21)
            if m.get('circ'): b += f'<circle cx="{x}" cy="{cy}" r="15" fill="none" stroke="{PEN}" stroke-width="2"/>'
            if m.get('root'): b += f'<path d="M{x - 18} {cy + 1}l4 -2l5 13l6 -26h16" fill="none" stroke="{PEN}" stroke-width="2"/>'
            if m.get('X'): b += f'<path d="M{x - 12} {cy - 13}L{x + 12} {cy + 13}M{x + 12} {cy - 13}L{x - 12} {cy + 13}" stroke="{PEN}" stroke-width="2.4"/>'
            if m.get('slash'): b += f'<path d="M{x + 12} {cy - 14}L{x - 12} {cy + 14}" stroke="{PEN}" stroke-width="2.4"/>'
            if m.get('dot'):
                for sf in m['dot']:
                    out = -1 if up else 1; gsign = 1 if q in (1, 4) else -1
                    dx, dy = {'Nh': (0, 0), 'N': (0, 13 * out), 'T': (0, -13 * out), 'G': (11 * gsign, 0), 'X': (-11 * gsign, 0)}[sf]
                    b += f'<circle cx="{x + dx}" cy="{cy + dy}" r="3.6" fill="{PEN}"/>'
            if m.get('note'):
                for i, txt in enumerate(m['note']):
                    if up: ay = cy - 20; ty = cy - 48 - i * 15; b += f'<path d="M{x} {ty + 5}V{ay}m-4 6l4 -6l4 6" fill="none" stroke="{PEN}" stroke-width="1.5"/>' if i == 0 else ''
                    else: ay = cy + 20; ty = cy + 58 + i * 15; b += f'<path d="M{x} {ty - 14}V{ay}m-4 -6l4 6l4 -6" fill="none" stroke="{PEN}" stroke-width="1.5"/>' if i == 0 else ''
                    b += f'<text x="{x}" y="{ty}" text-anchor="middle" font-size="12.5" font-style="italic" fill="{PEN}">{txt}</text>'
    for (q, t1, t2, txt) in braces:
        (x1, cy), (x2, _) = pos[(q, t1)], pos[(q, t2)]; up = q in (1, 2)
        lo, hi = min(x1, x2) - 12, max(x1, x2) + 12
        if up: yy = cy - 24; b += f'<path d="M{lo} {yy + 6}Q{lo} {yy} {lo + 8} {yy}H{hi - 8}Q{hi} {yy} {hi} {yy + 6}" fill="none" stroke="{PEN}" stroke-width="1.8"/><text x="{(lo + hi) / 2}" y="{yy - 6}" text-anchor="middle" font-size="12.5" font-style="italic" fill="{PEN}">{txt}</text>'
        else: yy = cy + 24; b += f'<path d="M{lo} {yy - 6}Q{lo} {yy} {lo + 8} {yy}H{hi - 8}Q{hi} {yy} {hi} {yy - 6}" fill="none" stroke="{PEN}" stroke-width="1.8"/><text x="{(lo + hi) / 2}" y="{yy + 16}" text-anchor="middle" font-size="12.5" font-style="italic" fill="{PEN}">{txt}</text>'
    if labels:
        for q, lx, ly in [(labels[0], MID - 40, 44), (labels[1], MID + 40, 44), (labels[3], MID - 40, h - 28), (labels[2], MID + 40, h - 28)]:
            b += f'<text x="{lx}" y="{ly}" text-anchor="middle" font-size="13" fill="#888">phân hàm {q}</text>'
    fig(name, 2 * MID, h, b, cap)

# sơ đồ trống: vĩnh viễn và sữa
chart13('cross8', {}, 'Sơ đồ bộ răng vĩnh viễn: phân hàm 1 (trên phải), 2 (trên trái), 3 (dưới trái), 4 (dưới phải); số răng 1–8 tính từ đường giữa ra.', h=200)
chart13('cross5', {}, 'Sơ đồ bộ răng sữa: phân hàm 5 (trên phải), 6 (trên trái), 7 (dưới trái), 8 (dưới phải); số răng 1–5.', n=5, h=200, labels=('5', '6', '7', '8'), W=56)
# vị trí chấm sâu theo mặt răng
chart13('dotpos', {(1, 6): {'circ': 1, 'dot': ['N']}, (1, 4): {'circ': 1, 'dot': ['G']}, (1, 1): {'circ': 1, 'dot': ['Nh']},
                   (2, 2): {'circ': 1, 'dot': ['X']}, (2, 6): {'circ': 1, 'dot': ['T']},
                   (3, 6): {'circ': 1, 'dot': ['Nh']}, (3, 1): {'circ': 1, 'dot': ['X']}, (4, 5): {'circ': 1, 'dot': ['N']}, (4, 7): {'circ': 1, 'dot': ['G']}},
        'Chấm sâu ghi đúng vị trí mặt răng: R16 mặt ngoài, R14 mặt gần, R11 rìa cắn, R22 mặt xa, R26 mặt trong, R36 mặt nhai, R31 mặt xa, R45 mặt ngoài, R47 mặt gần (vòng tròn: sâu cần trám).', h=230, labels=None)
# đáp án luyện tập 1
chart13('ex1', {(1, 8): {'X': 1}, (2, 6): {'X': 1}, (3, 8): {'X': 1}, (4, 7): {'slash': 1}, (1, 5): {'root': 1},
                (1, 6): {'circ': 1, 'dot': ['Nh']}, (3, 7): {'circ': 1, 'dot': ['Nh']}, (2, 1): {'circ': 1, 'dot': ['N']}, (2, 4): {'circ': 1, 'dot': ['G']},
                (1, 4): {'note': ['Co']}, (3, 6): {'note': ['A']}, (1, 1): {'note': ['mão toàn sứ']},
                (3, 1): {'note': ['LL II']}, (4, 1): {'note': ['LL II']}, (4, 4): {'note': ['xoay']}},
        'Đáp án luyện tập 1.', braces=[(2, 5, 7, 'Cầu răng sứ – KL')], h=300, labels=None)
# đáp án luyện tập 2
chart13('ex2', {(1, 6): {'X': 1}, (4, 6): {'X': 1}, (1, 7): {'note': ['nghiêng G']}, (4, 5): {'root': 1, 'slash': 1},
                (1, 2): {'circ': 1, 'dot': ['X']}, (3, 4): {'circ': 1, 'dot': ['Nh']}, (2, 7): {'note': ['GIC']},
                (2, 5): {'note': ['chốt + mão KL']}, (3, 8): {'note': ['đang mọc']}, (3, 6): {'note': ['lỗ dò N']}},
        'Đáp án luyện tập 2.', braces=[(3, 3, 5, 'tụt nướu')], h=300, labels=None)
chart13('chart', {(1, 6): {'note': ['A']}, (2, 6): {'note': ['mão sứ']}, (4, 6): {'X': 1}, (3, 6): {'circ': 1, 'dot': ['Nh']},
                 (1, 1): {'circ': 1, 'dot': ['N']}, (4, 7): {'note': ['Co']}, (1, 8): {'slash': 1}},
        'Ví dụ sơ đồ răng: R18 cần nhổ; R16 trám amalgam; R11 sâu mặt ngoài cần trám; R26 mão sứ; R36 sâu mặt nhai cần trám; R46 mất; R47 trám composite.', h=280, labels=None)
print('bài 13 xong')
