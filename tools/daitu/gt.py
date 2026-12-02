# Giáo trình thống nhất cho mọi môn (form chuẩn chốt 30/11/2026)
#  - Bìa: phong cách hiện tại, không có tiêu đề phụ (cover.py + cover-shot.js)
#  - Mục lục: tên bài + nguồn tài liệu dùng để biên soạn
#  - Nội dung: tên bài + nội dung bài (bỏ dòng mô tả phụ và mục lục các phần), font Times New Roman
# Đọc bài từ theory-data của index.html, in lại PDF từng bài (pdf/<tên cũ>) và giáo trình trọn bộ.
#   python3 -I gt.py html [book…]   -> print/*.html + print/jobs.json
#   node print.js print/jobs.json   (từ thư mục có playwright)
#   python3 -I gt.py book [book…]   -> pdf/GiaoTrinh-*.pdf + out/books.json
import os, re, sys, json, html, base64, io, subprocess
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..')
PR = D + '/print'; OUT = D + '/out'; PDF = R + '/pdf'
os.makedirs(PR, exist_ok=True); os.makedirs(OUT, exist_ok=True)
PW = os.environ.get('PW', '/home/claude/work261')
E = lambda s: html.escape(str(s), quote=False)

H = open(R + '/index.html', encoding='utf8').read()
J = lambda i: json.loads(re.search(r'<script type="application/json" id="%s">(.*?)</script>' % i, H, re.S).group(1).replace('<\\/', '</'))
F, T = J('fixed-data'), J('theory-data')
INFO = {}
for s in F['subjects']:
    for l in s['lessons']: INFO[l['id']] = (l.get('name', ''), l['title'], l.get('file', ''))
for i, n, t in re.findall(r"\{ id: '([\w-]+)', name: '([^']*)', title: '([^']*)'", H): INFO[i] = (n, t, '')
CKH = {f'ckh-b{m["b"]}': m['src'] for m in json.load(open(R + '/tools/ckh/meta.json', encoding='utf8'))}

# book id, tên môn, màu chữ, file giáo trình, danh sách bài
BOOKS = {
    'vlnk-gt': ('Vật liệu nha khoa', '#46317B'), 'avcn2-gt': ('Anh văn chuyên ngành 2', '#1E4E84'),
    'avcn3-gt': ('Anh văn chuyên ngành 3', '#3A2F8C'), 'nhi-gt': ('Nhi khoa', '#9E3249'),
    'mat-gt': ('Mắt', '#0B554C'), 'tmh-gt': ('Tai Mũi Họng', '#8A3B12'),
    'dl-gt': ('Da Liễu', '#8E3449'), 'bhm2-gt': ('Bệnh học miệng – Hàm mặt 2', '#174A63'),
    'ckh-gt': ('Cắn khớp học', '#1F5C43'),
}
if 'tmh-gt' not in T['books']:
    T['books']['tmh-gt'] = {'name': 'Tai - Mũi - Họng', 'prefix': 'tmh-bai-', 'unit': 'bài', 'file': 'GiaoTrinh-Tai-Mui-Hong.pdf',
                            'pdf': 'pdf/GiaoTrinh-Tai-Mui-Hong.pdf', 'lessons': [{'id': f'tmh-bai-{i}', 'page': 0} for i in range(1, 7)]}


def num(lid):
    n = INFO[lid][0]
    m = re.fullmatch(r'U(\d+)', n)
    return f'Unit {m.group(1)}' if m else n


def clean_title(lid):
    return INFO[lid][1]


def pages_of(s):
    m = re.search(r'(\d+)\s*trang\)?', s); return m.group(1) if m else ''


def lecture_name(fn):
    fn = re.sub(r'\.pdf$', '', fn); fn = re.sub(r'^\d+\.\s*', '', fn)
    return fn


