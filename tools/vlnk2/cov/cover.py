# Dựng cov/cover.html từ khung bìa chuẩn (../mprm/cov/cover.html) + nhân vật trong ve.py
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D + '/..')
from truyen import NV
from ve import face, arm, dovat, K
s = open(D + '/../../mprm/cov/cover.html', encoding='utf8').read()
for a, b in (('#F8F0F5', '#EDF8F5'), ('#EFDCEA', '#D2ECE6'), ('#5A2A50', '#0B4A44'), ('#7A3E6E', '#0F6E66'), ('#F3E8F0', '#E4F4F0'), ('#E6D3E1', '#CDE6E0'), ('#DCC2D5', '#B7D9D1')): s = s.replace(a, b)
s = s.replace('<span>Mô Phôi</span>', '<span>Vật Liệu</span>').replace('<span class="l2">Răng Miệng</span>', '<span class="l2">Nha Khoa</span>')
def nv(n, x, b, e, m, k=1.0):
    r = NV[n]; sv, fy, h, hw = r[0](0, 0, *r[1:]); up = m == 'laugh'
    a = ''.join(arm(q*(hw-4), -50, q*(hw+20), -58 if up else -46, q*(hw+(22 if up else 18)), -92 if up else -22, r[1]) for q in (-1, 1)) if hw else ''
    return f'<g transform="translate({x} {b}) scale({k})">{a}{sv}{face(0, fy, e, m, .95)}</g>'
art = '<ellipse cx="254" cy="368" rx="232" ry="20" fill="#C2E0D9"/>' + nv('sap', 92, 196, 'happy', 'laugh', .86) + nv('niti', 252, 188, 'happy', 'smile', .84) + nv('ama', 412, 196, 'happy', 'laugh', .84)
art += '<path d="M30 200H477" stroke="#7DB8AC" stroke-width="9" stroke-linecap="round"/><path d="M70 204v14M437 204v14" stroke="#7DB8AC" stroke-width="9"/>'
art += nv('keo', 92, 366, 'happy', 'laugh', .98) + nv('bs', 254, 370, 'happy', 'laugh', 1.16) + nv('fel', 416, 366, 'happy', 'smile', 1.0) + dovat('sao', 172, 58) + dovat('sao', 336, 58)
s = re.sub(r'<div class="card">.*?</svg>\s*</div>', lambda m: f'<div class="card"><svg viewBox="0 0 507 403" width="507" height="403">{art}</svg></div>', s, count=1, flags=re.S)
s = s.replace('@font-face{font-family:B2;', '@font-face{font-family:Baloo;src:url(baloo2.ttf);font-weight:400 800}\n@font-face{font-family:B2;', 1)
s = s.replace('.card svg text{font-family:BV,sans-serif}', '')
# Dòng lần biên soạn dưới tên sách (chủ dự án yêu cầu 24/12/2026)
s = s.replace('.card{position:absolute;', '.ed{position:absolute;left:46px;top:303px;padding:3px 0 3px 11px;border-left:4px solid #FFD66B;font-weight:700;font-size:15px;color:#0B4A44;white-space:nowrap}\n.card{position:absolute;', 1)
s = s.replace('</h1>\n', '</h1>\n<div class="ed">Bản biên soạn và sửa đổi lần thứ 2</div>\n', 1)
open(D + '/cover.html', 'w', encoding='utf8').write(s)
