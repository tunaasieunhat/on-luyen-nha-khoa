# Bỏ "bài rời" ở mục lý thuyết: mục này thành "Giáo trình", đọc trọn bộ giáo trình ngay trong app (không phải tải PDF mới xem được).
#  - Màn chọn môn: chỉ còn thẻ giáo trình (bìa, nút "Đọc giáo trình", mục lục chạm để nhảy tới bài). Bỏ danh sách bài và PDF từng bài.
#  - Trình đọc trọn bộ: bìa + tất cả các bài nối liền, mục lục theo bài, mỗi bài có nút Slide / Luyện từ 5 bậc nếu có.
#  - Trình đọc từng bài cũ chỉ còn dùng để xem slide bài giảng (mở từ nút Slide trong giáo trình).
# python3 -I tools/gtview/patch.py check|patch   (sửa cả 3 file HTML; chạy lại được)
import sys, os, re
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..')
FILES = ['index.html', 'android/app/src/main/assets/www/index.html', 'source/on-luyen-nha-khoa-offline.html']

CSS = r'''<style>/* @@GTV-CSS */
#th-list{display:none!important}
.th-body{min-width:0}
.gtv-tw{max-width:100%;overflow-x:auto;-webkit-overflow-scrolling:touch;margin:.6em 0}
.gtv-tw>table{margin:0}
.th-body img{max-width:100%;height:auto}
.th-book .tb-act .btn-read{font-size:1rem;padding:.55em 1.1em}
.tb-toc li button[data-gtv]{width:100%}
.th-read.gtv .th-tabs,.th-read.gtv .th-foot #th-prev,.th-read.gtv .th-foot #th-next{display:none!important}
.gtv-cover{display:block;width:min(240px,62%);margin:4px auto 22px;border:2px solid var(--ink);border-radius:14px;box-shadow:0 5px 0 var(--ink);overflow:hidden;background:#fff;padding:0;cursor:zoom-in}
.gtv-cover img{display:block;width:100%;height:auto}
.gtv-ch{scroll-margin-top:12px}
.gtv-ch+.gtv-ch{margin-top:34px;padding-top:24px;border-top:3px solid var(--ink)}
.gtv-chh{margin:0 0 14px}
.gtv-chh .eyebrow{display:inline-block;background:var(--scrub);color:#fff;border:2px solid var(--ink);border-radius:999px;padding:3px 10px;letter-spacing:.1em}
.gtv-chh h2{font-family:var(--f-display);font-weight:800;font-size:clamp(1.35rem,3.4vw,1.8rem);line-height:1.12;margin:.35em 0 0;color:var(--scrub-deep);overflow-wrap:anywhere}
.gtv-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.th-toc li.gtv-t a{display:flex;gap:6px;align-items:baseline}
.th-toc li.gtv-t a b{font-family:var(--f-mono);font-size:11px;color:var(--scrub);flex:none}
.th-read.gtv .th-body .th-fig img{cursor:zoom-in}
.gtv-tocbtn{position:fixed;right:max(16px,env(safe-area-inset-right,0px));bottom:calc(18px + env(safe-area-inset-bottom,0px));z-index:1000;display:inline-flex;align-items:center;gap:7px;padding:10px 16px;border:2px solid var(--ink);border-radius:999px;background:var(--scrub);color:#fff;font:700 .95rem/1 var(--f-body,inherit);box-shadow:0 4px 0 var(--ink);cursor:pointer;transition:opacity .2s,transform .2s}
.gtv-tocbtn svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.gtv-tocbtn:active{transform:translateY(3px);box-shadow:0 1px 0 var(--ink)}
.gtv-tocbtn.off{opacity:0;pointer-events:none;transform:translateY(12px)}
@media (min-width:861px){.gtv-tocbtn{display:none}}
/* @@GTV-CSS-END */</style>'''

