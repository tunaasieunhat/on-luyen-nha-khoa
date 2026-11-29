# AVCN3 (Anh văn chuyên ngành 3 – Research in Dentistry): w1–w4.txt + extra.py
#   -> out/lessons.json (B0, B1–B10), out/vt.json (Luyện từ 5 bậc, u = 300 + bài), out/questions.json, out/flashcards.json, out/meta.json
# python3 -I build.py
import os, re, json, html, math, zlib, glob, importlib.util
D = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('extra', os.path.join(D, 'extra.py')); X = importlib.util.module_from_spec(spec); spec.loader.exec_module(X)
OUT = os.path.join(D, 'out'); os.makedirs(OUT, exist_ok=True)
E = lambda s: html.escape(str(s), quote=False)
EA = lambda s: html.escape(str(s), quote=True)
norm = lambda s: re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()
POS = {'N-COUNT': 'danh từ đếm được', 'N-UNCOUNT': 'danh từ không đếm được', 'N-PLURAL': 'danh từ số nhiều', 'V-T': 'động từ (có tân ngữ)',
       'V-I': 'động từ (không cần tân ngữ)', 'ADJ': 'tính từ'}
SRCSHORT = {'L': 'Bài giảng của cô', 'N1': 'Bài báo sâu răng Nepal', 'N2': 'Bài báo màu răng', 'N3': 'Tổng quan vệ sinh răng miệng',
            'N4': 'Tổng quan khay trong suốt', 'N5': 'Ca bệnh nha chu'}


# ---------- đọc dữ liệu ----------
def load():
    L, W = {}, {}
    for f in sorted(glob.glob(os.path.join(D, 'w*.txt'))):
        cur = None; b = None
        for ln in open(f, encoding='utf8').read().split('\n'):
            if not ln.strip(): continue
            if ln.startswith('# B'):
                m = re.match(r'# B(\d+) \| (.+?) – (.+?) \| (.+)', ln); assert m, ln
                b = int(m.group(1)); L[b] = {'en': m.group(2).strip(), 'vi': m.group(3).strip(), 'intro': m.group(4).strip(), 'order': []}; continue
            tag, rest = ln[0], ln[1:].strip()
            if tag == '@':
                p = [x.strip() for x in rest.split(' | ')]; assert len(p) == 6, ln
                cur = {'t': p[0], 'ipa': p[1], 'say': p[2], 'm': p[3], 'pos': p[4], 'src': p[5].split(','), 'b': b}
                assert cur['pos'] in POS, ln
                assert all(x.strip() in X.SRC for x in cur['src']), ln
                cur['src'] = [x.strip() for x in cur['src']]
                assert cur['t'] not in W, ('trùng', cur['t'])
                W[cur['t']] = cur; L[b]['order'].append(cur['t'])
            elif tag == '+': cur['hook'] = rest
            elif tag == '=':
                en, _, vi = rest.partition(' => '); assert vi, ln; cur['ex'] = en.strip(); cur['exv'] = vi.strip()
            elif tag == '~':
                cur['ch'] = [[y.strip() for y in x.split(' = ', 1)] for x in rest.split(' | ')]
                assert all(len(c) == 2 and c[0] and c[1] for c in cur['ch']), ln
            elif tag == '!': cur['kw'] = rest
            else: raise SystemExit('dòng lạ: ' + ln)
    for w in W.values():
        w['en'] = ' '.join(c[0] for c in w['ch'])
        if not w['en'].endswith('.'): w['en'] += '.'
    return L, W


def term_pat(term):
    ws = term.split()
    return r'(?<![A-Za-z])' + r'\s+'.join(re.escape(w) + r'(?:s|es|d|ed|ing)?' for w in ws) + r'(?![A-Za-z-])'


def check(L, W):
    errs = []
    for t, w in W.items():
        for k in ('hook', 'ex', 'ch', 'kw'):
            if k not in w: errs.append(f'{t}: thiếu {k}')
        if 'ex' in w and not re.search(term_pat(t), w['ex'], re.I): errs.append(f'{t}: ví dụ không chứa từ: {w["ex"]}')
        if 'ch' in w and not re.search(term_pat(t), w['ch'][0][0], re.I) and not re.search(term_pat(t), w['en'], re.I):
            errs.append(f'{t}: định nghĩa không chứa từ: {w["en"]}')
    assert sorted(L) == list(range(1, 11)), sorted(L)
    for b in X.X: assert b in L
    return errs


