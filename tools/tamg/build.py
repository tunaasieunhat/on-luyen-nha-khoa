# Giáo trình "Tiếng Anh mất gốc → B2 VSTEP" (40 bài), mục riêng ở menu chính, form giáo trình chuẩn 30/11/2026.
#   node shot.js <đường dẫn tuyệt đối>/cover.html out/cover.png out/cover-1x.png   (chạy từ thư mục có playwright)
#   python3 -I build.py   -> out/GiaoTrinh-Tieng-Anh-mat-goc-B2.pdf + out/TAMG-Bai-NN-*.pdf
import os, sys, json, html, subprocess
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; os.makedirs(OUT, exist_ok=True)
PW = os.environ.get('PW', '/home/claude/work261'); PRINT = os.path.abspath(D + '/../daitu/print.js')
sys.path.insert(0, D)
E = lambda s: html.escape(str(s), quote=False)
AC = '#24529C'; BOOK = 'Tiếng Anh mất gốc → B2'

from lessons import LESSONS as L80, STAGES
from render import render, av_css
ONLY = [int(x) for x in os.environ.get('ONLY', '').split(',') if x]
LESSONS = [(n, t, slug, src) for n, st, t, slug, src in L80 if (not ONLY or n in ONLY) and os.path.exists(f'{D}/bai/{n}.html')]
STG = {n: st for n, st, *_ in L80}