JS = r'''/* @@GTV-JS: mục Giáo trình – đọc trọn bộ giáo trình trong app (thay cho bài rời) */
function gtvSub(bookId) {
  const b = (THEORY.books || {})[bookId]; if (!b) return null;
  return theorySubjects().find(s => s.lessons.some(l => b.prefix && String(l.id).startsWith(b.prefix))) || null;
}
function gtvIds(h, p) {
  // id trong từng bài trùng nhau (s1, s2…) → gắn tiền tố theo bài để mục lục và liên kết trong bài không nhảy nhầm
  return String(h || '').replace(/\sid="([^"]+)"/g, ` id="${p}-$1"`).replace(/\shref="#([^"]+)"/g, ` href="#${p}-$1"`).replace(/url\(#([^)]+)\)/g, `url(#${p}-$1)`)
    .replace(/<img(?![^>]*\sloading=)/g, '<img loading="lazy" decoding="async"')
    .replace(/<table\b/g, '<div class="gtv-tw"><table').replace(/<\/table>/g, '</table></div>');  // bảng rộng cuộn ngang trong khung, không đẩy cả trang
}
function renderBookReader(bookId) {
  const b = THEORY.books[bookId], sub = gtvSub(bookId);
  const ready = sub ? sub.lessons.filter(l => l.t) : [];
  const rd = $('#th-read'); rd.classList.add('gtv');
  $('#th-eyebrow').textContent = 'Giáo trình trọn bộ';
  $('#th-title').textContent = 'Giáo trình ' + b.name;
  const mins = ready.reduce((a, l) => a + (Number(l.t.mins) || 0), 0);
  $('#th-meta').textContent = `${ready.length} ${b.unit || 'bài'}${b.pages ? ` · ${b.pages} trang` : ''}${mins ? ` · khoảng ${mins} phút đọc` : ''}`;
  const pdfBtn = $('#th-pdf'); pdfBtn.dataset.thpdf = bookId; pdfBtn.hidden = !b.pdf;
  const cl = $('#th-close'); cl.lastChild.textContent = 'Danh sách môn';
  $('#th-sum').hidden = false; $('#th-sl').hidden = true;
  const toc = $('#th-toc'); let narrow = false; try { narrow = matchMedia('(max-width:860px)').matches; } catch {}
  toc.open = !narrow;
  toc.querySelector('summary').textContent = 'Mục lục';
  $('#th-toc-list').innerHTML = ready.map(l => `<li class="gtv-t"><a href="#gtv-${esc(l.id)}" data-thjump="gtv-${esc(l.id)}"><b>${esc(l.no || 'Bài')}</b><span>${esc(l.title || l.no)}</span></a></li>`).join('');
  const chips = l => {
    const a = [];
    if (slData(l.id)) a.push(`<button class="btn btn-sm" type="button" data-thsl="${esc(l.id)}">${SL_ICON}Slide bài giảng</button>`);
    if (vtUnitOf(l.id)) a.push(`<button class="btn btn-sm" type="button" data-vt="${vtUnitOf(l.id)}">${VT_ICON}Luyện từ 5 bậc</button>`);
    return a.length ? `<div class="gtv-chips">${a.join('')}</div>` : '';
  };
  $('#th-body').innerHTML = (b.cover ? `<button class="gtv-cover" type="button" data-thcover="${esc(bookId)}" aria-label="Xem bìa giáo trình ${esc(b.name)}"><img src="${b.cover}" width="${b.cw}" height="${b.ch}" alt="Bìa giáo trình ${esc(b.name)}"></button>` : '')
    + ready.map(l => `<section class="gtv-ch" id="gtv-${esc(l.id)}"><header class="gtv-chh"><span class="eyebrow">${esc(l.no || 'Bài')}</span><h2>${esc(l.title || l.no)}</h2>${chips(l)}</header>${gtvIds(l.t.html, 'g-' + l.id)}</section>`).join('')
    || '<p>Giáo trình đang được cập nhật.</p>';
  vtReader();
  gtvTocBtn();
}
/* nút nổi "Mục lục": cuộn xuống quá mục lục thì hiện, bấm để quay lại mục lục */
function gtvTocBtn() {
  let b = document.getElementById('gtv-tocbtn');
  if (!b) {
    b = document.createElement('button'); b.id = 'gtv-tocbtn'; b.type = 'button'; b.className = 'gtv-tocbtn off';
    b.setAttribute('aria-label', 'Quay lại mục lục');
    b.innerHTML = '<svg viewBox="0 0 24 24"><path d="M12 19V5M6 11l6-6 6 6"/></svg>Mục lục';
    b.addEventListener('click', () => {
      const toc = document.getElementById('th-toc'); if (!toc) return;
      toc.open = true; gtvScrollTo('th-toc');
    });
    document.body.appendChild(b);
    let pend = false;
    window.addEventListener('scroll', () => { if (!pend) { pend = true; requestAnimationFrame(() => { pend = false; gtvTocBtn(); }); } }, { passive: true });
  }
  const rd = document.getElementById('th-read'), toc = document.getElementById('th-toc');
  const on = !!(rd && !rd.hidden && rd.classList.contains('gtv') && rd.offsetParent !== null && toc && toc.getBoundingClientRect().bottom < 0);
  b.classList.toggle('off', !on); b.tabIndex = on ? 0 : -1;
}
let gtvUser = 0;
['touchstart', 'wheel', 'keydown'].forEach(ev => window.addEventListener(ev, () => { gtvUser = Date.now(); }, { passive: true }));
function gtvScrollTo(id) {
  // hình phía trên tải dần làm trang dài ra → canh lại vài lần nếu người dùng chưa tự cuộn
  const t0 = Date.now(), go = () => { const el = id && document.getElementById(id); if (gtvUser > t0) return; try { if (el) el.scrollIntoView({ block: 'start' }); else window.scrollTo(0, 0); } catch {} };
  requestAnimationFrame(go); [250, 700, 1400].forEach(ms => setTimeout(go, ms));
}
function openBook(bookId, at) {
  if (!(THEORY.books || {})[bookId]) return;
  S.th.book = bookId; S.th.open = null; renderTheory();
  gtvScrollTo(at ? 'gtv-' + at : '');
}
function closeBook() {
  S.th.book = null; S.th.open = null; renderTheory(); gtvTocBtn();
  try { const el = document.getElementById('th-book'); if (el) el.scrollIntoView({ block: 'start' }); else window.scrollTo(0, 0); } catch {}
}
document.addEventListener('click', e => {
  const a = e.target.closest && e.target.closest('#th-toc a[data-thjump^="gtv-"]');
  if (a) setTimeout(() => gtvScrollTo(a.dataset.thjump), 60);
});
/* @@GTV-JS-END */
'''

