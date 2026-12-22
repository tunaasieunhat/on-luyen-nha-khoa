# Giáo trình "Tai Mũi Họng thực hành" (10 bài) theo form chuẩn 30/11/2026:
# bìa phong cách bộ giáo trình (không tiêu đề phụ), mục lục = tên bài + nguồn biên soạn, nội dung = tên bài + bài, Times New Roman.
# Bản 8/12/2026: bài 2–10 viết lại theo hướng bệnh học – Đặc điểm bệnh, Lâm sàng, Chẩn đoán sơ bộ, Chẩn đoán phân biệt, Cận lâm sàng, Điều trị (bài 1 giữ dạng kỹ năng khám).
#   node shot.js cover.html out/cover.png out/cover-1x.png      (chạy từ thư mục có playwright)
#   python3 -I build.py                                          -> out/GiaoTrinh-Tai-Mui-Hong-thuc-hanh.pdf + out/TMHTH-Bai-0N-*.pdf
import os, sys, json, html, subprocess
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; os.makedirs(OUT, exist_ok=True)
PW = os.environ.get('PW', '/home/claude/work261'); PRINT = os.path.abspath(D + '/../daitu/print.js')
sys.path.insert(0, D)
E = lambda s: html.escape(str(s), quote=False)
AC = '#1F4E79'; BOOK = 'Tai Mũi Họng thực hành'