def a3_sources(h):
    m = re.search(r'lấy từ:</strong></p><ul>(.*?)</ul>', h, re.S)
    if not m: return []
    out = []
    for li in re.findall(r'<li>(.*?)</li>', m.group(1), re.S):
        lab = re.search(r'<b>(.*?):?</b>', li); ti = re.search(r'<span lang="en">(.*?)</span>', li)
        out.append((re.sub(r':$', '', html.unescape(lab.group(1))) if lab else '', html.unescape(re.sub('<[^>]+>', '', ti.group(1))) if ti else ''))
    return out


def source(book, lid):
    t = T['lessons'][lid]; sl = t.get('srcline', ''); n, title, fn = INFO[lid]
    if book == 'vlnk-gt':
        m = re.search(r'chương (\d+), trang ([\d–-]+)', sl)
        if m: return f'Giáo trình Vật liệu nha khoa ứng dụng, chương {m.group(1)}, tr. {m.group(2)}'
        m = re.search(r'trang ([\d–-]+)', sl)
        return f'Tài liệu GT_VLNK của bộ môn, tr. {m.group(1)}; đối chiếu giáo trình Vật liệu nha khoa ứng dụng'
    if book == 'dl-gt':
        m = re.search(r'bài (\d+), trang ([\d–-]+)', sl); return f'Giáo trình lý thuyết Da liễu, bài {m.group(1)}, tr. {m.group(2)}'
    if book == 'bhm2-gt':
        m = re.search(r'bài (\d+), trang ([\d–-]+)', sl); return f'Giáo trình Bệnh học miệng – Hàm mặt tập 2, bài {m.group(1)}, tr. {m.group(2)}; bài giảng của bộ môn'
    if book == 'ckh-gt':
        return CKH[lid]
    if book == 'nhi-gt':
        return f'Tài liệu học tập “{lecture_name(fn)}” ({pages_of(sl)} trang)'
    if book == 'mat-gt':
        return f'Bài giảng “{lecture_name(fn)}” ({pages_of(sl)} trang)'
    if book == 'tmh-gt':
        m = re.search(r'bài giảng (.*?\.pdf) \((\d+) trang\)', sl); return f'Bài giảng “{lecture_name(m.group(1))}” ({m.group(2)} trang)'
    if book == 'avcn2-gt':
        m = re.fullmatch(r'U(\d+)', n)
        return f'Glossary môn Anh văn chuyên ngành 2, Unit {m.group(1)}' if m else 'Biên soạn bổ sung, dựa trên 177 từ trong Glossary của môn'
    if book == 'avcn3-gt':
        s = a3_sources(t['html'])
        if not s: return 'Biên soạn bổ sung, dựa trên bài giảng Research in Dentistry và các bài báo của lớp'
        return '; '.join(x[0] for x in s)


def references(book, ids):
    if book == 'vlnk-gt': return ['Giáo trình Vật liệu nha khoa ứng dụng.', 'Tài liệu GT_VLNK của bộ môn (bài Amalgam).']
    if book == 'dl-gt': return ['Giáo trình lý thuyết Da liễu.']
    if book == 'bhm2-gt': return ['Giáo trình Bệnh học miệng – Hàm mặt, tập 2 (phần bệnh lý vùng hàm mặt và điều trị nội khoa).',
                                  'Bài giảng của bộ môn cho 13 bài tương ứng.',
                                  'Các chỗ giáo trình khác hướng dẫn hiện hành được ghi rõ trong khung lưu ý của từng bài (ví dụ khuyến cáo AHA về kháng sinh dự phòng viêm nội tâm mạc nhiễm khuẩn).']
    if book == 'ckh-gt': return ['Hoàng Tử Hùng (2005). Cắn khớp học. Nhà xuất bản Y học, chi nhánh TP. Hồ Chí Minh.',
                                 'Bài giảng môn Cắn khớp học của bộ môn (13 bài).',
                                 'Okeson J.P. (2019). Management of Temporomandibular Disorders and Occlusion, 8th ed. Elsevier.',
                                 'Dawson P.E. (2007). Functional Occlusion: From TMJ to Smile Design. Mosby.',
                                 'Duminil G., Laplanche O. (2016). Occlusion Made Easy. Corlet Imprimeur.']
    if book == 'avcn2-gt': return ['Glossary môn Anh văn chuyên ngành 2 (177 từ, 15 Unit).']
    if book == 'avcn3-gt':
        seen = []
        for i in ids:
            for lab, ti in a3_sources(T['lessons'][i]['html']):
                k = f'{lab}: {ti}' if ti else lab
                if k not in seen: seen.append(k)
        return seen
    if book in ('nhi-gt',): return [f'Tài liệu học tập “{lecture_name(INFO[i][2])}”.' for i in ids]
    if book == 'mat-gt': return [f'Bài giảng “{lecture_name(INFO[i][2])}”.' for i in ids]
    if book == 'tmh-gt': return [f'Bài giảng “{lecture_name(re.search(r"bài giảng (.*?\.pdf)", T["lessons"][i]["srcline"]).group(1))}”.' for i in ids]