LS, W = load()
errs = check(LS, W)
if errs: raise SystemExit('\n'.join(errs))


def pattern(w):
    en, pos = w['en'], w['pos']
    if pos.startswith('V') or re.match(r'^To\s', en): return 4
    if pos == 'ADJ': return 5
    if pos == 'N-COUNT': return 1 if re.search(r'\b(is|are) (someone|a person|people)\b', en) else 2
    return 3


def stem_def(w):
    m = re.sub(term_pat(w['t']), '_____', w['en'], count=1, flags=re.I)
    m = re.sub(r'\b(A|a)n? _____', lambda x: x.group(1) + '/' + ('An' if x.group(1) == 'A' else 'an') + ' _____', m)
    return m


def blank_ex(w):
    return re.sub(term_pat(w['t']), '_____', w['ex'], count=1, flags=re.I)


SAY_SVG = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9z"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/></svg>'


def say_btn(t, cls='vw-say'):
    return f'<button class="{cls}" type="button" data-say="{EA(t)}" aria-label="Nghe đọc {EA(t)}">{SAY_SVG}</button>'


def hl(text, term):
    s = E(text)
    return re.sub(term_pat(E(term)), lambda m: f'<b>{m.group(0)}</b>', s, count=1, flags=re.I)


PATL = {1: 'từ chỉ NGƯỜI', 2: 'danh từ đếm được', 3: 'danh từ không đếm được / số nhiều (không có a/an)', 4: 'ĐỘNG TỪ (To ___ is to…)', 5: 'TÍNH TỪ'}


def card(w):
    chips = ''.join(f'<span class="ck"><i>{E(a)}</i><small>{E(b)}</small></span>' for a, b in w['ch'])
    src = ' · '.join(SRCSHORT[s] for s in w['src'])
    return (f'<div class="vw" id="vw-{re.sub(r"[^a-z0-9]+", "-", w["t"].lower())}">'
            f'<div class="vw-h">{say_btn(w["t"])}<div class="vw-hw"><b class="vw-t">{E(w["t"])}</b> <span class="vw-ipa">{E(w["ipa"])}</span>'
            f'<span class="vw-s">Đọc gần giống: <b>{E(w["say"])}</b></span></div></div>'
            f'<p class="vw-m">{E(w["m"])}<span class="vw-pos">{E(POS[w["pos"]])}</span></p>'
            f'<p class="vw-hook"><strong>Nhớ nhanh:</strong> {E(w["hook"])}</p>'
            f'<p class="vw-ex"><strong>Ví dụ:</strong> <span lang="en">{hl(w["ex"], w["t"])}</span> {say_btn(w["ex"], "vw-say sm")}<br><span class="vw-exv">→ {E(w["exv"])}</span></p>'
            f'<div class="vw-def"><div class="vw-dl"><strong>Định nghĩa tiếng Anh</strong> · đọc theo từng cụm → {E(PATL[pattern(w)])}</div><div class="vw-ck" lang="en">{chips}</div></div>'
            f'<p class="vw-kw">Trong đề thấy <b>{E(w["kw"])}</b> → chọn <b class="vw-ans">{E(w["t"])}</b><span class="vw-src">Nguồn: {E(src)}</span></p></div>')


