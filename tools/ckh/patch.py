# Vá app: thêm môn Cắn khớp học (13 bài lý thuyết ckh-b1..13 + giáo trình trọn bộ ckh-gt). Chạy lại nhiều lần vẫn ra cùng kết quả.
#   python3 -I figs.py <ảnh> ; python3 -I md2html.py ; python3 -I patch.py check|patch
#   (sau khi chạy daitu/gt.py book ckh-gt thì chạy lại patch.py patch để lấy số trang, bìa của giáo trình)
# Môn đặt ngay sau "Bệnh học miệng - Hàm mặt 2". Hình chép vào slides/ckh/fig/ (không nhúng base64 vào HTML).
import os, sys, re, json, base64, shutil
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..')
FILES = ['index.html', 'source/on-luyen-nha-khoa-offline.html', 'android/app/src/main/assets/www/index.html']
NAME = 'Cắn khớp học'; BOOK = 'ckh-gt'; BOOK_PDF = 'GiaoTrinh-Can-khop-hoc.pdf'
M = json.load(open(D + '/meta.json', encoding='utf8')); L = json.load(open(D + '/out/lessons.json', encoding='utf8'))
BJ = R + '/tools/daitu/out/books.json'
BK = json.load(open(BJ)).get(BOOK) if os.path.exists(BJ) else None
jdump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
FIGMAP = {base64.b64encode(open(f'{D}/fig/{fn}', 'rb').read()).decode(): fn for fn in os.listdir(D + '/fig') if fn.endswith('.webp')}
unembed = lambda h: re.sub(r'src="data:image/webp;base64,([A-Za-z0-9+/=]+)"', lambda mm: f'src="slides/ckh/fig/{FIGMAP[mm.group(1)]}"', h)


def patch(F, write):
    s = open(F, encoding='utf8').read(); n0 = len(s)

    def js(i):
        m = re.search(r'(<script type="application/json" id="%s">)(.*?)(</script>)' % i, s, re.S); assert m, i; return m
    fd = json.loads(js('fixed-data').group(2).replace('<\\/', '</'))
    subs = [x for x in fd['subjects'] if x['name'] != NAME]
    i = next(i for i, x in enumerate(subs) if x['name'] == 'Bệnh học miệng - Hàm mặt 2')
    subs.insert(i + 1, {'name': NAME, 'lessons': [{'id': f'ckh-b{x["b"]}', 'name': f'Bài {x["b"]}', 'title': x['title'], 'file': L[f'ckh-b{x["b"]}']['file']} for x in M]})
    fd['subjects'] = subs
    m = js('fixed-data'); s = s[:m.start(2)] + jdump(fd) + s[m.end(2):]
    td = json.loads(js('theory-data').group(2).replace('<\\/', '</'))
    for k in [k for k in td['lessons'] if k.startswith('ckh-')]: del td['lessons'][k]
    for x in M:
        k = f'ckh-b{x["b"]}'; v = L[k]; td['lessons'][k] = {**v, 'html': unembed(v['html'])}
        assert 'data:image' not in td['lessons'][k]['html']
    book = {'name': NAME, 'prefix': 'ckh-b', 'unit': 'bài', 'file': BOOK_PDF, 'pdf': 'pdf/' + BOOK_PDF,
            'lessons': [{'id': f'ckh-b{x["b"]}', 'page': 0} for x in M], 'nfig': sum(L[f'ckh-b{x["b"]}']['html'].count('<figure') for x in M)}
    if BK: book.update({'pages': BK['pages'], 'size': BK['size'], 'lessons': BK['lessons'], 'cover': BK['cover'], 'cw': 600, 'ch': 850})
    td['books'][BOOK] = book
    m = js('theory-data'); s = s[:m.start(2)] + jdump(td) + s[m.end(2):]
    print(os.path.relpath(F, R), n0, '->', len(s), 'giáo trình', 'có' if BK else 'CHƯA có (chạy gt.py book ckh-gt)')
    if write: open(F, 'w', encoding='utf8').write(s)


if __name__ == '__main__':
    w = (sys.argv[1:] or ['check'])[0] == 'patch'
    for f in FILES: patch(R + '/' + f, w)
    if w:
        os.makedirs(R + '/slides/ckh/fig', exist_ok=True)
        for fn in os.listdir(R + '/slides/ckh/fig'):
            if fn.startswith('f') and fn.endswith('.webp') and fn not in FIGMAP.values(): os.remove(R + '/slides/ckh/fig/' + fn)
        for fn in FIGMAP.values(): shutil.copyfile(f'{D}/fig/{fn}', f'{R}/slides/ckh/fig/{fn}')
        print('đã chép', len(FIGMAP), 'hình vào slides/ckh/fig/')