FONT = ''.join("@font-face{font-family:'Times New Roman';src:local('Times New Roman'),url('file:///usr/share/fonts/truetype/liberation/LiberationSerif-%s.ttf');font-weight:%s;font-style:%s}" % (f, w, s)
               for f, w, s in [('Regular', 400, 'normal'), ('Bold', 700, 'normal'), ('Italic', 400, 'italic'), ('BoldItalic', 700, 'italic')])
FONT += "@font-face{font-family:'Times New Roman';src:url('file:///usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf');font-weight:800 900}"


def css(ac):
    return FONT + '''@page{size:A4;margin:18mm 18mm 18mm 20mm}*{box-sizing:border-box}
body{margin:0;font-family:'Times New Roman','Liberation Serif','DejaVu Serif',serif;font-size:12.5pt;line-height:1.42;color:#1A1A1A;-webkit-print-color-adjust:exact;print-color-adjust:exact;text-align:justify;hyphens:none}
*{font-family:inherit}
.no{font-size:11pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:AC;margin:0 0 2px}
h1{margin:0 0 14px;padding-bottom:8px;border-bottom:1.6px solid AC;font-size:20pt;line-height:1.2;color:AC;text-align:left}
h3{font-size:14pt;color:AC;margin:16px 0 6px;break-after:avoid;text-align:left}
h4{font-size:12.5pt;margin:11px 0 4px;color:#222;break-after:avoid;text-align:left}h5{font-size:12pt;font-style:italic;margin:8px 0 3px;break-after:avoid}
p{margin:4px 0}ul,ol{margin:3px 0 6px;padding-left:22px}li{margin:1px 0}
.th-note{border:1px solid #CFCFCF;border-left:3.5px solid AC;background:#F7F7F5;padding:6px 10px;margin:8px 0;break-inside:avoid}
.th-note.warn{border-left-color:#B03A2E;background:#FBF1EF}.th-note.tip{border-left-color:#C99A1E;background:#FFF9E8}
.th-note p{margin:2px 0}
table{border-collapse:collapse;width:100%;font-size:11pt;margin:6px 0;text-align:left}th,td{border:1px solid #9A9A9A;padding:3px 6px;vertical-align:top}
th{background:#ECECEC;font-weight:700}tr{break-inside:avoid}
figure{margin:9px auto;text-align:center;break-inside:avoid}figure img{max-width:100%;max-height:75mm;width:auto;height:auto}
figcaption{font-size:10.5pt;font-style:italic;color:#333;margin-top:3px;text-align:center}
sub,sup{line-height:0}
.vw{border:1px solid #BDBDBD;padding:7px 10px;margin:8px 0;break-inside:avoid}
.vw-h,.vw-hw{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 10px}
.vw-t{font-size:14pt;font-weight:700;color:AC}.vw-ipa{font-size:11pt;color:#444}.vw-s{font-size:10.5pt;color:#444}.vw-s b{color:#8A2A2A}
.vw-m{font-weight:700;margin:3px 0}.vw-pos{font-size:9pt;font-weight:700;text-transform:uppercase;border:1px solid #BDBDBD;padding:0 5px;margin-left:6px}
.vw-hook,.vw-ex{font-size:11.5pt}.vw-exv{color:#444}
.vw-def{background:#F4F4F2;padding:5px 7px;margin:4px 0}.vw-dl{font-size:10pt;color:#444;margin-bottom:3px}
.vw-ck{display:flex;flex-wrap:wrap;gap:4px}.ck{display:inline-flex;flex-direction:column;border:1px solid #CFCFCF;background:#fff;padding:2px 6px}
.ck i{font-style:normal;font-weight:700;font-size:11pt}.ck small{font-size:10pt;color:#333}.ck.more{border-style:dashed}
.vw-kw{font-size:11pt;background:#FFF6DA;padding:3px 7px;margin:3px 0 0}.vw-src{display:block;font-size:10pt;color:#555;margin-top:2px}
.a3-read{margin:4px 0 6px;border-left:3px solid AC;background:#F4F4F2;padding:7px 10px;font-style:italic;break-inside:avoid}
a{color:inherit;text-decoration:none}
.vw-say,.vt-go,.vt-prog,button,svg{display:none!important}
.tocp h2{font-size:22pt;color:AC;margin:0 0 4px;text-align:left}.tocp .sj{font-size:13pt;margin:0 0 12px;color:#444}
.tocp table{font-size:11.5pt}.tocp td.n{white-space:nowrap;font-weight:700}.tocp td.pg{text-align:right;white-space:nowrap}.tocp td.s{font-size:10.5pt;color:#333}
.tocp h3{margin-top:18px}.tocp ol{font-size:11.5pt}.tocp .note{font-size:10.5pt;font-style:italic;color:#444;margin-top:10px}
'''.replace('AC', ac)