LESSONS = [
    (1, 'Cách khám Tai Mũi Họng', 'Cach-kham-Tai-Mui-Hong',
     'Bài giảng bộ môn: Kỹ năng hỏi – khám lâm sàng cơ bản Tai Mũi Họng; Liên quan giữa TMH và các chuyên khoa; Nghe kém. Đối chiếu: Bộ Y tế QĐ 5643/QĐ-BYT (2015); WHO, World report on hearing (2021).'),
    (2, 'Các hội chứng trong Tai Mũi Họng', 'Cac-hoi-chung-trong-Tai-Mui-Hong',
     'Bài giảng bộ môn: Các hội chứng trong Tai Mũi Họng; Các vấn đề lâm sàng Tai Mũi Họng; Liên quan giữa TMH và các chuyên khoa; Nghe kém. Đối chiếu: Bộ Y tế QĐ 5643/QĐ-BYT (2015) – các bài chóng mặt, ù tai, điếc đột ngột, ngạt mũi, rối loạn giọng.'),
    (3, 'Viêm amidan', 'Viem-amidan',
     'Bài giảng bộ môn: Viêm amidan – VA, cách chăm sóc (BS.CKII Hồ Lê Hoài Nhân); Viêm họng đặc hiệu. Đối chiếu: Bộ Y tế QĐ 5643/QĐ-BYT (2015) – Viêm amidan cấp và mạn tính; IDSA (2012); AAO-HNS (2019).'),
    (4, 'Viêm VA', 'Viem-VA',
     'Bài giảng bộ môn: Viêm amidan – VA, cách chăm sóc (BS.CKII Hồ Lê Hoài Nhân); Liên quan giữa TMH và các chuyên khoa; Viêm tai giữa. Đối chiếu: Bộ Y tế QĐ 5643/QĐ-BYT (2015) – Viêm V.A cấp và mạn tính.'),
    (5, 'Viêm họng', 'Viem-hong',
     'Bài giảng bộ môn: Viêm họng đặc hiệu; Các vấn đề lâm sàng Tai Mũi Họng (đau họng). Đối chiếu: Bộ Y tế QĐ 5643/QĐ-BYT (2015) – Viêm họng cấp, mạn tính; WHO, hướng dẫn xử trí bạch hầu.'),
    (6, 'Viêm mũi xoang', 'Viem-mui-xoang',
     'Bài giảng bộ môn: Viêm mũi xoang; Viêm mũi xoang trẻ em (BS. Hồ Lê Hoài Nhân). Đối chiếu: Bộ Y tế QĐ 5643/QĐ-BYT (2015); EPOS (2020); AAO-HNS (2015); AAP (2013).'),
    (7, 'Viêm tai giữa', 'Viem-tai-giua',
     'Bài giảng bộ môn: Viêm tai giữa; Viêm tai giữa cấp (BS. Hồ Lê Hoài Nhân); Nghe kém. Đối chiếu: Bộ Y tế QĐ 5643/QĐ-BYT (2015); AAP (2013); AAO-HNS (2016).'),
    (8, 'Chảy máu mũi', 'Chay-mau-mui',
     'Bài giảng bộ môn: Chảy máu mũi (ThS.BS. Lê Thiện Chí, BV Tai Mũi Họng Cần Thơ). Đối chiếu: AAO-HNS, Clinical practice guideline: Nosebleed (2020).'),
    (9, 'Khó thở thanh quản', 'Kho-tho-thanh-quan',
     'Bài giảng bộ môn: Chấn thương thanh quản; Các hội chứng trong Tai Mũi Họng (khó thở thanh quản). Đối chiếu: Bộ Y tế QĐ 5643/QĐ-BYT (2015) – Viêm thanh quản cấp, Viêm thanh quản cấp hạ thanh môn, Viêm phù nề thanh thiệt cấp, Mềm sụn thanh quản.'),
    (10, 'Dị vật đường ăn – Dị vật đường thở', 'Di-vat-duong-an-Di-vat-duong-tho',
     'Bài giảng bộ môn: Dị vật đường thở; Dị vật đường ăn; Dị vật đường ăn (BV Tai Mũi Họng TP Cần Thơ). Đối chiếu: Bộ Y tế QĐ 5643/QĐ-BYT (2015) – Dị vật đường thở, Dị vật đường ăn; AHA (2020) – xử trí hóc dị vật; NCPC – hướng dẫn xử trí nuốt pin cúc áo.'),
]
REFS = [
    'Bộ môn Tai Mũi Họng. Bài giảng: Liên quan giữa Tai Mũi Họng và các chuyên khoa; Chảy máu mũi; Viêm mũi xoang; Viêm tai giữa; Nghe kém; Viêm họng đặc hiệu; Chấn thương thanh quản (tài liệu giảng dạy, 7 bài).',
    'Bộ môn Tai Mũi Họng. Bài giảng bổ sung (12/2026): Kỹ năng hỏi – khám lâm sàng cơ bản Tai Mũi Họng; Các hội chứng trong Tai Mũi Họng; Các vấn đề lâm sàng Tai Mũi Họng; Viêm amidan – VA, cách chăm sóc; Viêm mũi xoang trẻ em; Viêm tai giữa cấp; Chảy máu mũi (BV Tai Mũi Họng Cần Thơ); Dị vật đường thở; Dị vật đường ăn (2 bài).',
    'Wald E.R. và cộng sự. Clinical Practice Guideline for the Diagnosis and Management of Acute Bacterial Sinusitis in Children Aged 1 to 18 Years. Pediatrics, 2013; 132(1): e262–e280.',
    'Bộ Y tế. Hướng dẫn chẩn đoán và điều trị một số bệnh về tai mũi họng (ban hành kèm Quyết định số 5643/QĐ-BYT ngày 31/12/2015). Nhà xuất bản Y học.',
    'Tunkel D.E. và cộng sự. Clinical Practice Guideline: Nosebleed (Epistaxis). Otolaryngology–Head and Neck Surgery, 2020; 162(1S): S1–S38.',
    'Mitchell R.B. và cộng sự. Clinical Practice Guideline: Tonsillectomy in Children (Update). Otolaryngology–Head and Neck Surgery, 2019; 160(1S): S1–S42.',
    'Shulman S.T. và cộng sự. Clinical Practice Guideline for the Diagnosis and Management of Group A Streptococcal Pharyngitis: 2012 Update by the Infectious Diseases Society of America. Clinical Infectious Diseases, 2012; 55(10): e86–e102.',
    'Lieberthal A.S. và cộng sự. The Diagnosis and Management of Acute Otitis Media. Pediatrics, 2013; 131(3): e964–e999.',
    'Rosenfeld R.M. và cộng sự. Clinical Practice Guideline: Otitis Media with Effusion (Update). Otolaryngology–Head and Neck Surgery, 2016; 154(1S): S1–S41.',
    'Rosenfeld R.M. và cộng sự. Clinical Practice Guideline (Update): Adult Sinusitis. Otolaryngology–Head and Neck Surgery, 2015; 152(2S): S1–S39.',
    'Fokkens W.J. và cộng sự. European Position Paper on Rhinosinusitis and Nasal Polyps 2020 (EPOS 2020). Rhinology, 2020; 58(Suppl S29): 1–464.',
    'World Health Organization. World report on hearing. Geneva: WHO, 2021.',
    'American Heart Association. 2020 Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care (phần xử trí tắc nghẽn đường thở do dị vật).',
    'National Capital Poison Center (Hoa Kỳ). Button Battery Ingestion Triage and Treatment Guideline.',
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
    jobs.append({'html': h, 'pdf': f'{OUT}/TMHTH-Bai-{n:02d}-{slug}.pdf', 'footer': E(f'{BOOK} · Bài {n}. {t}')})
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
            '<p class="note">Giáo trình biên soạn để ôn tập thực hành, mang tính tham khảo. Nội dung dựa trên bài giảng của bộ môn Tai Mũi Họng và hướng dẫn chẩn đoán, điều trị của Bộ Y tế; '
            'những điểm mới được đối chiếu với các hướng dẫn quốc tế hiện hành và ghi rõ trong bài. Liều thuốc và phác đồ chỉ để học tập; khi điều trị thật phải theo chẩn đoán và phác đồ của cơ sở điều trị.</p></div>')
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
bp = f'{OUT}/GiaoTrinh-Tai-Mui-Hong-thuc-hanh.pdf'; wr.write(bp)
n = len(PdfReader(bp).pages); assert n == end - 1, (n, end)
print('trang mỗi bài', npg, '| tổng', n, 'trang |', os.path.getsize(bp) // 1024, 'KB')
