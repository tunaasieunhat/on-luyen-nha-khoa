# 2.9.2: đưa 4 giáo trình (chỉ giáo trình) vào app: Giải phẫu răng, Sinh học miệng, Tai Mũi Họng thực hành, Da liễu thực hành.
#   (dựng PDF trước: tools/gpr, tools/shm, tools/tmh-th: python3 -I build.py; tools/dl-th/out có sẵn)
#   python3 -I tools/gt-extra/patch.py check|patch
# Hình: GPR từ /home/claude/gpr/fig3, SHM từ /home/claude/shm/fig -> slides/<id>/fig/*.webp
import os, sys, re, json, io, base64, shutil, html as H
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..'); T = R + '/tools'
from pypdf import PdfReader
from PIL import Image

FILES = ['index.html', 'source/on-luyen-nha-khoa-offline.html', 'android/app/src/main/assets/www/index.html']


def lessons_from_build(d):
    src = open(f'{T}/{d}/build.py', encoding='utf8').read()
    return eval(re.search(r'^LESSONS = (\[.*?^\])', src, re.S | re.M).group(1))


def dl_lessons():
    out = f'{T}/dl-th/out'; jobs = json.load(open(f'{out}/jobs.json'))
    toc = open(f'{out}/toc.html', encoding='utf8').read()
    srcs = [H.unescape(re.sub(r'<[^>]+>', '', x)).strip() for x in re.findall(r'<td class="s">(.*?)</td>', toc, re.S)]
    L = []
    for i, j in enumerate(jobs):
        n = i + 1; fn = os.path.basename(j['pdf']); slug = re.sub(r'^DLTH-Bai-\d+-|\.pdf$', '', fn)
        t = j['footer'].split(f'Bài {n}. ', 1)[1]
        L.append((n, t, slug, srcs[i] if i < len(srcs) else 'Biên soạn theo tài liệu chính thống'))
    return L


BOOKS = [
    dict(id='gpr', subj='Giải phẫu răng', after='Cắn khớp học', dir='gpr', pre='GPR', pdf='GiaoTrinh-Giai-phau-rang.pdf', note='giáo trình',
         body=lambda n: open(f'{T}/gpr/out/app/{n}.html', encoding='utf8').read(), figsrc='/home/claude/gpr/fig3/'),
    dict(id='shm', subj='Sinh học miệng', after='Giải phẫu răng', dir='shm', pre='SHM', pdf='GiaoTrinh-Sinh-hoc-mieng.pdf', note='giáo trình',
         body=lambda n: open(f'{T}/shm/out/app/{n}.html', encoding='utf8').read(), figsrc='/home/claude/shm/fig/'),
    dict(id='tmhth', subj='Tai - Mũi - Họng thực hành', after='Tai - Mũi - Họng', dir='tmh-th', pre='TMHTH', pdf='GiaoTrinh-Tai-Mui-Hong-thuc-hanh.pdf', note='giáo trình thực hành',
         body=lambda n: open(f'{T}/tmh-th/bai/{n}.html', encoding='utf8').read()),
    dict(id='dlth', subj='Da Liễu thực hành', after='Da Liễu', dir='dl-th', pre='DLTH', pdf='GiaoTrinh-Da-lieu-thuc-hanh.pdf', note='giáo trình thực hành',
         body=lambda n: re.search(r'</h1>(.*?)</body>', open(f'{T}/dl-th/out/bai{n}.html', encoding='utf8').read(), re.S).group(1)),
]


def conv_figs(b, body, figs):
    """img file://… -> slides/<id>/fig/<tên>.webp; figure -> th-fig."""
    def img(m):
        src = m.group(1); name = os.path.splitext(os.path.basename(src))[0]
        full = b['figsrc'] + os.path.basename(src)
        full = full if os.path.exists(full) else src.replace('file://', '')
        im = Image.open(full); im = im.convert('L' if im.mode == 'L' else 'RGB'); im.thumbnail((900, 900))
        rel = f'slides/{b["id"]}/fig/{name}.webp'; figs[rel] = im
        return f'<img src="{rel}" width="{im.width}" height="{im.height}" alt="" loading="lazy" decoding="async">'
    body = re.sub(r'<img src="(file://[^"]+)">', img, body)
    body = re.sub(r'<div class="bfs">(.*?)</div>', r'\1', body, flags=re.S)
    body = re.sub(r'<figure class="[^"]*">', '<figure class="th-fig">', body)
    body = re.sub(r'<span class="gs">(.*?)</span>', r'<small>\1</small>', body)
    return body