REFS = [
    'Bộ Giáo dục và Đào tạo. Thông tư 01/2014/TT-BGDĐT ban hành Khung năng lực ngoại ngữ 6 bậc dùng cho Việt Nam.',
    'Bộ Giáo dục và Đào tạo. Quyết định 729/QĐ-BGDĐT (11/3/2015) ban hành định dạng đề thi đánh giá năng lực sử dụng tiếng Anh từ bậc 3 đến bậc 5 (VSTEP.3-5).',
    'Trung tâm Khảo thí – Trường Đại học Ngoại ngữ, ĐHQG Hà Nội. VSTEP Test format; Scores & Levels; đề thi mẫu VSTEP.3-5 (vstep.vnu.edu.vn).',
    'Murphy R. English Grammar in Use, 5th edition. Cambridge University Press, 2019.',
    'Swan M. Practical English Usage, 4th edition. Oxford University Press, 2016.',
    'Roach P. English Phonetics and Phonology, 4th edition. Cambridge University Press, 2009.',
    'Hancock M. English Pronunciation in Use – Intermediate, 2nd edition. Cambridge University Press, 2012.',
    'McCarthy M., O’Dell F. English Vocabulary in Use – Pre-intermediate & Intermediate; English Collocations in Use. Cambridge University Press, 2017.',
    'Oxford University Press. The Oxford 3000 and Oxford 5000 word lists (CEFR A1–C1), 2019.',
    'Cambridge Dictionary (dictionary.cambridge.org) – phiên âm, nghĩa và ví dụ.',
    'Tài liệu tham khảo bổ trợ của chủ dự án: Học tiếng Anh từ con số 0 (Phạm Trọng Hiếu); Ngữ pháp tiếng Anh trọn đời (Vũ Thị Mai Phương – Ngoại ngữ 24h); Lấp lỗ hổng tiếng Anh (Hồng Lê); Lộ trình tự học lại tiếng Anh (Wiser English); 3000 từ vựng tiếng Anh thông dụng. Chỉ dùng để tham khảo trình tự và trọng tâm; nội dung, ví dụ và bài tập trong giáo trình được viết mới.',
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
.tocp h2{font-size:22pt;color:AC;margin:0 0 4px;text-align:left}.tocp .sj{font-size:13pt;margin:0 0 12px;color:#444}
.tocp table{font-size:11.5pt}.tocp td.n{white-space:nowrap;font-weight:700}.tocp td.pg{text-align:right;white-space:nowrap}.tocp td.s{font-size:10.5pt;color:#333}
.tocp h3{margin-top:18px}.tocp ol{font-size:11.5pt}.tocp .note{font-size:10.5pt;font-style:italic;color:#444;margin-top:10px}
.tocp tr.stg td{background:#E8EEF8;font-weight:700;color:AC;font-size:11.5pt}
.tg-stage{border:1.5px solid AC;border-radius:8px;padding:8px 12px;margin:0 0 12px;background:#EEF3FB}.tg-stage b{display:block;font-size:14pt;color:AC}.tg-stage span{font-size:11pt;color:#333}
.dlg{border:1px solid #C9D4E6;border-radius:6px;background:#F5F8FD;padding:6px 12px;margin:8px 0;break-inside:avoid}.dlg .dt{font-weight:700;color:AC;margin:0 0 4px;font-size:11.5pt}
.dlg .ln{margin:2px 0}.dlg .vi{font-size:10.5pt;color:#555;font-style:italic}.dlg .nar{font-style:italic;color:#444;font-size:11pt}
.dlg.lst{background:#F7F7F5;border-color:#CFCFCF}
.qz{border-top:1.5px dashed #9DB0D0;margin:12px 0 6px;padding-top:4px}.qz .qt{font-weight:700;color:AC;font-size:13pt;margin:4px 0}.qz .qi{font-style:italic;margin:2px 0}
.qz li{margin:3px 0;break-inside:avoid}.ops{display:flex;flex-wrap:wrap;gap:2px 18px;font-size:11.5pt}.qz.test{border-top-style:solid}
ol.ans{font-size:11pt;columns:2;column-gap:24px}ol.ans li{break-inside:avoid}
.tg-fig{margin:8px auto;text-align:center;break-inside:avoid}.tg-fig svg{max-width:100%;height:auto;max-height:70mm}.tg-fig figcaption{font-size:10.5pt;font-style:italic;color:#444;margin-top:2px}
.tg-stage svg{display:block;width:100%;height:auto;max-height:52mm;margin:0 0 6px;border-radius:6px}
'''.replace('AC', AC) + av_css('.dlg')
page = lambda body, title='': f'<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>{E(title)}</title><style>{CSS}</style></head><body>{body}</body></html>'


def run(jobs, name):
    p = f'{OUT}/{name}.json'; json.dump(jobs, open(p, 'w'), ensure_ascii=False)
    subprocess.run(['node', PRINT, p], check=True, cwd=PW, stdout=subprocess.DEVNULL)


from pypdf import PdfReader, PdfWriter
jobs = []
for n, t, slug, src in LESSONS:
    body = render(n, 'pdf')[0]
    h = f'{OUT}/bai{n}.html'; open(h, 'w', encoding='utf8').write(page(f'<p class="no">Bài {n}</p><h1>{E(t)}</h1>{body}', t))
    jobs.append({'html': h, 'pdf': f'{OUT}/TAMG-Bai-{n:02d}-{slug}.pdf', 'footer': E(f'{BOOK} · Bài {n}. {t}')})
run(jobs, 'jobs')
npg = {n: len(PdfReader(j['pdf']).pages) for (n, *_), j in zip(LESSONS, jobs)}


def toc(start):
    pg = {}; s = start
    for n, *_ in LESSONS: pg[n] = s; s += npg[n]
    rows = ''; last = 0
    for n, t, _, src in LESSONS:
        if STG[n] != last:
            last = STG[n]; a, b, c = STAGES[last]; rows += f'<tr class="stg"><td colspan="4">{E(a)} · {E(b)} – {E(c)}</td></tr>'
        rows += f'<tr><td class="n">Bài {n}</td><td>{E(t)}</td><td class="s">{E(src)}</td><td class="pg">{pg[n]}</td></tr>'
    refs = ''.join(f'<li>{E(x)}</li>' for x in REFS)
    body = (f'<div class="tocp"><h2>Mục lục</h2><p class="sj">Giáo trình {E(BOOK)}</p>'
            f'<table><thead><tr><th>Bài</th><th>Tên bài</th><th>Nguồn tài liệu biên soạn</th><th style="text-align:right">Trang</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<h3>Tài liệu dùng để biên soạn</h3><ol>{refs}</ol>'
            '<p class="note">Giáo trình biên soạn lại, mang tính tham khảo, dành cho người học lại tiếng Anh từ đầu với mục tiêu đạt bậc 4 (B2) theo định dạng VSTEP. Đi qua 4 chặng: Lấy gốc → A1–A2 → B1 → B2, theo câu chuyện của Minh, Emma và Linh. Mỗi bài có hội thoại song ngữ, giải thích bằng tiếng Việt, lỗi hay gặp, bài luyện tập và đáp án; cuối mỗi chặng có bài kiểm tra (đạt từ 70% là qua chặng). Hội thoại, từ vựng, bài tập và kiểm tra được biên soạn mới. Định dạng đề thi có thể được đơn vị tổ chức điều chỉnh; luôn xem thông báo mới nhất của nơi dự thi.')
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
wr.add_metadata({'/Title': 'Giáo trình Tiếng Anh mất gốc đến B2 VSTEP', '/Author': 'Ôn Luyện Nha Khoa'})
bp = f'{OUT}/GiaoTrinh-Tieng-Anh-mat-goc-B2.pdf'; wr.write(bp)
n = len(PdfReader(bp).pages); assert n == end - 1, (n, end)
print('trang mỗi bài', npg, '| tổng', n, 'trang |', os.path.getsize(bp) // 1024, 'KB')
