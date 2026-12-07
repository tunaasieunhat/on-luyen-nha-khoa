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
RD, BL = '#E74C3C', '#3B6FB6'
M = {(1, 6): {'O': BL}, (2, 6): {'ring': 1}, (4, 6): {'X': 1}, (3, 6): {'O': RD, 'D': RD}, (1, 1): {'B': RD}, (4, 7): {'M': BL, 'O': BL}}
b = ''; X0 = 40; W = 42; MID = X0 + 8 * W + 8
for q, y_cell, y_num in [(1, 30, 104), (2, 30, 104), (4, 172, 150), (3, 172, 150)]:
    for k in range(8):
        t = 8 - k if q in (1, 4) else k + 1
        x = X0 + k * W if q in (1, 4) else MID + 8 + k * W
        mk = dict(M.get((q, t), {}))
        if q in (1, 4) and ('M' in mk or 'D' in mk): mk['M'], mk['D'] = mk.pop('D', '#fff'), mk.pop('M', '#fff')
        if q in (3, 4) and ('B' in mk or 'L' in mk): mk['B'], mk['L'] = mk.pop('L', '#fff'), mk.pop('B', '#fff')
        b += cell(x + 2, y_cell, t, mk)
        b += f'<text x="{x + 19}" y="{y_num}" text-anchor="middle" font-size="19" font-weight="700" font-style="italic" font-family="Arial, sans-serif">{t}</text>'
b += f'<line x1="{MID}" y1="20" x2="{MID}" y2="222" stroke="{INK}" stroke-width="5"/><line x1="20" y1="122" x2="{2 * MID - 20}" y2="122" stroke="{INK}" stroke-width="5"/>'
b += f'<text x="30" y="16" font-size="12.5" font-style="italic">phải người bệnh</text><text x="{2 * MID - 30}" y="16" font-size="12.5" font-style="italic" text-anchor="end">trái người bệnh</text>'
b += f'<text x="{MID - 8}" y="240" font-size="12" text-anchor="end">hàm dưới</text><text x="{MID - 8}" y="14" font-size="12" text-anchor="end">hàm trên</text>'
leg = [(RD, '■ đỏ: sâu răng (răng 1 trên phải – mặt ngoài; răng 6 dưới trái – mặt nhai, xa)'), (BL, '■ xanh: miếng trám tốt (6 trên phải – mặt nhai; 7 dưới phải – nhai, gần)'),
       (INK, '✕: răng đã mất (6 dưới phải)'), (AC, '○: mão răng (6 trên trái)')]
for i, (c, t) in enumerate(leg):
    b += f'<text x="30" y="{266 + i * 20}" font-size="13" fill="{c}">{t}</text>'
fig('chart', 760, 345, b, 'Ví dụ sơ đồ răng dạng chữ thập: mỗi răng vẽ 5 ô (ô giữa – mặt nhai; ô phía ngoài cung răng – mặt ngoài; ô phía đường ngang – mặt trong; hai bên – mặt gần (phía đường giữa) và mặt xa).')
print('đã vẽ', sorted(os.listdir(D + '/fig')))


# ================= Bài 13: vẽ sơ đồ răng =================
def num(x, y, t, size=19, col=INK):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="700" font-style="italic" font-family="Arial, sans-serif" fill="{col}">{t}</text>'

# --- các bước vẽ chữ thập ---
b = ''
for i, title in enumerate(['Bước 1: kẻ đường ngang', 'Bước 2: kẻ đường dọc (đường giữa)', 'Bước 3: ghi số 1→8 từ giữa ra']):
    ox = 20 + i * 245
    b += f'<rect x="{ox}" y="10" width="225" height="150" rx="10" fill="#F7F9FB" stroke="#C9D3DD"/>'
    b += f'<text x="{ox + 112}" y="32" text-anchor="middle" font-size="13" font-weight="700">{title}</text>'
    b += f'<line x1="{ox + 15}" y1="96" x2="{ox + 210}" y2="96" stroke="{INK}" stroke-width="4"/>'
    if i >= 1: b += f'<line x1="{ox + 112}" y1="48" x2="{ox + 112}" y2="146" stroke="{INK}" stroke-width="4"/>'
    if i == 0: b += f'<text x="{ox + 112}" y="80" text-anchor="middle" font-size="12">hàm trên</text><text x="{ox + 112}" y="120" text-anchor="middle" font-size="12">hàm dưới</text>'
    if i == 1: b += f'<text x="{ox + 60}" y="70" text-anchor="middle" font-size="12">phải BN</text><text x="{ox + 165}" y="70" text-anchor="middle" font-size="12">trái BN</text>'
    if i == 2:
        for k in range(8):
            b += num(ox + 104 - k * 12.5, 88, k + 1, 12) + num(ox + 120 + k * 12.5, 88, k + 1, 12) + num(ox + 104 - k * 12.5, 114, k + 1, 12) + num(ox + 120 + k * 12.5, 114, k + 1, 12)