REPL = [
    # tên mục ở sảnh và đầu trang
    ('<strong>Ôn tập lý thuyết</strong><span class="d">Đọc bài, xem slide, tải PDF.</span>',
     '<strong>Giáo trình</strong><span class="d">Đọc trọn bộ giáo trình ngay trong app.</span>'),
    ('<div class="page-head"><h2>Tóm tắt bài học</h2><p>Chọn môn, chọn bài để đọc hoặc xem slide.</p></div>',
     '<div class="page-head"><h2>Giáo trình</h2><p>Chọn môn để đọc trọn bộ giáo trình ngay trong app, không cần tải về.</p></div>'),
    ('<section id="scr-theory" class="screen" hidden aria-label="Ôn tập lý thuyết">', '<section id="scr-theory" class="screen" hidden aria-label="Giáo trình">'),
    ('<h1 class="screen-title">Ôn tập lý thuyết</h1>', '<h1 class="screen-title">Giáo trình</h1>'),
    ("theory: 'Ôn tập lý thuyết', exam:", "theory: 'Giáo trình', exam:"),
    ('Mở “Ôn tập lý thuyết” xem slide trước khi làm bài nhé!', 'Mở “Giáo trình” đọc lại bài trước khi làm nhé!'),
    ('Bạn dùng Ôn tập lý thuyết và slide nhé.', 'Bạn dùng Giáo trình và slide nhé.'),
    ("go('theory', 'Đang mở thư viện bài học')", "go('theory', 'Đang mở tủ giáo trình')"),
    ('bài tóm tắt</span>`', 'bài giáo trình</span>`'),
    # renderTheory: thêm chế độ đọc trọn bộ; danh sách môn ghi số bài của giáo trình
    ("""  if (!open) S.th.open = null;
  $('#th-browse').hidden = !!open; $('#th-read').hidden = !open;
  if (open) { renderReader(open.l, open.s); return; }""",
     """  if (!open) S.th.open = null;
  /* @@GTV-R */ if (S.th.book && !(THEORY.books || {})[S.th.book]) S.th.book = null; const book = open ? null : S.th.book;
  $('#th-read').classList.remove('gtv');
  $('#th-browse').hidden = !!(open || book); $('#th-read').hidden = !(open || book);
  if (open) { renderReader(open.l, open.s); return; }
  if (book) { renderBookReader(book); return; }"""),
    ("""<small>${x.lessons.length ? `${x.lessons.length} bài${x.nReady < x.lessons.length ? ` · ${x.nReady ? `${x.nReady} bài có tóm tắt` : 'chưa có tóm tắt'}` : ''}` : 'Chưa có bài'}</small>""",
     """<small>${x.nReady ? `Giáo trình · ${x.nReady} bài` : 'Chưa có giáo trình'}</small>"""),
    ("""head.innerHTML = `<h4>${esc(sub.name)}</h4><span>${sub.lessons.length ? `${sub.lessons.length} bài${sub.nReady < sub.lessons.length ? ` · ${sub.nReady} bài có tóm tắt` : ''}` : 'Chưa có bài'}</span>`;""",
     """head.innerHTML = `<h4>${esc(sub.name)}</h4><span>${sub.nReady ? `Giáo trình ${sub.nReady} bài` : 'Chưa có giáo trình'}</span>`;"""),
    # trình đọc từng bài: chỉ còn để xem slide (mở từ giáo trình), nút đóng quay về giáo trình
    ("""  mmReader(l);
  vtReader();
}""", """  mmReader(l);
  vtReader();
  /* @@GTV-RD */ { const sl = !!slData(l.id); $('#th-tab-sum').hidden = sl; if (sl) mmSetTab('sl'); $('#th-pdf').hidden = true; $('#th-prev').hidden = true; $('#th-next').hidden = true;
    $('#th-close').lastChild.textContent = S.th.book ? 'Về giáo trình' : 'Danh sách môn'; }
}"""),
    ("""function closeLesson() {
  const id = S.th.open; S.th.open = null; renderTheory();""",
     """function closeLesson() {
  const id = S.th.open; S.th.open = null; renderTheory();
  /* @@GTV-CL */ if (S.th.book) { gtvScrollTo(id ? 'gtv-' + id : ''); return; }"""),
    # nút trên thanh đọc
    ("""    if (t.id === 'th-close') { closeLesson(); return; }""",
     """    if (t.id === 'th-close') { if (S.th.open) closeLesson(); else closeBook(); return; }"""),
    ("""    if (t.dataset.thread) { if (!t.closest('.th-foot')) S.th.tab = 'sum'; openLesson(t.dataset.thread); return; }""",
     """    if (t.dataset.gtv) { openBook(t.dataset.gtv, t.dataset.gtvat || ''); return; }
    if (t.dataset.thread) { if (!t.closest('.th-foot')) S.th.tab = 'sum'; openLesson(t.dataset.thread); return; }"""),
    # thẻ giáo trình ở màn chọn môn
    ("""    return `<li><button type="button" data-thread="${esc(x.id)}"><b>${esc(l.no || 'Bài')}</b><span>${esc(l.title || l.no)}</span><i>trang ${x.page}</i></button></li>`;""",
     """    return `<li><button type="button" data-gtv="${esc(id)}" data-gtvat="${esc(x.id)}"><b>${esc(l.no || 'Bài')}</b><span>${esc(l.title || l.no)}</span><i>trang ${x.page}</i></button></li>`;"""),
    ("""    <div class="tb-info"><span class="tb-eb"><b>Mới</b>Trọn bộ</span>
      <strong>Giáo trình ${esc(b.name)}</strong>
      <p>Bìa, mục lục và đủ ${(b.lessons || []).length} ${esc(b.unit || 'bài')} trong 1 file PDF · ${b.pages} trang · ${mb} MB</p></div>
    <div class="tb-act"><button class="btn btn-sm btn-scrub" type="button" data-thpdf="${esc(id)}">${I.download}Tải giáo trình PDF</button></div>""",
     """    <div class="tb-info"><span class="tb-eb"><b>Mới</b>Đọc trong app</span>
      <strong>Giáo trình ${esc(b.name)}</strong>
      <p>Đủ ${(b.lessons || []).length} ${esc(b.unit || 'bài')}${b.pages ? ` · ${b.pages} trang` : ''} · đọc ngay, không cần tải về</p></div>
    <div class="tb-act"><button class="btn btn-scrub btn-read" type="button" data-gtv="${esc(id)}">${I.book}Đọc giáo trình</button><button class="btn btn-sm" type="button" data-thpdf="${esc(id)}">${I.download}Tải PDF (${mb} MB)</button></div>"""),
]


