# Giáo trình "Nhi khoa thực hành" (6 bài) theo form chuẩn 30/11/2026:
# bìa phong cách bộ giáo trình (không tiêu đề phụ), mục lục = tên bài + nguồn biên soạn, nội dung = tên bài + bài, Times New Roman.
# Bản 8/12/2026: viết lại theo hướng bệnh học – Đặc điểm bệnh, Lâm sàng, Chẩn đoán sơ bộ, Chẩn đoán phân biệt, Cận lâm sàng, Điều trị.
#   node shot.js cover.html out/cover.png out/cover-1x.png      (chạy từ thư mục có playwright)
#   python3 -I build.py                                          -> out/GiaoTrinh-Nhi-khoa-thuc-hanh.pdf + out/NHITH-Bai-0N-*.pdf
import os, sys, json, html, subprocess
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; os.makedirs(OUT, exist_ok=True)
PW = os.environ.get('PW', '/home/claude/work261'); PRINT = os.path.abspath(D + '/../daitu/print.js')
sys.path.insert(0, D)
E = lambda s: html.escape(str(s), quote=False)
AC = '#A33C26'; BOOK = 'Nhi khoa thực hành'

LESSONS = [
    (1, 'Viêm phổi – Suy hô hấp', 'Viem-phoi-Suy-ho-hap',
     'Nhi khoa tập 1: Viêm phổi (tr. 267–286), Đặc điểm giải phẫu và sinh lý hệ hô hấp trẻ em (tr. 257–266); tập 2: Hội chứng suy hô hấp ở trẻ sơ sinh (tr. 306–333). Đối chiếu: Bộ Y tế QĐ 3312/QĐ-BYT (2015); WHO (2013, 2014).'),
    (2, 'Tiêu chảy cấp', 'Tieu-chay-cap',
     'Nhi khoa tập 1: Bệnh tiêu chảy (tr. 191–214). Đối chiếu: Bộ Y tế QĐ 4121/QĐ-BYT (2009) Hướng dẫn xử trí tiêu chảy ở trẻ em.'),
    (3, 'Lỵ', 'Ly',
     'Nhi khoa tập 1: Bệnh tiêu chảy – mục Hội chứng lỵ, kháng sinh (tr. 191–214). Đối chiếu: Bộ Y tế QĐ 4121/QĐ-BYT (2009); Quy trình chuyên môn điều trị tiêu chảy cấp ở trẻ em, QĐ 4068/QĐ-BYT (2016).'),
    (4, 'Thiếu máu thiếu sắt – Thalassemia', 'Thieu-mau-thieu-sat-Thalassemia',
     'Nhi khoa tập 2: Thiếu máu do dinh dưỡng (tr. 188–200), Thiếu máu huyết tán (tr. 201–211). Đối chiếu: Bộ Y tế QĐ 3312/QĐ-BYT (2015); WHO (2011); TIF (2021).'),
    (5, 'Xuất huyết giảm tiểu cầu', 'Xuat-huyet-giam-tieu-cau',
     'Nhi khoa tập 2: Hội chứng xuất huyết (tr. 212–220), Bệnh tiểu cầu (tr. 221–231). Đối chiếu: Bộ Y tế QĐ 3312/QĐ-BYT (2015); ASH (2019).'),
    (6, 'Hemophilia', 'Hemophilia',
     'Nhi khoa tập 2: Bệnh Hemophilia (tr. 232–240), Hội chứng xuất huyết (tr. 212–220). Đối chiếu: Bộ Y tế QĐ 3312/QĐ-BYT (2015); WFH (2020).'),
]
REFS = [
    'Hoàng Trọng Kim (chủ biên). Nhi khoa – Chương trình đại học, Tập 1. Bộ môn Nhi, Khoa Y, Đại học Y Dược TP. Hồ Chí Minh. Nhà xuất bản Y học, chi nhánh TP. Hồ Chí Minh (tái bản 2006).',
    'Hoàng Trọng Kim (chủ biên). Nhi khoa – Chương trình đại học, Tập 2. Bộ môn Nhi, Khoa Y, Đại học Y Dược TP. Hồ Chí Minh. Nhà xuất bản Y học, chi nhánh TP. Hồ Chí Minh (tái bản 2006).',
    'Bộ Y tế. Hướng dẫn xử trí tiêu chảy ở trẻ em (ban hành kèm Quyết định số 4121/QĐ-BYT ngày 28/10/2009).',
    'Bộ Y tế. Hướng dẫn chẩn đoán và điều trị một số bệnh thường gặp ở trẻ em (ban hành kèm Quyết định số 3312/QĐ-BYT ngày 07/8/2015).',
    'Bộ Y tế. Quy trình chuyên môn điều trị bệnh tiêu chảy cấp ở trẻ em (ban hành kèm Quyết định số 4068/QĐ-BYT, 2016).',
    'World Health Organization. Pocket book of hospital care for children, 2nd edition. Geneva: WHO, 2013.',
    'World Health Organization. Revised WHO classification and treatment of pneumonia in children at health facilities. Geneva: WHO, 2014.',
    'World Health Organization. Haemoglobin concentrations for the diagnosis of anaemia and assessment of severity. Geneva: WHO, 2011.',
    'Thalassaemia International Federation. Guidelines for the management of transfusion dependent thalassaemia, 4th edition, 2021.',
    'Neunert C. và cộng sự. American Society of Hematology 2019 guidelines for immune thrombocytopenia. Blood Advances, 2019.',
    'Srivastava A. và cộng sự. WFH Guidelines for the Management of Hemophilia, 3rd edition. Haemophilia, 2020.',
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
    jobs.append({'html': h, 'pdf': f'{OUT}/NHITH-Bai-{n:02d}-{slug}.pdf', 'footer': E(f'{BOOK} · Bài {n}. {t}')})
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
            '<p class="note">Giáo trình biên soạn lại để ôn tập thực hành, mang tính tham khảo. Nội dung chính theo giáo trình Nhi khoa của Bộ môn Nhi, Đại học Y Dược TP. Hồ Chí Minh; '
            'những điểm đã thay đổi được đối chiếu với hướng dẫn hiện hành và ghi rõ trong bài. Liều thuốc và phác đồ chỉ để học tập; khi điều trị thật phải theo chẩn đoán và phác đồ của cơ sở điều trị.</p></div>')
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
bp = f'{OUT}/GiaoTrinh-Nhi-khoa-thuc-hanh.pdf'; wr.write(bp)
n = len(PdfReader(bp).pages); assert n == end - 1, (n, end)
print('trang mỗi bài', npg, '| tổng', n, 'trang |', os.path.getsize(bp) // 1024, 'KB')