fig('steps', 760, 170, b, 'Ba bước vẽ sơ đồ chữ thập. Người khám nhìn vào mặt người bệnh (BN): bên trái tờ giấy là bên phải người bệnh.')

# --- 5 ô theo từng cung phần tư ---
def cell5(x, y, lab, s=70, i=22):
    top, bot, lef, rig, mid = lab
    g = f'<g stroke="{INK}" stroke-width="1.4" fill="#fff">'
    g += f'<path d="M{x} {y}L{x + s} {y}L{x + s - i} {y + i}L{x + i} {y + i}Z" fill="#E8F1F8"/><path d="M{x} {y + s}L{x + s} {y + s}L{x + s - i} {y + s - i}L{x + i} {y + s - i}Z" fill="#FCEBDD"/>'
    g += f'<path d="M{x} {y}L{x + i} {y + i}L{x + i} {y + s - i}L{x} {y + s}Z" fill="#EAF6EC"/><path d="M{x + s} {y}L{x + s - i} {y + i}L{x + s - i} {y + s - i}L{x + s} {y + s}Z" fill="#F6EEF8"/>'
    g += f'<rect x="{x + i}" y="{y + i}" width="{s - 2 * i}" height="{s - 2 * i}" fill="#FFF8D6"/></g>'
    for t, tx, ty in [(top, x + s / 2, y + 15), (bot, x + s / 2, y + s - 6), (lef, x + 10, y + s / 2 + 4), (rig, x + s - 10, y + s / 2 + 4), (mid, x + s / 2, y + s / 2 + 5)]:
        g += f'<text x="{tx}" y="{ty}" text-anchor="middle" font-size="12" font-weight="700">{t}</text>'
    return g
b = f'<line x1="380" y1="20" x2="380" y2="300" stroke="{INK}" stroke-width="5"/><line x1="40" y1="160" x2="720" y2="160" stroke="{INK}" stroke-width="5"/>'
b += cell5(250, 40, ('N', 'T', 'X', 'G', 'Nh')) + num(285, 138, '6 (16)', 15)
b += cell5(440, 40, ('N', 'T', 'G', 'X', 'Nh')) + num(475, 138, '6 (26)', 15)
b += cell5(250, 210, ('T', 'N', 'X', 'G', 'Nh')) + num(285, 194, '6 (46)', 15)
b += cell5(440, 210, ('T', 'N', 'G', 'X', 'Nh')) + num(475, 194, '6 (36)', 15)
b += '<text x="40" y="60" font-size="13">N: mặt ngoài (má, môi)</text><text x="40" y="80" font-size="13">T: mặt trong (khẩu cái, lưỡi)</text>'
b += '<text x="40" y="100" font-size="13">G: mặt gần (về phía đường giữa)</text><text x="40" y="120" font-size="13">X: mặt xa</text><text x="40" y="140" font-size="13">Nh: mặt nhai (răng trước: rìa cắn)</text>'
b += '<text x="560" y="240" font-size="12.5">Quy tắc nhớ:</text><text x="560" y="260" font-size="12.5">• mặt gần luôn quay vào</text><text x="568" y="276" font-size="12.5">đường dọc giữa</text><text x="560" y="296" font-size="12.5">• mặt ngoài luôn quay ra</text><text x="568" y="312" font-size="12.5">xa đường ngang</text>'
fig('quad5', 760, 320, b, 'Vị trí 5 mặt răng trên ô vẽ ở bốn cung phần tư (ví dụ răng hàm lớn thứ nhất). Mặt gần và mặt xa đổi bên giữa hai nửa sơ đồ; mặt ngoài và mặt trong đổi chỗ giữa hàm trên và hàm dưới.')

# --- răng sữa ---
b = f'<line x1="380" y1="14" x2="380" y2="150" stroke="{INK}" stroke-width="5"/><line x1="70" y1="80" x2="690" y2="80" stroke="{INK}" stroke-width="5"/>'
L = 'ABCDE'
for k in range(5):
    for x in (360 - k * 54, 400 + k * 54):
        b += num(x, 66, L[k], 22) + num(x, 112, L[k], 22)
