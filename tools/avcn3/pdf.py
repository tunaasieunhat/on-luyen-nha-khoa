# Bản in PDF cho AVCN3: 11 bài + bảng từ tóm tắt (1 trang/bài) + giáo trình trọn bộ (bìa + mục lục + 11 bài)
# python3 -I pdf.py html   -> out/print/*.html + jobs.json
# node ../v261-avcn2/print261.js out/print/jobs.json   (chạy từ thư mục có playwright)
# python3 -I pdf.py book   -> out/pdf/GiaoTrinh-Anh-van-chuyen-nganh-3.pdf + out/books.json
#   bìa: cover.html (chụp bằng cover-shot.js -> out/print/cover.png)
import os, re, sys, json, html, glob, importlib.util
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, 'out'); PR = os.path.join(OUT, 'print'); PDF = os.path.join(OUT, 'pdf')
os.makedirs(PR, exist_ok=True); os.makedirs(PDF, exist_ok=True)
L = json.load(open(os.path.join(OUT, 'lessons.json'), encoding='utf8'))
META = json.load(open(os.path.join(OUT, 'meta.json'), encoding='utf8'))
E = lambda s: html.escape(str(s), quote=False)
src261 = open(os.path.join(D, '..', 'v261-avcn2', 'pdf261.py'), encoding='utf8').read()
CSS = re.search(r"CSS = '''(.*?)'''", src261, re.S).group(1) + '''
.vw-src{display:block;font-size:7.6pt;color:#6B6790;margin-top:2px}
.a3-src{font-size:8.5pt;font-weight:700;color:#4F6D69;margin:6px 0 2px}
.a3-read{margin:4px 0 6px;border-left:4px solid #4B3F9E;background:#F3F1FB;border-radius:8px;padding:7px 10px;font-style:italic;break-inside:avoid}
a{color:#0B544C}
'''
TITLE = {'avcn3-b0': ('Bài 0', 'Bắt đầu từ đây – Cách học môn AVCN3')}
for m in META: TITLE[m['id']] = (f'Bài {m["b"]}', m['title'])
NAME = 'Anh văn chuyên ngành 3'


def page(no, title, meta, toc, body):
    tl = ''.join(f'<li>{E(x["t"])}</li>' for x in toc)
    return (f'<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>{E(title)}</title><style>{CSS}</style></head><body>'
            f'<div class="hd"><div class="eb">Lý thuyết · {NAME}</div><h1><span class="no">{E(no)}</span>{E(title)}</h1><p class="meta">{E(meta)}</p>'
            + (f'<ol class="toc">{tl}</ol>' if toc else '') + f'</div>{body}'
            '<p class="end">Từ vựng lấy từ bài giảng Research in Dentistry và các bài báo lớp đã dịch. Phần đọc gần giống, nghĩa ngắn, mẹo nhớ, ví dụ và dịch từng cụm là giải thích bổ sung để dễ học. '
            'Trong app có nút loa để nghe đọc và phần Luyện từ 5 bậc. · Ôn Luyện Nha Khoa</p></body></html>')


def words():
    out = {}
    for f in sorted(glob.glob(os.path.join(D, 'w*.txt'))):
        b = None; cur = None
        for ln in open(f, encoding='utf8').read().split('\n'):
            if ln.startswith('# B'): b = int(re.match(r'# B(\d+)', ln).group(1)); out[b] = []
            elif ln.startswith('@'):
                p = [x.strip() for x in ln[1:].split(' | ')]; cur = {'t': p[0], 'ipa': p[1], 'say': p[2], 'm': p[3]}; out[b].append(cur)
            elif ln.startswith('!'): cur['kw'] = ln[1:].strip()
    return out


def bangtu():
    css = CSS + '''@page{size:A4;margin:10mm 11mm 12mm}
.sheet{break-after:page}.sheet:last-child{break-after:auto}
.sh-h{display:flex;align-items:baseline;gap:10px;border-bottom:2px solid #0B544C;padding-bottom:4px;margin-bottom:5px}
.sh-h b{font-size:15pt;color:#0B544C}.sh-h span{font-size:9pt;color:#4F6D69}
.sheet table{font-size:8.2pt;margin:0}.sheet td,.sheet th{padding:2.5px 5px}
.sheet td.t{font-weight:800;color:#0B544C;font-size:9.2pt}
.sheet td.s{color:#9E3349}.sheet td.k{color:#7A5600;font-size:7.8pt}
.foot{font-size:7.6pt;color:#4F6D69;margin-top:4px}
'''
    W = words(); out = []
    for m in META:
        rows = ''.join(f'<tr><td class="t">{E(w["t"])}</td><td class="ipa">{E(w["ipa"])}</td><td class="s">{E(w["say"])}</td><td>{E(w["m"])}</td><td class="k">{E(w["kw"])}</td></tr>' for w in W[m['b']])
        out.append(f'<section class="sheet"><div class="sh-h"><b>Bài {m["b"]}</b><span>{E(m["title"])} · {len(W[m["b"]])} từ</span></div>'
                   f'<table><thead><tr><th>Từ</th><th>Phiên âm</th><th>Đọc gần giống</th><th>Nghĩa</th><th>Thấy trong đề (keyword)</th></tr></thead><tbody>{rows}</tbody></table>'
                   f'<p class="foot">Chữ IN HOA là âm đọc mạnh. Che cột Nghĩa để tự kiểm tra. · {NAME} · Ôn Luyện Nha Khoa</p></section>')
    return f'<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>Bảng từ AVCN3</title><style>{css}</style></head><body>{"".join(out)}</body></html>'


