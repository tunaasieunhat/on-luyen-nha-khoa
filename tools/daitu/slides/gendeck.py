# Sinh slide HTML (định dạng giống slide Da Liễu / AVCN2) từ bài lý thuyết trong theory-data, cho các bài chưa có slide.
#   python3 -I gendeck.py            -> out/gs.json (môn nội dung), out/a3.json (AVCN3), ảnh ra slides/<môn>/fig/
# Slide nội dung: mỗi mục h3/h4 một slide (≤ 5 ý, 1 bảng ≤ 6 dòng, 1 hình, 1 khung giải thích); dài thì tách "(tiếp)".
# Mục tiêu lấy từ khung "Học xong bài này"; Tổng kết từ "Ghi nhớ cả bài" (không có thì lấy thẻ "Ý chính");
# cứ ~6 slide chèn 1 slide trắc nghiệm 3 câu (Hiểu, Vận dụng, Vận dụng cao) lấy từ ngân hàng câu hỏi của bài.
import os, re, json, html as H, base64, random, zlib, glob
from html.parser import HTMLParser
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../../..'); OUT = D + '/out'; os.makedirs(OUT, exist_ok=True)
SRC = open(R + '/index.html', encoding='utf8').read()
J = lambda i: json.loads(re.search(r'<script type="application/json" id="%s">(.*?)</script>' % i, SRC, re.S).group(1).replace('<\\/', '</'))
T, F = J('theory-data'), J('fixed-data')
COURSE = {'vlnk': ('Vật liệu nha khoa', 21, 'vlnk'), 'bhm2': ('Bệnh học miệng – Hàm mặt 2', 13, 'bhm2'), 'nhi': ('Nhi khoa', 9, 'nhi'),
          'mat': ('Mắt', 5, 'mat'), 'tmh': ('Tai – Mũi – Họng', 6, 'tmh'), 'ckh': ('Cắn khớp học', 13, 'ckh'),
          'nhith': ('Nhi khoa thực hành', 6, 'nhith'), 'tmhth': ('Tai – Mũi – Họng thực hành', 10, 'tmhth'),
          'dlth': ('Da Liễu thực hành', 10, 'dlth'), 'gpr': ('Giải phẫu răng', 21, 'gpr'), 'shm': ('Sinh học miệng', 7, 'shm'),
          'mpnk': ('Mô Phỏng Nha Khoa', 13, 'mpnk')}
TARGET = [f'vlnk-bai-{n}' for n in range(12, 22)] + [f'bhm2-b{n}' for n in range(1, 14)] + [f'nhi-bai-{n}' for n in range(1, 10)] + \
         [f'mat-bai-{n}' for n in range(1, 6)] + [f'tmh-bai-{n}' for n in range(1, 7)] + [f'ckh-b{n}' for n in range(1, 14)]
# 8/12/2026: thêm slide cho 6 sách chỉ có giáo trình; NEW=1 chỉ sinh các bộ này rồi gộp vào out/gs.json cũ
NEW = [f'nhith-bai-{n}' for n in range(1, 7)] + [f'tmhth-bai-{n}' for n in range(1, 11)] + [f'dlth-bai-{n}' for n in range(1, 11)] + \
      [f'gpr-bai-{n}' for n in range(1, 22)] + [f'shm-bai-{n}' for n in range(1, 8)] + [f'mpnk-bai-{n}' for n in range(1, 14)]
if os.environ.get('NEW'): TARGET = NEW
import sys; sys.path.insert(0, D); from recap_extra import RECAP
SVGS = []  # (svg, đường dẫn webp) – chuyển ảnh bằng svg2webp.js
if os.environ.get('ONLY'): TARGET = [t for t in TARGET if t.startswith(os.environ['ONLY'])]
TITLE = {l['id']: l for s in F['subjects'] for l in s['lessons']}
QS = {}
for q in F['questions']: QS.setdefault(q['bank'], []).append(q)
ACR = set('HIV AIDS ART TMH VMX VTG ADA ISO FDA PFM CAD CAM NSAID COX TCM SDD BSA PASI CT PMMA MMA BPO GIC ZOE APF ADS EBV HSV HPV VA TTT IL ADN DNA RNA MUAC WHO RHM CD4 TPHA RPR PCR MRSA SJS TEN ELISA DIF ECG CTE II III IV VI VII VIII IX XI XII UV LED PVS SLS EDTA CHX GP GTR GBR PRF PRP EMD BMP RCT HLA TSH EPOS FESS SSSS VDCĐ ICU CPR NAT MTA RMGIC'.split())