def jpg(m):
    from PIL import Image
    im = Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert('RGB')
    b = io.BytesIO(); im.save(b, 'JPEG', quality=80, optimize=True, progressive=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()


def filejpg(m):
    b64 = base64.b64encode(open(R + '/' + m.group(1), 'rb').read()).decode()
    return 'src="' + jpg(re.match(r'(.*)', b64)) + '"'


def body(h):
    h = re.sub(r'data:image/webp;base64,([A-Za-z0-9+/=]+)', jpg, h)
    h = re.sub(r'src="((?:slides|pdf)/[^"]+\.(?:webp|png|jpg))"', filejpg, h)
    h = h.replace(' loading="lazy"', '')
    h = re.sub(r'<button\b.*?</button>', '', h, flags=re.S)
    return h


def lesson_html(book, lid):
    nm, ac = BOOKS[book]
    t = T['lessons'][lid]
    return (f'<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>{E(clean_title(lid))}</title><style>{css(ac)}</style></head><body>'
            f'<p class="no">{E(num(lid))}</p><h1>{E(clean_title(lid))}</h1>{body(t["html"])}</body></html>')


def foot(book, lid=None):
    nm = BOOKS[book][0]
    return E(f'{nm} · {num(lid)}. {clean_title(lid)}' if lid else f'{nm} · Mục lục')


def ids_of(book): return [x['id'] for x in T['books'][book]['lessons']]


SEL = sys.argv[2:] or list(BOOKS)
if sys.argv[1] == 'html':
    jobs = []
    for b in SEL:
        for lid in ids_of(b):
            p = f'{PR}/{lid}.html'; open(p, 'w', encoding='utf8').write(lesson_html(b, lid))
            jobs.append({'html': p, 'pdf': R + '/' + T['lessons'][lid]['pdf'], 'footer': foot(b, lid)})
    json.dump(jobs, open(PR + '/jobs.json', 'w'), ensure_ascii=False); print(len(jobs), 'bài')
else:
    from pypdf import PdfReader, PdfWriter
    res = json.load(open(OUT + '/books.json')) if os.path.exists(OUT + '/books.json') else {}
    for b in SEL:
        nm, ac = BOOKS[b]; ids = ids_of(b)
        npg = {i: len(PdfReader(R + '/' + T['lessons'][i]['pdf']).pages) for i in ids}

        def toc(start):
            pg = {}; s = start
            for i in ids: pg[i] = s; s += npg[i]
            rows = ''.join(f'<tr><td class="n">{E(num(i))}</td><td>{E(clean_title(i))}</td><td class="s">{E(source(b, i))}</td><td class="pg">{pg[i]}</td></tr>' for i in ids)
            refs = ''.join(f'<li>{E(x)}</li>' for x in references(b, ids))
            h = (f'<!doctype html><html lang="vi"><head><meta charset="utf-8"><style>{css(ac)}</style></head><body><div class="tocp">'
                 f'<h2>Mục lục</h2><p class="sj">Giáo trình {E(nm)}</p>'
                 f'<table><thead><tr><th>Bài</th><th>Tên bài</th><th>Nguồn tài liệu biên soạn</th><th style="text-align:right">Trang</th></tr></thead><tbody>{rows}</tbody></table>'
                 f'<h3>Tài liệu dùng để biên soạn</h3><ol>{refs}</ol>'
                 '<p class="note">Giáo trình biên soạn lại để ôn tập, mang tính tham khảo. Khi học và thi, đối chiếu với tài liệu chính thức của bộ môn.'
                 + (' Liều thuốc và phác đồ chỉ để học tập, khi điều trị thật phải theo chẩn đoán và hướng dẫn hiện hành.' if b in ('bhm2-gt', 'dl-gt', 'nhi-gt', 'mat-gt', 'tmh-gt') else '')
                 + '</p></div></body></html>')
            return h, pg, s
        # lần 1 đếm số trang mục lục, lần 2 in đúng số trang
        ntoc = 1
        for _ in range(2):
            h, pg, end = toc(2 + ntoc)
            open(f'{PR}/toc-{b}.html', 'w', encoding='utf8').write(h)
            json.dump([{'html': f'{PR}/toc-{b}.html', 'pdf': f'{PR}/toc-{b}.pdf', 'footer': foot(b)}], open(PR + '/jobs-toc.json', 'w'), ensure_ascii=False)
            subprocess.run(['node', D + '/print.js', PR + '/jobs-toc.json'], check=True, cwd=PW, stdout=subprocess.DEVNULL)
            n = len(PdfReader(f'{PR}/toc-{b}.pdf').pages)
            if n == ntoc: break
            ntoc = n
        from PIL import Image
        Image.open(f'{PR}/cover-{b}.png').convert('RGB').save(f'{PR}/cover-{b}.jpg', quality=90)
        open(f'{PR}/cover-{b}.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>@page{{size:A4;margin:0}}body{{margin:0}}img{{width:210mm;height:297mm;object-fit:cover;display:block}}</style></head><body><img src="cover-{b}.jpg"></body></html>')
        json.dump([{'html': f'{PR}/cover-{b}.html', 'pdf': f'{PR}/cover-{b}.pdf', 'footer': ''}], open(PR + '/jobs-cov.json', 'w'))
        subprocess.run(['node', D + '/print.js', PR + '/jobs-cov.json'], check=True, cwd=PW, stdout=subprocess.DEVNULL)
        wr = PdfWriter()
        for f in [f'{PR}/cover-{b}.pdf', f'{PR}/toc-{b}.pdf'] + [R + '/' + T['lessons'][i]['pdf'] for i in ids]:
            for p in PdfReader(f).pages: wr.add_page(p)
        try: wr.compress_identical_objects(remove_identicals=True, remove_orphans=True)
        except Exception as e: print('compress', e)
        bp = R + '/' + T['books'][b]['pdf']; wr.write(bp)
        n = len(PdfReader(bp).pages); assert n == end - 1, (n, end)
        im = Image.open(f'{PR}/cover-{b}-1x.png').convert('RGB'); bio = io.BytesIO(); im.save(bio, 'WEBP', quality=82)
        res[b] = {'pages': n, 'size': os.path.getsize(bp), 'lessons': [{'id': i, 'page': pg[i]} for i in ids],
                  'cover': 'data:image/webp;base64,' + base64.b64encode(bio.getvalue()).decode()}
        print(b, n, 'trang', os.path.getsize(bp) // 1024, 'KB')
    json.dump(res, open(OUT + '/books.json', 'w'))
