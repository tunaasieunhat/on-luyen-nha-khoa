# Giáo trình "Mô Phỏng Nha Khoa" (12 bài theo khung phân bài chủ dự án gửi 7/12/2026; biên soạn từ 24 tài liệu tham khảo của sách gốc + nguồn chính thống).
# Form chuẩn 30/11/2026: bìa không tiêu đề phụ, mục lục = tên bài + nguồn biên soạn, nội dung = tên bài + bài, Times New Roman.
#   python3 -I figs.py && python3 -I assemble.py               -> bai/N.html
#   node shot.js cover.html out/cover.png out/cover-1x.png      (chạy từ thư mục có playwright)
#   python3 -I build.py                                          -> out/GiaoTrinh-Mo-phong-nha-khoa.pdf + out/MPNK-Bai-NN-*.pdf
import os, sys, json, html, subprocess
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; os.makedirs(OUT, exist_ok=True)
PW = os.environ.get('PW', '/home/claude/work261'); PRINT = os.path.abspath(D + '/../daitu/print.js')
sys.path.insert(0, D)
E = lambda s: html.escape(str(s), quote=False)
AC = '#1F5A8A'; BOOK = 'Mô Phỏng Nha Khoa'
from refs import LESSONS, REFS, GLOSS

FONT = ''.join("@font-face{font-family:'Times New Roman';src:local('Times New Roman'),url('file:///usr/share/fonts/truetype/liberation/LiberationSerif-%s.ttf');font-weight:%s;font-style:%s}" % (f, w, s)
               for f, w, s in [('Regular', 400, 'normal'), ('Bold', 700, 'normal'), ('Italic', 400, 'italic'), ('BoldItalic', 700, 'italic')])
CSS = FONT + '''@page{size:A4;margin:18mm 18mm 18mm 20mm}*{box-sizing:border-box}
body{margin:0;font-family:'Times New Roman','Liberation Serif','DejaVu Serif',serif;font-size:12.5pt;line-height:1.42;color:#1A1A1A;-webkit-print-color-adjust:exact;print-color-adjust:exact;text-align:justify;hyphens:none}
*{font-family:inherit}
.no{font-size:11pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:AC;margin:0 0 2px}
h1{margin:0 0 14px;padding-bottom:8px;border-bottom:1.6px solid AC;font-size:20pt;line-height:1.2;color:AC;text-align:left}
h3{font-size:14pt;color:AC;margin:16px 0 6px;break-after:avoid;text-align:left}
h4{font-size:12.5pt;margin:11px 0 4px;color:#222;break-after:avoid;text-align:left}
p{margin:4px 0}ul,ol{margin:3px 0 6px;padding-left:22px}li{margin:1px 0}
.th-note{border:1px solid #CFCFCF;border-left:3.5px solid AC;background:#F7F7F5;padding:6px 10px;margin:8px 0;break-inside:avoid}
.th-note.warn{border-left-color:#B03A2E;background:#FBF1EF}.th-note.tip{border-left-color:#C99A1E;background:#FFF9E8}
.th-note p{margin:3px 0}
table{border-collapse:collapse;width:100%;font-size:11pt;margin:6px 0;text-align:left}th,td{border:1px solid #9A9A9A;padding:3px 6px;vertical-align:top}
th{background:#ECECEC;font-weight:700}tr{break-inside:avoid}tr:first-child{break-after:avoid}
li table{margin:4px 0}
.bk{font-size:10.5pt;line-height:1.3}.bk td,.bk th{padding:1.5px 6px}
sub,sup{line-height:0}
.vw-src{font-size:10.5pt;font-style:italic;color:#444;margin:2px 0 6px}
.tocp h2{font-size:22pt;color:AC;margin:0 0 4px;text-align:left}.tocp .sj{font-size:13pt;margin:0 0 12px;color:#444}
.tocp table{font-size:11.5pt}.tocp td.n{white-space:nowrap;font-weight:700}.tocp td.pg{text-align:right;white-space:nowrap}.tocp td.s{font-size:10.5pt;color:#333}
.th-fig{margin:10px auto 12px;text-align:center;break-inside:avoid}.th-fig img{max-width:100%;max-height:92mm;border:1px solid #CFCFCF;border-radius:3px}.th-fig .src{font-size:9pt;font-style:normal;color:#666}.row2{display:flex;gap:10px;align-items:flex-start;break-inside:avoid}.row2 figure{flex:1;min-width:0;margin:6px 0}.th-fig svg{max-width:100%;height:auto}.th-fig figcaption{font-size:10.5pt;font-style:italic;color:#333;margin-top:4px;text-align:center}
.tocp h3{margin-top:18px}.gl{font-size:10.5pt}.gl td,.gl th{padding:1.5px 6px}.gl td:first-child{width:50%}.tocp ol{font-size:11.5pt}.tocp .note{font-size:10.5pt;font-style:italic;color:#444;margin-top:10px}
'''.replace('AC', AC)
page = lambda body, title='': f'<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>{E(title)}</title><style>{CSS}</style></head><body>{body}</body></html>'


def run(jobs, name):
    p = f'{OUT}/{name}.json'; json.dump(jobs, open(p, 'w'), ensure_ascii=False)
    subprocess.run(['node', PRINT, p], check=True, cwd=PW, stdout=subprocess.DEVNULL)


