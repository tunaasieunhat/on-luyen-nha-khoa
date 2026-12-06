# Bìa giáo trình thống nhất (form chuẩn 30/11/2026): giữ phong cách bìa hiện tại, BỎ dòng tiêu đề phụ nhỏ (.sub) và dòng chủ đề (.top).
# python3 -I cover.py  -> cover/<book>.html ; rồi node cover-shot.js -> print/cover-<book>.png (2x) + out/cover-<book>.webp (600x850 cho app)
# Môn có mã nguồn bìa (AVCN3, BHM2, Da Liễu): lấy file gốc, bỏ 2 dòng. Môn mất mã nguồn (Mắt, Nhi, AVCN2, VLNK): dựng lại chữ bằng HTML,
# phần tranh minh hoạ cắt từ bìa cũ (cover/art-*.png). TMH: bìa mới, tranh vẽ SVG.
import os, re, json
D = os.path.dirname(os.path.abspath(__file__)); C = D + '/cover'; R = os.path.abspath(D + '/../..')

def strip(h):
    h = re.sub(r'<div class="sub">.*?</div>\n?', '', h)
    h = re.sub(r'<div class="top">.*?</div>\n?', '', h)
    h = re.sub(r'(\.pill\{position:absolute;left:46px;top:)\d+px', r'\g<1>150px', h)
    h = re.sub(r'(\nh1\{position:absolute;left:46px;top:)\d+px', r'\g<1>176px', h)
    return h

SRC = {'avcn3-gt': 'tools/avcn3/cover/cover.html', 'bhm2-gt': 'tools/bhm2/cover/cover.html', 'dl-gt': 'tools/rebuild-da-lieu/cover.html', 'ckh-gt': 'tools/ckh/cover/cover.html'}

TPL = open(R + '/tools/bhm2/cover/cover.html', encoding='utf8').read()
HEAD = TPL.split('<div class="card">')[0]

# bảng màu lấy mẫu từ bìa cũ: nền, vòng tròn, nhãn, viền nhãn, chữ tiêu đề
PAL = {
    'mat-gt':   ('#F1F8F6', '#D7F1EB', '#177C75', '#0F443D', '#0B554C', 92, ['Mắt']),
    'nhi-gt':   ('#FFF9F2', '#FBE4E7', '#C45163', '#583634', '#9E3249', 84, ['Nhi khoa']),
    'avcn2-gt': ('#F4F7FD', '#DDE8F9', '#3471AC', '#173B56', '#1E4E84', 60, ['Anh văn', 'chuyên ngành 2']),
    'vlnk-gt':  ('#F7F4FC', '#E4DCF3', '#6950A1', '#383151', '#46317B', 70, ['Vật liệu', 'nha khoa']),
    'tmh-gt':   ('#FFF7EF', '#FCE2CB', '#C8682A', '#6B3414', '#8A3B12', 76, ['Tai Mũi Họng']),
}