fdi = [('55 54 53 52 51', 210, 40), ('61 62 63 64 65', 510, 40), ('85 84 83 82 81', 210, 144), ('71 72 73 74 75', 510, 144)]
for t, x, y in fdi: b += f'<text x="{x}" y="{y}" text-anchor="middle" font-size="12.5" fill="{AC}">FDI: {t}</text>'
b += '<text x="380" y="178" text-anchor="middle" font-size="12.5">A: răng cửa giữa · B: răng cửa bên · C: răng nanh · D: răng hàm sữa I · E: răng hàm sữa II</text>'
fig('primary', 760, 190, b, 'Sơ đồ chữ thập cho bộ răng sữa (20 răng). Một số nơi dùng số La Mã I–V thay cho A–E.')

# --- ví dụ hoàn chỉnh ---
def cellx(x, y, mk, s=34, i=10):
    g = cell(x, y, 0, {k: v for k, v in mk.items() if k in 'BLMDO' or k in ('X', 'ring')})
    c = x + s / 2
    if mk.get('endo'): g += f'<line x1="{c}" y1="{y - 4}" x2="{c}" y2="{y + s + 4}" stroke="{AC}" stroke-width="3"/>'
    if mk.get('txt'): g += f'<text x="{c}" y="{y + s / 2 + 6}" text-anchor="middle" font-size="15" font-weight="700" fill="{mk.get("tc", INK)}">{mk["txt"]}</text>'
    if mk.get('ext'): g += f'<circle cx="{c}" cy="{y + s / 2}" r="{s / 2 + 5}" fill="none" stroke="{RED}" stroke-width="2.4" stroke-dasharray="4 3"/>'
    if mk.get('arr'): g += f'<path d="M{x + 4} {y + s + 9}h{s - 8}m-6 -4l6 4l-6 4" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    if mk.get('mob'): g += f'<text x="{c}" y="{y - 5}" text-anchor="middle" font-size="12" font-weight="700" fill="{RED}">{mk["mob"]}</text>'
    return g
RD, BL = '#E74C3C', '#3B6FB6'
EX = {(1, 8): {'txt': 'CM'}, (1, 7): {'O': BL}, (1, 6): {'O': RD, 'M': RD}, (1, 2): {'arr': 1}, (1, 1): {'ring': 1},
      (2, 4): {'ring': 1}, (2, 5): {'X': 1}, (2, 6): {'ring': 1}, (2, 7): {'O': RD}, (2, 8): {'txt': 'R', 'tc': RED, 'ext': 1},
      (3, 5): {'O': BL}, (3, 6): {'endo': 1, 'ring': 1}, (3, 7): {'O': RD, 'B': RD}, (3, 8): {'txt': 'N'},
      (4, 1): {'mob': 'II'}, (4, 2): {'mob': 'II'}, (4, 5): {'B': RD}, (4, 6): {'X': 1}, (4, 7): {'arr': 1}, (4, 8): {'txt': 'N'}}
b = ''; X0 = 40; W = 42; MID = X0 + 8 * W + 8; pos = {}
for q, y_cell, y_num in [(1, 34, 108), (2, 34, 108), (4, 176, 154), (3, 176, 154)]:
    for k in range(8):
        t = 8 - k if q in (1, 4) else k + 1
        x = X0 + k * W if q in (1, 4) else MID + 8 + k * W
        mk = dict(EX.get((q, t), {}))
        if q in (1, 4) and ('M' in mk or 'D' in mk): mk['M'], mk['D'] = mk.pop('D', '#fff'), mk.pop('M', '#fff')
        if q in (3, 4) and ('B' in mk or 'L' in mk): mk['B'], mk['L'] = mk.pop('L', '#fff'), mk.pop('B', '#fff')
        b += cellx(x + 2, y_cell, mk); pos[(q, t)] = (x + 19, y_cell)
        b += num(x + 19, y_num, t)
x1, y = pos[(2, 4)]; x2, _ = pos[(2, 6)]
b += f'<line x1="{x1}" y1="{y - 9}" x2="{x2}" y2="{y - 9}" stroke="{AC}" stroke-width="3"/><line x1="{x1}" y1="{y - 13}" x2="{x1}" y2="{y - 5}" stroke="{AC}" stroke-width="3"/><line x1="{x2}" y1="{y - 13}" x2="{x2}" y2="{y - 5}" stroke="{AC}" stroke-width="3"/>'
b += f'<line x1="{MID}" y1="18" x2="{MID}" y2="232" stroke="{INK}" stroke-width="5"/><line x1="20" y1="126" x2="{2 * MID - 20}" y2="126" stroke="{INK}" stroke-width="5"/>'
b += f'<text x="30" y="14" font-size="12.5" font-style="italic">phải người bệnh</text><text x="{2 * MID - 30}" y="14" font-size="12.5" font-style="italic" text-anchor="end">trái người bệnh</text>'
fig('chartfull', 760, 245, b, 'Sơ đồ răng của người bệnh trong ví dụ mục 8, đã ghi đầy đủ ký hiệu.')
print('bài 13 xong')
