# Ôn Luyện OSCE: trạm tình huống lâm sàng (bệnh học, sang thương, toa thuốc) cho BHM2 (100 trạm/bài) và TMH (50 trạm/bài).
# Nguồn: data/<bài>.txt
#   @cb | @vd | @nc        mức cho các trạm sau (Hiểu / Vận dụng / Vận dụng cao)
#   @img fNN               hình sang thương (slides/bhm2/fig/fNN.webp) cho trạm kế tiếp
#   % tình huống           (tùy chọn) đoạn bệnh cảnh hiện trong khung riêng
#   ? câu hỏi / + đúng / - sai (3 dòng) / = giải thích
#   python3 -I osbuild.py check            -> đếm từng bài
#   python3 -I osbuild.py patch <html>…    -> ghi osce-data + khối @@OSCE-JS/@@OSCE-CSS, mở nút OSCE
import os, re, sys, json, glob, collections
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../../..')
SUBJ = [('bhm2', 'Bệnh học miệng – Hàm mặt 2', 100, [f'bhm2-b{n}' for n in range(1, 14)]),
        ('tmh', 'Tai – Mũi – Họng', 50, [f'tmh-bai-{n}' for n in range(1, 7)])]
H0 = open(R + '/index.html', encoding='utf8').read()
FD = json.loads(re.search(r'<script type="application/json" id="fixed-data">(.*?)</script>', H0, re.S).group(1).replace('<\\/', '</'))
TITLE = {l['id']: l['title'] for s in FD['subjects'] for l in s['lessons']}
jdump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

def parse(bank):
    p = f'{D}/data/{bank}.txt'
    if not os.path.exists(p): return []
    out, cur, lv, img, case = [], None, 'cb', None, None
    for ln in open(p, encoding='utf8').read().split('\n'):
        ln = ln.rstrip()
        if not ln or ln.startswith('#'): continue
        t, r = ln[0], ln[1:].strip()
        if ln.startswith('@img '): img = r.split()[1]; continue
        if t == '@': lv = r.split()[0]; assert lv in ('cb', 'vd', 'nc'), ln; continue
        if t == '%': case = r; continue
        if t == '?':
            cur = {'lv': lv, 'q': r, 'ok': None, 'bad': [], 'w': ''}
            if case: cur['c'] = case; case = None
            if img: cur['img'] = f'slides/bhm2/fig/{img}.webp'; img = None
            out.append(cur); continue
        if t == '+': cur['ok'] = r; continue
        if t == '-': cur['bad'].append(r); continue
        if t == '=': cur['w'] = r; continue
        raise ValueError((bank, ln))
    for q in out: assert q['ok'] and len(q['bad']) == 3, (bank, q['q'])
    return out

def build():
    subs, st = [], []
    for key, name, n, banks in SUBJ:
        ls = []
        for b in banks:
            qs = parse(b); cnt = [0] * 4
            want = {'cb': round(n * .5), 'vd': round(n * .3)}; want['nc'] = n - want['cb'] - want['vd']; seen = collections.Counter(); keep = []
            for q in qs:
                seen[q['lv']] += 1
                if seen[q['lv']] <= want[q['lv']]: keep.append(q)
            qs = keep
            for i, q in enumerate(qs):
                pos = min(range(4), key=lambda p: (cnt[p], (p - i) % 4)); cnt[pos] += 1
                o = q['bad'][:]; o.insert(pos, q['ok'])
                x = {'id': f'{b}-os{i + 1:03d}', 'b': b, 'lv': q['lv'], 'q': q['q'], 'o': o, 'a': pos, 'w': q['w']}
                for k in ('c', 'img'):
                    if q.get(k): x[k] = q[k]
                st.append(x)
            if qs: ls.append({'id': b, 'title': TITLE[b], 'n': len(qs)})
        subs.append({'key': key, 'name': name, 'target': n, 'lessons': ls})
    return {'v': 1, 'subjects': subs, 'st': st}

if sys.argv[1] == 'check':
    d = build(); by = collections.defaultdict(collections.Counter); pos = collections.defaultdict(collections.Counter)
    for s in d['st']: by[s['b']][s['lv']] += 1; pos[s['b']][s['a']] += 1
    for key, name, n, banks in SUBJ:
        for b in banks:
            c = by[b]; tot = sum(c.values())
            if not tot: print(b.ljust(10), 'chưa có'); continue
            want = {'cb': round(n * .5), 'vd': round(n * .3)}; want['nc'] = n - want['cb'] - want['vd']
            miss = {k: want[k] - c[k] for k in want if c[k] < want[k]}
            print(b.ljust(10), tot, dict(c), 'vị trí', [pos[b][i] for i in range(4)], ('THIẾU ' + str(miss)) if miss else '', 'hình', sum(1 for s in d['st'] if s['b'] == b and s.get('img')))
    print('tổng', len(d['st']))
    sys.exit()

if sys.argv[1] == 'patch':
    d = build(); data = jdump(d)
    JS = open(D + '/osce.js', encoding='utf8').read(); CSS = open(D + '/osce.css', encoding='utf8').read()
    MENU_OLD = re.compile(r'<!-- @@OSCE-MENU -->.*?<!-- @@OSCE-MENU-END -->', re.S)
    for f in sys.argv[2:]:
        s = open(f, encoding='utf8').read()
        s = re.sub(r'<script type="application/json" id="osce-data">.*?</script>\n?', '', s, flags=re.S)
        a = '<script type="application/json" id="fixed-data">'; assert s.count(a) == 1
        s = s.replace(a, f'<script type="application/json" id="osce-data">{data}</script>\n' + a)
        s = re.sub(r'/\* @@OSCE-JS:.*?/\* @@OSCE-JS-END \*/\n', '', s, flags=re.S)
        s = re.sub(r'/\* @@OSCE-CSS:.*?/\* @@OSCE-CSS-END \*/\n', '', s, flags=re.S)
        a = '/* @@DLS-JS-END */\n'; assert s.count(a) == 1; s = s.replace(a, a + JS)
        a = '/* @@DLS-CSS: slide Da Liễu (bản dựng lại) */\n'; assert s.count(a) == 1; s = s.replace(a, CSS + a)
        m = MENU_OLD.search(s); assert m
        btn = m.group(0)
        btn = btn.replace('class="menu-btn soon" id="go-osce" type="button" aria-disabled="true"', 'class="menu-btn" id="go-osce" type="button"')
        btn = re.sub(r'<span class="new soon">SẮP RA MẮT</span>', '<span class="new">MỚI</span>', btn)
        btn = re.sub(r'<span class="d">[^<]*</span>', '<span class="d">Trạm lâm sàng BHM2, TMH: bệnh học, sang thương, toa thuốc.</span>', btn)
        s = s[:m.start()] + btn + s[m.end():]
        open(f, 'w', encoding='utf8').write(s); print(f, len(d['st']), 'trạm', len(data) // 1024, 'KB')