TMH_ART = '''<div class="card" style="background:#FDEBDC;background-image:linear-gradient(#F6D6BC 1px,transparent 1px),linear-gradient(90deg,#F6D6BC 1px,transparent 1px);background-size:24px 24px;box-shadow:0 4px 0 #F0CDAE"><svg viewBox="0 8 507 403" width="507" height="403">
<defs><g id="sp"><path d="M0-9C1-2 2-1 9 0 2 1 1 2 0 9-1 2-2 1-9 0-2-1-1-2 0-9Z"/></g></defs>
<g stroke="#1E2A30" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round">
<ellipse cx="250" cy="380" rx="215" ry="22" fill="#F6D2B4" stroke="none"/>
<!-- tai -->
<g transform="translate(40 60)">
 <path d="M60 10C112 0 152 42 146 96c-4 34-30 44-36 72-6 30-24 50-50 46-22-4-24-24-12-36 12-12 20-30 6-50C38 108 18 88 24 54 30 24 44 12 60 10Z" fill="#F7C2A6"/>
 <path d="M64 40c36-6 58 20 56 50-2 22-18 28-22 48" fill="none" stroke-width="3"/>
 <path d="M70 82c4-16 26-18 30 2" fill="none" stroke-width="3"/>
 <circle cx="80" cy="124" r="8" fill="#7E2F3A"/>
</g>
<!-- âm thoa -->
<g transform="translate(236 70) rotate(14)"><path d="M0 0v74a16 16 0 0 0 32 0V0" fill="none" stroke-width="9"/><path d="M0 0v74a16 16 0 0 0 32 0V0" fill="none" stroke="#C9CED6" stroke-width="5"/><path d="M16 90v70" stroke-width="9"/><path d="M16 90v70" stroke="#C9CED6" stroke-width="5"/>
 <path d="M-18 20c-8 10-8 24 0 34M-30 12c-12 16-12 34 0 50M50 20c8 10 8 24 0 34M62 12c12 16 12 34 0 50" fill="none" stroke="#C8682A" stroke-width="3"/></g>
<!-- đèn clar / gương trán -->
<g transform="translate(400 96)"><path d="M-70 0h140" stroke-width="10"/><path d="M-70 0h140" stroke="#5A6B7A" stroke-width="6"/><circle r="38" fill="#fff"/><circle r="22" fill="#FFE7A3"/><circle r="9" fill="#fff"/>
 <path d="M-14 44l-40 96M14 44l40 96" stroke="#FFD66B" stroke-width="5" opacity=".9"/></g>
<!-- họng: miệng há, lưỡi, lưỡi gà, amidan -->
<g transform="translate(300 214)">
 <path d="M0 70C0 26 40 0 90 0s90 26 90 70-40 92-90 92S0 114 0 70Z" fill="#F4A9A0"/>
 <path d="M20 72c0-34 30-54 70-54s70 20 70 54-30 72-70 72-70-38-70-72Z" fill="#7E2F3A"/>
 <path d="M80 26c0 26 4 34 10 34s10-8 10-34" fill="#E8877F" stroke-width="2"/>
 <ellipse cx="46" cy="72" rx="12" ry="18" fill="#E8877F" stroke-width="2"/><ellipse cx="134" cy="72" rx="12" ry="18" fill="#E8877F" stroke-width="2"/>
 <path d="M34 120c14-26 34-34 56-34s42 8 56 34c-14 18-32 26-56 26s-42-8-56-26Z" fill="#E8877F"/>
</g>
<!-- que đè lưỡi -->
<g transform="translate(330 360) rotate(-8)"><rect x="-70" y="-10" width="150" height="20" rx="10" fill="#F3DDB8"/></g>
<!-- mũi -->
<g transform="translate(150 250)"><path d="M30 -40c-6 30-30 46-30 64 0 14 14 20 26 16 6 8 22 8 28 0 12 4 26-2 26-16 0-18-24-34-30-64" fill="#F7C2A6"/><circle cx="34" cy="34" r="6" fill="#7E2F3A" stroke-width="1.6"/><circle cx="58" cy="34" r="6" fill="#7E2F3A" stroke-width="1.6"/></g>
<g stroke-width="1.6"><use href="#sp" transform="translate(196 40)" fill="#FFD66B"/><use href="#sp" transform="translate(482 200) scale(.8)" fill="#F7C6CF"/><use href="#sp" transform="translate(24 230) scale(.7)" fill="#9FD0C8"/><use href="#sp" transform="translate(270 330) scale(.7)" fill="#FFD66B"/></g>
<!-- @@MASCOT -->
<g transform="translate(24 278) scale(0.74)" stroke="#1E2A30" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"><ellipse cx="60" cy="132" rx="48" ry="6" fill="#1E2A30" opacity=".10" stroke="none"/><path d="M2 40C0 14 12 2 28 2c12 0 18 6 30 6S80 0 94 0c18 0 28 16 26 40-2 22-10 36-12 58-2 18-6 32-16 32s-14-18-20-34c-4-10-8-19-12-19s-8 9-12 19c-6 16-10 34-20 34S14 116 12 98C10 76 4 62 2 40Z" fill="#fff"/><path d="M25 30q8-16 28-17" fill="none" stroke="#9FD0E6" stroke-width="4.2"/><ellipse cx="25" cy="70" rx="8" ry="6" fill="#F4A3AC" stroke="none"/><ellipse cx="95" cy="70" rx="8" ry="6" fill="#F4A3AC" stroke="none"/><path d="M33 54q9-12 18 0M69 54q9-12 18 0" fill="none" stroke-width="3.6"/><g transform="translate(0 -4)"><path d="M51 66h18c0 8-4 12-9 12s-9-4-9-12Z" fill="#7E2F3A" stroke-width="2.6"/><path d="M55 74c2-3 8-3 10 0-2 3-8 3-10 0Z" fill="#F08A8A" stroke="none"/></g><path d="M14 34C26 14 94 14 106 34" fill="none" stroke-width="7"/><path d="M14 34C26 14 94 14 106 34" fill="none" stroke="#5A6B7A" stroke-width="3"/><circle cx="60" cy="14" r="15" fill="#fff" stroke-width="3"/><circle cx="60" cy="14" r="8.5" fill="#FFE7A3" stroke-width="2"/><circle cx="60" cy="14" r="3" fill="#fff" stroke-width="1.6"/></g>
<!-- /@@MASCOT -->
</g></svg></div>'''


