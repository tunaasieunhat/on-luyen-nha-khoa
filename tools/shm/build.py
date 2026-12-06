# Giáo trình "Sinh học miệng" (7 bài) theo form chuẩn 30/11/2026:
# bìa phong cách bộ giáo trình (không tiêu đề phụ), mục lục = tên bài + nguồn biên soạn, nội dung = tên bài + bài, Times New Roman.
#   node shot.js cover.html out/cover.png out/cover-1x.png      (chạy từ thư mục có playwright)
#   python3 -I build.py                                          -> out/GiaoTrinh-Sinh-hoc-mieng.pdf + out/SHM-Bai-0N-*.pdf
import os, sys, json, html, subprocess
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; os.makedirs(OUT, exist_ok=True)
PW = os.environ.get('PW', '/home/claude/work261'); PRINT = os.path.abspath(D + '/../daitu/print.js')
sys.path.insert(0, D)
E = lambda s: html.escape(str(s), quote=False)
AC = '#1D4F86'; BOOK = 'Sinh học miệng'

LESSONS = [
    (1, 'Môi trường miệng', 'Moi-truong-mieng', 'Bài giảng Sinh học miệng – Bài 1: Môi trường miệng (ThS. Nguyễn Thị Mộng Tuyền), giáo trình và slide. Đối chiếu: Edgar, Saliva and Oral Health (2012); Guyton & Hall (2021), chương 65.'),
    (2, 'Các thành phần tích tụ trên răng', 'Thanh-phan-tich-tu-tren-rang', 'Bài giảng: Các thành phần tích tụ trên răng (BS. Nguyễn Trương Thanh Nhân). Đối chiếu: Newman & Carranza’s Clinical Periodontology (2019), chương 8–9; Marsh & Martin, Oral Microbiology.'),
    (3, 'Sinh bệnh học các mô khoáng hóa', 'Sinh-benh-hoc-mo-khoang-hoa', 'Bài giảng Sinh học miệng – Bài 3: Sinh bệnh học các mô khoáng hóa (ThS. Nguyễn Thị Mộng Tuyền), giáo trình và slide. Đối chiếu: Fejerskov & Kidd, Dental Caries (2015); Nanci, Ten Cate’s Oral Histology (2018).'),
    (4, 'Sinh bệnh học tủy răng', 'Sinh-benh-hoc-tuy-rang', 'Bài giảng Sinh học miệng – Bài 4: Sinh bệnh học tủy răng. Đối chiếu: Cohen’s Pathways of the Pulp (2021), chương 12–15; AAE Consensus Conference on Diagnostic Terminology (2009).'),
    (5, 'Cảm giác xúc giác', 'Cam-giac-xuc-giac', 'Bài giảng: Cảm giác xúc giác (BS. Nguyễn Trương Thanh Nhân). Đối chiếu: Guyton & Hall Textbook of Medical Physiology (2021), chương 48–49.'),
    (6, 'Cảm giác nhiệt', 'Cam-giac-nhiet', 'Bài giảng: Cảm giác nhiệt. Đối chiếu: Guyton & Hall (2021), chương 49; Julius D., TRP channels and pain (Annu Rev Cell Dev Biol, 2013).'),
    (7, 'Vị giác', 'Vi-giac', 'Bài giảng Sinh học miệng – Bài 7: Vị giác, giáo trình và slide. Đối chiếu: Roper & Chaudhari, Taste buds: cells, signals and synapses (Nat Rev Neurosci, 2017); Guyton & Hall (2021), chương 54.'),
]
REFS = [
    'Bộ môn: Bài giảng Sinh học miệng – Bài 1 Môi trường miệng; Bài 3 Sinh bệnh học các mô khoáng hóa (ThS. Nguyễn Thị Mộng Tuyền); Bài 4 Sinh bệnh học tủy răng; Bài 7 Vị giác (giáo trình và slide).',
    'Bộ môn: Bài giảng Các thành phần tích tụ trên răng; Cảm giác xúc giác; Cảm giác nhiệt (BS. Nguyễn Trương Thanh Nhân), 2025.',
    'Edgar M., Dawes C., O’Mullane D. Saliva and Oral Health, 4th edition. British Dental Association, 2012.',
    'Hall J.E., Hall M.E. Guyton and Hall Textbook of Medical Physiology, 14th edition. Elsevier, 2021.',
    'Newman M.G., Takei H.H., Klokkevold P.R., Carranza F.A. Newman and Carranza’s Clinical Periodontology, 13th edition. Elsevier, 2019.',
    'Fejerskov O., Nyvad B., Kidd E. Dental Caries: The Disease and its Clinical Management, 3rd edition. Wiley-Blackwell, 2015.',
    'Nanci A. Ten Cate’s Oral Histology: Development, Structure, and Function, 9th edition. Elsevier, 2018.',
    'Berman L.H., Hargreaves K.M. Cohen’s Pathways of the Pulp, 12th edition. Elsevier, 2021.',
    'American Association of Endodontists. Consensus Conference Recommended Diagnostic Terminology. J Endod 2009;35(12):1634.',
    'Roper S.D., Chaudhari N. Taste buds: cells, signals and synapses. Nat Rev Neurosci 2017;18(8):485–497.',
]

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
th{background:#ECECEC;font-weight:700}tr{break-inside:avoid}
li table{margin:4px 0}
.bk{font-size:10.5pt;line-height:1.3}.bk td,.bk th{padding:1.5px 6px}
sub,sup{line-height:0}
.vw-src{font-size:10.5pt;font-style:italic;color:#444;margin:2px 0 6px}
.num td,.num th{text-align:center;padding:2px 4px}.num td:first-child{text-align:left}.cap{margin:10px 0 0;text-align:left}
.bfs{text-align:center;margin:6px 0 8px}.bf{display:inline-block;vertical-align:top;width:48%;margin:4px 0.8%;text-align:center;break-inside:avoid}.bf.w{width:96%}.bf img{max-width:100%;max-height:82mm}.bf.w img{max-height:95mm}.bf figcaption{font-size:10pt;font-style:italic;color:#333;margin-top:3px;text-align:center;line-height:1.3}.bf figcaption b{font-style:normal}.gs{color:#777;font-size:9pt}
.gal h3{break-before:auto}.gal .gi{display:inline-block;width:49%;vertical-align:top;text-align:center;margin:4px 0 8px;break-inside:avoid}.gal .gi img{max-width:96%;max-height:78mm}.gal .gi figcaption{font-size:9.5pt;font-style:italic;color:#333;padding:0 4px;text-align:center}
.cols{display:flex;gap:18px}.cols>div{flex:1}.fg figcaption b{font-style:normal}
.fg{margin:8px auto 10px;text-align:center;break-inside:avoid}.fg img{max-width:100%;max-height:95mm}.fg figcaption{font-size:10.5pt;font-style:italic;color:#333;margin-top:3px}
.tocp h2{font-size:22pt;color:AC;margin:0 0 4px;text-align:left}.tocp .sj{font-size:13pt;margin:0 0 12px;color:#444}
.tocp table{font-size:11.5pt}.tocp td.n{white-space:nowrap;font-weight:700}.tocp td.pg{text-align:right;white-space:nowrap}.tocp td.s{font-size:10.5pt;color:#333}
.tocp h3{margin-top:18px}.leg{font-size:10pt}.leg td{padding:1px 5px;border-color:#BBB}.leg td.ln{font-weight:700;text-align:right;width:5%;white-space:nowrap}.tocp ol{font-size:11.5pt}.tocp .note{font-size:10.5pt;font-style:italic;color:#444;margin-top:10px}
'''.replace('AC', AC)
page = lambda body, title='': f'<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>{E(title)}</title><style>{CSS}</style></head><body>{body}</body></html>'


def run(jobs, name):
    p = f'{OUT}/{name}.json'; json.dump(jobs, open(p, 'w'), ensure_ascii=False)
    subprocess.run(['node', PRINT, p], check=True, cwd=PW, stdout=subprocess.DEVNULL)


from pypdf import PdfReader, PdfWriter
import re
FIG = '/home/claude/gpr/svg'
def figs(n, body):
    k = [0]
    def rep(m):
        k[0] += 1
        return f'<figure class="fg"><img src="file://{FIG}/{m.group(1)}.svg"><figcaption>Hình {n}.{k[0]}. {E(m.group(2))}</figcaption></figure>'
    return re.sub(r'\[\[([a-z0-9_]+)\|(.*?)\]\]', rep, body)

FIGD = '/home/claude/shm/fig'
def figs(n, body):
    k = [0]
    def rep(m):
        k[0] += 1
        return f'<figure class="fg"><img src="file://{FIGD}/{m.group(1)}.jpg"><figcaption><b>Hình {n}.{k[0]}.</b> {E(m.group(2))}</figcaption></figure>'
    return re.sub(r'\[\[([a-z0-9_]+)\|(.*?)\]\]', rep, body)

jobs = []
for n, t, slug, src in LESSONS:
    raw = open(f'{D}/bai/{n}.html', encoding='utf8').read()
    body = figs(n, raw)
    body = body.replace('<table>\n<tr><th style="width:8%">TT', '<table class="bk">\n<tr><th style="width:8%">TT')
    os.makedirs(f'{OUT}/app', exist_ok=True); open(f'{OUT}/app/{n}.html', 'w', encoding='utf8').write(body)   # bản cho app
    h = f'{OUT}/bai{n}.html'; open(h, 'w', encoding='utf8').write(page(f'<p class="no">Bài {n}</p><h1>{E(t)}</h1>{body}', t))
    jobs.append({'html': h, 'pdf': f'{OUT}/SHM-Bai-{n:02d}-{slug}.pdf', 'footer': E(f'{BOOK} · Bài {n}. {t}')})
run(jobs, 'jobs')
npg = {n: len(PdfReader(j['pdf']).pages) for (n, *_), j in zip(LESSONS, jobs)}


def pp(src):  # số trang in trên sách = số trang bản quét + 3
    return re.sub(r'tr\. (\d+)–(\d+)', lambda m: f'tr. {int(m.group(1))+3}–{int(m.group(2))+3}', src)


def toc(start):
    pg = {}; s = start
    for n, *_ in LESSONS: pg[n] = s; s += npg[n]
    rows = ''.join(f'<tr><td class="n">Bài {n}</td><td>{E(t)}</td><td class="s">{E(src)}</td><td class="pg">{pg[n]}</td></tr>' for n, t, _, src in LESSONS)
    refs = ''.join(f'<li>{E(x)}</li>' for x in REFS)
    body = (f'<div class="tocp"><h2>Mục lục</h2><p class="sj">Giáo trình {E(BOOK)}</p>'
            f'<table><thead><tr><th>Bài</th><th>Tên bài</th><th>Nguồn tài liệu biên soạn</th><th style="text-align:right">Trang</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<h3>Tài liệu dùng để biên soạn</h3><ol>{refs}</ol>'
            '<p class="note">Giáo trình biên soạn để ôn tập, mang tính tham khảo. Nội dung chính theo các bài giảng Sinh học miệng của bộ môn; '
            'các mục ghi "bổ sung" được đối chiếu từ sách giáo khoa và tài liệu chính thống liệt kê ở trên. Hình minh họa lấy từ bài giảng của bộ môn; tài liệu dùng cho học tập cá nhân.</p></div>')
    return page(body, 'Mục lục'), pg, s


ntoc = 1
for _ in range(3):
    h, pg, end = toc(2 + ntoc)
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
for f in [f'{OUT}/cover.pdf', f'{OUT}/toc.pdf'] + [j['pdf'] for j in jobs]:
    for p in PdfReader(f).pages: wr.add_page(p)
wr.add_metadata({'/Title': 'Giáo trình ' + BOOK, '/Author': 'Ôn Luyện Nha Khoa'})
bp = f'{OUT}/GiaoTrinh-Sinh-hoc-mieng.pdf'; wr.write(bp)
n = len(PdfReader(bp).pages); assert n == end - 1, (n, end)
print('trang mỗi bài', npg, '| tổng', n, 'trang |', os.path.getsize(bp) // 1024, 'KB')
