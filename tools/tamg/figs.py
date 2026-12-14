# Hình minh hoạ kiến thức (SVG tự vẽ) cho giáo trình Tiếng Anh mất gốc → B2: fig/<tên>.svg
#   python3 -I figs.py
import os, math
D = os.path.dirname(os.path.abspath(__file__)) + '/fig'
F = 'font-family="Arial,Helvetica,sans-serif"'
BL, OR, GR, PK, YE, INK = '#24529C', '#E57A3C', '#2E8B57', '#D9537A', '#F7C948', '#22303F'


def svg(w, h, body, bg='#FFFFFF'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" rx="12" fill="{bg}"/>{body}</svg>'


def T(x, y, s, size=14, fill=INK, w=700, anchor='middle', extra=''):
    return f'<text x="{x}" y="{y}" {F} font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'


FIG = {}

# ---- Bài 3: khẩu hình nguyên âm ----
def mouth(cx, cy, kind):
    face = f'<circle cx="{cx}" cy="{cy}" r="52" fill="#F7D6BF"/><circle cx="{cx-18}" cy="{cy-14}" r="4" fill="{INK}"/><circle cx="{cx+18}" cy="{cy-14}" r="4" fill="{INK}"/>'
    if kind == 'i':   m = f'<path d="M{cx-26} {cy+16}q26 12 52 0q-26 6-52 0z" fill="#9B2C2C" stroke="#7A2020" stroke-width="2"/>'
    elif kind == 'ae': m = f'<ellipse cx="{cx}" cy="{cy+20}" rx="20" ry="17" fill="#9B2C2C" stroke="#7A2020" stroke-width="2"/><rect x="{cx-12}" y="{cy+5}" width="24" height="5" fill="#fff"/>'
    else:              m = f'<circle cx="{cx}" cy="{cy+20}" r="9" fill="#9B2C2C" stroke="#C0533E" stroke-width="5"/>'
    return face + m
FIG['mouth-vowels'] = svg(540, 190, ''.join([
    mouth(90, 80, 'i'), T(90, 160, '/iː/  see, sheep', 15, BL), T(90, 180, 'cười mỉm, kéo môi sang hai bên', 12, '#555', 400),
    mouth(270, 80, 'ae'), T(270, 160, '/æ/  cat, bad', 15, BL), T(270, 180, 'há miệng to, hạ cằm', 12, '#555', 400),
    mouth(450, 80, 'u'), T(450, 160, '/uː/  food, blue', 15, BL), T(450, 180, 'chu môi tròn ra trước', 12, '#555', 400)]))

# ---- Bài 4: vị trí lưỡi khi đọc /θ/ /ð/ ----
FIG['tongue-th'] = svg(560, 200, ''.join([
    '<path d="M60 40q90-30 170 10q30 20 40 60q6 30-10 50q-40 30-120 30q-60 0-80-40z" fill="#F7D6BF" stroke="#C99A7A" stroke-width="3"/>',
    '<path d="M220 92q24 2 44 8" stroke="#C0533E" stroke-width="7" stroke-linecap="round"/>',
    '<path d="M222 120q22 2 42-4" stroke="#C0533E" stroke-width="7" stroke-linecap="round"/>',
    '<rect x="236" y="96" width="14" height="10" fill="#fff" stroke="#999"/><rect x="236" y="108" width="14" height="10" fill="#fff" stroke="#999"/>',
    '<path d="M120 112q70-10 128-4q8 2 8 6t-8 4q-60 6-128 4z" fill="#E26D7A" stroke="#B04656" stroke-width="2"/>',
    '<path d="M266 108q30 0 50 0" stroke="#7AA6D8" stroke-width="3" stroke-dasharray="6 5" marker-end="url(#ar)"/>',
    '<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0l8 4-8 4z" fill="#7AA6D8"/></marker></defs>',
    T(340, 60, 'Đầu lưỡi', 14, PK, anchor='start'), T(340, 78, 'đặt giữa hai hàm răng', 13, INK, 400, 'start'),
    T(340, 112, 'thổi hơi ra', 13, '#3B74C9', 700, 'start'),
    T(340, 146, '/θ/ think – không rung cổ', 13, INK, 400, 'start'), T(340, 166, '/ð/ this – rung cổ', 13, INK, 400, 'start'),
    '<path d="M330 64L262 104" stroke="#D9537A" stroke-width="2"/>']))

# ---- Bài 9: cây gia đình ----
def person(x, y, name, rel, col):
    return (f'<circle cx="{x}" cy="{y}" r="20" fill="{col}"/><circle cx="{x}" cy="{y-4}" r="9" fill="#F7D6BF"/><path d="M{x-12} {y+14}q12-14 24 0" fill="#F7D6BF"/>'
            + T(x, y + 38, name, 13, INK) + T(x, y + 54, rel, 12, '#555', 400))
FIG['family-tree'] = svg(600, 345, ''.join([
    '<g stroke="#9AA6C4" stroke-width="3" fill="none"><path d="M250 50h100M300 50v50M150 100h300M150 100v28M450 100v28"/>'
    '<path d="M150 150h100M200 150v72M150 222h100M150 222v20M250 222v20"/><path d="M450 150h100M500 150v92"/></g>',
    person(250, 50, 'Grandpa', 'ông', '#9AA6C4'), person(350, 50, 'Grandma', 'bà', '#E8A5B8'),
    person(150, 150, 'Dad', 'father', '#3B74C9'), person(250, 150, 'Mum', 'mother', '#D9537A'),
    person(450, 150, 'Uncle Hai', 'uncle', '#9AA6C4'), person(550, 150, 'Aunt Mai', 'aunt', '#E8A5B8'),
    person(150, 262, 'Minh', 'me', '#2F63B8'), person(250, 262, 'Nam', 'brother', '#3E8E5A'), person(500, 262, 'Bin', 'cousin', '#F0A030'),
    T(200, 334, 'siblings (anh chị em ruột)', 12, GR), T(500, 334, 'cousin = anh chị em họ', 12, OR)]))

# ---- Bài 10: đồng hồ ----
def clock(cx, cy, h, m, label, sub):
    s = f'<circle cx="{cx}" cy="{cy}" r="52" fill="#fff" stroke="{BL}" stroke-width="5"/>'
    for i in range(12):
        a = math.radians(i * 30); s += f'<circle cx="{cx+44*math.sin(a):.1f}" cy="{cy-44*math.cos(a):.1f}" r="{3 if i % 3 else 4.5}" fill="{INK}"/>'
    ah = math.radians((h % 12) * 30 + m * .5); am = math.radians(m * 6)
    s += f'<path d="M{cx} {cy}L{cx+26*math.sin(ah):.1f} {cy-26*math.cos(ah):.1f}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    s += f'<path d="M{cx} {cy}L{cx+40*math.sin(am):.1f} {cy-40*math.cos(am):.1f}" stroke="{OR}" stroke-width="4" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="5" fill="{INK}"/>'
    return s + T(cx, cy + 76, label, 14, BL) + T(cx, cy + 94, sub, 12, '#555', 400)
FIG['clock'] = svg(620, 200, ''.join([
    clock(80, 70, 7, 0, "seven o'clock", '7:00'), clock(230, 70, 7, 15, 'quarter past seven', '7:15'),
    clock(380, 70, 7, 30, 'half past seven', '7:30'), clock(530, 70, 7, 45, 'quarter to eight', '7:45')]))

# ---- Bài 11: giới từ nơi chốn ----
def box(x, y): return f'<path d="M{x} {y}h70v50h-70z" fill="#E9C99B" stroke="#8A6A4A" stroke-width="3"/><path d="M{x} {y}l12-12h70l-12 12M{x+70} {y}l12-12v50l-12 12" fill="#D8B27F" stroke="#8A6A4A" stroke-width="3"/>'
def ball(x, y, op=1): return f'<circle cx="{x}" cy="{y}" r="12" fill="{PK}" opacity="{op}"/><path d="M{x-8} {y-4}q8-6 14 2" stroke="#fff" stroke-width="2" fill="none"/>'
cells = [('in', lambda x, y: box(x, y) + ball(x + 35, y + 30, .9).replace('opacity=".9"', 'opacity=".9"')),
         ('on', lambda x, y: box(x, y) + ball(x + 40, y - 24)),
         ('under', lambda x, y: f'<path d="M{x-6} {y+20}h94M{x} {y+20}v40M{x+82} {y+20}v40" stroke="#8A6A4A" stroke-width="6"/>' + ball(x + 41, y + 48)),
         ('next to', lambda x, y: box(x, y) + ball(x + 100, y + 38)),
         ('between', lambda x, y: box(x - 18, y) + ball(x + 82, y + 38) + box(x + 104, y)),
         ('behind', lambda x, y: ball(x + 52, y + 2, .55) + box(x, y)),
         ('in front of', lambda x, y: box(x, y) + ball(x + 30, y + 58)),
         ('above', lambda x, y: box(x, y + 10) + ball(x + 40, y - 30))]
b = ''
for i, (lab, f) in enumerate(cells):
    x = 40 + (i % 4) * 170; y = 50 + (i // 4) * 170
    if lab == 'in': b += box(x, y) + f'<circle cx="{x+35}" cy="{y+30}" r="12" fill="{PK}"/><path d="M{x} {y}h70v22h-70z" fill="#E9C99B" opacity=".85"/>'
    else: b += f(x, y)
    b += T(x + 45, y + 104, lab, 16, BL)
FIG['prep-place'] = svg(690, 340, b)

# ---- Bài 12: một ngày của Minh ----
acts = [('6:30', 'get up', '⏰'), ('7:00', 'have breakfast', '🍜'), ('7:30', 'go to school', '🛵'), ('12:00', 'have lunch', '🍱'),
        ('5:00 pm', 'play badminton', '🏸'), ('7:00 pm', 'do homework', '📚'), ('11:00 pm', 'go to bed', '🛏️')]
b = f'<path d="M40 70H660" stroke="#C9D6EE" stroke-width="8" stroke-linecap="round"/>'
for i, (t, a, e) in enumerate(acts):
    x = 60 + i * 97
    b += f'<circle cx="{x}" cy="70" r="26" fill="#fff" stroke="{BL}" stroke-width="3"/>' + T(x, 79, e, 24, INK, 400) + T(x, 120, t, 13, OR) + T(x, 138, a, 12, INK, 400)
FIG['routine'] = svg(700, 160, b)

# ---- Bài 17: bản đồ hỏi đường ----
b = ('<rect x="0" y="0" width="640" height="300" rx="12" fill="#EEF4EA"/>'
     '<path d="M0 140h640M0 160h640" stroke="#fff" stroke-width="0"/><rect x="0" y="130" width="640" height="44" fill="#C9CED6"/><rect x="290" y="0" width="44" height="300" fill="#C9CED6"/>'
     '<path d="M0 152h290M334 152h306M312 0v130M312 174v126" stroke="#fff" stroke-width="3" stroke-dasharray="14 10"/>')
def bld(x, y, w, h, c, lab, e):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}"/>' + T(x + w / 2, y + h / 2 - 2, e, 22, INK, 400) + T(x + w / 2, y + h / 2 + 20, lab, 13, '#fff')
b += bld(30, 30, 110, 80, '#3B74C9', 'bank', '🏦') + bld(160, 30, 110, 80, OR, 'café', '☕') + bld(354, 30, 120, 80, GR, 'park', '🌳')
b += bld(30, 194, 110, 80, PK, 'pharmacy', '💊') + bld(160, 194, 110, 80, '#8A6AC0', 'school', '🏫') + bld(354, 194, 120, 80, '#C0533E', 'post office', '📮') + bld(494, 194, 120, 80, '#5B6B7A', 'supermarket', '🛒')
b += f'<circle cx="560" cy="152" r="14" fill="{YE}" stroke="{INK}" stroke-width="2"/>' + T(560, 158, '★', 16, INK) + f'<rect x="510" y="112" width="100" height="18" rx="5" fill="#fff"/>' + T(560, 126, 'You are here', 12, INK)
b += f'<path d="M546 152H324V198" fill="none" stroke="{PK}" stroke-width="4" stroke-dasharray="8 6"/><path d="M318 190l6 10 6-10" fill="{PK}"/>'
b += f'<rect x="360" y="158" width="170" height="20" rx="6" fill="#fff"/>' + T(445, 173, 'go straight, then turn left', 12, PK, 700)
FIG['map'] = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" width="640" height="300">' + b + '</svg>'

# ---- trục thời gian cho các thì (dùng chung) ----
def timeline(name, marks, note=''):
    b = f'<path d="M30 90H630" stroke="{INK}" stroke-width="3"/><path d="M630 90l-12-7v14z" fill="{INK}"/>'
    b += T(60, 125, 'quá khứ', 13, '#777', 400) + T(330, 125, 'bây giờ', 13, PK) + T(600, 125, 'tương lai', 13, '#777', 400)
    b += f'<path d="M330 70v40" stroke="{PK}" stroke-width="3"/>'
    for m in marks: b += m
    if note: b += T(330, 152, note, 13, INK, 400)
    FIG[name] = svg(660, 165, b)
def X(x, lab, c=BL, ly=64): return f'<path d="M{x-8} 82l16 16M{x+8} 82l-16 16" stroke="{c}" stroke-width="4"/>' + T(x, ly, lab, 13, c)
def WAVE(x1, x2, lab, c=OR, y=90):
    d = f'M{x1} {y}' + ''.join(f'q{6} -10 12 0 t12 0' for _ in range(int((x2 - x1) / 24)))
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="4"/>' + T((x1 + x2) / 2, y - 22, lab, 13, c)
def BAR(x1, x2, lab, c=GR): return f'<path d="M{x1} 90H{x2}" stroke="{c}" stroke-width="9" stroke-linecap="round" opacity=".75"/>' + T((x1 + x2) / 2, 66, lab, 13, c)
timeline('tl-present-simple', [X(130, 'Mon'), X(230, 'Tue'), X(330, 'today'), X(430, 'Thu'), X(530, 'Fri')], 'Hiện tại đơn: việc lặp lại, thói quen – I get up at 6:30 every day.')
timeline('tl-present-cont', [WAVE(282, 378, 'đang diễn ra')], 'Hiện tại tiếp diễn: đang xảy ra lúc nói – I am reading now.')
timeline('tl-past-simple', [X(170, 'yesterday', OR)], 'Quá khứ đơn: đã xong, có thời điểm rõ – I visited Hue last year.')
timeline('tl-going-to', [BAR(330, 480, 'kế hoạch đã định'), X(500, 'next week', GR)], 'Be going to: dự định có từ trước – I am going to visit Da Lat.')
timeline('tl-present-perfect', [BAR(140, 330, 'từ quá khứ … đến nay', BL)], 'Hiện tại hoàn thành: nối quá khứ với hiện tại – I have lived here for 3 years.')
timeline('tl-past-cont', [WAVE(100, 280, 'was cooking (đang nấu)'), X(200, 'the phone rang (chuông reo)', PK, 40)], 'Quá khứ tiếp diễn + quá khứ đơn: việc đang xảy ra thì việc khác xen vào.')
timeline('tl-past-perfect', [X(130, 'had left', OR), X(240, 'arrived', BL)], 'Quá khứ hoàn thành: việc xảy ra trước một việc khác trong quá khứ.')

# ---- Bài 28–29: so sánh chiều cao ----
def stick(x, base, h, col, name, av=None):
    top = base - h
    return (f'<rect x="{x-22}" y="{top}" width="44" height="{h}" rx="10" fill="{col}" opacity=".9"/>'
            f'<circle cx="{x}" cy="{top-20}" r="18" fill="#F7D6BF"/><circle cx="{x-6}" cy="{top-22}" r="2.5" fill="{INK}"/><circle cx="{x+6}" cy="{top-22}" r="2.5" fill="{INK}"/>'
            f'<path d="M{x-6} {top-13}q6 5 12 0" stroke="{INK}" stroke-width="2" fill="none"/>' + T(x, base + 22, name, 14, INK))
b = f'<path d="M30 230H590" stroke="{INK}" stroke-width="2"/>'
b += stick(110, 230, 120, '#E8A5B8', 'Linh 1m55') + stick(250, 230, 140, '#2F63B8', 'Minh 1m68') + stick(390, 230, 150, OR, 'Emma 1m72') + stick(530, 230, 170, GR, 'Jack 1m85')
b += T(180, 40, 'Minh is taller than Linh.', 14, BL, 700) + T(460, 40, 'Jack is the tallest.', 14, GR, 700)
b += T(320, 70, 'Emma isn’t as tall as Jack.', 13, OR, 700)
FIG['compare-height'] = svg(620, 262, b)

# ---- Bài 31: in – on – at (kim tự tháp) ----
b = (f'<path d="M310 20L560 230H60z" fill="#EEF3FB" stroke="{BL}" stroke-width="3"/><path d="M226 90h168M145 160h330" stroke="{BL}" stroke-width="2" stroke-dasharray="6 5"/>'
     + T(310, 70, 'AT', 22, PK, 900) + T(310, 140, 'ON', 22, OR, 900) + T(310, 212, 'IN', 22, GR, 900)
     + T(590, 62, 'giờ, thời điểm: at 7:30, at noon, at night, at the weekend', 12, INK, 400, 'end') if False else '')
b = (f'<path d="M200 20L380 230H20z" fill="#EEF3FB" stroke="{BL}" stroke-width="3"/><path d="M140 90h120M80 160h240" stroke="{BL}" stroke-width="2" stroke-dasharray="6 5"/>'
     + T(200, 72, 'AT', 22, PK, 900) + T(200, 140, 'ON', 22, OR, 900) + T(200, 212, 'IN', 22, GR, 900)
     + T(400, 56, 'cụ thể nhất: giờ, thời điểm', 13, PK, 700, 'start') + T(400, 76, 'at 7:30, at noon, at night, at the weekend', 12, INK, 400, 'start')
     + T(400, 126, 'ngày, thứ, ngày lễ cụ thể', 13, OR, 700, 'start') + T(400, 146, 'on Monday, on 2 May, on my birthday', 12, INK, 400, 'start')
     + T(400, 196, 'rộng nhất: tháng, năm, mùa, buổi', 13, GR, 700, 'start') + T(400, 216, 'in May, in 2026, in summer, in the morning', 12, INK, 400, 'start'))
FIG['in-on-at'] = svg(700, 245, b)

# ---- Bài 37: thời tiết ----
w = [('☀️', 'sunny', 'nắng'), ('☁️', 'cloudy', 'nhiều mây'), ('🌧️', 'rainy', 'mưa'), ('⛈️', 'stormy', 'bão, giông'), ('🌬️', 'windy', 'gió'), ('🌫️', 'foggy', 'sương mù'), ('❄️', 'snowy', 'tuyết'), ('🥵', 'hot / humid', 'nóng / ẩm')]
b = ''
for i, (e, en, vi) in enumerate(w):
    x = 50 + i * 82
    b += f'<circle cx="{x}" cy="52" r="32" fill="#EEF3FB"/>' + T(x, 64, e, 30, INK, 400) + T(x, 108, en, 13, BL) + T(x, 126, vi, 12, '#555', 400)
FIG['weather'] = svg(670, 140, b)

# ---- Bài 34/41: since – for ----
b = (f'<path d="M30 80H630" stroke="{INK}" stroke-width="3"/><path d="M630 80l-12-7v14z" fill="{INK}"/>'
     f'<path d="M150 80H470" stroke="{BL}" stroke-width="10" stroke-linecap="round" opacity=".7"/>'
     f'<path d="M150 60v40" stroke="{PK}" stroke-width="3"/><path d="M470 60v40" stroke="{PK}" stroke-width="3"/>'
     + T(150, 50, '2023', 14, PK) + T(470, 50, 'now', 14, PK) + T(310, 70, '3 years', 14, BL)
     + T(150, 130, 'SINCE + mốc: since 2023, since Monday', 13, PK, 700) + T(430, 130, 'FOR + khoảng: for 3 years, for two weeks', 13, BL, 700)
     + T(330, 158, 'I have lived here since 2023 = I have lived here for 3 years.', 13, INK, 400))
FIG['since-for'] = svg(660, 172, b)

if __name__ == '__main__':
    os.makedirs(D, exist_ok=True)
    for k, v in FIG.items(): open(f'{D}/{k}.svg', 'w', encoding='utf8').write(v)
    print(len(FIG), 'hình:', ', '.join(FIG))
