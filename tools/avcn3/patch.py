# Vá app: thêm môn AVCN3 (giáo trình 11 bài, câu hỏi, flashcard soạn sẵn, Luyện từ 5 bậc) + nút "Ôn Luyện OSCE – sắp ra mắt"
# python3 -I patch.py <file.html>   (chạy lại nhiều lần vẫn ra cùng kết quả; chạy sau build.py / pdf.py)
import os, re, sys, json, io, base64
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, 'out')
F = sys.argv[1]; s = open(F, encoding='utf8').read(); n0 = len(s)
J = lambda f: json.load(open(os.path.join(OUT, f), encoding='utf8'))
jdump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


def once(old, new):
    global s
    if new in s: return
    assert s.count(old) == 1, (old[:90], s.count(old)); s = s.replace(old, new)


def jscript(id_):
    m = re.search(r'(<script type="application/json" id="%s">)(.*?)(</script>)' % id_, s, re.S); assert m, id_; return m


def jset(id_, txt):
    global s
    m = jscript(id_); s = s[:m.start(2)] + txt + s[m.end(2):]


META, L, QS, FC, VTW, BK = J('meta.json'), J('lessons.json'), J('questions.json'), J('flashcards.json'), J('vt.json'), J('books.json')

# 1. môn AVCN3: danh sách bài, câu hỏi, thẻ (Flashcard vẫn khoá – thẻ soạn sẵn)
fd = json.loads(jscript('fixed-data').group(2).replace('<\\/', '</'))
subj = {'name': 'AVCN3', 'lessons': [{'id': m['id'], 'name': m['name'], 'title': m['title'], 'file': m['file']} for m in META]}
names = [x['name'] for x in fd['subjects'] if x['name'] != 'AVCN3']
fd['subjects'] = [x for x in fd['subjects'] if x['name'] != 'AVCN3']
fd['subjects'].insert(names.index('AVCN2') + 1, subj)
fd['questions'] = [q for q in fd['questions'] if q.get('subject') != 'AVCN3'] + QS
fd['flashcards'] = [c for c in fd.get('flashcards', []) if c.get('subject') != 'AVCN3'] + FC
jset('fixed-data', jdump(fd))

# 2. bài lý thuyết + giáo trình trọn bộ + bảng từ
td = json.loads(jscript('theory-data').group(2).replace('<\\/', '</'))
for k in [k for k in td['lessons'] if k.startswith('avcn3-')]: del td['lessons'][k]
for k in L['order']: td['lessons'][k] = L['lessons'][k]
from PIL import Image
im = Image.open(os.path.join(OUT, 'print', 'cover2x.png')).convert('RGB').resize((600, 850), Image.LANCZOS)
buf = io.BytesIO(); im.save(buf, 'WEBP', quality=86, method=6)
td['books']['avcn3-gt'] = {**BK['avcn3-gt'], 'cover': 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()}
td['books']['avcn3-bangtu'] = BK['avcn3-bangtu']
jset('theory-data', jdump(td))

# 3. Luyện từ 5 bậc: bài 0 của AVCN3, từ vựng (u = 300 + bài), chọn đúng môn khi luyện
i = s.index('/* @@VT-JS */'); j = s.index('/* @@VT-JS-END */'); b = s[i:j]
A3 = "AVCN3: [\n  { id: 'avcn3-b0', name: 'Bài 0', title: 'Bắt đầu từ đây – Cách học môn AVCN3', file: 'AVCN3-Bai-00-Bat-dau-tu-day.pdf' }\n] "
if 'AVCN3: [' not in b:
    k = b.index('var VT_WORDS = '); e = b.rindex('] };', 0, k)
    b = b[:e] + '],\n' + A3 + b[e + 1:]
