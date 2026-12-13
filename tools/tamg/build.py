# Giáo trình "Tiếng Anh mất gốc → B2 VSTEP" (40 bài), mục riêng ở menu chính, form giáo trình chuẩn 30/11/2026.
#   node shot.js <đường dẫn tuyệt đối>/cover.html out/cover.png out/cover-1x.png   (chạy từ thư mục có playwright)
#   python3 -I build.py   -> out/GiaoTrinh-Tieng-Anh-mat-goc-B2.pdf + out/TAMG-Bai-NN-*.pdf
import os, sys, json, html, subprocess
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; os.makedirs(OUT, exist_ok=True)
PW = os.environ.get('PW', '/home/claude/work261'); PRINT = os.path.abspath(D + '/../daitu/print.js')
sys.path.insert(0, D)
E = lambda s: html.escape(str(s), quote=False)
AC = '#24529C'; BOOK = 'Tiếng Anh mất gốc → B2'

G = 'Murphy, English Grammar in Use (2019); Swan, Practical English Usage (2016)'
HIEU = 'Học tiếng Anh từ con số 0 – Phạm Trọng Hiếu'
MP = 'Ngữ pháp tiếng Anh trọn đời – Vũ Thị Mai Phương'
HL = 'Lấp lỗ hổng tiếng Anh – Hồng Lê'
VS = 'Định dạng đề VSTEP.3-5 (QĐ 729/QĐ-BGDĐT, 2015; ĐHNN – ĐHQGHN)'
LESSONS = [
    (1, 'Lộ trình từ mất gốc đến B2 VSTEP', 'Lo-trinh-tu-mat-goc-den-B2', f'{VS}; TT 01/2014/TT-BGDĐT (Khung 6 bậc); Lộ trình tự học lại tiếng Anh – Wiser English.'),
    (2, 'Phát âm 1: Bảng phiên âm IPA và nguyên âm', 'Phat-am-1-IPA-nguyen-am', f'Roach, English Phonetics and Phonology (2009); Cambridge Dictionary; {HL}.'),
    (3, 'Phát âm 2: Phụ âm, âm cuối, đuôi -s/-es và -ed', 'Phat-am-2-phu-am-am-cuoi', f'Roach (2009); Hancock, English Pronunciation in Use (2012); {HL}.'),
    (4, 'Phát âm 3: Trọng âm, nối âm và ngữ điệu', 'Phat-am-3-trong-am-noi-am', f'Roach (2009); Hancock (2012); {MP}.'),
    (5, 'Từ loại và cấu trúc câu cơ bản', 'Tu-loai-va-cau-truc-cau', f'{G}; {HIEU}.'),
    (6, 'Danh từ: đếm được, không đếm được, số nhiều và sở hữu cách', 'Danh-tu', f'{G}; {HIEU} (Bài 1).'),
    (7, 'Đại từ, tính từ sở hữu và đại từ phản thân', 'Dai-tu', f'{G}; {HIEU} (Bài 1).'),
    (8, 'Mạo từ và lượng từ', 'Mao-tu-va-luong-tu', f'{G}; {HIEU} (Bài 2); {MP}.'),
    (9, 'Động từ to be và cấu trúc There is / There are', 'To-be-va-There-is', f'{G}; {HIEU}.'),
    (10, 'Thì hiện tại đơn', 'Hien-tai-don', f'{G}; {HIEU} (Bài 7); {MP}.'),
    (11, 'Thì hiện tại tiếp diễn', 'Hien-tai-tiep-dien', f'{G}; {HIEU} (Bài 7); {MP}.'),
    (12, 'Thì quá khứ đơn và động từ bất quy tắc', 'Qua-khu-don', f'{G}; {HIEU}; {MP}.'),
    (13, 'Quá khứ tiếp diễn và used to', 'Qua-khu-tiep-dien-used-to', f'{G}; {MP}.'),
    (14, 'Thì hiện tại hoàn thành', 'Hien-tai-hoan-thanh', f'{G}; {MP}.'),
    (15, 'Quá khứ hoàn thành và phối hợp các thì quá khứ', 'Qua-khu-hoan-thanh', f'{G}; {MP}.'),
    (16, 'Diễn tả tương lai', 'Dien-ta-tuong-lai', f'{G}; {MP}.'),
    (17, 'Tổng ôn các thì và hòa hợp chủ ngữ – động từ', 'Tong-on-cac-thi', f'{G}; {HIEU} (Bài 31); {MP}.'),
    (18, 'Động từ khuyết thiếu', 'Dong-tu-khuyet-thieu', f'{G}; {MP}.'),
    (19, 'Tính từ, trạng từ và so sánh', 'Tinh-tu-trang-tu-so-sanh', f'{G}; {MP}.'),
    (20, 'Giới từ', 'Gioi-tu', f'{G}; {MP}; Cambridge Dictionary.'),
    (21, 'Danh động từ (V-ing) và động từ nguyên mẫu (to V)', 'V-ing-va-to-V', f'{G}; {MP}.'),
    (22, 'Câu bị động', 'Cau-bi-dong', f'{G}; {MP}.'),
    (23, 'Câu điều kiện và câu ước', 'Cau-dieu-kien-cau-uoc', f'{G}; {MP}.'),
    (24, 'Mệnh đề quan hệ', 'Menh-de-quan-he', f'{G}; {MP}.'),
    (25, 'Câu tường thuật (câu gián tiếp)', 'Cau-tuong-thuat', f'{G}; {MP}.'),
    (26, 'Liên từ, mệnh đề trạng ngữ và từ nối', 'Lien-tu-tu-noi', f'{G}; {MP}.'),
    (27, 'Câu hỏi, câu hỏi đuôi và đảo ngữ cơ bản', 'Cau-hoi-dao-ngu', f'{G}; {MP}.'),
    (28, 'Cấu tạo từ: tiền tố, hậu tố và họ từ', 'Cau-tao-tu', f'McCarthy & O’Dell, English Vocabulary in Use (2017); {MP}.'),
    (29, 'Từ vựng chủ đề 1: Bản thân, gia đình, nhà cửa, sở thích', 'Tu-vung-ban-than-gia-dinh', 'Oxford 3000/5000 (2019); McCarthy & O’Dell (2017); 3000 từ vựng tiếng Anh thông dụng.'),
    (30, 'Từ vựng chủ đề 2: Học tập, công việc, công nghệ', 'Tu-vung-hoc-tap-cong-viec', 'Oxford 3000/5000 (2019); McCarthy & O’Dell (2017); 3000 từ vựng tiếng Anh thông dụng.'),
    (31, 'Từ vựng chủ đề 3: Sức khỏe, môi trường, du lịch, xã hội', 'Tu-vung-suc-khoe-moi-truong', 'Oxford 3000/5000 (2019); McCarthy & O’Dell (2017); 3000 từ vựng tiếng Anh thông dụng.'),
    (32, 'Collocation và cụm động từ thông dụng', 'Collocation-cum-dong-tu', f'McCarthy & O’Dell, English Collocations in Use (2017); Oxford Collocations Dictionary (2009); {MP}.'),
    (33, 'Luyện nghe 1: Nghe thông báo, hướng dẫn ngắn', 'Luyen-nghe-1', f'{VS}; Đề thi mẫu VSTEP – Trung tâm Khảo thí ĐHNN – ĐHQGHN.'),
    (34, 'Luyện nghe 2: Hội thoại dài và bài giảng', 'Luyen-nghe-2', f'{VS}; Đề thi mẫu VSTEP – Trung tâm Khảo thí ĐHNN – ĐHQGHN.'),
    (35, 'Luyện đọc 1: Đọc lướt, đọc tìm chi tiết, đoán nghĩa từ', 'Luyen-doc-1', f'{VS}; Đề thi mẫu VSTEP – ĐHNN – ĐHQGHN.'),
    (36, 'Luyện đọc 2: Ý chính, suy luận, thái độ, quy chiếu', 'Luyen-doc-2', f'{VS}; Đề thi mẫu VSTEP – ĐHNN – ĐHQGHN.'),
    (37, 'Viết 1: Viết thư, email (Task 1)', 'Viet-1-thu-email', f'{VS}; Tiêu chí chấm Viết VSTEP.'),
    (38, 'Viết 2: Viết bài luận (Task 2)', 'Viet-2-bai-luan', f'{VS}; Tiêu chí chấm Viết VSTEP.'),
    (39, 'Nói: Ba phần thi Speaking', 'Noi-ba-phan-thi', f'{VS}; Tiêu chí chấm Nói VSTEP.'),
    (40, 'Đề luyện tổng hợp và kế hoạch ôn thi 8 tuần', 'De-luyen-tong-hop', f'{VS}; tổng hợp các bài 1–39.'),
]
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
    jobs.append({'html': h, 'pdf': f'{OUT}/TAMG-Bai-{n:02d}-{slug}.pdf', 'footer': E(f'{BOOK} · Bài {n}. {t}')})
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
            '<p class="note">Giáo trình biên soạn lại, mang tính tham khảo, dành cho người học lại tiếng Anh từ đầu với mục tiêu đạt bậc 4 (B2) theo định dạng VSTEP. Đi theo thứ tự: phát âm → ngữ pháp nền → từ vựng theo chủ đề → 4 kỹ năng thi. Mỗi bài có giải thích bằng tiếng Việt, ví dụ song ngữ, lỗi hay gặp, mẹo làm bài VSTEP, bài tập và đáp án. Định dạng đề thi có thể được đơn vị tổ chức điều chỉnh; luôn xem thông báo mới nhất của nơi dự thi.')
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
