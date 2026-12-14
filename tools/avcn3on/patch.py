# Thay giáo trình AVCN3 bằng bản ÔN THI CUỐI HỌC PHẦN (12 bài avcn3-b0..b11, sách avcn3-gt) và bỏ 734 câu hỏi AVCN3 cũ
# (chủ dự án chốt 14/12/2026: chỉ còn giáo trình ôn thi; giữ Bảng từ tóm tắt, Luyện từ 5 bậc, thẻ flashcard).
#   python3 -I tools/avcn3on/cover.py ; python3 -I tools/avcn3on/build.py
#   python3 -I tools/avcn3on/patch.py check|patch
import os, sys, re, json, io, base64, shutil, html as H
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..'); OUT = D + '/out'
sys.path.insert(0, D)
from pypdf import PdfReader
from PIL import Image

FILES = ['index.html', 'source/on-luyen-nha-khoa-offline.html', 'android/app/src/main/assets/www/index.html']
SUBJ = 'AVCN3'; BOOK_NAME = 'Anh văn chuyên ngành 3'; PREFIX = 'avcn3-b'; BOOK_ID = 'avcn3-gt'; BOOK_PDF = 'GiaoTrinh-Anh-van-chuyen-nganh-3.pdf'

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
    fn = f'AVCN3-On-{n:02d}-{slug}.pdf'
    return lid, fn, {'pages': '', 'note': 'giáo trình', 'srcline': 'Nguồn: ' + srcline, 'file': fn,
                     'mins': max(5, round(words / 180)), 'toc': toc, 'html': body}


def build():
    lessons = {}; subj = []; files = []
    for n, t, slug, s in LESSONS:
        lid, fn, e = lesson_entry(n, t, slug, s)
        lessons[lid] = e
        if n: subj.append({'id': lid, 'name': f'Bài {n}', 'title': t, 'file': fn}); files.append(fn)
    ntoc = len(PdfReader(f'{OUT}/toc.pdf').pages); p = 2 + ntoc; pmap = []
    for n, t, slug, _ in LESSONS:
        pmap.append({'id': f'{PREFIX}{n}', 'page': p}); p += len(PdfReader(f'{OUT}/AVCN3-On-{n:02d}-{slug}.pdf').pages)
    bp = f'{OUT}/{BOOK_PDF}'; total = len(PdfReader(bp).pages); assert total == p - 1, (total, p)
    buf = io.BytesIO(); Image.open(f'{OUT}/cover-1x.png').convert('RGB').resize((600, 850)).save(buf, 'WEBP', quality=82)
    book = {'name': BOOK_NAME, 'prefix': PREFIX, 'file': BOOK_PDF, 'pdf': 'pdf/' + BOOK_PDF, 'pages': total, 'lessons': pmap, 'nfig': 0,
            'size': os.path.getsize(bp), 'cover': 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode(), 'cw': 600, 'ch': 850, 'unit': 'bài'}
    return lessons, subj, book, [BOOK_PDF]  # từ 2.9.3 chỉ phát hành PDF trọn quyển


def dumps(o):
    return json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


def patch_file(path, lessons, subj, book, write):
    s = open(path, encoding='utf8').read()
    out = s
    for tag in ('theory-data', 'fixed-data'):
        m = re.search(r'(<script type="application/json" id="%s">)(.*?)(</script>)' % tag, out, re.S)
        d = json.loads(m.group(2))
        if tag == 'theory-data':
            for k in [k for k in d['lessons'] if re.fullmatch(r'avcn3-b\d+', k)]: del d['lessons'][k]
            d['lessons'].update(lessons); d['books'][BOOK_ID] = book
        else:
            x = next(x for x in d['subjects'] if x.get('name') == SUBJ); x['lessons'] = subj
            nq = len(d['questions']); d['questions'] = [q for q in d['questions'] if q.get('subject') != SUBJ]
            print('  bỏ', nq - len(d['questions']), 'câu hỏi AVCN3')
        out = out[:m.start(2)] + dumps(d) + out[m.end(2):]
    # Bài 0 (qua TH_EXTRA.AVCN3) đổi tên; Luyện từ 5 bậc chỉ gắn với Bài 1–10 (bài 11 không có bộ từ riêng)
    t0 = next(t for n, t, *_ in LESSONS if n == 0); f0 = next(f'AVCN3-On-00-{sl}.pdf' for n, t, sl, _ in LESSONS if n == 0)
    out = re.sub(r"\{ id: 'avcn3-b0', name: 'Bài 0', title: '[^']*', file: '[^']*' \}",
                 "{ id: 'avcn3-b0', name: 'Bài 0', title: '%s', file: '%s' }" % (t0, f0), out)
    a = "const a = /^avcn3-b(\\d+)$/.exec(id); return a ? String(300 + Number(a[1])) : '';"
    b = "const a = /^avcn3-b(\\d+)$/.exec(id); return a && +a[1] >= 1 && +a[1] <= 10 ? String(300 + Number(a[1])) : '';"
    if b not in out:
        assert out.count(a) == 1, 'vtUnitOf'; out = out.replace(a, b)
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