from pypdf import PdfReader, PdfWriter
jobs = []
for n, t, slug, src in LESSONS:
    body = open(f'{D}/bai/{n}.html', encoding='utf8').read().replace('<table>\n<tr><th style="width:8%">TT', '<table class="bk">\n<tr><th style="width:8%">TT')
    h = f'{OUT}/bai{n}.html'; open(h, 'w', encoding='utf8').write(page(f'<p class="no">Bài {n}</p><h1>{E(t)}</h1>{body}', t))
    jobs.append({'html': h, 'pdf': f'{OUT}/MPNK-Bai-{n:02d}-{slug}.pdf', 'footer': E(f'{BOOK} · Bài {n}. {t}')})
run(jobs, 'jobs')
npg = {n: len(PdfReader(j['pdf']).pages) for (n, *_), j in zip(LESSONS, jobs)}


def toc(start):
    pg = {}; s = start
    for n, *_ in LESSONS: pg[n] = s; s += npg[n]
    rows = ''.join(f'<tr><td class="n">Bài {n}</td><td>{E(t)}</td><td class="s">{E(src)}</td><td class="pg">{pg[n]}</td></tr>' for n, t, _, src in LESSONS)
    refs = ''.join(f'<li>{E(x)}</li>' for x in REFS)
    body = (f'<div class="tocp"><h2>Mục lục</h2><p class="sj">Giáo trình {E(BOOK)}</p>'
            f'<table><thead><tr><th>Bài</th><th>Tên bài</th><th>Nguồn tài liệu biên soạn</th><th style="text-align:right">Trang</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<h3>Tài liệu dùng để biên soạn</h3><ol>{refs}</ol>'
            '<p class="note">Giáo trình biên soạn để ôn tập, mang tính tham khảo. Phân bài theo khung 12 bài của tài liệu học tập mô phỏng khám bệnh vùng miệng (TP. Hồ Chí Minh, 2023); nội dung tổng hợp từ các tài liệu tham khảo của tài liệu này '
            'và các hướng dẫn chính thống (WHO, FGDP(UK), SDCEP, ISO, AAE, AAP/EFP). Hình minh họa gồm sơ đồ tự vẽ và ảnh thật từ nguồn không giữ bản quyền hoặc giấy phép mở (NIDCR/NIH – Detecting Oral Cancer, ảnh khám của J. Konzelman, ảnh tổn thương của J.J. Pindborg; Wikimedia Commons – CC BY, CC BY-SA), ghi nguồn dưới từng ảnh. Các giá trị bình thường mang tính tham khảo; khi thực hành phải theo hướng dẫn của cơ sở đào tạo và điều trị.</p></div>')
    return page(body, 'Mục lục'), pg, s


def gloss_page():
    ev = sorted(GLOSS, key=lambda x: x[0].lower()); ve = sorted(GLOSS, key=lambda x: x[1].lower())
    tb = lambda rows, h1, h2: f'<table class="gl"><thead><tr><th>{h1}</th><th>{h2}</th></tr></thead><tbody>' + ''.join(f'<tr><td>{E(a)}</td><td>{E(b)}</td></tr>' for a, b in rows) + '</tbody></table>'
    body = ('<div class="tocp"><h2>Đối chiếu thuật ngữ Anh – Việt</h2>' + tb(ev, 'Tiếng Anh', 'Tiếng Việt') +
            '<h2 style="break-before:page">Đối chiếu thuật ngữ Việt – Anh</h2>' + tb([(b, a) for a, b in ve], 'Tiếng Việt', 'Tiếng Anh') + '</div>')
    return page(body, 'Đối chiếu thuật ngữ')
open(f'{OUT}/gloss.html', 'w', encoding='utf8').write(gloss_page())
run([{'html': f'{OUT}/gloss.html', 'pdf': f'{OUT}/gloss.pdf', 'footer': E(f'{BOOK} · Đối chiếu thuật ngữ')}], 'jobs-gl')
ngl = len(PdfReader(f'{OUT}/gloss.pdf').pages)
ntoc = 1
for _ in range(3):
    h, pg, end = toc(2 + ntoc + ngl)
    open(f'{OUT}/toc.html', 'w', encoding='utf8').write(h)
    run([{'html': f'{OUT}/toc.html', 'pdf': f'{OUT}/toc.pdf', 'footer': E(f'{BOOK} · Mục lục')}], 'jobs-toc')
    k = len(PdfReader(f'{OUT}/toc.pdf').pages)
    if k == ntoc: break
    ntoc = k
from PIL import Image
Image.open(f'{OUT}/cover.png').convert('RGB').save(f'{OUT}/cover.jpg', quality=90)
open(f'{OUT}/cover-p.html', 'w').write('<!doctype html><html><head><meta charset="utf-8"><style>@page{size:A4;margin:0}body{margin:0}img{width:210mm;height:297mm;object-fit:cover;display:block}</style></head><body><img src="cover.jpg"></body></html>')
run([{'html': f'{OUT}/cover-p.html', 'pdf': f'{OUT}/cover.pdf', 'footer': ''}], 'jobs-cov')
wr = PdfWriter()
for f in [f'{OUT}/cover.pdf', f'{OUT}/toc.pdf', f'{OUT}/gloss.pdf'] + [j['pdf'] for j in jobs]:
    for p in PdfReader(f).pages: wr.add_page(p)
wr.add_metadata({'/Title': 'Giáo trình ' + BOOK, '/Author': 'Ôn Luyện Nha Khoa'})
bp = f'{OUT}/GiaoTrinh-Mo-phong-nha-khoa.pdf'; wr.write(bp)
n = len(PdfReader(bp).pages); assert n == end - 1, (n, end)
print('trang mỗi bài', npg, '| tổng', n, 'trang |', os.path.getsize(bp) // 1024, 'KB')
