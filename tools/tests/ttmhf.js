// Kiểm thử hình minh hoạ Tai Mũi Họng: mở 6 bài, đếm hình, kiểm tra ảnh tải được, chụp 1 bài.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  const errs = [], bad = []; p.on('pageerror', e => errs.push(e.message)); p.on('response', r => { if (r.status() >= 400) bad.push(r.status() + ' ' + r.url()); });
  await p.route(/fonts\.(googleapis|gstatic)\.com|onesignal|github/, r => r.abort());
  await p.goto('http://localhost:8796/index.html'); await p.waitForTimeout(1500);
  await p.evaluate(() => { const l = document.getElementById('app-lock'); if (l) l.remove(); });
  await p.click('#intro-go'); await p.waitForTimeout(600); if (await p.isVisible('#v1-ok')) await p.click('#v1-ok');
  await p.fill('#in-name', 'Lan'); await p.fill('#in-school', 'DNC'); await p.click('#start-form button[type=submit]'); await p.waitForTimeout(1500);
  await p.click('#go-learn'); await p.waitForTimeout(800);
  await p.click('#go-theory'); await p.waitForSelector('#th-subjects [data-thsub]'); await p.waitForTimeout(400);
  const key = await p.$$eval('#th-subjects [data-thsub]', a => a.find(x => /Tai/.test(x.innerText)).dataset.thsub);
  await p.evaluate(k => document.querySelector(`[data-thsub="${k}"]`).click(), key); await p.waitForTimeout(600);
  console.log('thẻ sách:', (await p.innerText('#th-book')).replace(/\n+/g, ' / '));
  for (let i = 1; i <= 6; i++) {
    await p.evaluate(i => document.querySelector(`#th-list [data-thread="tmh-bai-${i}"]`).click(), i); await p.waitForTimeout(900);
    const imgs = await p.$$('#th-read figure img');
    for (const im of imgs) { await im.scrollIntoViewIfNeeded(); }
    await p.waitForTimeout(800);
    const r = await p.$$eval('#th-read figure img', a => a.map(x => x.complete && x.naturalWidth > 0));
    console.log(`bài ${i}: ${r.length} hình, tải được ${r.filter(Boolean).length} |`, (await p.innerText('#th-read .th-meta, #th-read .th-head small').catch(() => '')).slice(0, 80));
    if (i === 2) { const f = await p.$('#th-read figure'); await f.scrollIntoViewIfNeeded(); await p.screenshot({ path: '/tmp/sh/tmh-fig.png' }); }
    await p.evaluate(() => { const bk = [...document.querySelectorAll('#th-read button')].find(x => /Danh sách bài/.test(x.innerText)); bk.click(); }); await p.waitForTimeout(500);
  }
  console.log('lỗi', errs, bad.filter(x => !/fonts|onesignal|github/.test(x)));
  await b.close();
})();