def apply(h):
    miss = []
    for a, b in REPL:
        if b in h: continue
        if a in h: h = h.replace(a, b, 1)
        else: miss.append(a[:70])
    # khối JS/CSS cũ: gỡ ra rồi chèn bản mới (chạy lại được khi sửa khối)
    h = re.sub(r'/\* @@GTV-JS:.*?/\* @@GTV-JS-END \*/\n', '', h, flags=re.S)
    h = re.sub(r'<style>/\* @@GTV-CSS \*/.*?/\* @@GTV-CSS-END \*/</style>\n?', '', h, flags=re.S)
    if '/* @@GTV-JS:' not in h:
        k = '/* @@V23-JS-END */'
        assert h.count(k) == 1
        h = h.replace(k, k + '\n' + JS, 1)
    if '/* @@GTV-CSS */' not in h:
        k = '</head>'
        h = h.replace(k, CSS + '\n' + k, 1) if k in h else h + '\n' + CSS + '\n'  # bản offline không có </head>
    return h, miss


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    for f in FILES:
        p = R + '/' + f; h = open(p, encoding='utf8').read()
        n, miss = apply(h)
        print(f, 'thiếu:' if miss else 'ok', miss if miss else '', '(đã vá)' if n == h else '')
        if mode == 'patch' and not miss: open(p, 'w', encoding='utf8').write(n)
