# Giáo trình "Anh văn chuyên ngành 3" – bản ÔN THI CUỐI HỌC PHẦN (12 bài, kiểu ôn tập kiến thức), thay giáo trình 11 bài bản 2.8.0.
#   Bìa: python3 -I cover.py (lấy bìa sách cũ, gắn dải "ÔN THI CUỐI HỌC PHẦN") -> out/cover.png
#   python3 -I build.py   -> out/GiaoTrinh-Anh-van-chuyen-nganh-3.pdf + out/AVCN3-On-NN-*.pdf
import os, sys, json, html, subprocess
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; os.makedirs(OUT, exist_ok=True)
PW = os.environ.get('PW', '/home/claude/work261'); PRINT = os.path.abspath(D + '/../daitu/print.js')
sys.path.insert(0, D)
E = lambda s: html.escape(str(s), quote=False)
AC = '#4B3F9E'; BOOK = 'Anh văn chuyên ngành 3'

LESSONS = [
    (0, 'Hướng dẫn ôn thi cuối học phần', 'Huong-dan-on-thi', 'Bộ câu hỏi ôn tập AVCN3 – lớp DH23RHM01 (500 câu)'),
    (1, 'Research basics – Nghiên cứu khoa học và quy trình đăng bài', 'Research-basics', 'Bài giảng "Research in Dentistry" (AVCN3, lớp DH23RHM01); Giáo trình AVCN3 bản 2.8.0, Bài 1; Bộ câu hỏi ôn tập AVCN3 – lớp DH23RHM01 (500 câu)'),
    (2, 'Types of articles & study designs – Loại bài báo và thiết kế nghiên cứu', 'Types-of-articles', 'Bài giảng "Research in Dentistry" (AVCN3, lớp DH23RHM01); Giáo trình AVCN3 bản 2.8.0, Bài 2; Bộ câu hỏi ôn tập AVCN3 – lớp DH23RHM01 (500 câu)'),
    (3, 'IMRaD – Cấu trúc bài báo khoa học', 'IMRaD', 'Bài giảng "Research in Dentistry" (AVCN3, lớp DH23RHM01); Giáo trình AVCN3 bản 2.8.0, Bài 3; Bộ câu hỏi ôn tập AVCN3 – lớp DH23RHM01 (500 câu)'),
    (4, 'Research verbs – Động từ và collocation trong bài báo', 'Research-verbs', 'Bài giảng "Research in Dentistry" (AVCN3, lớp DH23RHM01); Giáo trình AVCN3 bản 2.8.0, Bài 4; Bộ câu hỏi ôn tập AVCN3 – lớp DH23RHM01 (500 câu)'),
    (5, 'Methods – Đối tượng, chọn mẫu, đạo đức, tổng quan hệ thống', 'Methods', 'Bài giảng "Research in Dentistry" (AVCN3, lớp DH23RHM01); Giáo trình AVCN3 bản 2.8.0, Bài 5; PRISMA 2020; Bộ câu hỏi ôn tập AVCN3 – lớp DH23RHM01 (500 câu)'),
    (6, 'Statistics and results – Thống kê và kết quả', 'Statistics-and-results', 'Bài giảng "Research in Dentistry" (AVCN3, lớp DH23RHM01); Giáo trình AVCN3 bản 2.8.0, Bài 6; Bộ câu hỏi ôn tập AVCN3 – lớp DH23RHM01 (500 câu)'),
    (7, 'Dental caries and oral hygiene – Sâu răng, vệ sinh răng miệng, sức khỏe chung', 'Dental-caries-and-oral-hygiene', 'Giáo trình AVCN3 bản 2.8.0, Bài 7 (5 bài báo lớp đã dịch); WHO Oral Health Surveys (2013); Bộ câu hỏi ôn tập AVCN3 – lớp DH23RHM01 (500 câu)'),
    (8, 'Orthodontics – Chỉnh nha', 'Orthodontics', 'Giáo trình AVCN3 bản 2.8.0, Bài 8 (bài báo lớp đã dịch); Bộ câu hỏi ôn tập AVCN3 – lớp DH23RHM01 (500 câu)'),
    (9, 'Periodontics and implants – Nha chu, phẫu thuật, implant', 'Periodontics-and-implants', 'Giáo trình AVCN3 bản 2.8.0, Bài 9 (bài báo lớp đã dịch); Bộ câu hỏi ôn tập AVCN3 – lớp DH23RHM01 (500 câu)'),
    (10, 'Endodontics, prosthodontics and esthetics – Nội nha, phục hình, màu răng', 'Endodontics-prosthodontics-esthetics', 'Giáo trình AVCN3 bản 2.8.0, Bài 10 (bài báo lớp đã dịch); Bộ câu hỏi ôn tập AVCN3 – lớp DH23RHM01 (500 câu)'),
    (11, 'Tổng hợp: viết tắt, trái nghĩa, dạng từ, giới từ', 'Tong-hop', 'Bộ câu hỏi ôn tập AVCN3 – lớp DH23RHM01 (500 câu); Giáo trình AVCN3 bản 2.8.0 (Bảng từ tóm tắt)'),
]

