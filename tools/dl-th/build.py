# Giáo trình "Da liễu thực hành" (10 bài) theo form chuẩn 30/11/2026:
# bìa phong cách bộ giáo trình (không tiêu đề phụ), mục lục = tên bài + nguồn biên soạn, nội dung = tên bài + bài, Times New Roman.
#   node shot.js cover.html out/cover.png out/cover-1x.png      (chạy từ thư mục có playwright)
#   python3 -I build.py                                          -> out/GiaoTrinh-Da-lieu-thuc-hanh.pdf + out/DLTH-Bai-NN-*.pdf
import os, sys, json, html, subprocess
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; os.makedirs(OUT, exist_ok=True)
PW = os.environ.get('PW', '/home/claude/work261'); PRINT = os.path.abspath(D + '/../daitu/print.js')
sys.path.insert(0, D)
E = lambda s: html.escape(str(s), quote=False)
AC = '#6B2F86'; BOOK = 'Da liễu thực hành'
GT = 'Giáo trình lý thuyết Da liễu'
BYT23 = 'Bộ Y tế, Hướng dẫn chẩn đoán và điều trị các bệnh da liễu (2023)'

LESSONS = [
    (1, 'Khám da và mô tả sang thương cơ bản', 'Kham-da-mo-ta-sang-thuong',
     f'{GT}: Cấu trúc, sinh lý và giải phẫu bệnh da (bài 1, tr. 1–11); Sang thương cơ bản (bài 2, tr. 12–26). Đối chiếu: {BYT23}.'),
    (2, 'Vảy nến', 'Vay-nen',
     f'{GT}: Bệnh vảy nến (bài 3, tr. 27–38). Đối chiếu: {BYT23} – Vảy nến thể thông thường, Vảy nến thể mủ.'),
    (3, 'Viêm da cơ địa', 'Viem-da-co-dia',
     f'{GT}: Viêm da cơ địa (bài 4, tr. 39–56). Đối chiếu: {BYT23} – Viêm da cơ địa.'),
    (4, 'Đỏ da toàn thân', 'Do-da-toan-than',
     f'{GT}: Đỏ da toàn thân (bài 5, tr. 57–70). Đối chiếu: {BYT23} – Đỏ da toàn thân, Phản ứng thuốc có tăng bạch cầu ái toan (DRESS).'),
    (5, 'Mụn trứng cá', 'Mun-trung-ca',
     f'{GT}: Mụn trứng cá (bài 6, tr. 71–93). Đối chiếu: AAD (2024) Guidelines of care for the management of acne vulgaris.'),
    (6, 'Vi nấm cạn và kỹ thuật soi tươi', 'Vi-nam-can',
     f'{GT}: Bệnh vi nấm cạn (bài 7, tr. 94–103). Đối chiếu: {BYT23} – Bệnh da do nấm sợi, Candida, Lang ben, Nấm da đầu.'),
    (7, 'Bệnh ghẻ', 'Ghe',
     f'{GT}: Bệnh ghẻ (bài 8, tr. 104–112). Đối chiếu: {BYT23} – Bệnh ghẻ.'),
    (8, 'Bệnh chốc', 'Choc',
     f'{GT}: Bệnh chốc (bài 9, tr. 113–118). Đối chiếu: {BYT23} – Bệnh chốc.'),
    (9, 'Giang mai', 'Giang-mai',
     f'{GT}: Giang mai (bài 10, tr. 119–129). Đối chiếu: Bộ Y tế QĐ 5186/QĐ-BYT (2021); CDC (2021).'),
    (10, 'Bệnh lậu', 'Lau',
     f'{GT}: Bệnh lậu (bài 11, tr. 130–141). Đối chiếu: Bộ Y tế QĐ 5165/QĐ-BYT (2021); CDC (2021); WHO (2024).'),
]
REFS = [
    'Giáo trình lý thuyết Da liễu (11 bài, 141 trang) – tài liệu học tập của lớp, bản đã biên soạn lại trong ứng dụng Ôn Luyện Nha Khoa (môn Da Liễu).',
    'Bộ Y tế. Hướng dẫn chẩn đoán và điều trị các bệnh da liễu (bản cập nhật năm 2023).',
    'Bộ Y tế. Hướng dẫn chẩn đoán và điều trị các bệnh da liễu (ban hành kèm Quyết định số 75/QĐ-BYT ngày 13/01/2015).',
    'Bộ Y tế. Hướng dẫn chẩn đoán và điều trị bệnh Giang mai (ban hành kèm Quyết định số 5186/QĐ-BYT ngày 09/11/2021).',
    'Bộ Y tế. Hướng dẫn chẩn đoán và điều trị bệnh Lậu (ban hành kèm Quyết định số 5165/QĐ-BYT ngày 09/11/2021).',
    'Bộ Y tế. Hướng dẫn chẩn đoán và điều trị bệnh Chlamydia trachomatis (ban hành kèm Quyết định số 5169/QĐ-BYT ngày 09/11/2021).',
    'Reynolds RV, Yeung H, Cheng CE và cộng sự. Guidelines of care for the management of acne vulgaris. J Am Acad Dermatol 2024; 90(5): 1006.e1–1006.e30.',
    'Workowski KA và cộng sự. Sexually Transmitted Infections Treatment Guidelines, 2021. MMWR Recomm Rep 2021; 70(4). Centers for Disease Control and Prevention.',
    'World Health Organization. Recommendations for the treatment of Trichomonas vaginalis, Mycoplasma genitalium, Candida albicans, bacterial vaginosis and human papillomavirus (anogenital warts) / updated recommendations for the treatment of Neisseria gonorrhoeae, Chlamydia trachomatis and Treponema pallidum (syphilis). Geneva: WHO, 2024.',
]

FONT = ''.join("@font-face{font-family:'Times New Roman';src:local('Times New Roman'),url('file:///usr/share/fonts/truetype/liberation/LiberationSerif-%s.ttf');font-weight:%s;font-style:%s}" % (f, w, s)
               for f, w, s in [('Regular', 400, 'normal'), ('Bold', 700, 'normal'), ('Italic', 400, 'italic'), ('BoldItalic', 700, 'italic')])
CSS = FONT + '''@page{size:A4;margin:18mm 18mm 18mm 20mm}*{box-sizing:border-box}
body{margin:0;font-family:'Times New Roman','Liberation Serif','DejaVu Serif',serif;font-size:12.5pt;line-height:1.36;color:#1A1A1A;-webkit-print-color-adjust:exact;print-color-adjust:exact;text-align:justify;hyphens:none}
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
    jobs.append({'html': h, 'pdf': f'{OUT}/DLTH-Bai-{n:02d}-{slug}.pdf', 'footer': E(f'{BOOK} · Bài {n}. {t}')})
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
            '<p class="note">Giáo trình biên soạn lại để ôn tập thực hành, mang tính tham khảo. Nội dung dựa trên giáo trình lý thuyết Da liễu của lớp, bổ sung kỹ năng thực hành; '
            'liều thuốc, phác đồ được đối chiếu với hướng dẫn của Bộ Y tế và hướng dẫn quốc tế hiện hành và ghi rõ trong bài. Liều thuốc và phác đồ chỉ để học tập; khi điều trị thật phải theo chẩn đoán và phác đồ của cơ sở điều trị.</p></div>')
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
bp = f'{OUT}/GiaoTrinh-Da-lieu-thuc-hanh.pdf'; wr.write(bp)
n = len(PdfReader(bp).pages); assert n == end - 1, (n, end)
print('trang mỗi bài', npg, '| tổng', n, 'trang |', os.path.getsize(bp) // 1024, 'KB')
