# 2.9.9 (nhánh ui299): theo yêu cầu chủ dự án 22/12/2026
#  (a) Tối giản: bỏ intro đầu app, bỏ màn nhập thông tin (vào thẳng sảnh, dùng người chơi đã lưu hoặc mặc định), bỏ nhạc nền.
#  (b) Phòng Thi: bài làm hiện như một tờ giấy đề thi (tiêu đề, môn, thời gian, mã đề, tất cả câu hỏi trên một tờ, tô đáp án).
#  (c) Giáo trình: mỗi bài là một tờ giấy A4 (chữ Times New Roman, lề như bản in); hình canh cỡ hợp lý (không quá to/nhỏ) toàn app.
# python3 -I tools/ui299/patch.py check|patch   (sửa cả 3 file HTML; chạy lại được)
import sys, os, re
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..')
FILES = ['index.html', 'android/app/src/main/assets/www/index.html', 'source/on-luyen-nha-khoa-offline.html']

CSS = r'''<style>/* @@UI299-CSS */
/* (a) tối giản */
#intro,.music-btn,.intro-music,.pc-slot,[data-change]{display:none!important}
#set-body .set-sec:first-child{display:none}
/* hình minh hoạ: cỡ vừa phải, không phóng to quá khổ, không bé tí */
.th-body .th-fig img,.th-body figure img{width:auto!important;height:auto!important;max-width:min(100%,560px)!important;max-height:440px;object-fit:contain}
.th-body .th-fig{max-width:600px;margin:1em auto 1.2em}
/* (c) giáo trình dạng tờ A4 */
.th-read.gtv .th-body{background:none;padding:0}
.th-read.gtv .gtv-ch{background:#fff;color:#1a1a1a;width:100%;max-width:794px;min-height:min(1123px,141.4vw);margin:0 auto 28px;padding:64px 72px 72px;
  border:1px solid #d9d4c7;border-radius:2px;box-shadow:0 2px 0 #e9e4d6,0 10px 28px rgba(18,51,46,.16);
  font-family:'Times New Roman',Tinos,'Liberation Serif',serif;font-size:17.5px;line-height:1.6;text-align:justify;hyphens:auto;position:relative}
.th-read.gtv .gtv-ch+.gtv-ch{margin-top:0;padding-top:64px;border-top:1px solid #d9d4c7}
.th-read.gtv .gtv-ch::after{content:attr(data-pg);position:absolute;left:0;right:0;bottom:22px;text-align:center;font-size:13px;color:#777;font-style:italic}
.th-read.gtv .gtv-chh{border-bottom:1.5px solid #1a1a1a;padding-bottom:10px;margin-bottom:18px;text-align:center}
.th-read.gtv .gtv-chh .eyebrow{background:none;border:0;color:#555;padding:0;font-family:inherit;font-size:14px;letter-spacing:.18em;text-transform:uppercase;font-weight:700}
.th-read.gtv .gtv-chh h2{font-family:inherit;color:#111;font-size:clamp(1.3rem,3.6vw,1.65rem);text-transform:uppercase;letter-spacing:.02em;margin-top:.25em}
.th-read.gtv .gtv-ch h3{font-family:inherit;color:#111;border-top:0;padding-top:0;font-size:1.18em;margin:1.3em 0 .4em}
.th-read.gtv .gtv-ch h4,.th-read.gtv .gtv-ch h5{font-family:inherit;color:#222}
.th-read.gtv .gtv-ch table{font-size:.92em;text-align:left}
.th-read.gtv .gtv-ch .th-note{border-radius:3px}
.th-read.gtv .gtv-ch figcaption{text-align:center;font-style:italic;color:#444}
.th-read.gtv .gtv-cover{border-radius:2px;box-shadow:0 10px 28px rgba(18,51,46,.18)}
@media (max-width:640px){.th-read.gtv .gtv-ch{padding:30px 20px 46px;font-size:16.5px;text-align:left;min-height:0}.th-read.gtv .gtv-ch+.gtv-ch{padding-top:30px}.th-read.gtv .gtv-ch::after{bottom:14px}}
/* (b) Phòng Thi: tờ giấy đề thi */
#ex-play.paper .ex-body{display:none}
.ex-paper{background:#fff;color:#111;max-width:860px;margin:14px auto 30px;padding:46px 56px 40px;border:1px solid #d9d4c7;border-radius:2px;
  box-shadow:0 2px 0 #e9e4d6,0 10px 28px rgba(18,51,46,.16);font-family:'Times New Roman',Tinos,'Liberation Serif',serif;font-size:17px;line-height:1.5}
.exp-head{display:grid;grid-template-columns:1fr 1.25fr;gap:10px 24px;text-align:center;align-items:start}
.exp-head p{margin:0}
.exp-head .u{text-transform:uppercase;font-weight:700}
.exp-head .rule{display:block;width:90px;height:0;border-top:1px solid #111;margin:6px auto 0}
.exp-code{display:inline-block;border:1.5px solid #111;padding:2px 10px;margin-top:8px;font-weight:700}
.exp-title{text-align:center;margin:22px 0 4px;font-size:1.35em;font-weight:700;text-transform:uppercase;letter-spacing:.02em}
.exp-sub{text-align:center;margin:0 0 4px}
.exp-cand{display:grid;grid-template-columns:1.6fr 1fr;gap:6px 18px;margin:16px 0 6px;padding:10px 0;border-top:1px solid #111;border-bottom:1px solid #111}
.exp-cand span{white-space:nowrap;overflow:hidden}
.exp-cand span::after{content:" ..........................................................................................."}
.exp-note{margin:6px 0 16px;font-style:italic;font-size:.94em}
.exp-q{margin:0 0 16px;break-inside:avoid}
.exp-q .qh{margin:0 0 6px}
.exp-q .qh b{margin-right:4px}
.exp-q .lvl{font-style:italic;color:#555;font-size:.9em}
.exp-q .fl{float:right;font:600 13px/1.2 var(--f-body,system-ui);color:#8a6d00;background:none;border:1px dashed #c9b25a;border-radius:999px;padding:3px 9px;margin-left:8px;cursor:pointer}
.exp-q.flag .fl{background:#fff3c4;border-style:solid}
.exp-opts{display:grid;grid-template-columns:1fr;gap:2px 18px;margin:0 0 0 18px}
.exp-opt{display:flex;gap:9px;align-items:flex-start;text-align:left;background:none;border:0;border-radius:6px;padding:4px 6px;font:inherit;color:inherit;cursor:pointer}
.exp-opt:hover{background:#f4f1e8}
.exp-opt .b{flex:none;display:inline-grid;place-items:center;width:1.55em;height:1.55em;border:1.5px solid #111;border-radius:50%;font-weight:700;font-size:.92em;line-height:1}
.exp-opt.pick .b{background:#111;color:#fff}
.exp-opt.pick{background:#f1efe6}
.exp-end{text-align:center;font-weight:700;letter-spacing:.2em;margin:22px 0 6px}
.exp-foot{text-align:center;font-style:italic;font-size:.92em;color:#444;margin:0 0 18px}
.exp-sheet{border-top:1px dashed #999;padding-top:14px}
.exp-sheet h3{font:inherit;font-weight:700;text-transform:uppercase;text-align:center;margin:0 0 8px;font-size:1em}
.exp-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(54px,1fr));gap:4px}
.exp-cell{font:600 14px/1 var(--f-mono,monospace);padding:7px 2px;border:1px solid #bbb;border-radius:4px;background:#fff;color:#111;cursor:pointer}
.exp-cell.done{background:#111;color:#fff;border-color:#111}
.exp-cell.flag{box-shadow:inset 0 -3px 0 #e0b100}
.exp-actions{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:18px}
@media (max-width:640px){.ex-paper{padding:24px 16px 26px;font-size:16px}.exp-head{grid-template-columns:1fr;gap:12px}.exp-cand{grid-template-columns:1fr}.exp-opts{margin-left:4px}}
/* @@UI299-CSS-END */</style>'''