if sys.argv[1] == 'html':
    jobs = []
    for k in L['order']:
        l = L['lessons'][k]; no, title = TITLE[k]; hp = os.path.join(PR, k + '.html')
        open(hp, 'w', encoding='utf8').write(page(no, title, f'{l["srcline"]} · khoảng {l["mins"]} phút đọc · Ôn Luyện Nha Khoa', l['toc'], l['html']))
        jobs.append({'html': hp, 'pdf': os.path.join(PDF, l['file']), 'footer': f'{NAME} · {no}: {title}'})
    hp = os.path.join(PR, 'bangtu.html'); open(hp, 'w', encoding='utf8').write(bangtu())
    jobs.append({'html': hp, 'pdf': os.path.join(PDF, 'AVCN3-Bang-tu-tom-tat.pdf'), 'footer': f'{NAME} · Bảng từ tóm tắt 10 bài'})
    json.dump(jobs, open(os.path.join(PR, 'jobs.json'), 'w', encoding='utf8'), ensure_ascii=False)
    print(len(jobs), 'trang in')
else:
    from pypdf import PdfReader, PdfWriter
    order = L['order']
    npg = {k: len(PdfReader(os.path.join(PDF, L['lessons'][k]['file'])).pages) for k in order}
    start = 3; pages = {}
    for k in order: pages[k] = start; start += npg[k]
    rows = ''.join(f'<tr><td><b>{E(TITLE[k][0])}</b></td><td>{E(TITLE[k][1])}</td><td style="text-align:right">{pages[k]}</td></tr>' for k in order)
    cov = ('<!doctype html><html><head><meta charset="utf-8"><style>@page{size:A4;margin:0}body{margin:0}img{width:210mm;height:297mm;object-fit:cover;display:block}</style></head>'
           '<body><img src="cover.jpg"></body></html>')
    nw = sum(m['n'] for m in META)
    toc = (f'<!doctype html><html lang="vi"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="hd"><div class="eb">Giáo trình trọn bộ</div>'
           f'<h1>{NAME}</h1><p class="meta">Research in Dentistry · {nw} từ vựng nghiên cứu và chuyên khoa, 10 bài, kèm bài Bắt đầu từ đây</p></div>'
           f'<h3>Mục lục</h3><table><thead><tr><th>Bài</th><th>Tên bài</th><th style="text-align:right">Trang</th></tr></thead><tbody>{rows}</tbody></table>'
           '<div class="th-note tip"><p><strong>Cách dùng:</strong> đọc Bài 0 trước, sau đó học mỗi ngày một bài theo lộ trình 10 ngày. Bảng từ tóm tắt 1 trang mỗi bài có trong file riêng AVCN3-Bang-tu-tom-tat.pdf.</p></div></body></html>')
    open(os.path.join(PR, 'cover.html'), 'w', encoding='utf8').write(cov); open(os.path.join(PR, 'toc.html'), 'w', encoding='utf8').write(toc)
    json.dump([{'html': os.path.join(PR, 'cover.html'), 'pdf': os.path.join(PR, 'cover.pdf'), 'footer': ''},
               {'html': os.path.join(PR, 'toc.html'), 'pdf': os.path.join(PR, 'toc.pdf'), 'footer': f'{NAME} · Mục lục'}],
              open(os.path.join(PR, 'jobs2.json'), 'w'), ensure_ascii=False)
    if sys.argv[1] == 'book':
        wr = PdfWriter()
        for f in [os.path.join(PR, 'cover.pdf'), os.path.join(PR, 'toc.pdf')] + [os.path.join(PDF, L['lessons'][k]['file']) for k in order]:
            for pg in PdfReader(f).pages: wr.add_page(pg)
        try: wr.compress_identical_objects(remove_identicals=True, remove_orphans=True)
        except Exception as e: print('compress', e)
        bp = os.path.join(PDF, 'GiaoTrinh-Anh-van-chuyen-nganh-3.pdf'); wr.write(bp)
        n = len(PdfReader(bp).pages); assert n == start - 1, (n, start)
        bt = os.path.join(PDF, 'AVCN3-Bang-tu-tom-tat.pdf')
        json.dump({'avcn3-gt': {'name': NAME, 'prefix': 'avcn3-b', 'unit': 'bài', 'file': 'GiaoTrinh-Anh-van-chuyen-nganh-3.pdf', 'pdf': 'pdf/GiaoTrinh-Anh-van-chuyen-nganh-3.pdf',
                                'pages': n, 'nfig': 0, 'size': os.path.getsize(bp), 'lessons': [{'id': k, 'page': pages[k]} for k in order], 'cw': 600, 'ch': 850},
                   'avcn3-bangtu': {'name': 'Bảng từ AVCN3', 'file': 'AVCN3-Bang-tu-tom-tat.pdf', 'pdf': 'pdf/AVCN3-Bang-tu-tom-tat.pdf', 'size': os.path.getsize(bt)}},
                  open(os.path.join(OUT, 'books.json'), 'w', encoding='utf8'), ensure_ascii=False)
        print('book', n, 'trang', os.path.getsize(bp), 'bytes')
