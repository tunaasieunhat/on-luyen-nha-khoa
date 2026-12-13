# Đưa giáo trình "Tiếng Anh mất gốc → B2" (40 bài) vào app như MỤC RIÊNG ở menu chính (nút #go-tamg):
#   môn tamg-bai-1..40 (ẩn khỏi danh sách môn của mục Giáo trình/Ôn luyện), sách tamg-gt.
#   python3 -I tools/tamg/build.py
#   python3 -I tools/tamg/patch.py check|patch
import os, sys, re, json, io, base64, shutil, html as H
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..'); OUT = D + '/out'
sys.path.insert(0, D)
from pypdf import PdfReader
from PIL import Image

FILES = ['index.html', 'source/on-luyen-nha-khoa-offline.html', 'android/app/src/main/assets/www/index.html']
SUBJ = 'Tiếng Anh mất gốc → B2'; PREFIX = 'tamg-bai-'; BOOK_ID = 'tamg-gt'; BOOK_PDF = 'GiaoTrinh-Tieng-Anh-mat-goc-B2.pdf'

src = open(D + '/build.py', encoding='utf8').read()
NS = {}
exec(re.search(r'^G = .*?^VS = .*?$', src, re.S | re.M).group(0), NS)
LESSONS = eval(re.search(r'^LESSONS = (\[.*?^\])', src, re.S | re.M).group(1), NS)


def lesson_entry(n, t, slug, srcline):
    lid = f'{PREFIX}{n}'; body = open(f'{D}/bai/{n}.html', encoding='utf8').read()
    toc = []; k = [0]

    def h3(m):
        k[0] += 1; hid = f'th-{lid}-{k[0]}'
        toc.append({'id': hid, 't': re.sub(r'<[^>]+>', '', H.unescape(m.group(1))).strip()})
        return f'<h3 id="{hid}">{m.group(1)}</h3>'
    body = re.sub(r'<h3>(.*?)</h3>', h3, body, flags=re.S)
    words = len(re.sub(r'<[^>]+>', ' ', body).split())
    fn = f'TAMG-Bai-{n:02d}-{slug}.pdf'
    return lid, fn, {'pages': '', 'note': 'giáo trình', 'srcline': 'Nguồn: ' + srcline, 'file': fn,
                     'mins': max(5, round(words / 180)), 'toc': toc, 'html': body}


def build():
    lessons = {}; subj = []; files = []
    for n, t, slug, s in LESSONS:
        lid, fn, e = lesson_entry(n, t, slug, s)
        lessons[lid] = e; subj.append({'id': lid, 'name': f'Bài {n}', 'title': t, 'file': fn}); files.append(fn)
    ntoc = len(PdfReader(f'{OUT}/toc.pdf').pages); p = 2 + ntoc; pmap = []
    for n, t, slug, _ in LESSONS:
        pmap.append({'id': f'{PREFIX}{n}', 'page': p}); p += len(PdfReader(f'{OUT}/TAMG-Bai-{n:02d}-{slug}.pdf').pages)
    bp = f'{OUT}/{BOOK_PDF}'; total = len(PdfReader(bp).pages); assert total == p - 1, (total, p)
    buf = io.BytesIO(); Image.open(f'{OUT}/cover-1x.png').convert('RGB').resize((600, 850)).save(buf, 'WEBP', quality=82)
    book = {'name': SUBJ, 'prefix': PREFIX, 'file': BOOK_PDF, 'pdf': 'pdf/' + BOOK_PDF, 'pages': total, 'lessons': pmap, 'nfig': 0,
            'size': os.path.getsize(bp), 'cover': 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode(), 'cw': 600, 'ch': 850, 'unit': 'bài'}
    return lessons, subj, book, [BOOK_PDF]  # từ 2.9.3 chỉ phát hành PDF trọn quyển


def dumps(o):
    return json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


MENU = ('<!-- @@TAMG-MENU --><button class="menu-btn tamg" id="go-tamg" type="button">\n'
        '            <span class="mi"><svg class="i" viewBox="0 0 24 24"><path d="M4 4h16v12H10l-5 4v-4H4z"/><path d="M9.5 13l2.5-6 2.5 6M10.4 11h3.2"/></svg></span>\n'
        '            <strong>Tiếng Anh mất gốc → B2<span class="new">MỚI</span></strong><span class="d">40 bài: phát âm, ngữ pháp, từ vựng, 4 kỹ năng thi VSTEP.</span>\n'
        '          </button><!-- @@TAMG-MENU-END -->')
JS = r"""/* @@TAMG-JS: mục riêng "Tiếng Anh mất gốc → B2" ở menu chính – mở thẳng giáo trình tamg-gt, nút quay lại về menu chính */
const TAMG = { from: false };
function tamgLabel() { if (TAMG.from && S.th.book === 'tamg-gt' && !S.th.open) { const c = document.getElementById('th-close'); if (c) c.lastChild.textContent = 'Menu chính'; } }
document.addEventListener('click', async e => {
  const b = e.target.closest && e.target.closest('#go-tamg');
  if (b) { e.preventDefault(); e.stopImmediatePropagation(); TAMG.from = true; await go('theory', 'Đang mở giáo trình tiếng Anh'); openBook('tamg-gt'); tamgLabel(); return; }
  const c = e.target.closest && e.target.closest('#th-close');
  if (c && TAMG.from && S.th.book === 'tamg-gt' && !S.th.open) {
    e.preventDefault(); e.stopImmediatePropagation(); TAMG.from = false;
    S.th.book = null; S.th.open = null; renderTheory(); gtvTocBtn(); show('lobby'); setLobbyView('main');
  }
}, true);
document.addEventListener('click', () => setTimeout(tamgLabel, 0));
/* @@TAMG-JS-END */
"""


def ui(s):
    s = re.sub(r'<!-- @@TAMG-MENU -->.*?<!-- @@TAMG-MENU-END -->\n?\s*', '', s, flags=re.S)
    s = s.replace('<!-- @@OSCE-MENU-END -->', '<!-- @@OSCE-MENU-END -->\n          ' + MENU, 1)
    s = re.sub(r'/\* @@TAMG-JS:.*?/\* @@TAMG-JS-END \*/\n', '', s, flags=re.S)
    assert s.count('/* @@GTV-JS-END */') == 1
    s = s.replace('/* @@GTV-JS-END */', JS + '/* @@GTV-JS-END */', 1)
    a = 'var CNN=CN.map(norm);'
    if 'function HID(' not in s:
        assert s.count(a) == 1
        s = s.replace(a, a + "\nfunction HID(n){return norm(n).indexOf('tieng anh mat goc')>=0}", 1)
        b = 'its.forEach(function(b){var nm=nameOf(b),c=isCN(nm)'
        assert s.count(b) == 1
        s = s.replace(b, "its.forEach(function(b){var nm=nameOf(b);if(HID(nm)){b.classList.add('sj-hide');return}var c=isCN(nm)", 1)
    return s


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
            subs.append({'name': SUBJ, 'lessons': subj}); d['subjects'] = subs
        out = out[:m.start(2)] + dumps(d) + out[m.end(2):]
    out = ui(out)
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