def sent(t):
    w = t.split(' ')
    out = []
    for i, x in enumerate(w):
        core = re.sub(r'[^\wĐđ]', '', x)
        if core.upper() == core and (core in ACR or re.fullmatch(r'[A-Z]{1,3}\d+|\d+', core) or (core.isupper() and len(core) <= 4 and not re.search(r'[À-ỹ]', core) and core in ACR)):
            out.append(x)
        else: out.append(x.lower())
    s = ' '.join(out)
    m = re.search(r'[a-zà-ỹđ]', s)
    return s[:m.start()] + s[m.start()].upper() + s[m.start() + 1:] if m else s

def inline(h):
    h = re.sub(r'<(strong|b)\b[^>]*>(.*?)</\1>', lambda m: '**' + re.sub(r'<[^>]+>', '', m.group(2)) + '**', h, flags=re.S)
    h = re.sub(r'<br\s*/?>', ' ', h); h = re.sub(r'<[^>]+>', '', h)
    t = re.sub(r'\s+', ' ', H.unescape(h)).strip()
    t = re.sub(r'\*\*\s*\*\*', '', t).replace('** **', ' ')
    return t

def cap(t, n):
    if len(t) <= n: return t
    cut = t[:n]; k = max(cut.rfind('; '), cut.rfind('. '), cut.rfind(', '))
    t = (cut[:k] if k > n * 0.55 else cut.rsplit(' ', 1)[0]) + '…'
    if t.count('**') % 2: t = t.replace('…', '**…')
    return t

class Blocks(HTMLParser):
    """Tách html bài thành các khối cấp cao: (tag, class, html bên trong)."""
    def __init__(self, src):
        super().__init__(convert_charrefs=False); self.src = src; self.out = []; self.depth = 0; self.cur = None
        self.lines = src  # vị trí theo offset
        self.feed(src)
    VOID = {'img', 'br', 'hr', 'input', 'meta', 'source', 'wbr'}
    def handle_starttag(self, tag, attrs):
        if tag in self.VOID: return
        if self.depth == 0: self.cur = [tag, dict(attrs).get('class', ''), self.getpos(), self.get_starttag_text()]
        self.depth += 1
    def handle_endtag(self, tag):
        if tag in self.VOID: return
        self.depth -= 1
        if self.depth == 0 and self.cur: self.cur.append(self.getpos()); self.out.append(self.cur); self.cur = None

def blocks(h):
    # dùng offset theo dòng/cột của HTMLParser: html một dòng nên cột = offset
    h1 = h.replace('\n', ' ')
    p = Blocks(h1); res = []
    for tag, cls, (l0, c0), st, (l1, c1) in p.out:
        end = h1.find('>', c1) + 1
        res.append((tag, cls, h1[c0:end]))
    return res

def figfile(lesson, n, src):
    sub = lesson.split('-')[0]
    if not src.startswith('data:'): return src
    d = f'{R}/slides/{COURSE[sub][2]}/fig'; os.makedirs(d, exist_ok=True)
    fn = f'{lesson}-f{n:02d}.webp'; open(f'{d}/{fn}', 'wb').write(base64.b64decode(src.split(',', 1)[1]))
    return f'slides/{COURSE[sub][2]}/fig/{fn}'

def lis(ul):
    """Ý cấp 0 và cấp 1 từ <ul>/<ol>."""
    out = []
    for m in re.finditer(r'<li>(.*?)</li>(?=\s*(<li>|</ul>|</ol>|$))', ul, re.S):
        body = m.group(1); sub = re.search(r'<(ul|ol)>(.*)</\1>', body, re.S)
        head = body[:sub.start()] if sub else body
        t = inline(head)
        if t and len(t) > 170 and os.environ.get('NEW'):
            ss = [x for x in re.split(r'(?<=[.;:])\s+(?=[A-ZĐÀ-Ỹ*(])', t) if x]
            if len(ss) > 1:
                out.append([cap(ss[0], 170), 0]); out.extend([cap(x, 150), 1] for x in ss[1:3]); t = ''
        if t: out.append([cap(t, 210 if os.environ.get('NEW') else 160), 0])
        if sub:
            for s2 in re.findall(r'<li>(.*?)</li>', sub.group(2), re.S)[:3]:
                t2 = inline(s2)
                if t2: out.append([cap(t2, 130), 1])
    return out

