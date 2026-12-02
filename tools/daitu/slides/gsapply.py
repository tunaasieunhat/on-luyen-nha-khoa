# Gắn slide HTML sinh ra (out/gs.json) vào app: khối @@GS-JS (sau @@DLS-JS-END) và @@GS-CSS (sau @@DLS-CSS). Chạy lại được.
#   python3 -I gsapply.py <html>…
import sys, re, json, os
D = os.path.dirname(os.path.abspath(__file__))
G = json.load(open(D + '/out/gs.json', encoding='utf8'))
for k, v in G.items():
    key = k.split('-')[0]
    for s in v: s['gk'] = key
A3 = json.load(open(D + '/out/a3.json', encoding='utf8'))
a3data = json.dumps(A3, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
data = json.dumps(G, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
JS = r"""/* @@GS-JS: slide vẽ bằng HTML cho các bài chưa có slide (đại tu, form chuẩn) */
var GS_DECKS = %s;
var A3_DECKS = %s;
(function () {
  if (typeof SLIDES !== 'object' || !SLIDES || typeof AVS_DECKS !== 'object' || typeof dlsSlide !== 'function') return;
  const prev = avsSlide, prevT = avsThumb;
  function gsSlide(S, i, p) {
    const t = S[0], base = DLS_BASE; DLS_BASE = '';
    let h; try { h = dlsSlide(S, i, p); } finally { DLS_BASE = base; }
    return h.replace('Da Liễu · Ôn Luyện Nha Khoa', avsEsc(t.course) + ' · Ôn Luyện Nha Khoa').replace('<small>/11</small>', '<small>/' + t.tot + '</small>')
      .replace('Bạn đã học hết 11 bài Da Liễu.', 'Bạn đã học hết ' + t.tot + ' bài ' + avsEsc(t.course) + '.').replace('class="avs dl', 'class="avs dl gs gs-' + (S[i].gk || ''));
  }
  avsSlide = function (S, i, p) { return S && S[0] && S[0].gs ? gsSlide(S, i, p) : prev(S, i, p); };
  avsThumb = function (x, i) { return x && x.gs ? dlsThumb(x) : prevT(x, i); };
  for (const k in GS_DECKS) { AVS_DECKS[k] = GS_DECKS[k]; SLIDES[k] = { n: GS_DECKS[k].length, deck: true, dl: true, gs: true, base: '' }; }
  const r0 = slReader;
  slReader = function (l) { r0(l); const s = slData(l.id); document.querySelectorAll('[data-sldl]').forEach(b => { b.hidden = !!(s && !s[b.dataset.sldl]); }); };
  // AVCN3: dùng khung slide AVCN2
  const prevA = avsSlide;
  avsSlide = function (S, i, p) {
    if (!(S && S[0] && S[0].a3)) return prevA(S, i, p);
    return prevA(S, i, p).replace('Anh văn chuyên ngành 2', 'Anh văn chuyên ngành 3').replace('<small>/15</small>', '<small>/10</small>')
      .replace('<div class="big-u">U', '<div class="big-u">B').replace(/Unit /g, 'Bài ').replace(/<b>U(\d+) ·/, '<b>Bài $1 ·').replace('Bạn đã đi hết 15 Bài', 'Bạn đã đi hết 10 bài AVCN3')
      .replace('Trắc nghiệm sau mỗi 4 từ', 'Trắc nghiệm 50/30/20 sau mỗi 4 từ');
  };
  for (const k in A3_DECKS) { AVS_DECKS[k] = A3_DECKS[k]; SLIDES[k] = { n: A3_DECKS[k].length, deck: true, base: '' }; }
  window.__gs = { decks: GS_DECKS, a3: A3_DECKS };
})();
/* @@GS-JS-END */
""" % (data, a3data)
CSS = """/* @@GS-CSS: màu slide theo môn (đại tu) */
.avs.dl.gs-vlnk{--a-teal:#1F6F8B;--a-teal-d:#154E63;--a-teal-s:#E1F0F5;--a-line:#C6DFE8;--a-mut:#5A6E76;--a-ink:#1B2A30}
.avs.dl.gs-bhm2{--a-teal:#6B4FA0;--a-teal-d:#4A3573;--a-teal-s:#EEE8F7;--a-line:#D8CCEB;--a-mut:#6A6078;--a-ink:#251E30}
.avs.dl.gs-nhi{--a-teal:#C2662D;--a-teal-d:#8F4A1F;--a-teal-s:#FBEBDD;--a-line:#F0D3BC;--a-mut:#7A6252;--a-ink:#2E2119}
.avs.dl.gs-mat{--a-teal:#2C5FA8;--a-teal-d:#1E4378;--a-teal-s:#E3ECF8;--a-line:#C9D8EE;--a-mut:#5B6678;--a-ink:#1C2433}
.avs.dl.gs-tmh{--a-teal:#3E7F4E;--a-teal-d:#2A5A36;--a-teal-s:#E4F2E7;--a-line:#C8E2CE;--a-mut:#5C6E60;--a-ink:#1E2B21}
.avs.dl.gs-ckh{--a-teal:#22786A;--a-teal-d:#17544A;--a-teal-s:#E0F2EE;--a-line:#C2E1DA;--a-mut:#566D68;--a-ink:#1A2B28}
/* @@GS-CSS-END */
"""
for f in sys.argv[1:]:
    s = open(f, encoding='utf8').read()
    s = re.sub(r'/\* @@GS-JS:.*?/\* @@GS-JS-END \*/\n', '', s, flags=re.S)
    s = re.sub(r'/\* @@GS-CSS:.*?/\* @@GS-CSS-END \*/\n', '', s, flags=re.S)
    a = '/* @@DLS-JS-END */\n'; assert s.count(a) == 1; s = s.replace(a, a + JS)
    a = '/* @@DLS-CSS: slide Da Liễu (bản dựng lại) */\n'; assert s.count(a) == 1; s = s.replace(a, CSS + a)
    open(f, 'w', encoding='utf8').write(s); print(f, len(G) + len(A3), 'bộ slide', (len(data) + len(a3data)) // 1024, 'KB')