k = b.index('var VT_WORDS = ') + len('var VT_WORDS = ')
arr, end = json.JSONDecoder().raw_decode(b, k)
arr = [w for w in arr if w['u'] < 300] + VTW
b = b[:k] + json.dumps(arr, ensure_ascii=False, separators=(',', ':')) + b[end:]
REP = [
    ("function vtUnitOf(id) { const m = /^avcn2-u(\\d+)$/.exec(String(id || '')); return m ? m[1] : ''; }",
     "function vtUnitOf(id) { id = String(id || ''); const m = /^avcn2-u(\\d+)$/.exec(id); if (m) return m[1]; const a = /^avcn3-b(\\d+)$/.exec(id); return a ? String(300 + Number(a[1])) : ''; }\n"
     "function vtLabel(u) { u = Number(u) || 0; return u > 300 ? 'AVCN3 · Bài ' + (u - 300) : u === 300 ? 'AVCN3 · cả 10 bài' : u ? 'Unit ' + u : 'tất cả Unit'; }"),
    ("function vtPool(u) { u = Number(u) || 0; return VT_WORDS.filter(w => !u || w.u === u); }",
     "function vtPool(u) { u = Number(u) || 0; return VT_WORDS.filter(w => u === 300 ? w.u > 300 : !u ? w.u < 300 : w.u === u); }"),
    ("other = VT_WORDS.filter(x => x.t !== w.t && x.u !== w.u);", "other = VT_WORDS.filter(x => x.t !== w.t && x.u !== w.u && (x.u > 300) === (w.u > 300));"),
    ("`Luyện từ 5 bậc · ${R.u ? 'Unit ' + R.u : 'tất cả Unit'}`", "`Luyện từ 5 bậc · ${vtLabel(R.u)}`"),
]
for a, c in REP:
    if c in b: continue
    assert b.count(a) == 1, a[:80]; b = b.replace(a, c)
s = s[:i] + b + s[j:]

# 4. CSS cho dòng nguồn, đoạn trích bài báo, nút OSCE
CSS = '''/* @@A3-CSS: AVCN3 + nút Ôn Luyện OSCE (sắp ra mắt) */
.th-body .vw-src{display:block;margin-top:3px;font-size:.78em;color:var(--muted,#4F6D69);opacity:.9}
.th-body .a3-src{margin:10px 0 4px;font-size:.88em;font-weight:700;color:var(--muted,#4F6D69)}
.th-body .a3-read{margin:6px 0 10px;padding:10px 14px;border-left:4px solid #4B3F9E;border-radius:10px;background:#F3F1FB;color:#221F3A;font-style:italic;line-height:1.6}
.th-body .a3-read .vw-say{font-style:normal;vertical-align:middle}
.menu-btn.soon{opacity:.82;filter:saturate(.7);cursor:default}
.menu-btn.soon:hover{transform:none}
.menu-btn .new.soon{background:#FFD66B;color:#5A4000;white-space:nowrap}
/* @@A3-CSS-END */'''
s = re.sub(r'/\* @@A3-CSS:.*?@@A3-CSS-END \*/\n?', '', s, flags=re.S)
assert s.count('/* @@VT-CSS */') == 1; s = s.replace('/* @@VT-CSS */', CSS + '\n/* @@VT-CSS */', 1)

# 5. nút Ôn Luyện OSCE ở menu chính
BTN = ('<!-- @@OSCE-MENU --><button class="menu-btn soon" id="go-osce" type="button" aria-disabled="true">\n'
       '            <span class="mi"><svg class="i" viewBox="0 0 24 24"><path d="M6 3v6a5 5 0 0 0 10 0V3"/><path d="M11 14v2a5 5 0 0 0 10 0v-2"/><circle cx="21" cy="12" r="2"/><path d="M4 3h4M14 3h4"/></svg></span>\n'
       '            <strong>Ôn Luyện OSCE<span class="new soon">SẮP RA MẮT</span></strong><span class="d">Luyện thi trạm lâm sàng. Đang được biên soạn.</span>\n'
       '          </button><!-- @@OSCE-MENU-END -->\n          ')
s = re.sub(r'<!-- @@OSCE-MENU -->.*?<!-- @@OSCE-MENU-END -->\n\s*', '', s, flags=re.S)
once('          <!-- @@V253-MENU -->', '          ' + BTN + '<!-- @@V253-MENU -->')
once("  if (t.id === 'learn-back') { setLobbyView('main', true); return; }\n",
     "  if (t.id === 'learn-back') { setLobbyView('main', true); return; }\n"
     "  if (t.id === 'go-osce') { toast('Ôn Luyện OSCE sắp ra mắt. Hẹn bạn ở bản cập nhật sau nhé!'); return; }\n")
open(F, 'w', encoding='utf8').write(s); print(os.path.basename(F), n0, '->', len(s))