def build(b):
    d = b['dir']; out = f'{T}/{d}/out'
    L = dl_lessons() if d == 'dl-th' else lessons_from_build(d)
    lessons = {}; subj = []; files = []; figs = {}
    for n, t, slug, srcline in L:
        lid = f'{b["id"]}-bai-{n}'; body = b['body'](n)
        body = body.replace('<table>\n<tr><th style="width:8%">TT', '<table class="bk">\n<tr><th style="width:8%">TT')
        if 'figsrc' in b: body = conv_figs(b, body, figs)
        toc = []; k = [0]
        def h3(m):
            k[0] += 1; hid = f'th-{lid}-{k[0]}'
            toc.append({'id': hid, 't': re.sub(r'<[^>]+>', '', H.unescape(m.group(1))).strip()})
            return f'<h3 id="{hid}">{m.group(1)}</h3>'
        body = re.sub(r'<h3[^>]*>(.*?)</h3>', h3, body, flags=re.S)
        words = len(re.sub(r'<[^>]+>', ' ', body).split())
        fn = f'{b["pre"]}-Bai-{n:02d}-{slug}.pdf'; assert os.path.exists(f'{out}/{fn}'), fn
        lessons[lid] = {'pages': '', 'note': b['note'], 'srcline': 'Nguồn: ' + srcline, 'pdf': 'pdf/' + fn, 'file': fn,
                        'mins': max(5, round(words / 180)), 'toc': toc, 'html': body}
        subj.append({'id': lid, 'name': f'Bài {n}', 'title': t, 'file': fn}); files.append(fn)
    ntoc = len(PdfReader(f'{out}/toc.pdf').pages); p = 2 + ntoc; pmap = []
    for n, t, slug, _ in L:
        pmap.append({'id': f'{b["id"]}-bai-{n}', 'page': p}); p += len(PdfReader(f'{out}/{b["pre"]}-Bai-{n:02d}-{slug}.pdf').pages)
    bp = f'{out}/{b["pdf"]}'; total = len(PdfReader(bp).pages); assert total == p - 1, (b['id'], total, p)
    buf = io.BytesIO(); Image.open(f'{out}/cover-1x.png').convert('RGB').resize((600, 850)).save(buf, 'WEBP', quality=82)
    book = {'name': b['subj'], 'prefix': f'{b["id"]}-bai-', 'file': b['pdf'], 'pdf': 'pdf/' + b['pdf'], 'pages': total, 'lessons': pmap,
            'nfig': sum(e['html'].count('<figure') for e in lessons.values()), 'size': os.path.getsize(bp),
            'cover': 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode(), 'cw': 600, 'ch': 850, 'unit': 'bài'}
    return lessons, subj, book, files + [b['pdf']], figs


def dumps(o):
    return json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


def patch_file(path, built, write):
    s = open(path, encoding='utf8').read(); out = s
    for tag in ('theory-data', 'fixed-data'):
        m = re.search(r'(<script type="application/json" id="%s">)(.*?)(</script>)' % tag, out, re.S)
        d = json.loads(m.group(2))
        for b, (lessons, subj, book, _, _) in built:
            if tag == 'theory-data':
                d['lessons'].update(lessons); d['books'][f'{b["id"]}-gt'] = book
            else:
                subs = [x for x in d['subjects'] if x.get('name') != b['subj']]
                i = next(i for i, x in enumerate(subs) if x.get('name') == b['after'])
                subs.insert(i + 1, {'name': b['subj'], 'lessons': subj}); d['subjects'] = subs
        out = out[:m.start(2)] + dumps(d) + out[m.end(2):]
    print(path, len(s), '->', len(out))
    if write: open(path, 'w', encoding='utf8').write(out)


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    built = []
    for b in BOOKS:
        r = build(b); built.append((b, r))
        print(b['id'], len(r[0]), 'bài', r[2]['pages'], 'trang', r[2]['size'] // 1024, 'KB', 'hình', r[2]['nfig'], len(r[4]))
    for f in FILES: patch_file(f'{R}/{f}', built, mode == 'patch')
    if mode == 'patch':
        for b, (_, _, _, pdfs, figs) in built:
            out = f'{T}/{b["dir"]}/out'
            for fn in pdfs: shutil.copyfile(f'{out}/{fn}', f'{R}/pdf/{fn}')
            for rel, im in figs.items():
                os.makedirs(os.path.dirname(f'{R}/{rel}'), exist_ok=True); im.save(f'{R}/{rel}', 'WEBP', quality=72, method=6)
        print('đã chép PDF và hình')
