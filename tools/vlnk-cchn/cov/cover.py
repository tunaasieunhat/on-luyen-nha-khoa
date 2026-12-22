# Dựng cov/cover.html từ khung bìa chuẩn (../mprm/cov/cover.html) + nhân vật trong ve.py
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D + '/..')
from ve import NV, face, arm, dovat, K
s = open(D + '/../../mprm/cov/cover.html', encoding='utf8').read()
for a, b in (('#F8F0F5', '#EEF6FB'), ('#EFDCEA', '#D6E8F4'), ('#5A2A50', '#173F5F'), ('#7A3E6E', '#1F5F8B'), ('#F3E8F0', '#E7F1F8'), ('#E6D3E1', '#D3E3EF'), ('#DCC2D5', '#BFD6E6')): s = s.replace(a, b)
s = s.replace('GIÁO TRÌNH CHUYÊN NGÀNH', 'GIÁO TRÌNH ÔN THI HÀNH NGHỀ').replace('<span>Mô Phôi</span>', '<span>Vật Liệu</span>').replace('<span class="l2">Răng Miệng</span>', '<span class="l2">Nha Khoa</span>')
def nv(n, x, b, e, m, k=1.0):
    r = NV[n]; sv, fy, h, hw = r[0](0, 0, *r[1:]); up = m == 'laugh'
    a = ''.join(arm(q*(hw-4), -50, q*(hw+20), -58 if up else -46, q*(hw+(22 if up else 18)), -92 if up else -22, r[1]) for q in (-1, 1)) if hw else ''
    return f'<g transform="translate({x} {b}) scale({k})">{a}{sv}{face(0, fy, e, m, .95)}</g>'
art = '<ellipse cx="254" cy="368" rx="232" ry="20" fill="#C9DDEA"/>' + nv('gic', 92, 196, 'happy', 'laugh', .86) + nv('ls2', 252, 184, 'happy', 'smile', .84) + nv('vang', 412, 196, 'happy', 'laugh', .84)
art += '<path d="M30 200H477" stroke="#8FB4CB" stroke-width="9" stroke-linecap="round"/><path d="M70 204v14M437 204v14" stroke="#8FB4CB" stroke-width="9"/>'
art += nv('com', 92, 366, 'happy', 'laugh', .98) + nv('bs', 254, 370, 'happy', 'laugh', 1.16) + nv('zir', 416, 366, 'happy', 'smile', 1.0) + dovat('sao', 172, 58) + dovat('sao', 336, 58)
s = re.sub(r'<div class="card">.*?</svg>\s*</div>', lambda m: f'<div class="card"><svg viewBox="0 0 507 403" width="507" height="403">{art}</svg></div>', s, count=1, flags=re.S)
s = re.sub(r'<div class="ref">.*?</div>', '<div class="ref">17 bài · 106 câu hỏi tự lượng giá · 17 truyện vui</div>', s, flags=re.S)
s = s.replace('@font-face{font-family:B2;', '@font-face{font-family:Baloo;src:url(baloo2.ttf);font-weight:400 800}\n@font-face{font-family:B2;', 1)
s = s.replace('.card svg text{font-family:BV,sans-serif}', '')
open(D + '/cover.html', 'w', encoding='utf8').write(s)