def tbl(head, rows, cls=None):
    c = cls or f'c{len(head)}'
    return (f'<div class="tbl"><table class="{c}"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in rows) + '</tbody></table></div>')


def note(kind, label, body):
    return f'<div class="th-note {kind}"><p><strong>{label}</strong> {body}</p></div>'


class Doc:
    def __init__(self, key): self.key, self.toc, self.html = key, [], []
    def h3(self, t):
        k = len(self.toc) + 1; hid = f'th-{self.key}-{k}'; t = f'{k}. {t}'
        self.toc.append({'id': hid, 't': t}); self.html.append(f'<h3 id="{hid}">{E(t)}</h3>')
    def add(self, s): self.html.append(s)
    def text(self): return ''.join(self.html)


def words_count(h):
    return len(re.findall(r'\w+', re.sub(r'<[^>]+>', ' ', h)))


def src_line(code):
    lab, title, url = X.SRC[code]
    t = f'<b>{E(lab)}:</b> <span lang="en">{E(title)}</span>'
    if url: t += f' · <a href="{EA(url)}" target="_blank" rel="noopener">xem bài gốc</a>'
    return t


def slug(s): return re.sub(r'[^A-Za-z0-9]+', '-', s).strip('-')


VT_BTN = lambda u, label: f'<p class="vt-go"><button class="btn btn-sm btn-scrub" type="button" data-vt="{u}">{label}</button></p><div class="vt-prog" data-vtu="{u}"></div>'
BANGTU = '<p class="vt-go"><button class="btn btn-sm" type="button" data-thpdf="avcn3-bangtu">Tải bảng từ tóm tắt để in (10 bài, mỗi bài 1 trang)</button></p>'
BOOKFILE = 'GiaoTrinh-Anh-van-chuyen-nganh-3.pdf'
lessons, meta = {}, []
for b in range(1, 11):
    L = LS[b]; x = X.X[b]; ws = [W[t] for t in L['order']]
    d = Doc(f'a3b{b}')
    d.add(note('goal', 'Bài này học gì:', E(L['intro'])))
    d.add('<div class="th-note why"><p><strong>Từ trong bài lấy từ:</strong></p><ul>' + ''.join(f'<li>{src_line(c)}</li>' for c in x['src']) + '</ul></div>')
    d.add(note('tip', f'Cách học {len(ws)} từ trong 15–20 phút:', '① Bấm loa nghe từng từ, đọc theo 2–3 lần. ② Nhớ <b>nghĩa ngắn</b> và câu <b>Nhớ nhanh</b>. '
               '③ Đọc câu ví dụ (lấy theo nội dung bài báo của lớp) và định nghĩa theo từng cụm. ④ Bấm <b>Luyện từ 5 bậc</b> ở cuối bài.'))
    d.h3('Bảng từ nhanh')
    d.add(tbl(['Từ', 'Đọc gần giống', 'Nghĩa'], [[f'<strong>{E(w["t"])}</strong>', E(w['say']), E(w['m'])] for w in ws], 'c3 vw-tb'))
    d.add(BANGTU)
    d.add(note('key', 'Đọc gần giống:', 'chữ IN HOA là âm đọc mạnh (trọng âm). Cách đọc bằng chữ Việt chỉ gần đúng, hãy bấm loa nghe giọng chuẩn rồi đọc theo.'))
    d.h3('Học từng từ')
    for w in ws: d.add(card(w))
    if x.get('table'):
        cap, head, rows = x['table']
        d.h3(cap); d.add(tbl(head, rows))
    d.h3('Từ dễ nhầm')
    d.add(tbl(['Cặp từ', 'Phân biệt nhanh'], [[f'<strong>{E(a)}</strong> – <strong>{E(c)}</strong>', E(z)] for a, c, z in x['confuse']]))
    d.add(note('tip', 'Mẹo nhớ:', E(x['tip'])))
    d.h3('Đọc hiểu: trích từ bài báo')
    src, en, vi, q, a = x['read']
    src = re.sub(r'^(N\d|Lecture)\b', lambda m: SRCSHORT.get(m.group(1), 'Bài giảng của cô'), src)
    d.add(f'<p class="a3-src">{E(src)}</p><blockquote class="a3-read" lang="en">{E(en)} {say_btn(en, "vw-say sm")}</blockquote>'
          f'<ul><li><strong>Dịch:</strong> {E(vi)}</li><li><strong>Câu hỏi thử:</strong> <span lang="en">"{E(q)}"</span> → Đáp án: <span lang="en">{E(a)}</span>.</li></ul>')
    if x['fix']:
        d.h3('Sửa lỗi hay gặp trong slide')
        d.add('<p>Một số slide thuyết trình của lớp có lỗi chính tả hoặc dịch chưa đúng. Khi ôn, học theo cách viết đúng dưới đây:</p>')
        d.add(tbl(['Trong slide ghi', 'Sửa lại'], [[E(a), z] for a, z in x['fix']]))
    d.h3('Keyword làm trắc nghiệm')
    d.add('<p>Thấy cụm từ ở cột trái trong câu hỏi thì chọn từ ở cột phải.</p>')
    d.add(tbl(['Thấy trong đề', 'Chọn đáp án'], [[f'<span lang="en">{E(w["kw"])}</span>', f'<strong>{E(w["t"])}</strong>'] for w in sorted(ws, key=lambda w: w['t'].lower())]))
    d.h3('Luyện tập')
    d.add('<p>Luyện từ 5 bậc đi từ dễ đến khó: <b>nghe và chọn nghĩa</b> → <b>nghĩa Việt ra từ</b> → <b>keyword ra từ</b> → <b>định nghĩa ra từ</b> → <b>điền từ vào câu</b>. '
          'Đúng thì từ lên bậc, sai thì xuống một bậc và được hỏi lại. Từ nào qua đủ 5 bậc là đã thuộc.</p>')
    d.add(VT_BTN(300 + b, f'Luyện từ 5 bậc · Bài {b}'))
    d.add('<p>Sau đó làm câu hỏi của bài này trong <b>Câu hỏi hệ thống</b> (môn AVCN3).</p>')
    h = d.text()
    fn = f'AVCN3-Bai-{b:02d}-{slug(L["en"])}.pdf'
    lessons[f'avcn3-b{b}'] = {'pages': '', 'note': f'{len(ws)} từ vựng', 'srcline': f'{len(ws)} từ vựng · có loa đọc, mẹo nhớ, ví dụ theo bài báo của lớp',
                              'pdf': f'pdf/{fn}', 'file': fn, 'cta': 'Học từ vựng', 'mins': max(1, math.ceil(words_count(h) / 200)), 'toc': d.toc, 'html': h}
    meta.append({'b': b, 'id': f'avcn3-b{b}', 'name': f'Bài {b}', 'title': f'{L["en"]} – {L["vi"]}', 'en': L['en'], 'vi': L['vi'], 'file': fn, 'n': len(ws)})

# ---------- B0: Bắt đầu từ đây ----------
d = Doc('a3b0')
d.add(note('goal', 'Đọc bài này trước:', 'khoảng 10 phút. Bài cho biết môn học gì, cách đọc một bài báo quốc tế, các bài báo lớp đã dịch, những lỗi hay gặp trong slide và lộ trình học 10 bài.'))
d.h3('Môn này học gì?')
d.add(f'<p>Anh văn chuyên ngành 3 học <b>tiếng Anh để đọc nghiên cứu và bài báo quốc tế</b> về nha khoa. Giáo trình gom <b>{len(W)} từ</b> từ bài giảng '
      '<i>Research in Dentistry</i> của cô và từ các bài báo lớp đã dịch, chia theo chủ đề thành <b>10 bài</b>:</p>')
d.add(tbl(['Bài', 'Chủ đề', 'Số từ'], [[f'<b>Bài {m["b"]}</b>', f'<span lang="en">{E(m["en"])}</span> – {E(m["vi"])}', str(m['n'])] for m in meta]))
d.add(note('tip', 'Hai nhóm từ:', 'Bài 1–6 là <b>từ vựng nghiên cứu</b> (loại bài báo, cấu trúc IMRaD, phương pháp, thống kê) dùng được cho mọi bài báo. '
           'Bài 7–10 là <b>từ vựng chuyên khoa</b> (sâu răng, chỉnh nha, nha chu, nội nha – phục hình – thẩm mỹ) lấy từ bài báo của lớp.'))
d.h3('Đọc một bài báo quốc tế trong 5 bước')
d.add('<ol><li><b>Title</b>: đọc tiêu đề, tìm từ khóa cuối tiêu đề để biết loại bài (<i>a case report</i>, <i>a systematic review</i>…).</li>'
      '<li><b>Abstract</b>: đọc 4 ý Background – Methods – Results – Conclusion.</li>'
      '<li><b>Keywords</b>: kiểm tra chủ đề chính.</li>'
      '<li><b>Tables và Figures</b>: nhìn bảng, biểu đồ để thấy kết quả chính.</li>'
      '<li><b>Discussion và Conclusion</b>: tác giả giải thích kết quả, nêu hạn chế (limitations).</li></ol>')
d.add(tbl(['Phần', 'Câu hỏi tự đặt'], [['<b>I</b>ntroduction', 'Why was the study done? – Vì sao làm nghiên cứu?'], ['<b>M</b>ethods', 'How was it done? – Làm như thế nào?'],
                                         ['<b>R</b>esults', 'What did they find? – Tìm thấy gì?'], ['<b>D</b>iscussion', 'What do the findings mean? – Kết quả có ý nghĩa gì?']]))
d.h3('Các bài báo lớp đã dịch')
d.add(tbl(['Bài báo', 'Loại bài', 'Từ học ở'],
          [[src_line('N1'), 'Analytical cross-sectional study', 'Bài 2, 4, 5, 6, 7'], [src_line('N2'), 'Nghiên cứu cắt ngang mô tả', 'Bài 3, 10'],
           [src_line('N3'), 'Systematic review + meta-analysis', 'Bài 2, 5, 6, 7'], [src_line('N4'), 'Systematic review (PRISMA)', 'Bài 2, 5, 8'],
           [src_line('N5'), 'Case report', 'Bài 2, 9']]))
d.h3('Lỗi hay gặp trong slide của lớp')
d.add('<p>Khi ôn từ slide thuyết trình, chú ý các chỗ viết sai sau (mỗi bài có mục sửa lỗi riêng):</p>')
d.add(tbl(['Trong slide ghi', 'Sửa lại', 'Xem bài'], [[E(a), z, f'Bài {b}'] for b in range(1, 11) for a, z in X.X[b]['fix']]))
d.h3('Đọc phiên âm (IPA)')
IPA = [('ˈ', 'đặt trước âm đọc mạnh; trong dòng Đọc gần giống viết IN HOA', 'reˈsearch → ri-XƠ-ch'), ('θ', 'đầu lưỡi giữa hai răng, thổi hơi', 'thesis, therapy'),
       ('ʃ', 'gần “s” uốn lưỡi', 'section, malocclusion'), ('ʒ', 'gần “gi” rung', 'inclusion, intrusion'), ('tʃ', 'gần “ch” bật hơi', 'research, chief'),
       ('dʒ', 'gần “ch” rung (j)', 'journal, gingiva'), ('ə', '“ơ” rất nhẹ', 'analysis, abstract'), ('ɜː', '“ơ” kéo dài', 'research, journal'),
       ('s, z, t, d ở cuối từ', 'đọc rõ âm cuối, đừng nuốt', 'results, methods, cohort')]
d.add(tbl(['Ký hiệu', 'Đọc gần như', 'Ví dụ trong môn'], [[f'<b>{E(a)}</b>', E(b2), f'<span lang="en">{E(c)}</span>'] for a, b2, c in IPA]))
d.h3('Lộ trình 10 ngày')
d.add('<p>Mỗi ngày khoảng <b>20 phút</b>: học một bài mới, rồi vào <b>Luyện từ 5 bậc</b> để ôn cả từ cũ (app tự đưa lại từ sắp quên), cuối cùng làm Câu hỏi hệ thống của bài đó.</p>')
d.add(tbl(['Ngày', 'Học mới', 'Ôn'], [[f'<b>Ngày {m["b"]}</b>', f'Bài {m["b"]} · <span lang="en">{E(m["en"])}</span>', '—' if m['b'] == 1 else f'Luyện từ Bài 1–{m["b"] - 1}'] for m in meta]))
d.add(VT_BTN(300, 'Luyện từ 5 bậc · cả 10 bài'))
d.add(BANGTU)
h = d.text()
lessons['avcn3-b0'] = {'pages': '', 'note': 'bắt đầu từ đây', 'srcline': 'Cách đọc bài báo quốc tế, các bài báo của lớp, lỗi hay gặp trong slide, lộ trình 10 ngày',
                       'pdf': 'pdf/AVCN3-Bai-00-Bat-dau-tu-day.pdf', 'file': 'AVCN3-Bai-00-Bat-dau-tu-day.pdf', 'cta': 'Đọc trước',
                       'mins': max(1, math.ceil(words_count(h) / 200)), 'toc': d.toc, 'html': h}
ORDER = ['avcn3-b0'] + [f'avcn3-b{b}' for b in range(1, 11)]
json.dump({'order': ORDER, 'lessons': lessons}, open(os.path.join(OUT, 'lessons.json'), 'w', encoding='utf8'), ensure_ascii=False)
json.dump(meta, open(os.path.join(OUT, 'meta.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)

# ---------- Luyện từ 5 bậc ----------
vt = []
for b in range(1, 11):
    for t in LS[b]['order']:
        w = W[t]
        vt.append({'t': t, 'u': 300 + b, 'ipa': w['ipa'], 'm': w['m'], 'kw': w['kw'], 'd': stem_def(w), 'x': blank_ex(w), 'xv': w['exv'], 'p': pattern(w)})
        assert '_____' in vt[-1]['x'] and '_____' in vt[-1]['d'], (t, vt[-1])
json.dump(vt, open(os.path.join(OUT, 'vt.json'), 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))


# ---------- câu hỏi ----------
def rng(seed):
    st = [zlib.crc32(seed.encode()) or 1]
    def r():
        st[0] = (st[0] * 1103515245 + 12345) & 0x7fffffff; return st[0]
    return r


def mix(seed, right, wrong):
    """Trả về (options, answer) với vị trí đáp án cố định theo seed."""
    opts = sorted([right] + list(wrong[:3]), key=lambda o: zlib.crc32((seed + '|' + o).encode()))
    return opts, opts.index(right)


def pick(seed, pool, k, key):
    r = rng(seed + '#'); pool = list(pool); out, seen = [], set()
    while pool and len(out) < k:
        x = pool.pop(r() % len(pool)); v = key(x)
        if v not in seen: seen.add(v); out.append(x)
    return out


def distract(w, k=3, key=lambda x: x['t'], same_pat=False):
    same = [x for x in W.values() if x['b'] == w['b'] and x['t'] != w['t'] and key(x) != key(w)]
    other = [x for x in W.values() if x['b'] != w['b'] and key(x) != key(w)]
    pref = [x for x in same if pattern(x) == pattern(w)] if same_pat else []
    out = pick(w['t'] + key.__name__ + str(same_pat), pref, k, key)
    seen = {key(x) for x in out}
    for x in pick(w['t'] + 's', same, 20, key) + pick(w['t'] + 'o', other, 20, key):
        if len(out) >= k: break
        if key(x) not in seen: seen.add(key(x)); out.append(x)
    return out


def m_of(x): return x['m'][0].upper() + x['m'][1:]


QS, FC = [], []
for b in range(1, 11):
    M = meta[b - 1]; topic = f'Bài {b}: {M["title"]}'; bank = f'avcn3-b{b}'; ws = [W[t] for t in LS[b]['order']]; n = 0

    def add(q, right, wrong, explain, level=None, tag=''):
        global n
        n += 1; qid = f'{bank}-{tag}{n:03d}'
        opts, ans = mix(qid, right, wrong)
        assert len(set(opts)) == 4, (qid, opts)
        o = {'id': qid, 'subject': 'AVCN3', 'topic': topic, 'q': q, 'options': opts, 'answer': ans, 'explain': explain, 'source': 'pdf', 'file': M['file'], 'bank': bank}
        if level: o['level'] = level
        QS.append(o)
    for w in ws:   # cơ bản: nghĩa
        add(f'Từ “{w["t"]}” có nghĩa là gì?', m_of(w), [m_of(x) for x in distract(w, key=lambda x: x['m'])],
            f'Bài {b} · {w["t"]} [{w["pos"]}] = {w["m"]}. Keyword: {w["kw"]}.')
    for w in ws:   # cơ bản: nghĩa Việt → từ
        add(f'Từ tiếng Anh nào có nghĩa là “{w["m"]}”?', w['t'], [x['t'] for x in distract(w)], f'Bài {b} · {w["m"]} = {w["t"]} {w["ipa"]}.')
    for w in ws:   # vận dụng: định nghĩa → từ
        add(f'Chọn từ điền vào chỗ trống: “{stem_def(w)}”', w['t'], [x['t'] for x in distract(w, same_pat=True)],
            f'Bài {b} · {w["t"]} = {w["m"]}. Keyword: {w["kw"]}.', 'vd')
    for w in ws:   # vận dụng: điền vào câu ví dụ
        add(f'Điền từ: “{blank_ex(w)}” (Nghĩa của câu: {w["exv"]})', w['t'], [x['t'] for x in distract(w, same_pat=True)], f'Bài {b} · {w["ex"]} → {w["exv"]}', 'vd')
    for q, o, a, e in X.NC[b]:   # nâng cao: viết tay
        add(q, o[a], [y for i, y in enumerate(o) if i != a], f'Bài {b} · {e}', 'nc', 'nc-')
    for w in ws:
        FC.append({'id': f'avcn3-fc-b{b}-{len(FC) + 1:03d}', 'subject': 'AVCN3', 'topic': topic, 'bank': bank,
                   'front': f'{w["t"]} {w["ipa"]}', 'back': f'{w["m"]} ({POS[w["pos"]]})\nVí dụ: {w["ex"]}\n→ {w["exv"]}'})
json.dump(QS, open(os.path.join(OUT, 'questions.json'), 'w', encoding='utf8'), ensure_ascii=False)
json.dump(FC, open(os.path.join(OUT, 'flashcards.json'), 'w', encoding='utf8'), ensure_ascii=False)
from collections import Counter
print('từ', len(W), '| bài', {k: (len(v['toc']), v['mins']) for k, v in lessons.items()})
print('câu hỏi', len(QS), Counter(q.get('level', 'cb') for q in QS), '| vị trí đáp án', sorted(Counter(q['answer'] for q in QS).items()), '| thẻ', len(FC), '| vt', len(vt))