REFS = [
    'Bài giảng "Research in Dentistry" – học phần Anh văn chuyên ngành 3 (Răng Hàm Mặt), lớp DH23RHM01.',
    'Bộ câu hỏi ôn tập Anh văn chuyên ngành 3 (RHM), lớp DH23RHM01 – 500 câu trắc nghiệm.',
    'Ôn Luyện Nha Khoa. Giáo trình Anh văn chuyên ngành 3 (11 bài và Bảng từ tóm tắt), bản 2.8.0, 2026 – biên soạn từ bài giảng và 5 bài báo lớp đã dịch.',
    'Page M.J. và cộng sự. The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. BMJ, 2021; 372: n71.',
    'World Health Organization. Oral Health Surveys: Basic Methods, 5th edition. Geneva: WHO, 2013.',
    'Cambridge Dictionary (dictionary.cambridge.org) – phiên âm và nghĩa thuật ngữ.',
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
.tkt td:last-child{font-weight:700;color:AC}.tkt th{background:#E8E6F5}
.tocp h3{margin-top:18px}.tocp ol{font-size:11.5pt}.tocp .note{font-size:10.5pt;font-style:italic;color:#444;margin-top:10px}
'''.replace('AC', AC)
page = lambda body, title='': f'<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>{E(title)}</title><style>{CSS}</style></head><body>{body}</body></html>'


def run(jobs, name):
    p = f'{OUT}/{name}.json'; json.dump(jobs, open(p, 'w'), ensure_ascii=False)
    subprocess.run(['node', PRINT, p], check=True, cwd=PW, stdout=subprocess.DEVNULL)


from pypdf import PdfReader, PdfWriter
jobs = []
for n, t, slug, src in LESSONS:
    body = open(f'{D}/bai/{n}.html', encoding='utf8').read()
    h = f'{OUT}/bai{n}.html'; open(h, 'w', encoding='utf8').write(page(f'<p class="no">Bài {n}</p><h1>{E(t)}</h1>{body}', t))
    jobs.append({'html': h, 'pdf': f'{OUT}/AVCN3-On-{n:02d}-{slug}.pdf', 'footer': E(f'{BOOK} · Bài {n}. {t}')})
run(jobs, 'jobs')
npg = {n: len(PdfReader(j['pdf']).pages) for (n, *_), j in zip(LESSONS, jobs)}


def toc(start):
    pg = {}; s = start
    for n, *_ in LESSONS: pg[n] = s; s += npg[n]
    rows = ''.join(f'<tr><td class="n">Bài {n}</td><td>{E(t)}</td><td class="s">{E(src)}</td><td class="pg">{pg[n]}</td></tr>' for n, t, _, src in LESSONS)
    refs = ''.join(f'<li>{E(x)}</li>' for x in REFS)
    body = (f'<div class="tocp"><h2>Mục lục</h2><p class="sj">Giáo trình {E(BOOK)} – ôn thi cuối học phần</p>'
            f'<table><thead><tr><th>Bài</th><th>Tên bài</th><th>Nguồn tài liệu biên soạn</th><th style="text-align:right">Trang</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<h3>Tài liệu dùng để biên soạn</h3><ol>{refs}</ol>'
            '<p class="note">Bản ôn thi cuối học phần, viết theo kiểu ôn tập kiến thức: hệ thống lại toàn bộ nội dung mà bộ 500 câu ôn tập của lớp kiểm tra, bám theo 10 bài của giáo trình AVCN3 và bài giảng Research in Dentistry. Mỗi bài gồm bảng trọng tâm, bẫy hay gặp và phần Tự kiểm tra nhanh.')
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
wr.add_metadata({'/Title': 'Giáo trình ' + BOOK + ' – ôn thi cuối học phần', '/Author': 'Ôn Luyện Nha Khoa'})
bp = f'{OUT}/GiaoTrinh-Anh-van-chuyen-nganh-3.pdf'; wr.write(bp)
n = len(PdfReader(bp).pages); assert n == end - 1, (n, end)
print('trang mỗi bài', npg, '| tổng', n, 'trang |', os.path.getsize(bp) // 1024, 'KB')
