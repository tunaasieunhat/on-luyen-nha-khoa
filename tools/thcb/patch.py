# Đưa giáo trình "Ôn thi chứng chỉ Tin học cơ bản" (26 bài: 19 bài lý thuyết theo bài giảng + 7 bài thực hành; hình chụp thật Office 2021 và hình vẽ mô phỏng) vào app – môn riêng, tab "Chuyên ngành khác", sau "Da Liễu thực hành".
#   python3 -I tools/thcb/build.py   (dựng PDF trước)
#   python3 -I tools/thcb/patch.py check|patch
# Hình -> slides/thcb/fig/*.webp (artpack gom vào figpack). Chỉ chép PDF trọn quyển.
import os, sys, re, io, base64, shutil, importlib.util
import html as H
from pypdf import PdfReader
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..'); T = R + '/tools'
spec = importlib.util.spec_from_file_location('gtx', T + '/gt-extra/patch.py'); gtx = importlib.util.module_from_spec(spec); spec.loader.exec_module(gtx)
spec2 = importlib.util.spec_from_file_location('thb', D + '/build_meta.py'); thb = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(thb)
B = dict(id='thcb', subj='Tin học cơ bản', after='Da Liễu thực hành', pre='THCB', pdf='GiaoTrinh-Tin-hoc-co-ban.pdf', note='giáo trình', figsrc=D + '/real/')


def build(b):
    out = D + '/out'; lessons = {}; subj = []; files = []; figs = {}
    for n, t, slug, srcline in thb.LESSONS:
        lid = f'{b["id"]}-bai-{n}'
        body = re.search(r'</h1>(.*?)</body>', open(f'{out}/bai{n}.html', encoding='utf8').read(), re.S).group(1)
        body = gtx.conv_figs(b, body, figs)
        toc = []; k = [0]
        def h3(m):
            k[0] += 1; hid = f'th-{lid}-{k[0]}'
            toc.append({'id': hid, 't': re.sub(r'<[^>]+>', '', H.unescape(m.group(1))).strip()})
            return f'<h3 id="{hid}">{m.group(1)}</h3>'
        body = re.sub(r'<h3[^>]*>(.*?)</h3>', h3, body, flags=re.S)
        words = len(re.sub(r'<[^>]+>', ' ', body).split())
        fn = f'{b["pre"]}-Bai-{n:02d}-{slug}.pdf'; assert os.path.exists(f'{out}/{fn}'), fn
        lessons[lid] = {'pages': '', 'note': b['note'], 'srcline': 'Nguồn: ' + srcline, 'file': fn,
                        'mins': max(5, round(words / 180)), 'toc': toc, 'html': body}
        subj.append({'id': lid, 'name': f'Bài {n}', 'title': t, 'file': fn}); files.append(fn)
    p = 2 + len(PdfReader(f'{out}/toc.pdf').pages); pmap = []
    for n, t, slug, _ in thb.LESSONS:
        pmap.append({'id': f'{b["id"]}-bai-{n}', 'page': p}); p += len(PdfReader(f'{out}/{b["pre"]}-Bai-{n:02d}-{slug}.pdf').pages)
    bp = f'{out}/{b["pdf"]}'; total = len(PdfReader(bp).pages); assert total == p - 1, (total, p)
    buf = io.BytesIO(); Image.open(f'{D}/cov/cover-1x.png').convert('RGB').resize((600, 850)).save(buf, 'WEBP', quality=82)
    book = {'name': b['subj'], 'prefix': f'{b["id"]}-bai-', 'file': b['pdf'], 'pdf': 'pdf/' + b['pdf'], 'pages': total, 'lessons': pmap,
            'nfig': sum(e['html'].count('<figure') for e in lessons.values()), 'size': os.path.getsize(bp),
            'cover': 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode(), 'cw': 600, 'ch': 850, 'unit': 'bài'}
    return lessons, subj, book, [b['pdf']], figs


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    r = build(B)
    print('thcb', len(r[0]), 'bài', r[2]['pages'], 'trang', r[2]['size'] // 1024, 'KB', 'hình', r[2]['nfig'], len(r[4]))
    for f in gtx.FILES: gtx.patch_file(f'{R}/{f}', [(B, r)], mode == 'patch')
    if mode == 'patch':
        shutil.copyfile(f'{D}/out/{B["pdf"]}', f'{R}/pdf/{B["pdf"]}')
        for rel, im in r[4].items():
            os.makedirs(os.path.dirname(f'{R}/{rel}'), exist_ok=True); im.save(f'{R}/{rel}', 'WEBP', quality=50, method=6)
        print('đã chép PDF và', len(r[4]), 'hình')
