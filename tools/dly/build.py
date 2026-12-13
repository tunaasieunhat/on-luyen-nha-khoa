# Giáo trình "Dược lý" (40 bài: 36 bài theo Dược lý học 2007 – ĐH Y Hà Nội + 4 bài ứng dụng Răng Hàm Mặt), form chuẩn 30/11/2026.
#   node shot.js <đường dẫn tuyệt đối>/cover.html out/cover.png out/cover-1x.png   (chạy từ thư mục có playwright)
#   python3 -I build.py   -> out/GiaoTrinh-Duoc-ly.pdf + out/DLY-Bai-NN-*.pdf
import os, sys, json, html, subprocess
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; os.makedirs(OUT, exist_ok=True)
PW = os.environ.get('PW', '/home/claude/work261'); PRINT = os.path.abspath(D + '/../daitu/print.js')
sys.path.insert(0, D)
E = lambda s: html.escape(str(s), quote=False)
AC = '#1F6B4E'; BOOK = 'Dược lý'

LESSONS = [
    (1, 'Đại cương về dược động học', 'Dai-cuong-ve-duoc-dong-hoc',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 1 (tr. 2–24). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (2, 'Đại cương về dược lực học', 'Dai-cuong-ve-duoc-luc-hoc',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 2 (tr. 25–37). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (3, 'Tương tác thuốc', 'Tuong-tac-thuoc',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 3 (tr. 38–44). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (4, 'Đại cương về thuốc tác dụng trên hệ thần kinh thực vật', 'Dai-cuong-ve-thuoc-tac-dung-tren-he-than-kinh-th',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 4 (tr. 45–51). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (5, 'Thuốc tác dụng trên hệ cholinergic', 'Thuoc-tac-dung-tren-he-cholinergic',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 5 (tr. 52–67). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (6, 'Thuốc tác dụng trên hệ adrenergic', 'Thuoc-tac-dung-tren-he-adrenergic',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 6 (tr. 68–87). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (7, 'Thuốc tê', 'Thuoc-te',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 7 (tr. 88–94). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021); Malamed (2020).'),
    (8, 'Thuốc ngủ và rượu', 'Thuoc-ngu-va-ruou',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 8 (tr. 95–102). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (9, 'Thuốc giảm đau loại morphin', 'Thuoc-giam-dau-loai-morphin',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 9 (tr. 103–117). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021); WHO (2019) – giảm đau.'),
    (10, 'Thuốc hạ sốt – giảm đau – chống viêm', 'Thuoc-ha-sot-giam-dau-chong-viem',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 10 (tr. 118–134). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021); Dược thư QG (2022); FDA – cảnh báo NSAID.'),
    (11, 'Thuốc chữa gút', 'Thuoc-chua-gut',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 11 (tr. 135–138). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (12, 'Thuốc an thần kinh và thuốc bình thần', 'Thuoc-an-than-kinh-va-thuoc-binh-than',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 12 (tr. 139–147). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (13, 'Thuốc chữa động kinh', 'Thuoc-chua-dong-kinh',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 13 (tr. 148–153). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (14, 'Thuốc kháng sinh kháng khuẩn', 'Thuoc-khang-sinh-khang-khuan',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 14 (tr. 154–182). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021); Bộ Y tế QĐ 708/QĐ-BYT (2015); WHO AWaRe (2023).'),
    (15, 'Thuốc kháng virus', 'Thuoc-khang-virus',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 15 (tr. 183–190). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021); Bộ Y tế – hướng dẫn HIV (2021).'),
    (16, 'Thuốc kháng nấm', 'Thuoc-khang-nam',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 16 (tr. 191–195). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (17, 'Thuốc chống lao – thuốc điều trị phong', 'Thuoc-chong-lao-thuoc-dieu-tri-phong',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 17 (tr. 196–206). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021); Bộ Y tế – hướng dẫn chẩn đoán, điều trị lao (2020).'),
    (18, 'Thuốc điều trị sốt rét', 'Thuoc-dieu-tri-sot-ret',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 18 (tr. 207–222). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021); Bộ Y tế QĐ 3232/QĐ-BYT (2019).'),
    (19, 'Thuốc chống giun sán', 'Thuoc-chong-giun-san',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 19 (tr. 223–230). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (20, 'Thuốc chống amip – trichomonas', 'Thuoc-chong-amip-trichomonas',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 20 (tr. 231–238). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (21, 'Thuốc sát khuẩn – thuốc tẩy uế', 'Thuoc-sat-khuan-thuoc-tay-ue',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 21 (tr. 239–244). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021); Bộ Y tế – hướng dẫn kiểm soát nhiễm khuẩn (2012); CDC (2003, 2016) – nha khoa.'),
    (22, 'Thuốc trợ tim', 'Thuoc-tro-tim',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 22 (tr. 245–255). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (23, 'Thuốc điều trị cơn đau thắt ngực', 'Thuoc-dieu-tri-con-dau-that-nguc',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 23 (tr. 256–262). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (24, 'Thuốc điều trị tăng huyết áp', 'Thuoc-dieu-tri-tang-huyet-ap',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 24 (tr. 263–276). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021); Hội Tim mạch Việt Nam (2022); ESC/ESH (2023).'),
    (25, 'Thuốc lợi niệu', 'Thuoc-loi-nieu',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 25 (tr. 277–288). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (26, 'Các chất điện giải chính và dịch truyền', 'Cac-chat-dien-giai-chinh-va-dich-truyen',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 26 (tr. 289–303). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (27, 'Thuốc điều chỉnh rối loạn tiêu hóa', 'Thuoc-dieu-chinh-roi-loan-tieu-hoa',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 27 (tr. 304–326). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (28, 'Thuốc điều chỉnh rối loạn hô hấp', 'Thuoc-dieu-chinh-roi-loan-ho-hap',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 28 (tr. 327–341). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (29, 'Thuốc điều trị thiếu máu', 'Thuoc-dieu-tri-thieu-mau',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 29 (tr. 342–350). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (30, 'Thuốc tác dụng trên quá trình đông máu', 'Thuoc-tac-dung-tren-qua-trinh-dong-mau',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 30 (tr. 351–366). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021); ACCP (2012); ADA (2020) – chống đông và thủ thuật nha khoa.'),
    (31, 'Thuốc điều trị rối loạn lipoprotein máu', 'Thuoc-dieu-tri-roi-loan-lipoprotein-mau',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 31 (tr. 367–374). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (32, 'Thuốc hạ glucose máu', 'Thuoc-ha-glucose-mau',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 32 (tr. 375–382). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021); ADA Standards of Care (2024).'),
    (33, 'Histamin và thuốc kháng histamin', 'Histamin-va-thuoc-khang-histamin',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 33 (tr. 383–389). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (34, 'Vitamin', 'Vitamin',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 34 (tr. 390–398). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (35, 'Hormon và thuốc kháng hormon', 'Hormon-va-thuoc-khang-hormon',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 35 (tr. 399–430). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021).'),
    (36, 'Điều trị ngộ độc thuốc cấp tính', 'Dieu-tri-ngo-doc-thuoc-cap-tinh',
     'Dược lý học 2007 (ĐH Y Hà Nội), Bài 36 (tr. 431–440). Đối chiếu: Dược thư quốc gia Việt Nam (2022); Katzung (2021); Bộ Y tế TT 51/2017/TT-BYT – phản vệ.'),
    (37, 'Thuốc tê trong thực hành nha khoa', 'Thuoc-te-trong-thuc-hanh-nha-khoa',
     'Malamed, Handbook of Local Anesthesia (2020); Dược thư quốc gia Việt Nam (2022); ADA – Oral Health Topics: Anesthesia.'),
    (38, 'Kê đơn giảm đau và kháng sinh trong Răng Hàm Mặt', 'Ke-don-giam-dau-va-khang-sinh-trong-Rang-Ham-Mat',
     'Bộ Y tế QĐ 708/QĐ-BYT (2015); ADA (2019, 2021) – kháng sinh và giảm đau trong nha khoa; AHA (2021) – dự phòng viêm nội tâm mạc; Bộ Y tế TT 52/2017/TT-BYT – kê đơn.'),
    (39, 'Dùng thuốc ở người bệnh đặc biệt trong nha khoa', 'Dung-thuoc-o-nguoi-benh-dac-biet-trong-nha-khoa',
     'Dược thư quốc gia Việt Nam (2022); ADA (2020) – chống đông; AAOMS (2022) – hoại tử xương hàm do thuốc; Little and Falace’s Dental Management of the Medically Compromised Patient (2023).'),
    (40, 'Cấp cứu nội khoa tại phòng nha và tác dụng của thuốc trên khoang miệng', 'Cap-cuu-noi-khoa-tai-phong-nha-va-tac-dung-cua-t',
     'Bộ Y tế TT 51/2017/TT-BYT – phản vệ; Malamed, Medical Emergencies in the Dental Office (2015); ADA (2023) – thuốc cấp cứu tại phòng nha.'),
]
REFS = [
    'Bộ môn Dược lý – Trường Đại học Y Hà Nội. Dược lý học (sách dùng cho sinh viên hệ bác sĩ đa khoa). Nhà xuất bản Y học, 2007.',
    'Bộ Y tế. Dược thư quốc gia Việt Nam, xuất bản lần thứ ba. Nhà xuất bản Y học, 2022.',
    'Katzung B.G., Vanderah T.W. Basic and Clinical Pharmacology, 15th edition. McGraw-Hill, 2021.',
    'Brunton L.L., Knollmann B.C. Goodman & Gilman’s The Pharmacological Basis of Therapeutics, 14th edition. McGraw-Hill, 2023.',
    'Malamed S.F. Handbook of Local Anesthesia, 7th edition. Elsevier, 2020.',
    'Malamed S.F. Medical Emergencies in the Dental Office, 7th edition. Elsevier, 2015.',
    'Little J.W., Miller C.S., Rhodus N.L. Little and Falace’s Dental Management of the Medically Compromised Patient, 10th edition. Elsevier, 2023.',
    'Bộ Y tế. Hướng dẫn sử dụng kháng sinh (ban hành kèm Quyết định số 708/QĐ-BYT ngày 02/3/2015).',
    'Bộ Y tế. Thông tư 51/2017/TT-BYT hướng dẫn phòng, chẩn đoán và xử trí phản vệ.',
    'Bộ Y tế. Thông tư 52/2017/TT-BYT quy định về đơn thuốc và kê đơn thuốc hóa dược, sinh phẩm trong điều trị ngoại trú (sửa đổi bởi Thông tư 18/2018/TT-BYT và 04/2022/TT-BYT).',
    'Wilson W.R. và cộng sự. Prevention of Viridans Group Streptococcal Infective Endocarditis: A Scientific Statement From the American Heart Association. Circulation, 2021; 143: e963–e978.',
    'Lockhart P.B. và cộng sự. Evidence-based clinical practice guideline on antibiotic use for the urgent management of pulpal- and periapical-related dental pain and intraoral swelling. JADA, 2019; 150(11): 906–921.',
    'Ruggiero S.L. và cộng sự. American Association of Oral and Maxillofacial Surgeons’ Position Paper on Medication-Related Osteonecrosis of the Jaws – 2022 Update. J Oral Maxillofac Surg, 2022; 80(5): 920–943.',
    'World Health Organization. The WHO AWaRe (Access, Watch, Reserve) antibiotic book. Geneva: WHO, 2022.',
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
    jobs.append({'html': h, 'pdf': f'{OUT}/DLY-Bai-{n:02d}-{slug}.pdf', 'footer': E(f'{BOOK} · Bài {n}. {t}')})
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
            '<p class="note">Giáo trình biên soạn lại để ôn tập thực hành, mang tính tham khảo. Nội dung chính theo giáo trình Dược lý học của Trường Đại học Y Hà Nội (2007), cập nhật theo Dược thư quốc gia Việt Nam và tài liệu quốc tế; mỗi bài có phần ứng dụng cho sinh viên Răng Hàm Mặt, bài 37–40 dành riêng cho thực hành nha khoa. Liều thuốc chỉ để học tập; khi điều trị thật phải theo hướng dẫn hiện hành và tờ hướng dẫn sử dụng của thuốc.')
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
bp = f'{OUT}/GiaoTrinh-Duoc-ly.pdf'; wr.write(bp)
n = len(PdfReader(bp).pages); assert n == end - 1, (n, end)
print('trang mỗi bài', npg, '| tổng', n, 'trang |', os.path.getsize(bp) // 1024, 'KB')