def gen(book, P):
    bg, circ, pill, pillb, tc, fs, lines = P
    h = HEAD
    h = re.sub(r'(\.pg\{[^}]*background:)#[0-9A-Fa-f]{6}', r'\g<1>' + bg, h)
    h = re.sub(r'(\.c[12]\{[^}]*background:)#[0-9A-Fa-f]{6}', r'\g<1>' + circ, h)
    h = re.sub(r'(\.pill\{[^}]*background:)#[0-9A-Fa-f]{6}', r'\g<1>' + pill, h)
    h = re.sub(r'(\.pill\{[^}]*border:1\.6px solid )#[0-9A-Fa-f]{6}', r'\g<1>' + pillb, h)
    h = re.sub(r'(\nh1\{[^}]*font-size:)\d+px', r'\g<1>%dpx' % fs, h)
    h = re.sub(r'(\nh1\{[^}]*color:)#[0-9A-Fa-f]{6}', r'\g<1>' + tc, h)
    h = re.sub(r'(h1 \.l2:before\{[^}]*top:)\d+px', r'\g<1>%dpx' % int(fs * .6), h)
    h = re.sub(r'(h1 \.l2:before\{[^}]*height:)\d+px', r'\g<1>%dpx' % max(13, int(fs * .22)), h)
    t = '<br>'.join(f'<span>{x}</span>' if i < len(lines) - 1 else f'<span class="l2">{x}</span>' for i, x in enumerate(lines))
    h = re.sub(r'<h1>.*?</h1>', '<h1>' + t + '</h1>', h, flags=re.S)
    h = strip(h)
    if book == 'tmh-gt': card = TMH_ART
    else: card = f'<img src="art-{book}.png" style="position:absolute;left:44px;top:353px;width:513px;height:411px">'
    return h + card + '\n<div class="ref">Tài liệu mang tính tham khảo</div>\n</div></body></html>'


out = []
for b, p in SRC.items():
    open(f'{C}/{b}.html', 'w', encoding='utf8').write(strip(open(R + '/' + p, encoding='utf8').read())); out.append(b)
for b, P in PAL.items():
    open(f'{C}/{b}.html', 'w', encoding='utf8').write(gen(b, P)); out.append(b)
json.dump(out, open(C + '/list.json', 'w')); print(out)
