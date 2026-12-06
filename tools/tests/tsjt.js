// Kiểm thử tab Chuyên ngành / Chuyên ngành khác + tìm kiếm môn (lý thuyết, câu hỏi hệ thống, phòng thi, OSCE, flashcard).
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.route(/fonts\.(googleapis|gstatic)\.com|onesignal|github/, r => r.abort());
  await p.goto('http://localhost:8796/' + (process.env.F || 'index.html')); await p.waitForTimeout(1500);
  await p.evaluate(() => { const l = document.getElementById('app-lock'); if (l) l.remove(); });
  await p.click('#intro-go'); await p.waitForTimeout(600); if (await p.isVisible('#v1-ok')) await p.click('#v1-ok');
  await p.fill('#in-name', 'Lan'); await p.fill('#in-school', 'DNC'); await p.click('#start-form button[type=submit]'); await p.waitForTimeout(1500);
  const toLobby = async () => { for (let i = 0; i < 4; i++) { if (await p.isVisible('#go-learn') || await p.isVisible('#go-flash')) return; await p.evaluate(() => { const x = [...document.querySelectorAll('[data-back]')].find(b => b.offsetParent); x && x.click(); }); await p.waitForTimeout(700); } };
  const vis = sel => p.$$eval(sel + ' > button', a => a.filter(x => x.offsetParent).map(x => (x.querySelector('strong') || x).textContent.trim()));
  // Lý thuyết
  await p.click('#go-learn'); await p.waitForTimeout(800); await p.click('#go-theory'); await p.waitForSelector('#th-subjects [data-thsub]'); await p.waitForTimeout(400);
  console.log('TH tab mặc định:', await vis('#th-subjects'));
  await p.screenshot({ path: '/tmp/sh/sj-th1.png' });
  await p.click('[data-sjfor="th"] [data-sjtab="khac"]'); await p.waitForTimeout(200);
  console.log('TH khác:', await vis('#th-subjects'));
  await p.fill('[data-sjfor="th"] input', 'tmh'); await p.waitForTimeout(200);
  console.log('TH tìm "tmh":', await vis('#th-subjects'));
  await p.fill('[data-sjfor="th"] input', 'giai phau'); await p.waitForTimeout(200);
  console.log('TH tìm "giai phau":', await vis('#th-subjects'));
  await p.screenshot({ path: '/tmp/sh/sj-th2.png' });
  await p.fill('[data-sjfor="th"] input', 'xyz'); await p.waitForTimeout(200);
  console.log('TH tìm "xyz":', await p.innerText('#th-subjects'));
  await p.fill('[data-sjfor="th"] input', ''); await p.waitForTimeout(200);
  // chọn môn khác rồi xem danh sách vẫn lọc
  await p.click('[data-sjfor="th"] [data-sjtab="khac"]'); await p.evaluate(() => [...document.querySelectorAll('#th-subjects [data-thsub]')].find(x => /Mắt/.test(x.innerText)).click()); await p.waitForTimeout(500);
  console.log('TH sau khi chọn Mắt:', await vis('#th-subjects'), '| tab', await p.$$eval('[data-sjfor="th"] [aria-pressed="true"]', a => a.map(x => x.dataset.sjtab)));
  // Flashcard
  await p.evaluate(() => { const x = [...document.querySelectorAll('[data-back]')].find(b => b.offsetParent); x && x.click(); }); await p.waitForTimeout(900);
  await p.screenshot({ path: '/tmp/sh/sj-lobby.png' });
  await toLobby(); if (!(await p.isVisible('#go-flash'))) { await p.click('#go-learn'); await p.waitForTimeout(800); } await p.click('#go-flash'); await p.waitForTimeout(1200);
  console.log('FC:', await p.$$eval('#deck-filter optgroup', a => a.map(g => g.label + ': ' + [...g.children].map(o => o.textContent).join(', '))));
  const opt = await p.$$eval('#deck-filter option', a => a.map(o => o.value)); await p.selectOption('#deck-filter', opt[3]); await p.waitForTimeout(500);
  console.log('FC chọn:', await p.$eval('#deck-filter', s => s.value + ' / ' + s.options[s.selectedIndex].textContent), '| nhóm:', await p.$$eval('#deck-filter optgroup', a => a.length));
  // Phòng thi + hệ thống + OSCE: tìm nút vào
  await p.evaluate(() => { const x = [...document.querySelectorAll('[data-back]')].find(b => b.offsetParent); x && x.click(); }); await p.waitForTimeout(800);
  for (const [go, sel, id] of [['#go-exam', '#ex-subjects', 'ex'], ['#go-osce', '.os-row', 'os']]) {
    await toLobby();
    if (!(await p.isVisible(go)) && await p.isVisible('#go-learn')) { await p.click('#go-learn'); await p.waitForTimeout(800); }
    if (go === '#go-osce') { await p.evaluate(() => document.getElementById('go-osce').click()); await p.waitForTimeout(1500); const has = await p.$('[data-sjfor="os"]'); console.log('os thanh:', !!has, await p.$$eval('.os-row > button', a => a.filter(x => x.offsetParent).map(x => x.textContent.trim()))); await p.screenshot({ path: '/tmp/sh/sj-os.png' }); continue; }
    const ok = await p.isVisible(go); if (!ok) { console.log('không thấy', go); continue; }
    await p.click(go); await p.waitForTimeout(1200);
    const has = await p.$(`[data-sjfor="${id}"]`);
    console.log(id, 'thanh:', !!has, '| hiện:', await p.$$eval(sel + ' > button', a => a.filter(x => x.offsetParent).map(x => (x.querySelector('strong') || x).textContent.trim())));
    await p.screenshot({ path: `/tmp/sh/sj-${id}.png` });
    await p.evaluate(() => { const x = [...document.querySelectorAll('[data-back]')].find(b => b.offsetParent); x && x.click(); }); await p.waitForTimeout(800);
  }
  console.log('lỗi', errs);
  await b.close();
})();
