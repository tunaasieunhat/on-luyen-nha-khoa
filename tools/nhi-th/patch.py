# Đưa giáo trình "Nhi khoa thực hành" (chỉ giáo trình, không câu hỏi/flashcard/slide) vào app.
#   python3 -I tools/nhi-th/build.py           (tạo out/*.pdf)
#   python3 -I tools/nhi-th/patch.py check|patch
# Thêm môn "Nhi khoa thực hành" (bài nhith-bai-1..6) ngay sau "Nhi khoa", sách nhith-gt, chép PDF vào pdf/.
import os, sys, re, json, io, base64, shutil, html as H
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..'); OUT = D + '/out'
sys.path.insert(0, D)
from pypdf import PdfReader
from PIL import Image

FILES = ['index.html', 'source/on-luyen-nha-khoa-offline.html', 'android/app/src/main/assets/www/index.html']
SUBJ = 'Nhi khoa thực hành'; PREFIX = 'nhith-bai-'; BOOK_ID = 'nhith-gt'; BOOK_PDF = 'GiaoTrinh-Nhi-khoa-thuc-hanh.pdf'

src = open(D + '/build.py', encoding='utf8').read()
LESSONS = eval(re.search(r'^LESSONS = (\[.*?^\])', src, re.S | re.M).group(1))


def lesson_entry(n, t, slug, srcline):
    lid = f'{PREFIX}{n}'; body = open(f'{D}/bai/{n}.html', encoding='utf8').read()
    toc = []; k = [0]

    def h3(m):
        k[0] += 1; hid = f'th-{lid}-{k[0]}'
        toc.append({'id': hid, 't': re.sub(r'<[^>]+>', '', H.unescape(m.group(1))).strip()})
        return f'<h3 id="{hid}">{m.group(1)}</h3>'
    body = re.sub(r'<h3>(.*?)</h3>', h3, body, flags=re.S)
    words = len(re.sub(r'<[^>]+>', ' ', body).split())
    fn = f'NHITH-Bai-{n:02d}-{slug}.pdf'
    return lid, fn, {'pages': '', 'note': 'giáo trình thực hành', 'srcline': 'Nguồn: ' + srcline, 'pdf': 'pdf/' + fn, 'file': fn,
                     'mins': max(5, round(words / 180)), 'toc': toc, 'html': body}


def build():
    lessons = {}; subj = []; files = []
    for n, t, slug, s in LESSONS:
        lid, fn, e = lesson_entry(n, t, slug, s)
        lessons[lid] = e; subj.append({'id': lid, 'name': f'Bài {n}', 'title': t, 'file': fn}); files.append(fn)
    ntoc = len(PdfReader(f'{OUT}/toc.pdf').pages); p = 2 + ntoc; pmap = []
    for n, t, slug, _ in LESSONS:
        pmap.append({'id': f'{PREFIX}{n}', 'page': p}); p += len(PdfReader(f'{OUT}/NHITH-Bai-{n:02d}-{slug}.pdf').pages)
    bp = f'{OUT}/{BOOK_PDF}'; total = len(PdfReader(bp).pages); assert total == p - 1, (total, p)
    buf = io.BytesIO(); Image.open(f'{OUT}/cover-1x.png').convert('RGB').resize((600, 850)).save(buf, 'WEBP', quality=82)
    book = {'name': SUBJ, 'prefix': PREFIX, 'file': BOOK_PDF, 'pdf': 'pdf/' + BOOK_PDF, 'pages': total, 'lessons': pmap, 'nfig': 0,
            'size': os.path.getsize(bp), 'cover': 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode(), 'cw': 600, 'ch': 850, 'unit': 'bài'}
    return lessons, subj, book, files + [BOOK_PDF]


def dumps(o):
    return json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


def patch_file(path, lessons, subj, book, write):
    s = open(path, encoding='utf8').read()
    out = s
    for tag in ('theory-data', 'fixed-data'):
        m = re.search(r'(<script type="application/json" id="%s">)(.*?)(</script>)' % tag, out, re.S)
        d = json.loads(m.group(2))
        if tag == 'theory-data':
            d['lessons'].update(lessons); d['books'][BOOK_ID] = book
        else:
            subs = [x for x in d['subjects'] if x.get('name') != SUBJ]
            i = next(i for i, x in enumerate(subs) if x.get('name') == 'Nhi khoa')
            subs.insert(i + 1, {'name': SUBJ, 'lessons': subj}); d['subjects'] = subs
        out = out[:m.start(2)] + dumps(d) + out[m.end(2):]
    print(path, len(s), '->', len(out))
    if write: open(path, 'w', encoding='utf8').write(out)


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    lessons, subj, book, pdfs = build()
    print('sách', book['pages'], 'trang', book['size'] // 1024, 'KB', [x['page'] for x in book['lessons']])
    for lid, e in lessons.items(): print(lid, e['mins'], 'phút', len(e['toc']), 'mục')
    for f in FILES: patch_file(f'{R}/{f}', lessons, subj, book, mode == 'patch')
    if mode == 'patch':
        for fn in pdfs: shutil.copyfile(f'{OUT}/{fn}', f'{R}/pdf/{fn}')
        print('đã chép', len(pdfs), 'PDF vào pdf/')
