/* @@OSCE-JS: Ôn Luyện OSCE – trạm tình huống lâm sàng (BHM2, TMH) */
(function () {
  let OD = null;
  try { OD = JSON.parse(document.getElementById('osce-data').textContent); } catch (e) { return; }
  const LV = { cb: 'Hiểu', vd: 'Vận dụng', nc: 'Vận dụng cao' }, LVC = { cb: 'lv-de', vd: 'lv-vd', nc: 'lv-nc' };
  const E = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
  const ST = { sub: OD.subjects[0].key, lesson: '', mode: 'learn', count: 20, run: null, timer: null };
  try { Object.assign(ST, JSON.parse(localStorage.getItem('osceCfg') || '{}'), { run: null, timer: null }); } catch (e) {}
  const save = () => { try { localStorage.setItem('osceCfg', JSON.stringify({ sub: ST.sub, lesson: ST.lesson, mode: ST.mode, count: ST.count })); } catch (e) {} };
  const best = (k, v) => { try { const m = JSON.parse(localStorage.getItem('osceBest') || '{}'); if (v != null) { if (!(m[k] >= v)) { m[k] = v; localStorage.setItem('osceBest', JSON.stringify(m)); } } return m[k]; } catch (e) { return null; } };
  const box = document.createElement('section'); box.id = 'osce'; box.className = 'os'; box.hidden = true; box.setAttribute('aria-label', 'Ôn Luyện OSCE');
  box.innerHTML = `<div class="os-wrap"><header class="os-top"><button class="btn btn-sm" type="button" id="os-x"><svg class="i" viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg>Sảnh</button><h1>Ôn Luyện OSCE</h1><span class="os-clock" id="os-clock" hidden></span></header><div id="os-body"></div></div>`;
  document.body.appendChild(box);
  const body = box.querySelector('#os-body'), clock = box.querySelector('#os-clock');
  const subj = () => OD.subjects.find(s => s.key === ST.sub) || OD.subjects[0];
  const pool = () => { const s = subj(), ids = new Set(s.lessons.map(l => l.id)); return OD.st.filter(x => ST.lesson ? x.b === ST.lesson : ids.has(x.b)); };
  function pick(all, n) {
    const by = { cb: [], vd: [], nc: [] }; all.forEach(x => by[x.lv].push(x)); Object.values(by).forEach(shuffle);
    if (n === 'all' || n >= all.length) return [...by.cb, ...by.vd, ...by.nc];
    const want = { cb: Math.round(n * .5), vd: Math.round(n * .3) }; want.nc = n - want.cb - want.vd;
    let out = []; for (const k of ['cb', 'vd', 'nc']) out = out.concat(by[k].splice(0, want[k]));
    const rest = shuffle([...by.cb, ...by.vd, ...by.nc]); while (out.length < n && rest.length) out.push(rest.pop());
    const ord = { cb: 0, vd: 1, nc: 2 }; return out.sort((a, b) => ord[a.lv] - ord[b.lv]);
  }
  function home() {
    stopT(); clock.hidden = true; const s = subj(), all = pool(), lk = ST.lesson || s.key, bs = best(lk + ':' + ST.mode);
    body.innerHTML = `<p class="os-lead">Mỗi trạm là một <b>tình huống lâm sàng</b>: đọc bệnh cảnh, nhìn sang thương, chẩn đoán, xử trí hoặc ghi toa. Trạm chia 3 mức <span class="lv-tag lv-de">Hiểu</span> <span class="lv-tag lv-vd">Vận dụng</span> <span class="lv-tag lv-nc">Vận dụng cao</span> theo tỉ lệ 50/30/20.</p>
    <div class="os-card"><span class="os-lbl">1. Môn</span><div class="os-row">${OD.subjects.map(x => `<button class="chip" type="button" data-ossub="${x.key}" aria-pressed="${x.key === s.key}">${E(x.name)}</button>`).join('')}</div>
    <span class="os-lbl">2. Bài</span><div class="os-ls"><button type="button" class="os-l" data-osl="" aria-pressed="${!ST.lesson}"><b>Trộn cả môn</b><small>${s.lessons.reduce((a, l) => a + l.n, 0)} trạm</small></button>${s.lessons.map(l => `<button type="button" class="os-l" data-osl="${l.id}" aria-pressed="${ST.lesson === l.id}"><b>Bài ${l.id.match(/\d+$/)[0]}. ${E(l.title)}</b><small>${l.n} trạm${best(l.id + ':' + ST.mode) != null ? ' · tốt nhất ' + best(l.id + ':' + ST.mode) + '/10' : ''}</small></button>`).join('')}</div>
    <span class="os-lbl">3. Cách luyện</span><div class="os-row"><button class="chip" type="button" data-osmode="learn" aria-pressed="${ST.mode === 'learn'}">Luyện tập: xem đáp án ngay</button><button class="chip" type="button" data-osmode="exam" aria-pressed="${ST.mode === 'exam'}">Thi trạm: 60 giây/trạm, chấm cuối</button></div>
    <span class="os-lbl">4. Số trạm</span><div class="os-row">${[10, 20, 30, 50, 'all'].map(n => `<button class="chip" type="button" data-oscount="${n}" aria-pressed="${String(ST.count) === String(n)}"${n !== 'all' && n > all.length ? ' disabled' : ''}>${n === 'all' ? 'Tất cả (' + all.length + ')' : n + ' trạm'}</button>`).join('')}</div>
    <div class="os-go"><button class="btn btn-gum btn-lg" type="button" id="os-start">Vào trạm</button>${bs != null ? `<span class="os-best">Tốt nhất: <b>${bs}/10</b></span>` : ''}</div></div>`;
  }
  function start(list) {
    const items = list || pick(pool(), ST.count === 'all' ? 'all' : +ST.count);
    if (!items.length) { toast('Chưa có trạm cho phần này.'); return; }
    ST.run = { items, i: 0, ans: items.map(() => null), t0: Date.now(), key: (ST.lesson || subj().key) + ':' + ST.mode, retry: !!list }; station();
  }
  function stopT() { clearInterval(ST.timer); ST.timer = null; }
  function station() {
    stopT(); const r = ST.run, x = r.items[r.i], n = r.items.length, done = r.ans[r.i] != null, exam = ST.mode === 'exam';
    const L = OD.subjects.flatMap(s => s.lessons).find(l => l.id === x.b);
    body.innerHTML = `<div class="os-st"><div class="os-sh"><b>Trạm ${r.i + 1}/${n}</b><span class="lv-tag ${LVC[x.lv]}">${LV[x.lv]}</span><span class="os-src">${E(L ? L.title : '')}</span></div>
      <div class="os-bar"><i style="width:${(r.i / n) * 100}%"></i></div>
      ${x.c ? `<div class="os-case"><span class="os-lbl">Tình huống</span>${E(x.c)}</div>` : ''}
      ${x.img ? `<figure class="os-fig"><img src="${E(x.img)}" alt="Hình ảnh lâm sàng của trạm" decoding="async"><figcaption>Chạm để phóng to</figcaption></figure>` : ''}
      <p class="os-q">${E(x.q)}</p>
      <div class="os-opts">${x.o.map((o, j) => { let c = ''; if (done && !exam) c = j === x.a ? ' ok' : (j === r.ans[r.i] ? ' no' : ''); else if (done && j === r.ans[r.i]) c = ' sel'; return `<button type="button" class="os-o${c}" data-oso="${j}"${done && !exam ? ' disabled' : ''}><i>${'ABCD'[j]}</i><span>${E(o)}</span></button>`; }).join('')}</div>
      ${done && !exam ? `<div class="os-why ${r.ans[r.i] === x.a ? 'ok' : 'no'}"><b>${r.ans[r.i] === x.a ? 'Chính xác!' : 'Chưa đúng. Đáp án: ' + 'ABCD'[x.a]}</b> ${E(x.w)}</div>` : ''}
      <div class="os-nav">${exam ? '<span class="os-src">Thi trạm: không quay lại trạm trước</span>' : `<button class="btn btn-sm" type="button" id="os-prev"${r.i ? '' : ' disabled'}>Trạm trước</button>`}<span class="spacer"></span>
      ${r.i < n - 1 ? `<button class="btn btn-sm btn-scrub" type="button" id="os-next"${!done && !exam ? ' disabled' : ''}>Trạm tiếp</button>` : `<button class="btn btn-sm btn-gum" type="button" id="os-end">Nộp bài, xem điểm</button>`}</div></div>`;
    box.scrollTop = 0;
    if (exam) {
      clock.hidden = false; if (r.dlFor !== r.i) { r.dl = Date.now() + 60000; r.dlFor = r.i; }
      const tick = () => { const left = Math.max(0, Math.ceil((r.dl - Date.now()) / 1000)); clock.textContent = `⏱ ${left}s`; clock.classList.toggle('warn', left <= 10); if (!left) { stopT(); if (r.i < n - 1) { r.i++; station(); } else result(); } };
      tick(); ST.timer = setInterval(tick, 500);
    } else clock.hidden = true;
  }
  function result() {
    stopT(); clock.hidden = true; const r = ST.run, n = r.items.length, ok = r.items.filter((x, i) => r.ans[i] === x.a).length, sc = Math.round(ok / n * 100) / 10;
    if (!r.retry) best(r.key, sc);
    const lv = { cb: [0, 0], vd: [0, 0], nc: [0, 0] }; r.items.forEach((x, i) => { lv[x.lv][1]++; if (r.ans[i] === x.a) lv[x.lv][0]++; });
    const wrong = r.items.map((x, i) => [x, i]).filter(([x, i]) => r.ans[i] !== x.a);
    const msg = sc >= 9 ? 'Xuất sắc! Bạn xử lý trạm rất chắc.' : sc >= 7 ? 'Tốt! Xem lại vài trạm sai là ổn.' : sc >= 5 ? 'Đạt. Hãy ôn lại phần giải thích các trạm sai.' : 'Chưa đạt. Đọc lại giáo trình rồi luyện tiếp nhé.';
    body.innerHTML = `<div class="os-card os-res"><div class="os-score"><b>${String(sc).replace('.', ',')}</b><small>/10</small></div><p>Đúng <b>${ok}/${n}</b> trạm. ${msg}</p>
      <div class="os-row">${['cb', 'vd', 'nc'].filter(k => lv[k][1]).map(k => `<span class="lv-tag ${LVC[k]}">${LV[k]} ${lv[k][0]}/${lv[k][1]}</span>`).join(' ')}</div>
      <div class="os-go">${wrong.length ? '<button class="btn btn-gum" type="button" id="os-retry">Làm lại các trạm sai</button>' : ''}<button class="btn btn-sm" type="button" id="os-home">Chọn bài khác</button></div></div>
      ${wrong.length ? `<h3 class="os-h3">Xem lại trạm sai</h3>${wrong.map(([x, i]) => `<div class="os-rv"><b>Trạm ${i + 1}.</b> ${x.c ? E(x.c) + ' ' : ''}${E(x.q)}<div class="os-rv-a">Bạn chọn: ${r.ans[i] == null ? '(bỏ trống)' : E('ABCD'[r.ans[i]] + '. ' + x.o[r.ans[i]])}<br><b>Đáp án: ${E('ABCD'[x.a] + '. ' + x.o[x.a])}</b><br>${E(x.w)}</div></div>`).join('')}` : ''}`;
    box.scrollTop = 0;
  }
  function open() { box.hidden = false; document.body.classList.add('os-open'); ST.run ? station() : home(); }
  function close() { stopT(); box.hidden = true; document.body.classList.remove('os-open'); }
  box.addEventListener('click', e => {
    const t = e.target.closest('button, img'); if (!t) return;
    if (t.id === 'os-x') { if (ST.run && !confirmLeave()) return; ST.run = null; close(); return; }
    if (t.dataset.ossub != null) { ST.sub = t.dataset.ossub; ST.lesson = ''; save(); home(); return; }
    if (t.dataset.osl != null) { ST.lesson = t.dataset.osl; save(); home(); return; }
    if (t.dataset.osmode) { ST.mode = t.dataset.osmode; save(); home(); return; }
    if (t.dataset.oscount) { ST.count = t.dataset.oscount; save(); home(); return; }
    if (t.id === 'os-start') { start(); return; }
    if (t.dataset.oso != null && ST.run) { ST.run.ans[ST.run.i] = +t.dataset.oso; station(); return; }
    if (t.id === 'os-next') { ST.run.i++; station(); return; }
    if (t.id === 'os-prev') { ST.run.i--; station(); return; }
    if (t.id === 'os-end') { result(); return; }
    if (t.id === 'os-retry') { const r = ST.run; start(r.items.filter((x, i) => r.ans[i] !== x.a)); return; }
    if (t.id === 'os-home') { ST.run = null; home(); return; }
    if (t.tagName === 'IMG' && typeof figOpen === 'function') figOpen(t);
  });
  let armed = 0;
  function confirmLeave() { if (Date.now() - armed < 3000) return true; armed = Date.now(); toast('Bấm Sảnh lần nữa để thoát (kết quả trạm đang làm sẽ không lưu).'); return false; }
  document.addEventListener('keydown', e => { if (box.hidden || !ST.run) return; const k = e.key.toUpperCase(); if ('ABCD'.includes(k) && k.length === 1) { const b = box.querySelector(`[data-oso="${'ABCD'.indexOf(k)}"]`); if (b && !b.disabled) b.click(); } else if (e.key === 'ArrowRight') { const b = box.querySelector('#os-next'); if (b && !b.disabled) b.click(); } else if (e.key === 'ArrowLeft') { const b = box.querySelector('#os-prev'); if (b && !b.disabled) b.click(); } });
  window.__osce = { open, close, data: OD, state: ST };
  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('#go-osce'); if (b) { e.stopImmediatePropagation(); e.preventDefault(); open(); } }, true);
})();
/* @@OSCE-JS-END */
