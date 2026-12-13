# Đưa giáo trình "Mô Phỏng Nha Khoa" (chỉ giáo trình, 12 bài) vào app – môn riêng, tab Chuyên ngành, ngay sau "Sinh học miệng".
#   python3 -I tools/mpnk/build.py    (dựng PDF trước)
#   python3 -I tools/mpnk/patch.py check|patch
# Dùng lại bộ vá của tools/gt-extra/patch.py; bản PDF có thêm trang "Đối chiếu thuật ngữ" sau mục lục nên tự tính số trang từng bài.
# Chỉ chép PDF trọn quyển (từ 2.9.3 không phát hành PDF từng bài).
import os, sys, re, io, base64, shutil, importlib.util
import html as H
from pypdf import PdfReader
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..'); T = R + '/tools'
spec = importlib.util.spec_from_file_location('gtx', T + '/gt-extra/patch.py'); gtx = importlib.util.module_from_spec(spec); spec.loader.exec_module(gtx)
sys.path.insert(0, D)
from refs import LESSONS

SUBJ = 'Mô Phỏng Nha Khoa'
B = dict(id='mpnk', subj=SUBJ, after='Sinh học miệng', pre='MPNK', pdf='GiaoTrinh-Mo-phong-nha-khoa.pdf', note='giáo trình', figsrc=D + '/photo/')
CN_OLD = '"Sinh học miệng"];'; CN_NEW = '"Sinh học miệng", "' + SUBJ + '"];'
SRC_OLD = "'Sinh học miệng']"; SRC_NEW = "'Sinh học miệng', '" + SUBJ + "']"


def build(b):
    out = D + '/out'; lessons = {}; subj = []; files = []; figs = {}
    for n, t, slug, srcline in LESSONS:
        lid = f'{b["id"]}-bai-{n}'; body = gtx.conv_figs(b, open(f'{D}/bai/{n}.html', encoding='utf8').read(), figs)  # ảnh thật -> slides/mpnk/fig/*.webp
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
    p = 2 + len(PdfReader(f'{out}/toc.pdf').pages) + len(PdfReader(f'{out}/gloss.pdf').pages); pmap = []
    for n, t, slug, _ in LESSONS:
        pmap.append({'id': f'{b["id"]}-bai-{n}', 'page': p}); p += len(PdfReader(f'{out}/{b["pre"]}-Bai-{n:02d}-{slug}.pdf').pages)
    bp = f'{out}/{b["pdf"]}'; total = len(PdfReader(bp).pages); assert total == p - 1, (total, p)
    buf = io.BytesIO(); Image.open(f'{out}/cover-1x.png').convert('RGB').resize((600, 850)).save(buf, 'WEBP', quality=82)
    book = {'name': b['subj'], 'prefix': f'{b["id"]}-bai-', 'file': b['pdf'], 'pdf': 'pdf/' + b['pdf'], 'pages': total, 'lessons': pmap,
            'nfig': sum(e['html'].count('<figure') for e in lessons.values()), 'size': os.path.getsize(bp),
            'cover': 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode(), 'cw': 600, 'ch': 850, 'unit': 'bài'}
    return lessons, subj, book, files + [b['pdf']], figs


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    r = build(B); lessons, subj, book = r[:3]
    print('mpnk', len(lessons), 'bài', book['pages'], 'trang', book['size'] // 1024, 'KB', 'hình', book['nfig'])
    for f in gtx.FILES:
        p = f'{R}/{f}'
        gtx.patch_file(p, [(B, r)], mode == 'patch')
        if mode == 'patch':
            s = open(p, encoding='utf8').read()
            if CN_NEW.rstrip("];") not in s:
                assert s.count(CN_OLD) == 1, f; s = s.replace(CN_OLD, CN_NEW); open(p, 'w', encoding='utf8').write(s)
    if mode == 'patch':
        shutil.copyfile(f'{D}/out/{B["pdf"]}', f'{R}/pdf/{B["pdf"]}')
        for rel, im in r[4].items():
            os.makedirs(os.path.dirname(f'{R}/{rel}'), exist_ok=True); im.save(f'{R}/{rel}', 'WEBP', quality=60, method=6)
        print('đã lưu', len(r[4]), 'ảnh thật')
        src = open(f'{T}/subjtab/patch.py', encoding='utf8').read()
        if SUBJ not in src: open(f'{T}/subjtab/patch.py', 'w', encoding='utf8').write(src.replace(SRC_OLD, SRC_NEW, 1))
        print('đã chép PDF, thêm môn vào tab Chuyên ngành')
