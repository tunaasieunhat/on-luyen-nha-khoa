# Giáo trình "Vật Liệu Nha Khoa" bản học theo môn, 21 bài cùng số thứ tự với môn VLNK trong app (chủ dự án yêu cầu 22/12/2026).
#   Dùng chung hình (../vlnk-cchn/hinh.py) và bộ vẽ truyện (../vlnk-cchn/ve.py).  truyen.py -> cov/cover.py + shot.js -> build.py  => out/GiaoTrinh-VatLieuNhaKhoa.pdf
#   Cú pháp bai/N.txt như bản ôn thi, thêm: "@lay n a-b" lấy mục a đến b của bản ôn thi; "?? câu hỏi" + "=> trả lời" (Câu hỏi suy luận). Số mục và số hình đánh tự động.
import os, sys, re, json, html, subprocess, collections
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from pypdf import PdfReader, PdfWriter
from PIL import Image
from meta import LESSONS, PHAN, CHINH
CC = os.path.abspath(D + '/../vlnk-cchn'); OUT = D + '/out'; os.makedirs(OUT + '/fig', exist_ok=True); PW = '/home/claude/work261'; PRINT = os.path.abspath(D + '/../daitu/print.js'); BOOK = 'Vật Liệu Nha Khoa'
LESSONS = [l for l in LESSONS if os.path.exists(f'{D}/bai/{l[0]}.txt')]
FONT = ''.join("@font-face{font-family:'Times New Roman';src:local('Times New Roman'),url('file:///usr/share/fonts/truetype/liberation/LiberationSerif-%s.ttf');font-weight:%s;font-style:%s}" % t for t in [('Regular', 400, 'normal'), ('Bold', 700, 'normal'), ('Italic', 400, 'italic'), ('BoldItalic', 700, 'italic')])
CSS = FONT + '''@page{size:A4;margin:16mm 16mm 18mm 18mm}*{box-sizing:border-box}
body{margin:0;font-family:'Times New Roman','Liberation Serif',serif;font-size:12.5pt;line-height:1.4;color:#1b1b1b;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.no{font-size:11pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:AC;margin:0 0 2px}h1{font-size:20pt;color:AC;border-bottom:2px solid AC;padding-bottom:5px;margin:0 0 10px;line-height:1.2}
p.lead{background:#f3f7fb;border-radius:4px;padding:6px 10px}p.cdr{font-size:11.5pt;border:1px solid #9fb3c8;border-radius:4px;padding:5px 10px;margin:6px 0 10px}p.cdr b{color:AC}
h3{font-size:14pt;color:#fff;background:AC;padding:4px 10px;border-radius:4px;margin:16px 0 8px;break-after:avoid}h4{font-size:13pt;color:AC;margin:11px 0 4px;break-after:avoid}
p{margin:4px 0;orphans:2;widows:2}ul,ol{margin:3px 0 6px;padding-left:22px}li{margin:2px 0}
figure{margin:8px auto;text-align:center;break-inside:avoid}figure img{max-width:100%;max-height:60mm;padding:5px;background:#fff;border:1px solid #cfd8e3;border-radius:4px}figcaption{font-size:10.5pt;font-style:italic;color:#444;margin-top:3px}
.row2{display:flex;gap:10px;align-items:flex-start;break-inside:avoid}.row2 figure{flex:1;min-width:0}.row2 img{max-height:50mm}
.tip,.warn{border-left:5px solid #2e7d32;background:#eaf4ea;padding:6px 10px;border-radius:4px;margin:8px 0;break-inside:avoid}.warn{background:#fff3e0;border-color:#e65100}
table{border-collapse:collapse;width:calc(100% - 2px);margin:8px 0;font-size:11.5pt}tr{break-inside:avoid}thead{display:table-header-group}tr:first-child{break-after:avoid}tr:nth-last-child(2){break-after:avoid}h5{font-size:12.5pt;color:#333;margin:9px 0 3px;break-after:avoid}th,td{border:1px solid #9fb3c8;padding:4px 6px;vertical-align:top}th{background:#dbe7f3;text-align:left}
.vd{background:#fff8e6;border-left:5px solid #c98a00;padding:6px 10px;border-radius:4px;margin:8px 0;break-inside:avoid}.vd p,.bk p,.tip p,.warn p{margin:3px 0}.bk{break-inside:avoid;margin:10px 0;background:#f6f8fb;border:1px dashed #9fb3c8;padding:6px 10px;border-radius:4px}.bk ul{margin:2px 0}
.tr{margin:10px auto;width:91%;break-inside:avoid;border:1.5px solid AC;border-radius:8px;padding:5px 5px 6px}.tr img{width:100%;display:block}.tr p{margin:4px 8px 0;font-size:11.5pt}
.sl{break-inside:avoid;margin:8px 0}.sl p{margin:2px 0}.sl .tl{margin-left:14px;font-size:12pt}.q{break-inside:avoid;margin:9px 0}.q p{margin:2px 0}.q .o{margin-left:16px}.q i.m{font-size:10.5pt;color:#555}.da{font-size:11.5pt}.da p{margin:5px 0;break-inside:avoid}.da b.k{color:AC}
.tocp h2{font-size:22pt;color:AC;margin:0 0 4px}.tocp .sj{font-size:13pt;margin:0 0 10px;color:#444}.tocp table{font-size:11pt}.tocp td{padding:3px 6px}.tocp td.n{white-space:nowrap;font-weight:700}.tocp td.pg{text-align:right}.tocp td.s{font-size:10pt;color:#333}.tocp tr.pt td{background:#eef3f9;font-weight:700;color:AC}.tocp .note{font-size:10.5pt;font-style:italic;color:#444;margin-top:8px}
'''.replace('AC', '#0F6E66')
E = lambda s: html.escape(str(s), quote=False)
page = lambda b, t='': f'<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>{E(t)}</title><style>{CSS}</style></head><body>{b}</body></html>'
def chinh(n): a = CHINH.get(n); return f'<style>figure img{{max-height:{a[0]}mm}}.tr{{width:{a[1]}%}}</style>' if a else ''
def il(s): return re.sub(r'\*(\w[^*]*)\*', r'<i>\1</i>', re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', E(s.strip())))
SO = [0, 0]  # bài đang dựng, số hình
def hinh(a, c, w=125):
    p = f'{OUT}/fig/{a}.jpg'
    if not os.path.exists(p): im = Image.open(f'{CC}/out/hinh/{a}.webp').convert('RGB'); im.thumbnail((1200, 1200)); im.save(p, quality=84)
    SO[1] += 1; c = re.sub(r'^Hình \d+\.\d+\. ', '', c); return f'<figure><img src="file://{p}" style="max-width:{w}mm"><figcaption>Hình {SO[0]}.{SO[1]}. {il(c)}</figcaption></figure>'
DB = {1: 12, 2: 2, 3: 14, 4: 5, 5: 7, 6: 6, 7: 7, 8: 7, 9: 16, 10: 8, 11: 15, 12: 18, 13: 20, 14: 10, 15: 11, 16: 21, 17: 1}  # số bài bản ôn thi -> bản này
def lay(n, r, con=''):
    """Lấy các mục lớn a-b của bản ôn thi, bỏ truyện, câu hỏi và lời nhắc về bài thi."""
    a, b = (r.split('-') + [r])[:2]; o = []; on = False
    for l in open(f'{CC}/bai/{n}.txt', encoding='utf8').read().split('\n'):
        if l.startswith('?'): break
        m = re.match(r'# (\d+)\. ', l)
        if m: on = int(a) <= int(m.group(1)) <= int(b)
        if on and not l.startswith(('!truyen', '!tip Khi làm bài thi')): o.append(re.sub(r'Bài (\d+)', lambda k: f'Bài {DB[int(k.group(1))]}', l))
    if con: o = [re.sub(r'^(#+) ', r'#\1 ', l) for l in o]  # '+' ở cuối @lay: hạ các mục xuống một cấp
    return o
def dich(n):
    L = []
    for l in open(f'{D}/bai/{n}.txt', encoding='utf8').read().split('\n'):
        L += lay(*l.split()[1:]) if l.startswith('@lay ') else [l]
    o = []; i = 0; qs = []; h1 = h2 = 0; SO[:] = [n, 0]
    while i < len(L):
        s = L[i].rstrip(); i += 1
        if not s.strip(): continue
        if s.startswith('?? '):
            if not L[i].startswith('=> '): raise SystemExit(f'thiếu trả lời bài {n}: {s[:60]}')
            qs.append((s[3:], L[i][3:])); i += 1; continue
        if s.startswith('> '): o.append(f'<p class="lead">{il(s[2:])}</p>')
        elif s.startswith('### '): o.append(f'<h5>{il(re.sub(r"^[0-9.]+ ", "", s[4:]))}</h5>')
        elif s.startswith('## '): h2 += 1; o.append(f'<h4>{h1}.{h2}. {il(re.sub(r"^[0-9.]+ ", "", s[3:]))}</h4>')
        elif s.startswith('# '): h1 += 1; h2 = 0; o.append(f'<h3>{h1}. {il(re.sub(r"^[0-9]+[.] ", "", s[2:]))}</h3>')
        elif s.startswith('- ') or re.match(r'\d+\) ', s):
            ol = s[0] != '-'; it = [s]
            while i < len(L) and (re.match(r'\d+\) ', L[i]) if ol else L[i].startswith('- ')): it.append(L[i]); i += 1
            t = 'ol' if ol else 'ul'; o.append(f'<{t}>' + ''.join('<li>' + il(re.sub(r'^(- |\d+\) )', '', x)) + '</li>' for x in it) + f'</{t}>')
        elif s[0] == '|':
            r = [s]
            while i < len(L) and L[i].startswith('|'): r.append(L[i]); i += 1
            r = [[il(c) for c in re.sub(r'^\||\|$', '', x.strip()).split('|')] for x in r]
            if len({len(x) for x in r}) != 1: raise SystemExit(f'bảng lệch cột bài {n}: {r[0]}')
            o.append('<table><thead><tr>' + ''.join(f'<th>{c}</th>' for c in r[0]) + '</tr></thead>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in x) + '</tr>' for x in r[1:]) + '</table>')
        elif s.startswith('!vd '): t, b = s[4:].split(':', 1); o.append(f'<div class="vd"><p><b>{il(t)}</b></p>' + ''.join(f'<p>{il(x)}</p>' for x in b.split(' // ')) + '</div>')
        elif s.startswith('!nn '): o.append('<div class="bk"><p><b>Nhớ nhanh</b></p><ul>' + ''.join(f'<li>{il(x)}</li>' for x in s[4:].split(' // ')) + '</ul></div>')
        elif s.startswith('!tip '): o.append('<div class="tip">' + ''.join(f'<p>{il(x)}</p>' for x in s[5:].split(' // ')) + '</div>')
        elif s.startswith('!warn '): o.append('<div class="warn">' + ''.join(f'<p>{il(x)}</p>' for x in s[6:].split(' // ')) + '</div>')
        elif s.startswith('!truyen'): o.append(f'<div class="tr"><img src="file://{OUT}/tr/{n}.jpg"><p><b>Ý chính của truyện:</b> {il(s[8:])}</p></div>')
        elif s.startswith('!fig2 '): o.append('<div class="row2">' + ''.join(hinh(*[y.strip() for y in x.split('|')]) for x in s[6:].split('||')) + '</div>')
        elif s.startswith('!fig '): o.append(hinh(*[y.strip() for y in s[5:].split('|')]))
        elif s[0] in '!^>#': raise SystemExit(f'cú pháp lạ bài {n}: {s[:60]}')
        else: o.append(f'<p>{il(s)}</p>')
    if qs: o.append('<h3>Câu hỏi suy luận</h3>' + ''.join(f'<div class="sl"><p><b>Câu {k}.</b> {il(q)}</p><p class="tl"><b>Trả lời:</b> {il(a)}</p></div>' for k, (q, a) in enumerate(qs, 1)))
    return ''.join(o)
def run(jobs, name):
    p = f'{OUT}/{name}.json'; json.dump(jobs, open(p, 'w'), ensure_ascii=False); subprocess.run(['node', PRINT, p], check=True, cwd=PW, stdout=subprocess.DEVNULL)
jobs = []
for n, t, src in LESSONS:
    h = f'{OUT}/bai{n}.html'; no = f'Bài {n}'; open(h, 'w', encoding='utf8').write(page(chinh(n) + f'<p class="no">{no}</p><h1>{E(t)}</h1>{dich(n)}', t))
    jobs.append({'html': h, 'pdf': f'{OUT}/bai{n}.pdf', 'footer': '', 'ft': E(f'{BOOK} · {no}. {t}')})
run(jobs, 'jobs'); npg = {n: len(PdfReader(j['pdf']).pages) for (n, *_), j in zip(LESSONS, jobs)}
def toc(start):
    rows = ''; s = start
    for n, t, src in LESSONS:
        if n in PHAN: rows += f'<tr class="pt"><td colspan="4">{E(PHAN[n])}</td></tr>'
        rows += f'<tr><td class="n">Bài {n}</td><td>{E(t)}</td><td class="s">{E(src)}</td><td class="pg">{s}</td></tr>'; s += npg[n]
    return page(f'<div class="tocp"><h2>Mục lục</h2><p class="sj">Giáo trình {BOOK} – 21 bài</p><table><tr><th>Bài</th><th>Tên bài</th><th>Nguồn tài liệu biên soạn</th><th>Trang</th></tr>{rows}</table>'
      '<p class="note">Chữ viết tắt: <b>VLNK</b> = Vật liệu nha khoa ứng dụng (giáo trình môn học). Số liệu trong sách là giá trị tham khảo; khi làm lâm sàng, luôn theo hướng dẫn của nhà sản xuất. Tài liệu ôn tập, mang tính tham khảo.</p></div>', 'Mục lục'), s
ntoc = 1
for _ in range(3):
    h, end = toc(2 + ntoc); open(f'{OUT}/toc.html', 'w', encoding='utf8').write(h); run([{'html': f'{OUT}/toc.html', 'pdf': f'{OUT}/toc.pdf', 'footer': ''}], 'jt'); k = len(PdfReader(f'{OUT}/toc.pdf').pages)
    if k == ntoc: break
    ntoc = k
fs = [f'{OUT}/toc.pdf'] + [j['pdf'] for j in jobs]
if os.path.exists(f'{D}/cov/cover.png'):
    Image.open(f'{D}/cov/cover.png').convert('RGB').save(f'{OUT}/cover.jpg', quality=90); open(f'{OUT}/cp.html', 'w').write('<!doctype html><meta charset="utf-8"><style>@page{size:A4;margin:0}body{margin:0}img{width:210mm;height:297mm;object-fit:cover;display:block}</style><img src="cover.jpg">')
    run([{'html': f'{OUT}/cp.html', 'pdf': f'{OUT}/cover.pdf', 'footer': ''}], 'jc'); fs.insert(0, f'{OUT}/cover.pdf')
w = PdfWriter(); ft = []  # chân trang in chồng: số trang tính theo cả quyển, khớp với mục lục
for f in fs:
    t = next((j['ft'] for j in jobs if j['pdf'] == f), '' if 'cover' in f else f'{BOOK} · Mục lục')
    for p in PdfReader(f).pages: w.add_page(p); ft.append(t)
open(f'{OUT}/ft.html', 'w', encoding='utf8').write("<!doctype html><meta charset='utf-8'><style>@page{size:A4;margin:0}body{margin:0;font:8.5pt 'Liberation Serif',serif;color:#555}div{height:296.9mm;position:relative;page-break-after:always}p{position:absolute;left:18mm;right:16mm;bottom:8mm;margin:0;display:flex;justify-content:space-between}</style>" + ''.join(f'<div><p><span>{t}</span><span>{"Trang " + str(i) if t else ""}</span></p></div>' for i, t in enumerate(ft, 1)))
run([{'html': f'{OUT}/ft.html', 'pdf': f'{OUT}/ft.pdf', 'footer': ''}], 'jf'); F = PdfReader(f'{OUT}/ft.pdf').pages; assert len(F) >= len(ft), (len(F), len(ft))
for i, p in enumerate(w.pages):
    if ft[i]: p.merge_page(F[i])
w.add_metadata({'/Title': 'Giáo trình ' + BOOK, '/Author': 'Ôn Luyện Nha Khoa'}); [p.compress_content_streams() for p in w.pages]; w.compress_identical_objects(); bp = f'{OUT}/GiaoTrinh-VatLieuNhaKhoa.pdf'; w.write(bp)
print('trang', npg, '| tổng', len(PdfReader(bp).pages), '|', os.path.getsize(bp)//1024, 'KB')
