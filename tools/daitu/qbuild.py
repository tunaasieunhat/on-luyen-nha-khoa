# Ngân hàng câu hỏi theo form chuẩn: mỗi bài N câu = Hiểu 50% (không có level) + Vận dụng 30% ('vd') + Vận dụng cao 20% ('nc').
# N = 120 với môn chuyên ngành (VLNK, BHM2), 50 với môn còn lại. Đáp án đúng chia đều 4 vị trí.
#   python3 -I qbuild.py pool              -> data/pool.json (chụp ngân hàng cũ từ index.html, chỉ chạy 1 lần)
#   python3 -I qbuild.py check             -> báo thiếu/thừa từng bài
#   python3 -I qbuild.py patch <html>…     -> ghi fixed-data.questions vào các file app
# Câu mới soạn: data/q/<bank>.txt, mỗi câu:
#   @cb | @vd | @nc   (thêm " case" nếu là tình huống lâm sàng) – áp dụng cho các câu sau đến khi gặp @ mới
#   ? câu hỏi
#   + đáp án đúng
#   - đáp án sai (3 dòng)
#   = giải thích
import os, re, sys, json, glob, collections
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..'); DATA = D + '/data'
os.makedirs(DATA + '/q', exist_ok=True)
H = open(R + '/index.html', encoding='utf8').read()
J = lambda i, s=H: json.loads(re.search(r'<script type="application/json" id="%s">(.*?)</script>' % i, s, re.S).group(1).replace('<\\/', '</'))
jdump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
BIG = {'Vật liệu nha khoa': 120, 'Bệnh học miệng - Hàm mặt 2': 120, 'Cắn khớp học': 120}
SHARE = {'cb': .5, 'vd': .3, 'nc': .2}


def targets(n):
    a = {'cb': round(n * .5), 'vd': round(n * .3)}; a['nc'] = n - a['cb'] - a['vd']; return a


def lv(q): return q.get('level') if q.get('level') in ('vd', 'nc') else 'cb'


def parse(path):
    bank = os.path.basename(path)[:-4]; out = []; cur = None; level = 'cb'; case = False
    for ln in open(path, encoding='utf8').read().split('\n'):
        ln = ln.rstrip()
        if not ln or ln.startswith('#'): continue
        tag, rest = ln[0], ln[1:].strip()
        if tag == '@':
            p = rest.split(); level = p[0]; case = 'case' in p[1:]; assert level in SHARE, ln
        elif tag == '?':
            cur = {'q': rest, 'ok': None, 'bad': [], 'ex': '', 'level': level, 'case': case}; out.append(cur)
        elif tag == '+': cur['ok'] = rest
        elif tag == '-': cur['bad'].append(rest)
        elif tag == '=': cur['ex'] = rest
        elif cur and cur['ex']: cur['ex'] += ' ' + ln.strip()
        else: raise ValueError(f'{path}: {ln[:60]}')
    for i, c in enumerate(out):
        assert c['ok'] and len(c['bad']) == 3 and c['ex'], (path, i + 1, c['q'][:60])
        assert len({c['ok'], *c['bad']}) == 4, (path, 'trùng đáp án', c['q'][:60])
    return bank, out


def subjects():
    F = J('fixed-data'); m = {}
    for s in F['subjects']:
        for i, l in enumerate(s['lessons']): m[l['id']] = (s['name'], f'{l["name"]}: {l["title"]}', l.get('file', ''), i + 1)
    return F, m


def new_questions(LES):
    out = collections.defaultdict(list)
    for p in sorted(glob.glob(DATA + '/q/*.txt')):
        bank, qs = parse(p); sj, topic, fn, no = LES[bank]
        short = bank.replace('-bai-', '-b')
        for k, c in enumerate(qs):
            q = {'id': f'{short}-n{k + 1:03d}', 'subject': sj, 'topic': topic, 'q': c['q'], 'opts': [c['ok']] + c['bad'], 'explain': c['ex'],
                 'source': 'pdf', 'file': fn, 'bank': bank}
            if c['level'] != 'cb': q['level'] = c['level']
            if c['case']: q['kind'] = 'case'
            out[bank].append(q)
    return out


def place(q, pos):
    o = q.pop('opts'); ok = o[0]; bad = o[1:]
    q['options'] = bad[:pos] + [ok] + bad[pos:]; q['answer'] = pos
    return q


def select(cands, k, cnt):
    # câu cũ (đã có answer) ưu tiên trước, giữ thứ tự, cân vị trí đáp án; thiếu thì bù câu mới (opts) đặt vào vị trí đang ít nhất.
    chosen = []; old = [q for q in cands if 'opts' not in q]; new = [q for q in cands if 'opts' in q]
    byp = {p: [q for q in old if q['answer'] == p] for p in range(4)}
    while len(chosen) < k and any(byp.values()):
        p = min((p for p in range(4) if byp[p]), key=lambda p: (cnt[p], p))
        chosen.append(byp[p].pop(0)); cnt[p] += 1
    for q in new[:k - len(chosen)]:
        pos = min(range(4), key=lambda p: (cnt[p], p)); chosen.append(place(dict(q), pos)); cnt[pos] += 1
    return chosen


def build():
    F, LES = subjects(); pool = json.load(open(DATA + '/pool.json', encoding='utf8')); NEW = new_questions(LES)
    by = collections.defaultdict(lambda: collections.defaultdict(list))
    for q in pool: by[q['bank']][lv(q)].append(q)
    for b, qs in NEW.items():
        for q in qs: by[b][lv(q)].insert(0, q) if False else None
    out, report = [], []
    for s in F['subjects']:
        n = BIG.get(s['name'], 50); tg = targets(n)
        for l in s['lessons']:
            b = l['id']; cnt = collections.Counter(); got = {}
            for L in ('cb', 'vd', 'nc'):
                c = [q for q in NEW.get(b, []) if lv(q) == L] + by[b][L]
                sel = select(c, tg[L], cnt); got[L] = len(sel); out += sel
            report.append((s['name'], b, n, got, dict(cnt)))
    return F, out, report


if sys.argv[1] == 'pool':
    p = DATA + '/pool.json'
    if os.path.exists(p): sys.exit('pool.json đã có')
    json.dump(J('fixed-data')['questions'], open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=0); print('đã chụp')
elif sys.argv[1] == 'check':
    F, out, rep = build(); miss = 0
    for sj, b, n, got, cnt in rep:
        tg = targets(n); lack = {L: tg[L] - got[L] for L in tg if got[L] < tg[L]}; miss += sum(lack.values())
        print(f'{b:12s} {got} vị trí {dict(sorted(cnt.items()))}' + (f'  THIẾU {lack}' if lack else ''))
    print('tổng', len(out), 'câu; còn thiếu', miss)
elif sys.argv[1] == 'patch':
    F, out, rep = build()
    for f in sys.argv[2:]:
        s = open(f, encoding='utf8').read(); m = re.search(r'(<script type="application/json" id="fixed-data">)(.*?)(</script>)', s, re.S)
        fd = json.loads(m.group(2).replace('<\\/', '</')); fd['questions'] = out; fd['version'] = max(fd.get('version', 0), 10)
        s = s[:m.start(2)] + jdump(fd) + s[m.end(2):]; open(f, 'w', encoding='utf8').write(s); print(f, len(out), 'câu')