def table(tb):
    rows = [[cap(inline(c), 150 if os.environ.get('NEW') else 110) for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', r, re.S)] for r in re.findall(r'<tr.*?</tr>', tb, re.S)]
    rows = [r for r in rows if r]
    if not rows: return []
    n = max(len(r) for r in rows); rows = [r + [''] * (n - len(r)) for r in rows]
    if n > 4: rows = [r[:4] for r in rows]
    return rows

def note(div, cls):
    kind = cls.split()[-1]; body = div[div.find('>') + 1:div.rfind('</div>')]
    m = re.match(r'\s*(?:<p>)?\s*<(?:strong|b)>([^<]{1,60}?)[:.]?\s*</(?:strong|b)>[:.]?\s*', body)
    lab = m.group(1).strip().rstrip(':') if m else {'tip': 'Mẹo nhớ', 'why': 'Hiểu nhanh', 'warn': 'Lưu ý', 'key': 'Ghi nhớ'}.get(kind, 'Ghi nhớ')
    t = inline(body[m.end():] if m else body)
    t = re.sub(r'^(\**)(\w)', lambda m: m.group(1) + m.group(2).upper(), t)
    return {'kind': kind if kind in ('tip', 'why', 'warn', 'key') else 'key', 'lab': cap(lab, 40), 't': t}

def quizzes(lesson, k):
    qs = QS.get(lesson, []); rnd = random.Random(zlib.crc32(lesson.encode()))
    pools = {lv: [q for q in qs if (q.get('level') or 'cb') == lv] for lv in ('cb', 'vd', 'nc')}
    for p in pools.values(): rnd.shuffle(p)
    out = []
    for j in range(k):
        q3 = []
        for lv, lab in (('cb', 'Hiểu'), ('vd', 'Vận dụng'), ('nc', 'Vận dụng cao')):
            if pools[lv]:
                q = pools[lv].pop(); q3.append({'lab': lab, 'p': q['q'], 'o': q['options'], 'a': q['answer'], 'why': q.get('explain') or ''})
        out.append(q3)
    return out

def deck(lesson):
    sub = lesson.split('-')[0]; course, total, _ = COURSE[sub]; L = TITLE[lesson]; b = int(re.findall(r'\d+', lesson)[-1])
    h = T['lessons'][lesson]['html']; BL = blocks(h)
    S = [{'k': 'title', 'gs': 1, 'b': b, 't': L['title'], 'course': course, 'tot': total}]
    goal, recap, slides, cur, nfig = [], [], [], None, 0
    sec, h4 = 'Mở đầu', 'Hiểu nhanh'; mode = ''; h3s = []
    def new(cont=False):
        nonlocal cur
        if cur and (cur.get('items') or cur.get('rows') or cur.get('fig') or cur.get('note')): slides.append(cur)
        cur = {'k': 'c', 'gs': 1, 'b': b, 'sec': sec, 'h': (h4 or sec) + (' (tiếp)' if cont else '')}
    new()
    for tag, cls, raw in BL:
        if tag == 'h3':
            t3 = re.sub(r'^\s*\d+(\.\d+)*\.?\s*', '', inline(raw))
            mode = 'goal' if re.match(r'Mục tiêu', t3) else ('skip' if re.match(r'Bảng kiểm', t3) else '')
            h3s.append(t3)
            sec = cap(sent(re.sub(r'^\s*\d+(\.\d+)*\.?\s*', lambda m: m.group(0), inline(raw))), 70); h4 = ''; new(); continue
        if mode == 'skip': continue
        if mode == 'goal':
            if tag in ('ul', 'ol'): goal = [cap(t, 150) for t, lv in lis(raw) if lv == 0][:5]
            continue
        if tag in ('h4', 'h5'): h4 = cap(inline(raw), 80); new(); continue
        if tag == 'div' and 'th-note' in cls:
            n = note(raw, cls)
            if 'goal' in cls:
                goal = [cap(x.strip(), 150) for x in re.split(r';\s*', n['t']) if x.strip()][:5]; continue
            if n['lab'].lower().startswith('ghi nhớ cả bài'):
                li = [inline(x) for x in re.findall(r'<li>(.*?)</li>', raw, re.S)]
                if li: recap = [cap(x, 170) for x in li if x][:8]; continue
                parts = re.split(r'(?<=[.;])\s+(?=[A-ZĐÀ-Ỹ*])', n['t'])
                if len(parts) < 3: parts = re.split(r'(?<=[.;])\s+', n['t'])
                recap = [cap(x.strip(' .;')[:1].upper() + x.strip(' .;')[1:], 170) for x in parts if len(x.strip()) > 3][:8]; continue
            n['t'] = cap(n['t'], 230)
            if cur.get('note') or len(cur.get('items', [])) > 3 or (cur.get('rows') and len(cur['rows']) > 4): new(True)
            cur['note'] = n; continue
        if tag in ('ul', 'ol'):
            for it in lis(raw):
                if len(cur.get('items', [])) >= (3 if cur.get('note') or cur.get('fig') else 4) or (cur.get('rows') and len(cur.get('items', [])) >= 1): new(True)
                cur.setdefault('items', []).append(it)
            continue
        if tag == 'p':
            t = inline(raw)
            if len(t) < 3: continue
            parts = [t] if len(t) <= 220 else [x for x in re.split(r'(?<=[.!?])\s+', t) if x][:3]
            for x in parts:
                if len(cur.get('items', [])) >= (3 if cur.get('note') or cur.get('fig') else 4): new(True)
                cur.setdefault('items', []).append([cap(x, 170), 0])
            continue
        if tag == 'table' or (tag == 'div' and 'tbl' in cls):
            rows = table(raw)
            if not rows: continue
            body = rows[1:]
            for i in range(0, max(1, len(body)), 5):
                if cur.get('rows') or cur.get('fig') or cur.get('note') or len(cur.get('items', [])) > 1: new(True)
                if not cur.get('items'): cur['tfirst'] = 1
                cur['rows'] = [rows[0]] + body[i:i + 5]
            continue
        if tag == 'figure' and '<svg' in raw and '<img' not in raw:
            sv = re.search(r'<svg.*?</svg>', raw, re.S).group(0)
            w = re.search(r'<svg[^>]*\swidth="([\d.]+)"', sv); hh = re.search(r'<svg[^>]*\sheight="([\d.]+)"', sv)
            capt = re.sub(r'^\s*Hình\s*\d+(\.\d+)*\.?\s*', '', inline(re.search(r'<figcaption>(.*?)</figcaption>', raw, re.S).group(1)) if '<figcaption>' in raw else '').replace('**', '')
            if cur.get('fig') or cur.get('rows'): new(True)
            nfig += 1; rel = f'slides/{COURSE[sub][2]}/fig/{lesson}-s{nfig:02d}.webp'; SVGS.append((sv, rel))
            cur['fig'] = {'src': rel, 'cap': cap(capt, 120) or 'Hình minh họa', 'w': int(float(w.group(1))) if w else 800, 'h': int(float(hh.group(1))) if hh else 600}
            continue
        if tag == 'figure':
            m = re.search(r'<img[^>]*src="([^"]+)"[^>]*?(?:width="(\d+)")?[^>]*?(?:height="(\d+)")?', raw)
            if not m: continue
            w = re.search(r'width="(\d+)"', raw); hh = re.search(r'height="(\d+)"', raw)
            capt = re.sub(r'^\s*Hình\s*\d+(\.\d+)*\.?\s*', '', inline(re.search(r'<figcaption>(.*?)</figcaption>', raw, re.S).group(1)) if '<figcaption>' in raw else '').replace('**', '')
            if cur.get('fig') or cur.get('rows'): new(True)
            nfig += 1
            cur['fig'] = {'src': figfile(lesson, nfig, m.group(1)), 'cap': cap(capt, 120) or 'Hình minh họa', 'w': int(w.group(1)) if w else 800, 'h': int(hh.group(1)) if hh else 600}
            continue
    new()
    # gộp slide thưa: cùng mục, không trùng bảng/hình/khung, tổng ≤ 6 ý
    packed = []
    for x in slides:
        y = packed[-1] if packed else None
        ni = len(x.get('items', [])) + len(y.get('items', [])) if y else 99
        if y and y['sec'] == x['sec'] and not (x.get('note') and y.get('note')) and not (x.get('fig') and y.get('fig')) \
           and not (x.get('rows') and y.get('rows')) and ni <= (3 if x.get('note') or y.get('note') or x.get('fig') or y.get('fig') else 4) and not (x.get('rows') and (x.get('fig') or y.get('fig'))) \
           and not (y.get('rows') and x.get('fig')) and (ni <= 1 or not (x.get('rows') or y.get('rows'))) and not ((x.get('rows') or y.get('rows')) and (x.get('note') or y.get('note')) and ni > 0):
            if x.get('items') and x['h'] != y['h'] and not x['h'].endswith('(tiếp)'):
                x['items'] = [['**' + x['h'] + '**', 0]] + x['items']
                if len(x['items']) + len(y.get('items', [])) > 4:
                    packed.append(x); continue
            if x.get('rows') and not y.get('items'): y['tfirst'] = 1
            for k in ('rows', 'fig', 'note'):
                if x.get(k): y[k] = x[k]
            y.setdefault('items', []).extend(x.get('items', []))
            if not y['items']: del y['items']
        else: packed.append(x)
    slides = packed
    for s in slides:
        if s.get('rows'): assert len({len(r) for r in s['rows']}) == 1
    if not goal:
        hs = [x for x in h3s if not re.match(r'(Ca lâm sàng|Tự lượng giá|Ghi kết quả)', x)]
        goal = [cap('Nắm được ' + x[0].lower() + x[1:], 150) if x and not re.match(r'[A-ZĐ]{2,}', x) else cap('Nắm được ' + x, 150) for x in hs][:5] or ['Nắm các ý chính của bài']
    if not recap and lesson in RECAP: recap = RECAP[lesson]
    if not recap:
        p = f'{R}/tools/daitu/data/fc/{lesson}.txt'
        if os.path.exists(p):
            recap = [cap(re.sub(r' // ', '; ', '**' + ln[1:].strip().replace(' | ', '**: ', 1)), 170) for ln in open(p, encoding='utf8') if ln.startswith('T ')][:8]
    nq = min(3, max(1, len(slides) // 6))
    Q = quizzes(lesson, nq); out = [S[0], {'k': 'goal', 'gs': 1, 'b': b, 'items': [[g, 0] for g in goal]}]
    step = max(4, len(slides) // (nq + 0)) if nq else 99
    qi = 0
    for i, s in enumerate(slides, 1):
        out.append(s)
        if qi < nq and i % step == 0 and Q[qi]:
            out.append({'k': 'quiz', 'gs': 1, 'b': b, 'title': f'Kiểm tra nhanh {qi + 1}', 'q': Q[qi]}); qi += 1
    while qi < nq:
        if Q[qi]: out.append({'k': 'quiz', 'gs': 1, 'b': b, 'title': f'Kiểm tra nhanh {qi + 1}', 'q': Q[qi]})
        qi += 1
    up = lambda x: re.sub(r'^(\**)(\w)', lambda m: m.group(1) + m.group(2).upper(), x)
    out.append({'k': 'recap', 'gs': 1, 'b': b, 'items': [[up(r), 0] for r in recap]})
    nx = TITLE.get(re.sub(r'\d+$', str(b + 1), lesson))
    out.append({'k': 'end', 'gs': 1, 'b': b, 'next': nx['title'] if nx and b < total else None})
    out[0].update(n=len(out), nq=sum(len(s['q']) for s in out if s['k'] == 'quiz'), mins=max(8, round(len(out) * 1.3)))
    return out

if __name__ == '__main__':
    G = json.load(open(OUT + '/gs.json', encoding='utf8')) if os.environ.get('NEW') else {}
    for l in TARGET:
        G[l] = deck(l); print(l, len(G[l]), 'slide', G[l][0]['nq'], 'câu', sum(1 for s in G[l] if s.get('fig')), 'hình')
    json.dump(G, open(OUT + '/gs.json', 'w', encoding='utf8'), ensure_ascii=False)
    if SVGS: json.dump(SVGS, open(OUT + '/svgs.json', 'w', encoding='utf8'), ensure_ascii=False); print('cần chuyển', len(SVGS), 'hình SVG: node svg2webp.js')