JS = r'''/* @@UI299-JS: Phòng Thi dạng tờ giấy đề thi + đánh số trang giáo trình */
function exPaperCode(r) { let h = 0; for (const it of r.items) h = (h * 31 + String(it.id).length + it.o[0]) % 997; return String(101 + (r.start + h) % 899); }
function exPaperSync() {
  const r = EX.run, play = $('#ex-play'); if (!r || !play) return;
  play.classList.add('paper');
  let pp = $('#ex-paper');
  if (!pp) { pp = document.createElement('div'); pp.id = 'ex-paper'; pp.className = 'ex-paper'; const tl = play.querySelector('.ex-tline'); tl.after(pp); }
  if (pp.dataset.run !== String(r.start)) {
    pp.dataset.run = String(r.start);
    const d = new Date(r.start), dd = `${String(d.getDate()).padStart(2, '0')}/${String(d.getMonth() + 1).padStart(2, '0')}/${d.getFullYear()}`;
    pp.innerHTML = `<div class="exp-head"><div><p class="u">Ôn Luyện Nha Khoa</p><p class="u">Phòng Thi</p><span class="rule"></span><span class="exp-code">Mã đề ${exPaperCode(r)}</span></div>
      <div><p class="u">Đề thi kết thúc học phần</p><p>Môn: <b>${esc(r.name)}</b></p><p>Phạm vi: ${esc(r.scope)}</p><p>Thời gian làm bài: <b>${r.time} phút</b> · ${r.count} câu</p><span class="rule"></span></div></div>
      <p class="exp-title">Đề thi trắc nghiệm</p><p class="exp-sub">Ngày thi: ${dd}</p>
      <div class="exp-cand"><span>Họ và tên thí sinh:</span><span>Lớp:</span></div>
      <p class="exp-note">Chọn một đáp án đúng nhất cho mỗi câu (chạm vào chữ cái để tô; chạm lần nữa để bỏ). Đề gồm 50% Hiểu, 30% Vận dụng, 20% Vận dụng cao.</p>`
      + r.items.map((it, k) => `<section class="exp-q" id="exq-${k}" data-k="${k}"><p class="qh"><button type="button" class="fl" data-expflag="${k}">Đánh dấu</button><b>Câu ${k + 1}.</b>${it.q.kind === 'case' ? ' <span class="lvl">(Tình huống lâm sàng)</span>' : ''} ${esc(it.q.q)}</p>
        <div class="exp-opts">${it.o.map((oi, j) => `<button type="button" class="exp-opt" data-expk="${k}" data-expj="${j}" aria-pressed="false"><span class="b">${'ABCD'[j]}</span><span>${esc(it.q.options[oi])}</span></button>`).join('')}</div></section>`).join('')
      + `<p class="exp-end">— HẾT —</p><p class="exp-foot">Thí sinh không được sử dụng tài liệu. Cán bộ coi thi không giải thích gì thêm.</p>
      <div class="exp-sheet"><h3>Phiếu kiểm tra bài làm</h3><div class="exp-grid">${r.items.map((it, k) => `<button type="button" class="exp-cell" data-expgo="${k}">${k + 1}</button>`).join('')}</div>
      <div class="exp-actions"><button class="btn btn-gum" type="button" data-expsubmit>Nộp bài</button></div></div>`;
  }
  r.items.forEach((it, k) => {
    const sec = document.getElementById('exq-' + k); if (!sec) return;
    sec.classList.toggle('flag', !!it.f);
    const fb = sec.querySelector('.fl'); if (fb) fb.textContent = it.f ? 'Đã đánh dấu' : 'Đánh dấu';
    sec.querySelectorAll('.exp-opt').forEach((b, j) => { const on = it.a === j; b.classList.toggle('pick', on); b.setAttribute('aria-pressed', String(on)); });
    const c = pp.querySelector(`[data-expgo="${k}"]`); if (c) { c.classList.toggle('done', it.a >= 0); c.classList.toggle('flag', !!it.f); }
  });
}
document.addEventListener('click', e => {
  const t = e.target.closest && e.target.closest('#ex-paper button'); if (!t || !EX.run) return;
  const r = EX.run;
  if (t.dataset.expk !== undefined) { r.i = +t.dataset.expk; exPick(+t.dataset.expj); return; }
  if (t.dataset.expflag !== undefined) { r.i = +t.dataset.expflag; exFlag(); return; }
  if (t.dataset.expgo !== undefined) { const el = document.getElementById('exq-' + t.dataset.expgo), bar = $('.ex-bar'); if (el) { const y = el.getBoundingClientRect().top + window.scrollY - (bar ? bar.getBoundingClientRect().height + 16 : 16); try { window.scrollTo({ top: y, behavior: reduced ? 'auto' : 'smooth' }); } catch { window.scrollTo(0, y); } } return; }
  if (t.dataset.expsubmit !== undefined) { $('#ex-submit').click(); return; }
});
function gtvPageNums() {
  const all = document.querySelectorAll('#th-read.gtv .gtv-ch');
  all.forEach((s, i) => s.setAttribute('data-pg', `— ${i + 1} —`));
}
/* @@UI299-JS-END */
'''

