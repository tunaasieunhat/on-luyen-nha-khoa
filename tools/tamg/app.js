/* @@TAMG-JS: mục riêng "Tiếng Anh mất gốc → B2" ở menu chính – giáo trình tamg-gt: bài tập bấm, nghe giọng đọc, tiến độ 4 chặng, huy hiệu */
const TAMG = { from: false, key: 'tamg-v1' };
(function () { const st = document.createElement('style'); st.textContent = /*CSS*/''; document.head.appendChild(st); })();
function tgLoad() { try { const d = JSON.parse(localStorage.getItem(TAMG.key) || '{}'); return { q: d.q || {}, t: d.t || {} }; } catch { return { q: {}, t: {} }; } }
function tgSave(d) { try { localStorage.setItem(TAMG.key, JSON.stringify(d)); } catch {} }
const TG_STAGES = [['Chặng 1', 'Lấy gốc'], ['Chặng 2', 'A1 → A2'], ['Chặng 3', 'B1'], ['Chặng 4', 'B2']];
function tgLabel() { if (TAMG.from && S.th.book === 'tamg-gt' && !S.th.open) { const c = document.getElementById('th-close'); if (c) c.lastChild.textContent = 'Menu chính'; } }
/* ---- giọng đọc hội thoại ---- */
function tgVoices() {
  let vs = []; try { vs = (speechSynthesis.getVoices() || []).filter(v => /^en/i.test(v.lang)); } catch {}
  const f = vs.find(v => /female|samantha|zira|aria|jenny|susan|karen|libby|sonia|hazel|serena|emma/i.test(v.name));
  const m = vs.find(v => /\bmale|david|guy|daniel|ryan|alex|mark|george|fred|thomas/i.test(v.name) && v !== f);
  return { f: f || vtVoice || vs[0] || null, m: m || vtVoice || vs[0] || null };
}
const TG_F = /^(emma|linh|lan|mai|hoa|huong|anna|sarah|woman|girl|lady|mum|mom|mother|grandma|aunt|waitress|mrs|ms)/i;
function tgSay(box, slow) {
  let lines = []; try { lines = JSON.parse(box.dataset.say || '[]'); } catch {}
  if (!lines.length) return;
  tgStop();
  try { if (window.AndroidApp && typeof AndroidApp.speak === 'function') { vtSpeak(lines.map(x => x[1]).join(' … '), slow); return; } } catch {}
  if (!window.speechSynthesis || typeof SpeechSynthesisUtterance === 'undefined') { vtSpeak(lines.map(x => x[1]).join(' '), slow); return; }
  const V = tgVoices(), ps = box.querySelectorAll('.ln');
  lines.forEach((x, i) => {
    const u = new SpeechSynthesisUtterance(x[1]); const fem = TG_F.test(x[0] || '');
    const v = fem ? V.f : V.m; if (v) { u.voice = v; u.lang = v.lang; } else u.lang = 'en-US';
    u.rate = slow ? .72 : .92; if (V.f === V.m) u.pitch = fem ? 1.2 : .85;
    u.onstart = () => { ps.forEach(p => p.classList.remove('on')); if (ps[i]) ps[i].classList.add('on'); };
    u.onend = () => { if (i === lines.length - 1) ps.forEach(p => p.classList.remove('on')); };
    speechSynthesis.speak(u);
  });
}
function tgStop() { try { speechSynthesis.cancel(); } catch {} try { if (window.AndroidApp && typeof AndroidApp.stop === 'function') AndroidApp.stop(); } catch {} document.querySelectorAll('.tg-dlg .ln.on,.tg-lst .ln.on').forEach(p => p.classList.remove('on')); }
/* ---- bài tập ---- */
const tgNorm = s => String(s || '').toLowerCase().replace(/[’‘`]/g, "'").replace(/[.!?,;:]+$/g, '').replace(/\s+/g, ' ').trim();
function tgScore(qz) {
  const n = qz.querySelectorAll('.tg-q').length, d = qz.querySelectorAll('.tg-q.done').length, ok = qz.querySelectorAll('.tg-q.right').length;
  const sc = qz.querySelector('.tg-score'); if (sc) sc.textContent = d < n ? `Đúng ${ok}/${d} câu đã làm · còn ${n - d} câu` : `Hoàn thành: đúng ${ok}/${n} câu (${Math.round(ok * 100 / n)}%)`;
  if (d === n && !qz.dataset.saved) {
    qz.dataset.saved = '1'; const db = tgLoad(); db.q[qz.dataset.qz] = [ok, n];
    if (qz.dataset.stage) {
      const st = qz.dataset.stage, pc = Math.round(ok * 100 / n), had = (db.t[st] || 0) >= 70;
      db.t[st] = Math.max(db.t[st] || 0, pc);
      if (pc >= 70 && !had) toast(`🏅 Chúc mừng! Bạn đạt ${pc}% và nhận huy hiệu ${TG_STAGES[st - 1][0]}!`);
      else if (pc < 70) toast(`Bạn đạt ${pc}%. Cần từ 70% để nhận huy hiệu – ôn lại các bài sai nhiều rồi làm lại nhé!`);
    }
    tgSave(db); tgProgress();
  }
}
function tgMark(li, right, ansText) {
  li.classList.add('done', right ? 'right' : 'wrong');
  const ex = li.querySelector('.tg-ex');
  if (ex) { ex.classList.add(right ? 'ok' : 'bad'); if (!right && ansText) ex.innerHTML = `Đáp án: <b>${esc(ansText)}</b>${ex.innerHTML ? '. ' + ex.innerHTML : ''}`; }
  tgScore(li.closest('.tg-qz'));
}
function tgCheckGap(li) {
  if (li.classList.contains('done')) return;
  const inp = li.querySelector('input'); const v = tgNorm(inp.value); if (!v) { inp.focus(); return; }
  let ans = []; try { ans = JSON.parse(li.dataset.ans); } catch {}
  const right = ans.some(a => tgNorm(a) === v);
  inp.classList.add(right ? 'ok' : 'bad'); inp.readOnly = true;
  tgMark(li, right, right ? '' : ans[0]);
}
function tgRedo(qz) {
  qz.dataset.saved = '';
  qz.querySelectorAll('.tg-q').forEach(li => {
    li.classList.remove('done', 'right', 'wrong');
    li.querySelectorAll('.tg-op').forEach(b => b.classList.remove('ok', 'bad'));
    const inp = li.querySelector('input'); if (inp) { inp.value = ''; inp.readOnly = false; inp.classList.remove('ok', 'bad'); }
    const ex = li.querySelector('.tg-ex'); if (ex) { if (ex.dataset.orig === undefined) ex.dataset.orig = ''; ex.innerHTML = ex.dataset.orig; ex.className = 'tg-ex'; ex.hidden = true; }
  });
  tgScore(qz); qz.dataset.saved = '';
}
/* ---- tiến độ ---- */
function tgProgress() {
  const body = document.getElementById('th-body'); if (!body || S.th.book !== 'tamg-gt') return;
  const db = tgLoad(), secs = [...body.querySelectorAll('section.gtv-ch')];
  const done = {}, tot = [0, 0, 0, 0], dn = [0, 0, 0, 0];
  secs.forEach(sec => {
    const n = +String(sec.id).replace(/\D+/g, ''), st = Math.min(3, Math.floor((n - 1) / 20));
    const qs = [...sec.querySelectorAll('.tg-qz')];
    qs.forEach(q => {
      const r = db.q[q.dataset.qz], t = q.querySelector('.qt');
      if (r && t && !t.querySelector('.tg-done')) t.insertAdjacentHTML('beforeend', `<span class="tg-done">✓ đã làm: ${r[0]}/${r[1]}</span>`);
    });
    tot[st]++; if (qs.length && qs.every(q => db.q[q.dataset.qz])) { dn[st]++; done[sec.id] = 1; }
  });
  document.querySelectorAll('#th-toc-list li.gtv-t').forEach(li => { const a = li.querySelector('a'); li.classList.toggle('tg-dn', !!(a && done[String(a.dataset.thjump || '').replace(/^gtv-/, 'gtv-')])); });
  let box = document.getElementById('tg-prog');
  if (!box) { box = document.createElement('div'); box.id = 'tg-prog'; box.className = 'tg-prog'; const cv = body.querySelector('.gtv-cover'); if (cv) cv.after(box); else body.prepend(box); }
  box.innerHTML = '<h3>🗺️ Hành trình của bạn</h3>' + TG_STAGES.map((s, i) => {
    const pc = tot[i] ? Math.round(dn[i] * 100 / tot[i]) : 0, t = db.t[i + 1] || 0;
    return `<div class="row"><span class="nm">${s[0]} · ${s[1]}</span><span class="bar"><i style="width:${pc}%"></i></span><span class="ct">${dn[i]}/${tot[i]} bài</span>`
      + `<span class="bd${t >= 70 ? ' got' : ''}">${t >= 70 ? `🏅 Đã nhận huy hiệu (kiểm tra ${t}%)` : t ? `Kiểm tra cuối chặng: ${t}% – cần 70% để nhận huy hiệu` : 'Huy hiệu: làm bài kiểm tra cuối chặng đạt từ 70%'}</span></div>`;
  }).join('') + '<p class="hint">Một bài được tính là xong khi bạn làm hết các phần luyện tập trong bài. Tiến độ lưu trên máy này.</p>';
}
document.addEventListener('click', async e => {
  const t = e.target;
  const b = t.closest && t.closest('#go-tamg');
  if (b) { e.preventDefault(); e.stopImmediatePropagation(); TAMG.from = true; await go('theory', 'Đang mở giáo trình tiếng Anh'); openBook('tamg-gt'); tgLabel(); tgProgress(); return; }
  const c = t.closest && t.closest('#th-close');
  if (c && TAMG.from && S.th.book === 'tamg-gt' && !S.th.open) {
    e.preventDefault(); e.stopImmediatePropagation(); TAMG.from = false; tgStop();
    S.th.book = null; S.th.open = null; renderTheory(); gtvTocBtn(); show('lobby'); setLobbyView('main'); return;
  }
  if (!t.closest || !t.closest('#th-body')) return;
  const op = t.closest('.tg-op');
  if (op) {
    const li = op.closest('.tg-q'); if (li.classList.contains('done')) return;
    const a = +li.dataset.a, k = +op.dataset.o, ops = li.querySelectorAll('.tg-op');
    ops[a].classList.add('ok'); if (k !== a) op.classList.add('bad');
    const ex = li.querySelector('.tg-ex'); if (ex && ex.dataset.orig === undefined) ex.dataset.orig = ex.innerHTML;
    tgMark(li, k === a, ''); if (ex) ex.hidden = false; return;
  }
  const ck = t.closest('.tg-chk');
  if (ck) { const li = ck.closest('.tg-q'), ex = li.querySelector('.tg-ex'); if (ex && ex.dataset.orig === undefined) ex.dataset.orig = ex.innerHTML; tgCheckGap(li); if (ex && li.classList.contains('done')) ex.hidden = false; return; }
  const rd = t.closest('.tg-redo'); if (rd) { tgRedo(rd.closest('.tg-qz')); return; }
  const sy = t.closest('.tg-say'); if (sy) { tgSay(sy.closest('.tg-dlg,.tg-lst'), !!sy.dataset.slow); return; }
  if (t.closest('.tg-stop')) { tgStop(); return; }
  const vi = t.closest('.tg-vi'); if (vi) { const d = vi.closest('.tg-dlg'); d.classList.toggle('vi-on'); vi.textContent = d.classList.contains('vi-on') ? 'Ẩn nghĩa' : 'Hiện nghĩa'; return; }
  const td = t.closest('table.vc td');
  if (td && (td.classList.contains('s') || (td.cellIndex === 0 && !td.closest('table').querySelector('td.s')))) {
    const txt = td.textContent.replace(/\/[^/]*\//g, ' ').replace(/\([^)]*\)/g, ' ').replace(/[–—]/g, ',').replace(/\s+/g, ' ').trim(); if (txt) vtSpeak(txt, false);
  }
}, true);
document.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.closest && e.target.closest('.tg-gap')) { e.preventDefault(); const li = e.target.closest('.tg-q'), ex = li.querySelector('.tg-ex'); if (ex && ex.dataset.orig === undefined) ex.dataset.orig = ex.innerHTML; tgCheckGap(li); if (ex && li.classList.contains('done')) ex.hidden = false; } });
document.addEventListener('click', () => setTimeout(() => { tgLabel(); if (S.th.book === 'tamg-gt' && !document.getElementById('tg-prog')) tgProgress(); }, 0));
/* @@TAMG-JS-END */
