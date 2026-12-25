# Bìa 4 giáo trình (khung bìa chuẩn ../mprm/cov/cover.html, nhân vật nét sạch như bìa Vật Liệu).
#   python3 bia.py <sách>  -> <sách>/cov/cover.html, cover.png, cover-1x.png
import os, re, sys, subprocess, shutil
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D + '/../vlnk-cchn')
from ve import face, arm, dovat, NV, K, chu
S = f'stroke="{K}" stroke-width="3.6" stroke-linejoin="round" stroke-linecap="round"'
def p(d, f, them=''): return f'<path d="{d}" fill="{f}" {S} {them}/>'
def sang(d, c='#fff', w=5): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" opacity=".9"/>'
# mỗi hình: (svg vẽ quanh x=0, đáy y=0; y khuôn mặt; nửa rộng tay; y tay)
H = {
 'lcau': (p('M-50-88C-54-112-26-126 0-126C26-126 54-112 50-88C46-66 26-60 22-44L24-6Q0 4-24-6L-22-44C-26-60-46-66-50-88Z', '#F6E7C3') + sang('M-38-98q8-14 24-17') + chu(0, -24, 'lồi cầu', z=11.5), -84, 34, -58),
 'dia': (p('M-62-52C-72-74-52-92-34-86C-16-78 10-80 30-92C50-104 72-86 66-62C62-42 42-36 28-46C12-54-16-52-32-42C-46-34-58-38-62-52Z', '#A9D6E6') + sang('M-52-64q4-12 14-13'), -66, 60, -56),
 'co': (p('M-22-118C-8-124 8-124 22-118C20-104 44-88 44-62C44-36 20-20 22-6C8 0-8 0-22-6C-20-20-44-36-44-62C-44-88-20-104-22-118Z', '#E98074') + sang('M-20-114h40M-20-9h40', '#FBEDE4', 6) + sang('M-31-84c-7 14-7 30 0 44M31-84c7 14 7 30 0 44', '#F6B6AE', 3.4) + chu(0, -28, 'cơ', z=15), -66, 42, -56),
 'mang': (p('M-74-26C-82-74-44-96 0-96C44-96 82-74 74-26C68-12 48-12 46-28C42-50 24-58 0-58C-24-58-42-50-46-28C-48-12-68-12-74-26Z', '#BFE6F1') + sang('M-60-52c8-18 28-28 46-30', '#F4FCFF'), -78, 70, -48),
 'gkh': (''.join(f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{w}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w-7}" stroke-linecap="round"/>' for d, w, c in (('M-56-8H54V-104H-56', 17, '#AFC0CF'), ('M-52-14V-98', 13, '#E6EDF3'))) + p('M-36-88H34V-24H-36Z', '#FFF3D9') + f'<circle cx="54" cy="-102" r="10" fill="#FFC93C" {S}/>', -60, 60, -56),
 'gcan': (p('M-44-104C-24-112 24-96 44-106V-10C24 0-24-16-44-6Z', '#7FA6D9') + sang('M-34-96c12-4 26 0 38 2', '#DCE9F8') + chu(0, -22, 'giấy cắn', '#fff', 13), -66, 44, -56),
 'cua': (p('M-30-128C-14-134 14-134 30-128C34-104 28-84 22-70C18-40 10-2 0 0C-10-2-18-40-22-70C-28-84-34-104-30-128Z', '#fff') + sang('M-20-112v22', '#DCE9F5') + p('M-24-74Q0-60 24-74', 'none', 'opacity=".28"'), -98, 28, -76),
 'nanh': (p('M-32-96C-26-112-12-128 0-134C12-128 26-112 32-96C36-80 30-68 24-60C20-34 10-2 0 0C-10-2-20-34-24-60C-30-68-36-80-32-96Z', '#FFF6DE') + sang('M-20-98q4-10 11-16'), -86, 30, -68),
 'cnho': (p('M-36-92C-40-118-24-128-12-118C-6-112 6-112 12-118C24-128 40-118 36-92C36-76 30-66 24-58C20-32 10-2 0 0C-10-2-20-32-24-58C-30-66-36-76-36-92Z', '#FFFFFF') + sang('M-27-98q2-14 11-13', '#DCE9F5'), -84, 34, -66),
 'cl': (p('M-46-92C-50-122-30-130-18-118C-10-110-6-110 0-116C6-110 10-110 18-118C30-130 50-122 46-92C46-74 42-66 38-56C36-30 28-2 18 0C10 0 12-32 0-34C-12-32-10 0-18 0C-28-2-36-30-38-56C-42-66-46-74-46-92Z', '#fff') + sang('M-37-96q2-18 14-17', '#DCE9F5'), -82, 44, -62),
 'cltren': (p('M-46-84C-50-114-30-122-16-110C-8-104 8-104 16-110C30-122 50-114 46-84C44-62 42-56 40-46C40-22 38-2 30 0C22 0 22-24 14-32C10-14 6 2 0 2C-6 2-10-14-14-32C-22-24-22 0-30 0C-38-2-40-22-40-46C-42-56-44-62-46-84Z', '#FFF9EC') + sang('M-37-88q2-18 14-17', '#fff'), -74, 44, -58),
 'sua': (p('M-34-66C-38-90-22-98-11-90C-5-86 5-86 11-90C22-98 38-90 34-66C32-54 26-50 26-44C32-26 32-4 24 0C16 0 14-26 0-28C-14-26-16 0-24 0C-32-4-32-26-26-44C-26-50-32-54-34-66Z', '#F2F8FF') + sang('M-26-70q2-13 10-12'), -60, 32, -48),
}
def nv(t, x, b, e='happy', m='laugh', k=1.0, vay=None):
    if t in H: sv, fy, hw, ay = H[t]; x0 = 0
    else: r = NV[t]; sv, fy, _, hw = r[0](0, 0, *r[1:]); ay = -54; x0 = 0
    up = m == 'laugh' if vay is None else vay
    a = ''.join(arm(q*(hw-4), ay, q*(hw+20), ay - 8 if up else ay + 4, q*(hw+(22 if up else 18)), ay - 40 if up else ay + 30, '#fff') for q in (-1, 1))
    return f'<g transform="translate({x} {b}) scale({k})">{a}{sv}{face(0, fy, e, m, .8 if t in ("cua", "nanh", "cnho", "sua", "dia", "mang") else .95)}</g>'
SACH = {
 # nền, vòng tròn, chữ đậm, chữ chính, nền khung, ô lưới, bóng khung, sàn, kệ
 'ckh': (('#FBF5EC', '#F1E3CF', '#5A3412', '#8A4F1D', '#F9F0E1', '#ECDDC4', '#DECBAA', '#E6D3B3', '#C79A62'), 'Cắn Khớp', 'Học', 2, [('mang', 94, 198, 'happy', 'smile', .84), ('gkh', 254, 192, 'happy', 'laugh', .92), ('gcan', 414, 196, 'happy', 'laugh', .88)], [('lcau', 92, 366, 'happy', 'laugh', 1.0), ('bs', 254, 370, 'happy', 'laugh', 1.16), ('co', 416, 366, 'happy', 'smile', 1.02)]),
 'gpr': (('#F1F2FB', '#DEE1F6', '#26306B', '#3B4A9E', '#EDEFFA', '#D9DDF2', '#C2C8E8', '#CDD3EE', '#8E9AD0'), 'Giải Phẫu', 'Răng', 2, [('cua', 94, 196, 'happy', 'smile', .92), ('nanh', 254, 196, 'happy', 'laugh', .94), ('cnho', 414, 196, 'happy', 'laugh', .94)], [('cltren', 90, 366, 'happy', 'smile', 1.06), ('bs', 254, 370, 'happy', 'laugh', 1.16), ('sua', 416, 366, 'happy', 'smile', 1.1)]),
 'ckhthi': (('#EEF6FB', '#D6E8F4', '#173F5F', '#1F5F8B', '#E7F1F8', '#D3E3EF', '#BFD6E6', '#C9DDEA', '#8FB4CB'), 'Cắn Khớp', 'Học', 0, [('gcan', 94, 196, 'happy', 'laugh', .88), ('dia', 252, 220, 'happy', 'smile', .84), ('mang', 420, 198, 'happy', 'smile', .78)], [('co', 92, 366, 'happy', 'laugh', 1.02), ('bs', 254, 370, 'happy', 'laugh', 1.16), ('gkh', 420, 360, 'happy', 'smile', .84)]),
 'gprthi': (('#EEF6FB', '#D6E8F4', '#173F5F', '#1F5F8B', '#E7F1F8', '#D3E3EF', '#BFD6E6', '#C9DDEA', '#8FB4CB'), 'Giải Phẫu', 'Răng', 0, [('nanh', 94, 196, 'happy', 'laugh', .94), ('sua', 254, 196, 'happy', 'smile', .98), ('cua', 414, 196, 'happy', 'laugh', .92)], [('cnho', 92, 366, 'happy', 'smile', 1.08), ('bs', 254, 370, 'happy', 'laugh', 1.16), ('cl', 418, 366, 'happy', 'smile', 1.04)]),
}
def dung(sach):
    mau, a, b, lan, tren, duoi = SACH[sach]; V = f'{D}/{sach}/cov'
    s = open(D + '/../mprm/cov/cover.html', encoding='utf8').read()
    for x, y in zip(('#F8F0F5', '#EFDCEA', '#5A2A50', '#7A3E6E', '#F3E8F0', '#E6D3E1', '#DCC2D5'), mau): s = s.replace(x, y)
    s = s.replace('<span>Mô Phôi</span>', f'<span>{a}</span>').replace('<span class="l2">Răng Miệng</span>', f'<span class="l2">{b}</span>')
    if not lan: s = s.replace('GIÁO TRÌNH CHUYÊN NGÀNH', 'GIÁO TRÌNH ÔN THI HÀNH NGHỀ')
    art = f'<ellipse cx="254" cy="368" rx="232" ry="20" fill="{mau[7]}"/><path d="M30 200H477" stroke="{mau[8]}" stroke-width="9" stroke-linecap="round"/><path d="M70 204v14M437 204v14" stroke="{mau[8]}" stroke-width="9"/>'
    art += ''.join(nv(*q) for q in tren) + ''.join(nv(*q) for q in duoi) + dovat('sao', 172, 58) + dovat('sao', 336, 58)
    s = re.sub(r'<div class="card">.*?</svg>\s*</div>', lambda m: f'<div class="card"><svg viewBox="0 0 507 403" width="507" height="403">{art}</svg></div>', s, count=1, flags=re.S)
    s = s.replace('@font-face{font-family:B2;', '@font-face{font-family:Baloo;src:url(baloo2.ttf);font-weight:400 800}\n@font-face{font-family:B2;', 1).replace('.card svg text{font-family:BV,sans-serif}', '')
    if lan:
        s = s.replace('.card{position:absolute;', '.ed{position:absolute;left:46px;top:303px;padding:3px 0 3px 11px;border-left:4px solid #FFD66B;font-weight:700;font-size:15px;color:' + mau[2] + ';white-space:nowrap}\n.card{position:absolute;', 1)
        s = s.replace('</h1>\n', f'</h1>\n<div class="ed">Bản biên soạn và sửa đổi lần thứ {lan}</div>\n', 1)
    s = re.sub(r'url\(([\w-]+\.ttf)\)', lambda m: f'url(../../../vlnk2/cov/{m[1]})', s)
    open(V + '/cover.html', 'w', encoding='utf8').write(s); W = '/home/claude/work261'; shutil.copy(D + '/../vlnk2/cov/shot.js', W)
    subprocess.run(['node', 'shot.js', V + '/cover.html', V + '/cover.png', V + '/cover-1x.png'], cwd=W, env={**os.environ, 'PLAYWRIGHT_BROWSERS_PATH': '/opt/pw-browsers'}, check=True)
if __name__ == '__main__':
    for x in sys.argv[1:]: dung(x)
