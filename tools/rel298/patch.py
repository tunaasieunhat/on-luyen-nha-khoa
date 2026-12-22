# 2.9.8: (1) giáo trình TMH thực hành rà soát theo 10 bài giảng (17/12); (2) thêm "Ôn luyện TMH thực hành" (kiến thức cần nắm + biện luận)
#   làm chương cuối trong môn TMH thực hành, kèm nút tải PDF; (3) môn mới "Mô Phôi Răng Miệng" (chỉ giáo trình, 11 bài, hình đã Việt hoá –
#   chủ dự án chốt 22/12 đưa hình bài giảng/sách vào app), tab Chuyên ngành sau "Sinh học miệng".
# Dựng trước: python3 -I tools/tmh-th/build.py ; tools/tmh-th/onluyen/build.py ; tools/mprm/build.py (MPRM_FIG=/home/claude/mprm/final)
#   python3 -I tools/rel298/patch.py check|patch
import os, sys, re, io, json, base64, shutil, importlib.util
import html as H
from pypdf import PdfReader
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..'); T = R + '/tools'
def load(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
gtx = load('gtx', T + '/gt-extra/patch.py'); mp = load('mpm', T + '/mprm/meta.py')

# ---------- TMH thực hành ----------
TMH = gtx.BOOKS[2]; assert TMH['id'] == 'tmhth'

def build_tmh():
    out = f'{T}/tmh-th/out'
    if not os.path.exists(f'{out}/cover-1x.png'): shutil.copyfile(f'{out}/cover.png', f'{out}/cover-1x.png')
    return gtx.build(TMH)

# ---------- Ôn luyện TMH thực hành ----------
ON_ID = 'tmhth-on'; ON_PDF = 'OnLuyen-TMHTH-Kien-thuc-can-nam.pdf'

def build_on():
    src = open(f'{T}/tmh-th/onluyen/on.html', encoding='utf8').read()
    b = src
    b = re.sub(r'<h4([^>]*)>', r'<h5\1>', b).replace('</h4>', '</h5>')
    b = re.sub(r'<h3([^>]*)>', r'<h4\1>', b).replace('</h3>', '</h4>')
    b = re.sub(r'<h2[^>]*>', '<h3>', b).replace('</h2>', '</h3>')
    b = b.replace('<div class="tip">', '<div class="th-note tip">').replace('<div class="warn">', '<div class="th-note warn">')
    b = b.replace('<div class="bl">', '<div class="th-note">').replace('<div class="rhm">', '<div class="th-note goal">')
    b = b.replace('<ul class="cd">', '<ul>').replace('<p class="lead">', '<p>')
    assert not re.search(r'class="(tip|warn|bl|rhm|cd|lead|pb|tn)"', b), re.findall(r'class="[^"]*"', b)[:5]
    toc = []; k = [0]
    def h3(m):
        k[0] += 1; hid = f'th-{ON_ID}-{k[0]}'
        toc.append({'id': hid, 't': re.sub(r'<[^>]+>', '', H.unescape(m.group(1))).strip()})
        return f'<h3 id="{hid}">{m.group(1)}</h3>'
    b = re.sub(r'<h3>(.*?)</h3>', h3, b, flags=re.S)
    pdfp = f'{T}/tmh-th/onluyen/out/{ON_PDF}'; npg = len(PdfReader(pdfp).pages)
    head = (f'<p>Phần ôn thi: cách làm một tình huống lâm sàng và kiến thức cần nắm của từng bệnh theo 6 mục '
            f'(lâm sàng, hội chứng liên quan, chẩn đoán sơ bộ, cận lâm sàng, chẩn đoán phân biệt và biện luận, điều trị).</p>'
            f'<p class="vt-go"><button class="btn btn-sm" type="button" data-thpdf="{ON_ID}">Tải bản PDF để in ({npg} trang)</button></p>')
    words = len(re.sub(r'<[^>]+>', ' ', b).split())
    lesson = {'pages': '', 'note': 'ôn luyện', 'srcline': 'Nguồn: tổng hợp từ giáo trình TMH thực hành và 10 bài giảng bổ sung (12/2026)',
              'file': ON_PDF, 'mins': max(5, round(words / 180)), 'toc': toc, 'html': head + b}
    subj = {'id': ON_ID, 'name': 'Ôn luyện', 'title': 'Kiến thức cần nắm và biện luận', 'file': ON_PDF}
    book = {'name': 'Ôn luyện TMH thực hành', 'file': ON_PDF, 'pdf': 'pdf/' + ON_PDF, 'pages': npg, 'size': os.path.getsize(pdfp)}
    return lesson, subj, book, pdfp

# ---------- Mô Phôi Răng Miệng ----------
MP_SUBJ = 'Mô Phôi Răng Miệng'
MP = dict(id='mprm', subj=MP_SUBJ, after='Sinh học miệng', pre='MPRM', pdf='GiaoTrinh-Mo-phoi-rang-mieng.pdf', note='giáo trình',
          figsrc=T + '/mprm/out/fig/')
MP_PDF_SMALL = os.environ.get('MPRM_PDF', '/home/claude/drive/GiaoTrinh-Mo-phoi-rang-mieng.pdf')  # bản nén 7 MB, cùng số trang
CN_OLD = '"Sinh học miệng", "Mô Phỏng Nha Khoa"'; CN_NEW = f'"Sinh học miệng", "{MP_SUBJ}", "Mô Phỏng Nha Khoa"'
SRC_OLD = "'Sinh học miệng', 'Mô Phỏng Nha Khoa'"; SRC_NEW = f"'Sinh học miệng', '{MP_SUBJ}', 'Mô Phỏng Nha Khoa'"

def build_mp():
    b = MP; out = T + '/mprm/out'; lessons = {}; subj = []; figs = {}
    for n, t, slug, srcline in mp.LESSONS:
        lid = f'mprm-bai-{n}'
        body = re.search(r'</h1>(.*?)</body>', open(f'{out}/bai{n}.html', encoding='utf8').read(), re.S).group(1)
        body = gtx.conv_figs(b, body, figs)
        body = re.sub(r'<div class="row[23]">(.*?)</div>', r'\1', body, flags=re.S)
        body = body.replace('<div class="tip">', '<div class="th-note tip">').replace('<div class="warn">', '<div class="th-note warn">')
        body = body.replace('<div class="bk">', '<div class="th-note">').replace('<p class="bk">', '<p>').replace('<p class="lead">', '<p>')
        assert not re.search(r'class="(tip|warn|bk|lead|row2|row3|no)"', body), (n, re.findall(r'class="[^"]*"', body)[:8])
        assert 'file://' not in body, n
        toc = []; k = [0]
        def h3(m):
            k[0] += 1; hid = f'th-{lid}-{k[0]}'
            toc.append({'id': hid, 't': re.sub(r'<[^>]+>', '', H.unescape(m.group(1))).strip()})
            return f'<h3 id="{hid}">{m.group(1)}</h3>'
        body = re.sub(r'<h3[^>]*>(.*?)</h3>', h3, body, flags=re.S)
        words = len(re.sub(r'<[^>]+>', ' ', body).split())
        fn = f'MPRM-Bai-{n:02d}-{slug}.pdf'; assert os.path.exists(f'{out}/{fn}'), fn
        lessons[lid] = {'pages': '', 'note': b['note'], 'srcline': 'Nguồn: ' + srcline, 'file': fn,
                        'mins': max(5, round(words / 180)), 'toc': toc, 'html': body}
        subj.append({'id': lid, 'name': f'Bài {n}', 'title': t, 'file': fn})
    p = 2 + len(PdfReader(f'{out}/toc.pdf').pages); pmap = []
    for n, t, slug, _ in mp.LESSONS:
        pmap.append({'id': f'mprm-bai-{n}', 'page': p}); p += len(PdfReader(f'{out}/MPRM-Bai-{n:02d}-{slug}.pdf').pages)
    total = len(PdfReader(MP_PDF_SMALL).pages); assert total == p - 1, (total, p)
    buf = io.BytesIO(); Image.open(f'{T}/mprm/cov/cover-1x.png').convert('RGB').resize((600, 850)).save(buf, 'WEBP', quality=82)
    book = {'name': MP_SUBJ, 'prefix': 'mprm-bai-', 'file': b['pdf'], 'pdf': 'pdf/' + b['pdf'], 'pages': total, 'lessons': pmap,
            'nfig': sum(e['html'].count('<figure') for e in lessons.values()), 'size': os.path.getsize(MP_PDF_SMALL),
            'cover': 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode(), 'cw': 600, 'ch': 850, 'unit': 'bài'}
    return lessons, subj, book, figs


def patch_file(path, tmh, on, mpb, write):
    s = open(path, encoding='utf8').read(); out = s
    tl, ts, tb, _, _ = tmh; ol, osub, ob, _ = on; ml, ms, mb, _ = mpb
    for tag in ('theory-data', 'fixed-data'):
        m = re.search(r'(<script type="application/json" id="%s">)(.*?)(</script>)' % tag, out, re.S)
        d = json.loads(m.group(2))
        if tag == 'theory-data':
            tb['cover'] = d['books']['tmhth-gt'].get('cover', tb['cover'])   # giữ bìa bé răng đang dùng
            d['lessons'].update(tl); d['books']['tmhth-gt'] = tb
            d['lessons'][ON_ID] = ol; d['books'][ON_ID] = ob
            d['lessons'].update(ml); d['books']['mprm-gt'] = mb
        else:
            subs = [x for x in d['subjects'] if x.get('name') not in (TMH['subj'], MP_SUBJ)]
            i = next(i for i, x in enumerate(subs) if x.get('name') == TMH['after']); subs.insert(i + 1, {'name': TMH['subj'], 'lessons': ts + [osub]})
            i = next(i for i, x in enumerate(subs) if x.get('name') == MP['after']); subs.insert(i + 1, {'name': MP_SUBJ, 'lessons': ms})
            d['subjects'] = subs
        out = out[:m.start(2)] + gtx.dumps(d) + out[m.end(2):]
    if CN_NEW not in out:
        assert out.count(CN_OLD) == 1, path; out = out.replace(CN_OLD, CN_NEW)
    print(path, len(s), '->', len(out))
    if write: open(path, 'w', encoding='utf8').write(out)


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    tmh = build_tmh(); print('tmhth', len(tmh[0]), 'bài', tmh[2]['pages'], 'trang')
    on = build_on(); print('ôn luyện', on[2]['pages'], 'trang', len(on[0]['toc']), 'mục', on[0]['mins'], 'phút')
    mpb = build_mp(); print('mprm', len(mpb[0]), 'bài', mpb[2]['pages'], 'trang', mpb[2]['size'] // 1024, 'KB', 'hình', mpb[2]['nfig'], len(mpb[3]))
    for f in gtx.FILES: patch_file(f'{R}/{f}', tmh, on, mpb, mode == 'patch')
    if mode == 'patch':
        shutil.copyfile(f'{T}/tmh-th/out/{TMH["pdf"]}', f'{R}/pdf/{TMH["pdf"]}')
        shutil.copyfile(on[3], f'{R}/pdf/{ON_PDF}')
        shutil.copyfile(MP_PDF_SMALL, f'{R}/pdf/{MP["pdf"]}')
        for rel, im in mpb[3].items():
            os.makedirs(os.path.dirname(f'{R}/{rel}'), exist_ok=True); im.save(f'{R}/{rel}', 'WEBP', quality=50, method=6)
        src = open(f'{T}/subjtab/patch.py', encoding='utf8').read()
        if MP_SUBJ not in src:
            assert src.count(SRC_OLD) == 1; open(f'{T}/subjtab/patch.py', 'w', encoding='utf8').write(src.replace(SRC_OLD, SRC_NEW))
        print('đã chép 3 PDF và', len(mpb[3]), 'hình Mô Phôi; thêm Mô Phôi vào tab Chuyên ngành')