REPL = [
    # (a) vào thẳng sảnh, không intro, không form
    ("  if (data && data.player && data.screen && data.screen !== 'start') { S.player = data.player; show('lobby'); openV1Notice(); }\n  else { show('start'); openIntro(); }",
     "  /* @@UI299-START */ S.player = (data && data.player) || (saved && saved.name ? saved : null) || { name: 'Bạn', school: 'Ôn Luyện Nha Khoa' };\n  store.set('player', S.player); show('lobby'); openV1Notice();"),
    ("  music: store.get('music', true), introOpen: false,", "  music: false, introOpen: false,"),
    # (b) tờ đề: đồng bộ sau mỗi lần vẽ bảng câu hỏi
    ("  $('#ex-gstat').textContent = `Đã làm ${done}/${r.count} · chưa làm ${r.count - done}${fl ? ` · đánh dấu ${fl}` : ''}`;\n}",
     "  $('#ex-gstat').textContent = `Đã làm ${done}/${r.count} · chưa làm ${r.count - done}${fl ? ` · đánh dấu ${fl}` : ''}`;\n  exPaperSync();\n}"),
    ("  $('#ex-setup').hidden = true; $('#ex-play').hidden = false; $('#ex-result').hidden = true; Music.setMode('quiz');",
     "  $('#ex-setup').hidden = true; $('#ex-play').hidden = false; $('#ex-result').hidden = true; Music.setMode('quiz'); { const pp = $('#ex-paper'); if (pp) pp.dataset.run = ''; }"),
    ('<p class="kbd-hint">Đổi đáp án tùy ý trước khi nộp · A–D chọn, ← → chuyển câu, F đánh dấu</p>', '<p class="kbd-hint">Đổi đáp án tùy ý trước khi nộp · A–D chọn, ← → chuyển câu, F đánh dấu</p>'),
    ('Nhạc nền, âm lượng, âm thanh', 'Âm thanh, hiệu ứng'),
    # (c) đánh số trang giáo trình
    ("  vtReader();\n  gtvTocBtn();\n}", "  vtReader();\n  gtvTocBtn();\n  gtvPageNums();\n}"),
]
ANCHOR_JS = 'const hot = window.claude && window.claude.hot;'


def patch(s):
    s = re.sub(r'<style>/\* @@UI299-CSS \*/.*?/\* @@UI299-CSS-END \*/</style>\n?', '', s, flags=re.S)
    s = re.sub(r'/\* @@UI299-JS:.*?/\* @@UI299-JS-END \*/\n', '', s, flags=re.S)
    for a, b in REPL:
        if b in s and a != b: continue
        assert s.count(a) == 1, a[:90]; s = s.replace(a, b)
    BG = '<div id="bg" aria-hidden="true"></div>'
    assert s.count(BG) == 1; s = s.replace(BG, CSS + '\n' + BG)
    assert s.count(ANCHOR_JS) == 1; s = s.replace(ANCHOR_JS, JS + ANCHOR_JS)
    return s


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    for f in FILES:
        p = f'{R}/{f}'; s = open(p, encoding='utf8').read(); o = patch(s)
        print(f, len(s), '->', len(o))
        if mode == 'patch': open(p, 'w', encoding='utf8').write(o)
