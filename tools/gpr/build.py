# Giáo trình "Giải phẫu răng" (13 bài) theo form chuẩn 30/11/2026:
# bìa phong cách bộ giáo trình (không tiêu đề phụ), mục lục = tên bài + nguồn biên soạn, nội dung = tên bài + bài, Times New Roman.
#   node shot.js cover.html out/cover.png out/cover-1x.png      (chạy từ thư mục có playwright)
#   python3 -I build.py                                          -> out/GiaoTrinh-Giai-phau-rang.pdf + out/GPR-Bai-0N-*.pdf
import os, sys, json, html, subprocess
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; os.makedirs(OUT, exist_ok=True)
PW = os.environ.get('PW', '/home/claude/work261'); PRINT = os.path.abspath(D + '/../daitu/print.js')
sys.path.insert(0, D)
E = lambda s: html.escape(str(s), quote=False)
AC = '#17594F'; BOOK = 'Giải phẫu răng'

LESSONS = [
    (1, 'Bài mở đầu: đại cương giải phẫu răng', 'Bai-mo-dau', 'Giải phẫu răng (Hoàng Tử Hùng, 2006): Bài mở đầu, tr. 17–25. Đối chiếu: FDI/ISO 3950 (hệ thống ký hiệu răng).'),
    (2, 'Thuật ngữ giải phẫu răng', 'Thuat-ngu', 'Giải phẫu răng (2006): Thuật ngữ, tr. 26–33. Đối chiếu: Wheeler’s Dental Anatomy (2020), chương 1.'),
    (3, 'Đặc điểm chung về hình thái răng', 'Dac-diem-chung-hinh-thai-rang', 'Giải phẫu răng (2006): Đặc điểm chung về hình thái răng, tr. 35–40.'),
    (4, 'Cung răng và hệ thống môi – má – lưỡi', 'Cung-rang-he-thong-moi-ma-luoi', 'Giải phẫu răng (2006): Cung răng và hệ thống môi – má – lưỡi, tr. 41–51. Đối chiếu: Wheeler (2020), chương 16.'),
    (5, 'Đặc điểm mặt nhai răng sau, tư thế lồng múi', 'Mat-nhai-rang-sau-tu-the-long-mui', 'Giải phẫu răng (2006): Đặc điểm mặt nhai răng sau, tư thế lồng múi, tr. 52–61.'),
    (6, 'Những yếu tố hình thái tự bảo vệ của bộ răng', 'Yeu-to-hinh-thai-tu-bao-ve', 'Giải phẫu răng (2006): Những yếu tố hình thái tự bảo vệ, tr. 62–75. Đối chiếu: Wheeler (2020), chương 5.'),
    (7, 'Nhóm răng cửa', 'Nhom-rang-cua', 'Giải phẫu răng (2006): Răng cửa trên, Răng cửa dưới, tr. 77–102. Đối chiếu: Wheeler (2020), chương 6–7.'),
    (8, 'Nhóm răng nanh', 'Nhom-rang-nanh', 'Giải phẫu răng (2006): Răng nanh trên, Răng nanh dưới, tr. 103–116. Đối chiếu: Wheeler (2020), chương 8.'),
    (9, 'Nhóm răng cối nhỏ', 'Nhom-rang-coi-nho', 'Giải phẫu răng (2006): Răng cối nhỏ trên, Răng cối nhỏ dưới, tr. 117–143. Đối chiếu: Wheeler (2020), chương 9–10.'),
    (10, 'Răng cối lớn trên', 'Rang-coi-lon-tren', 'Giải phẫu răng (2006): Nhóm răng cối lớn, Răng cối lớn trên, tr. 144–164. Đối chiếu: Wheeler (2020), chương 11.'),
    (11, 'Răng cối lớn dưới', 'Rang-coi-lon-duoi', 'Giải phẫu răng (2006): Răng cối lớn dưới, tr. 165–182. Đối chiếu: Wheeler (2020), chương 12.'),
    (12, 'Bộ răng sữa', 'Bo-rang-sua', 'Giải phẫu răng (2006): Bộ răng sữa, tr. 184–193. Đối chiếu: Wheeler (2020), chương 2–3.'),
    (13, 'Giải phẫu mô tả răng sữa', 'Giai-phau-mo-ta-rang-sua', 'Giải phẫu răng (2006): Giải phẫu mô tả răng sữa, tr. 194–208. Đối chiếu: Wheeler (2020), chương 3.'),
    (14, 'Đại cương giải phẫu so sánh răng', 'Giai-phau-so-sanh', 'Giải phẫu răng (2006): Sinh giới; Bài mở đầu về giải phẫu so sánh răng, tr. 209–224. Đối chiếu: Ungar, Mammal Teeth (2010); Hillson, Teeth (2005).'),
    (15, 'Bộ răng một số đại diện động vật', 'Bo-rang-dong-vat', 'Giải phẫu răng (2006): Đặc điểm bộ răng của một số đại diện động vật, tr. 225–260. Đối chiếu: Ungar (2010).'),
    (16, 'Răng động vật bộ Linh trưởng', 'Rang-linh-truong', 'Giải phẫu răng (2006): Răng của động vật bộ Linh trưởng, Bảng 5.1, tr. 261–276. Đối chiếu: Hillson (2005).'),
    (17, 'Hệ thống bám dính và sự thay răng', 'Bam-dinh-thay-rang', 'Giải phẫu răng (2006): Giải phẫu so sánh hệ thống bám dính và sự thay răng, tr. 277–285.'),
    (18, 'Tiến hóa vùng đầu – mặt – răng', 'Tien-hoa-dau-mat-rang', 'Giải phẫu răng (2006): Giải phẫu tiến hóa vùng đầu – mặt – răng; Đặc điểm tiến hóa, tr. 286–315. Đối chiếu: Hillson (2005).'),
    (19, 'Nhân học răng', 'Nhan-hoc-rang', 'Giải phẫu răng (2006): Nhân học răng, tr. 316–322. Đối chiếu: Scott & Turner, The Anthropology of Modern Human Teeth.'),
    (20, 'Thực hành: kích thước răng, vẽ răng, điêu khắc thạch cao', 'Thuc-hanh-ve-dieu-khac-thach-cao', 'Giải phẫu răng (2006): Phần thứ sáu – Bài mở đầu, Bảng 6-1…6-4; Thực tập vẽ răng; Điêu khắc răng bằng thạch cao, tr. 323–362.'),
    (21, 'Thực hành: điêu khắc răng bằng phương pháp thêm sáp', 'Thuc-hanh-dieu-khac-sap', 'Giải phẫu răng (2006): Điêu khắc răng bằng phương pháp thêm sáp (Payne, Thomas), tr. 363–379. Đối chiếu: Wheeler (2020).'),
]
REFS = [
    'Hoàng Tử Hùng (chủ biên). Giải phẫu răng (xuất bản lần thứ hai, có sửa chữa bổ sung). Bộ môn Nha khoa Cơ sở, Khoa Răng Hàm Mặt, Đại học Y Dược TP. Hồ Chí Minh. Nhà xuất bản Y học, chi nhánh TP. Hồ Chí Minh, 2006.',
    'Nelson S.J. Wheeler’s Dental Anatomy, Physiology and Occlusion, 11th edition. St. Louis: Elsevier, 2020.',
    'Scheid R.C., Weiss G. Woelfel’s Dental Anatomy, 9th edition. Philadelphia: Wolters Kluwer, 2017.',
    'Ungar P.S. Mammal Teeth: Origin, Evolution, and Diversity. Baltimore: Johns Hopkins University Press, 2010.',
    'Hillson S. Teeth, 2nd edition (Cambridge Manuals in Archaeology). Cambridge University Press, 2005.',
    'Scott G.R., Turner C.G. II. The Anthropology of Modern Human Teeth: Dental Morphology and Its Variation in Recent Human Populations. Cambridge University Press, 1997.',
    'International Organization for Standardization. ISO 3950: Dentistry – Designation system for teeth and areas of the oral cavity (hệ thống ký hiệu hai chữ số của FDI).',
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

SCAN = '/home/claude/gpr/fig3s'
SFIG = json.load(open('/home/claude/gpr/figs3.json'))
def fkey(k):
    a, b = k.split('-'); m = re.match(r'(\d+)(\D*)', b)
    return (int(a), int(m.group(1)), m.group(2))
def ccap(c):
    c = re.sub(r'^H[iìíỉ]nh\s*[\d\-.a-z]+\.?\s*', '', c).strip()
    c = re.split(r'\s\d+\.\d+\.?\s|\s\d+\.\s[A-ZĐÀ-Ỹ]{2,}|\s[A-ZĐ]{5,}\s', c)[0].strip()
    if len(c) > 260: c = c[:260].rsplit(' ', 1)[0] + '…'
    return c.rstrip(' ,;:') or 'Hình từ giáo trình gốc'
STOP = set('của và các có ở là trong với khi một những được theo nhìn phía mặt hình răng bên trái phải trên dưới a b c d e'.split())
def toks(t):
    w = [x for x in re.findall(r'[a-zà-ỹđ0-9]+', re.sub(r'<[^>]+>', ' ', t).lower())]
    return w
def bag(t):
    w = toks(t); u = {x for x in w if x not in STOP and len(x) > 1}
    bi = {w[i] + ' ' + w[i+1] for i in range(len(w)-1)}
    return u, bi
def place(n, src, raw):
    raw = re.sub(r'\[\[([a-z0-9_]+)\|(.*?)\]\]\s*', '', raw)   # bỏ hình vẽ lại, dùng hình sách
    m = re.search(r'tr\. (\d+)–(\d+)', src)
    if not m: return raw
    a, b = int(m.group(1)), int(m.group(2))
    ks = sorted([k for k, v in SFIG.items() if a <= v['page'] <= b and os.path.exists(f'{SCAN}/{k}.jpg')], key=fkey)
    parts = re.split(r'(?=<h3>)', raw)
    secs = [bag(x) for x in parts]
    where = {}; last = 0
    for k in ks:
        cu, cb = bag(ccap(SFIG[k]['cap']))
        best = (0, last)
        for i in range(last, len(parts)):
            su, sb = secs[i]
            sc = len(cu & su) + 3 * len(cb & sb)
            if i == 0 and len(parts) > 1: sc -= 1
            if sc > best[0]: best = (sc, i)
        last = best[1]; where.setdefault(last, []).append(k)
    cnt = [0]
    def fig(k):
        cnt[0] += 1
        v = SFIG[k]; wide = v['w'] / max(1, v['h'])
        cls = 'bf w' if wide > 1.25 else 'bf'
        return (f'<figure class="{cls}"><img src="file://{SCAN}/{k}.jpg"><figcaption><b>Hình {n}.{cnt[0]}.</b> {E(ccap(v["cap"]))} '
                f'<span class="gs">(GT gốc, hình {k})</span></figcaption></figure>')
    out = []
    for i, x in enumerate(parts):
        fl = where.get(i, [])
        if fl:
            # chèn hình sau đoạn văn đầu tiên của mục (hoặc cuối mục nếu mục ngắn)
            m2 = re.search(r'</(p|ul|ol|table)>', x)
            html_f = '<div class="bfs">' + ''.join(fig(k) for k in fl) + '</div>'
            x = x[:m2.end()] + html_f + x[m2.end():] if m2 and len(x) > 1800 else x + html_f
        out.append(x)
    return ''.join(out)

jobs = []
for n, t, slug, src in LESSONS:
    raw = open(f'{D}/bai/{n}.html', encoding='utf8').read()
    body = place(n, src, raw)
    body = body.replace('<table>\n<tr><th style="width:8%">TT', '<table class="bk">\n<tr><th style="width:8%">TT')
    os.makedirs(f'{OUT}/app', exist_ok=True); open(f'{OUT}/app/{n}.html', 'w', encoding='utf8').write(body)   # bản cho app
    h = f'{OUT}/bai{n}.html'; open(h, 'w', encoding='utf8').write(page(f'<p class="no">Bài {n}</p><h1>{E(t)}</h1>{body}', t))
    jobs.append({'html': h, 'pdf': f'{OUT}/GPR-Bai-{n:02d}-{slug}.pdf', 'footer': E(f'{BOOK} · Bài {n}. {t}')})
run(jobs, 'jobs')
npg = {n: len(PdfReader(j['pdf']).pages) for (n, *_), j in zip(LESSONS, jobs)}


def pp(src):  # số trang in trên sách = số trang bản quét + 3
    return re.sub(r'tr\. (\d+)–(\d+)', lambda m: f'tr. {int(m.group(1))+3}–{int(m.group(2))+3}', src)


def toc(start):
    pg = {}; s = start
    for n, *_ in LESSONS: pg[n] = s; s += npg[n]
    rows = ''.join(f'<tr><td class="n">Bài {n}</td><td>{E(t)}</td><td class="s">{E(pp(src))}</td><td class="pg">{pg[n]}</td></tr>' for n, t, _, src in LESSONS)
    refs = ''.join(f'<li>{E(x)}</li>' for x in REFS)
    L = [l.split('|') for l in open(f'{D}/legend.txt', encoding='utf8').read().strip().split('\n')]
    q = (len(L) + 2) // 3
    cols = [L[i*q:(i+1)*q] for i in range(3)]
    lrows = ''.join('<tr>' + ''.join(f'<td class="ln">{E(c[r][0])}</td><td>{E(c[r][1])}</td>' if r < len(c) else '<td></td><td></td>' for c in cols) + '</tr>' for r in range(q))
    leg = ('<h3 style="break-before:page">Bảng chú thích các chi tiết giải phẫu bằng số</h3>'
           '<p class="sj" style="font-size:11pt">Các số ghi trên hình răng (nhất là Bài 7–13) theo quy ước của giáo trình Giải phẫu răng (2006).</p>'
           f'<table class="leg">{lrows}</table>')
    body = (f'<div class="tocp"><h2>Mục lục</h2><p class="sj">Giáo trình {E(BOOK)}</p>'
            f'<table><thead><tr><th>Bài</th><th>Tên bài</th><th>Nguồn tài liệu biên soạn</th><th style="text-align:right">Trang</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<h3>Tài liệu dùng để biên soạn</h3><ol>{refs}</ol>'
            '<p class="note">Giáo trình biên soạn để ôn tập, mang tính tham khảo. Nội dung chính theo giáo trình Giải phẫu răng của Bộ môn Nha khoa Cơ sở, Đại học Y Dược TP. Hồ Chí Minh; '
            'kích thước răng theo số liệu trung bình của Wheeler (được dùng trong giáo trình). Hình minh họa lấy từ giáo trình gốc (đã làm sạch chữ thừa, giữ nguyên chú thích trong hình; số hình gốc ghi trong ngoặc); tài liệu dùng cho học tập cá nhân.</p>' + leg + '</div>')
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
bp = f'{OUT}/GiaoTrinh-Giai-phau-rang.pdf'; wr.write(bp)
n = len(PdfReader(bp).pages); assert n == end - 1, (n, end)
print('trang mỗi bài', npg, '| tổng', n, 'trang |', os.path.getsize(bp) // 1024, 'KB')
