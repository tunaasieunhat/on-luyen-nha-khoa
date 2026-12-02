# Chèn hình minh hoạ (figs.json, ảnh ở slides/tmh/fig/) vào 6 bài Tai Mũi Họng trong theory-data của 3 file HTML.
#   python3 -I patch.py figs           -> chèn hình (chạy lại nhiều lần vẫn ra cùng kết quả)
#   python3 -I patch.py book           -> cập nhật giáo trình tmh-gt (số trang, trang bài, dung lượng, số hình) từ tools/daitu/out/books.json
# Thứ tự: crop.py -> patch.py figs -> daitu/gt.py html tmh-gt -> node daitu/print.js … -> daitu/gt.py book tmh-gt -> patch.py book
import os, sys, re, json, html as H
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..')
FILES = ['index.html', 'source/on-luyen-nha-khoa-offline.html', 'android/app/src/main/assets/www/index.html']
FIGS = json.load(open(D + '/figs.json', encoding='utf8'))
jdump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
E = lambda s: H.escape(s, quote=True)


def add_figs(h, figs):
    h = re.sub(r'<figure class="th-fig" data-tmh="1">.*?</figure>', '', h, flags=re.S)
    parts = re.split(r'(?=<h3\b)', h)          # parts[0] = trước h3 đầu; parts[k] = mục k
    n = 0
    for k in range(1, len(parts)):
        for f in sorted((f for f in figs if f['sec'] == k), key=lambda f: f['n']):
            n += 1; w, hh = f['size']
            if w > 720: hh = round(hh * 720 / w); w = 720
            parts[k] = parts[k].rstrip() + (f'<figure class="th-fig" data-tmh="1"><img src="slides/tmh/fig/{f["img"]}" width="{w}" height="{hh}" alt="{E(f["cap"])}" '
                                            f'loading="lazy" decoding="async"><figcaption><b>Hình {n}.</b> {E(f["cap"])}</figcaption></figure>')
    assert n == len(figs), (n, len(figs))
    return ''.join(parts)


mode = sys.argv[1]
for fn in FILES:
    p = f'{R}/{fn}'; s = open(p, encoding='utf8').read()
    m = re.search(r'(<script type="application/json" id="theory-data">)(.*?)(</script>)', s, re.S)
    td = json.loads(m.group(2))
    if mode == 'figs':
        for b in range(1, 7):
            lid = f'tmh-bai-{b}'; t = td['lessons'][lid]
            t['html'] = add_figs(t['html'], [f for f in FIGS if f['b'] == b])
            t['note'] = re.sub(r' · \d+ hình minh hoạ$', '', t.get('note', '')) + f' · {sum(1 for f in FIGS if f["b"] == b)} hình minh hoạ'
    else:
        v = json.load(open(R + '/tools/daitu/out/books.json'))['tmh-gt']
        b = td['books']['tmh-gt']
        b.update({'pages': v['pages'], 'size': v['size'], 'lessons': v['lessons']})
        b['nfig'] = sum(td['lessons'][x['id']]['html'].count('<figure') for x in v['lessons'])
    s = s[:m.start(2)] + jdump(td) + s[m.end(2):]
    open(p, 'w', encoding='utf8').write(s); print(fn, mode, 'ok')
