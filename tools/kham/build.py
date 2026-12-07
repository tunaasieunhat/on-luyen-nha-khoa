# Giáo trình "Khám ngoài mặt và trong miệng" (9 bài, tự biên soạn từ nguồn mở + tài liệu chủ dự án gửi) theo form chuẩn 30/11/2026:
# bìa phong cách bộ giáo trình (không tiêu đề phụ), mục lục = tên bài + nguồn biên soạn, nội dung = tên bài + bài, Times New Roman.
#   node shot.js cover.html out/cover.png out/cover-1x.png      (chạy từ thư mục có playwright)
#   python3 -I build.py                                          -> out/GiaoTrinh-Kham-ngoai-mat-trong-mieng.pdf + out/KHAM-Bai-0N-*.pdf
import os, sys, json, html, subprocess
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; os.makedirs(OUT, exist_ok=True)
PW = os.environ.get('PW', '/home/claude/work261'); PRINT = os.path.abspath(D + '/../daitu/print.js')
sys.path.insert(0, D)
E = lambda s: html.escape(str(s), quote=False)
AC = '#0E5E6F'; BOOK = 'Khám ngoài mặt và trong miệng'

LESSONS = [
    (1, 'Đại cương và trình tự khám răng hàm mặt', 'Dai-cuong-va-trinh-tu-kham',
     'Bài giảng Bộ môn Bệnh học miệng ĐHYD TP.HCM (Khám ngoài mặt và trong miệng); FGDP(UK) 2016; Burgess K. (ĐH Toronto); MSD Manual.'),
    (2, 'Hỏi bệnh và khám tổng quát', 'Hoi-benh-va-kham-tong-quat',
     'Bài giảng Bộ môn Bệnh học miệng ĐHYD TP.HCM; FGDP(UK) 2016; SDCEP 2011; MSD Manual; Burgess K. (ĐH Toronto).'),
    (3, 'Khám ngoài mặt: mặt, da, môi, thần kinh', 'Kham-ngoai-mat',
     'Bài giảng Bộ môn Bệnh học miệng ĐHYD TP.HCM; Al-Helou N. (BDJ Team 2021); SDCEP 2011; Burgess K. (ĐH Toronto).'),
    (4, 'Khám hạch vùng đầu cổ và tuyến nước bọt', 'Kham-hach-va-tuyen-nuoc-bot',
     'Burgess K. (ĐH Toronto); Bài giảng Bộ môn Bệnh học miệng ĐHYD TP.HCM; Al-Helou N. (BDJ Team 2021); Neville và cs. (2015).'),
    (5, 'Khám khớp thái dương hàm và cơ nhai', 'Kham-khop-thai-duong-ham-va-co-nhai',
     'Bài giảng Bộ môn Bệnh học miệng ĐHYD TP.HCM; MSD Manual; SDCEP 2011; Burgess K. (ĐH Toronto).'),
    (6, 'Khám mô mềm trong miệng', 'Kham-mo-mem-trong-mieng',
     'Burgess K. (ĐH Toronto); Bài giảng "Khám trong miệng" – Bộ môn Bệnh học miệng ĐHYD TP.HCM; Al-Helou N. (BDJ Team 2021); MSD Manual.'),
    (7, 'Biến đổi bình thường, nhiễm sắc và mô tả tổn thương niêm mạc', 'Bien-doi-binh-thuong-va-mo-ta-ton-thuong',
     'Neville và cs. (2015); Odell (Cawson, 2017); Feller và cs. (2014); Mangold và cs. (2016); Burgess K. (ĐH Toronto); Al-Helou N. (BDJ Team 2021).'),
    (8, 'Khám răng, nha chu và khớp cắn', 'Kham-rang-nha-chu-va-khop-can',
     'WHO, Oral Health Surveys – Basic Methods (2013); SDCEP 2011; FDI/ISO 3950; ICDAS; Rotstein & Ingle (2019); Bài giảng Bộ môn Bệnh học miệng ĐHYD TP.HCM.'),
    (9, 'Phương tiện hỗ trợ chẩn đoán và bệnh án răng hàm mặt', 'Phuong-tien-ho-tro-chan-doan-va-benh-an',
     'Patton và cs. (JADA 2008); Epstein & Güneri (2009); Farah và cs. (2012); Poh và cs. (2006); Sciubba (1999); Kujan và cs. (2006); Nitzan & Kauffman (1999); SDCEP 2011; FGDP(UK) 2016.'),
]
REFS = [
    'Bộ môn Bệnh học miệng, Khoa Răng Hàm Mặt, Đại học Y Dược TP. Hồ Chí Minh. Bài giảng: Khám ngoài mặt và trong miệng; Khám trong miệng (BS. Nguyễn Thị Hồng).',
    'Burgess K. Extraoral and Intraoral Soft Tissue Examination. Dental Patient Education, Faculty of Dentistry, University of Toronto.',
    'Faculty of General Dental Practice (UK). Clinical Examination and Record-Keeping: Good Practice Guidelines. 3rd ed. London: FGDP(UK), 2016.',
    'Al-Helou N. The extra oral and intra oral examination. BDJ Team, 2021; 8: 18–21.',
    'Scottish Dental Clinical Effectiveness Programme (SDCEP). Oral Health Assessment and Review: Dental Clinical Guidance. Dundee: SDCEP, 2011.',
    'World Health Organization. Oral Health Surveys: Basic Methods. 5th ed. Geneva: WHO, 2013.',
    'Cẩm nang MSD (bản tiếng Việt dành cho chuyên gia). Đánh giá bệnh nhân nha khoa; Tổng quan về rối loạn khớp thái dương hàm.',
    'Neville BW, Damm DD, Allen CM, Chi AC. Oral and Maxillofacial Pathology. 4th ed. Elsevier, 2015.',
    'Odell EW. Cawson’s Essentials of Oral Pathology and Oral Medicine. 9th ed. Elsevier, 2017.',
    'Feller L, Masilana A, Khammissa RAG, et al. Melanin: the biophysiology of oral melanocytes and physiological oral pigmentation. Head Face Med. 2014; 10: 8.',
    'Mangold AR, Torgerson RR, Rogers RS. Diseases of the tongue. Clin Dermatol. 2016; 34(4): 458–469.',
    'Patton LL, Epstein JB, Kerr AR. Adjunctive techniques for oral cancer examination and lesion diagnosis: a systematic review of the literature. J Am Dent Assoc. 2008; 139: 896–905.',
    'Epstein JB, Güneri P. The adjunctive role of toluidine blue in detection of oral premalignant and malignant lesions. Curr Opin Otolaryngol Head Neck Surg. 2009; 17(2): 79–87.',
    'Farah CS, McIntosh L, Georgiou A, McCullough MJ. Efficacy of tissue autofluorescence imaging (VELScope) in the visualization of oral mucosal lesions. Head Neck. 2012; 34(6): 856–862.',
    'Poh CF, Zhang L, Anderson DW, et al. Fluorescence visualization detection of field alterations in tumor margins of oral cancer patients. Clin Cancer Res. 2006; 12(22): 6716–6722.',
    'Sciubba JJ. Improving detection of precancerous and cancerous oral lesions: computer-assisted analysis of the oral brush biopsy. J Am Dent Assoc. 1999; 130(10): 1445–1457.',
    'Kujan O, Desai M, Sargent A, et al. Potential applications of oral brush cytology with liquid-based technology: results from a cohort of normal oral mucosa. Oral Oncol. 2006; 42: 810–818.',
    'Nitzan Y, Kauffman M. Endogenous porphyrin production in bacteria by δ-aminolaevulinic acid and subsequent bacterial photoeradication. Lasers Med Sci. 1999; 14: 269–277.',
    'Rotstein I, Ingle JI. Ingle’s Endodontics. 7th ed. PMPH USA, 2019.',
    'International Organization for Standardization. ISO 3950: Dentistry – Designation system for teeth and areas of the oral cavity (hệ thống ký hiệu răng FDI).',
    'Ismail AI, Sohn W, Tellez M, et al. The International Caries Detection and Assessment System (ICDAS). Community Dent Oral Epidemiol. 2007; 35: 170–178.',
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
th{background:#ECECEC;font-weight:700}tr{break-inside:avoid}tr:first-child{break-after:avoid}
li table{margin:4px 0}
.bk{font-size:10.5pt;line-height:1.3}.bk td,.bk th{padding:1.5px 6px}
sub,sup{line-height:0}
.vw-src{font-size:10.5pt;font-style:italic;color:#444;margin:2px 0 6px}
.tocp h2{font-size:22pt;color:AC;margin:0 0 4px;text-align:left}.tocp .sj{font-size:13pt;margin:0 0 12px;color:#444}
.tocp table{font-size:11.5pt}.tocp td.n{white-space:nowrap;font-weight:700}.tocp td.pg{text-align:right;white-space:nowrap}.tocp td.s{font-size:10.5pt;color:#333}
.th-fig{margin:10px auto 12px;text-align:center;break-inside:avoid}.th-fig svg{max-width:100%;height:auto}.th-fig figcaption{font-size:10.5pt;font-style:italic;color:#333;margin-top:4px;text-align:center}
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
    jobs.append({'html': h, 'pdf': f'{OUT}/KHAM-Bai-{n:02d}-{slug}.pdf', 'footer': E(f'{BOOK} · Bài {n}. {t}')})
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
            '<p class="note">Giáo trình biên soạn để ôn tập, mang tính tham khảo. Nội dung tổng hợp từ bài giảng của Bộ môn Bệnh học miệng (ĐHYD TP.HCM), các hướng dẫn khám và ghi hồ sơ của FGDP(UK), SDCEP, WHO, tài liệu của Khoa Răng Hàm Mặt Đại học Toronto, '
            'các sách bệnh học miệng và các bài báo về phương tiện hỗ trợ chẩn đoán. Hình minh họa là sơ đồ tự vẽ. Các giá trị bình thường mang tính tham khảo; khi thực hành phải theo hướng dẫn của cơ sở đào tạo và điều trị.</p></div>')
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
bp = f'{OUT}/GiaoTrinh-Kham-ngoai-mat-trong-mieng.pdf'; wr.write(bp)
n = len(PdfReader(bp).pages); assert n == end - 1, (n, end)
print('trang mỗi bài', npg, '| tổng', n, 'trang |', os.path.getsize(bp) // 1024, 'KB')
