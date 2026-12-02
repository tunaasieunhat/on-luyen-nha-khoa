// Kiểm thử môn "Cắn khớp học": thẻ giáo trình, mục lục, đọc bài, nút tải PDF.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  const errs = [], bad = []; p.on('pageerror', e => errs.push(e.message)); p.on('response', r => { if (r.status() >= 400) bad.push(r.status() + ' ' + r.url()); });
  await p.route(/fonts\.(googleapis|gstatic)\.com|onesignal|github/, r => r.abort());
  await p.goto('http://localhost:8796/' + (process.env.F || 'index.html')); await p.waitForTimeout(1500);
  await p.evaluate(() => { const l = document.getElementById('app-lock'); if (l) l.remove(); });
  await p.click('#intro-go'); await p.waitForTimeout(600); if (await p.isVisible('#v1-ok')) await p.click('#v1-ok');
  await p.fill('#in-name', 'Lan'); await p.fill('#in-school', 'DNC'); await p.click('#start-form button[type=submit]'); await p.waitForTimeout(1500);
  await p.click('#go-learn'); await p.waitForTimeout(800);
  await p.click('#go-theory'); await p.waitForSelector('#th-subjects [data-thsub]'); await p.waitForTimeout(400);
  console.log(await p.$$eval('#th-subjects [data-thsub]', a => a.map(x => x.innerText.replace(/\n/g, ' / ')).join(' | ')));
  const key = await p.$$eval('#th-subjects [data-thsub]', a => a.find(x => /Cắn khớp/.test(x.innerText)).dataset.thsub);
  await p.evaluate(k => document.querySelector(`[data-thsub="${k}"]`).click(), key); await p.waitForTimeout(600);
  console.log('KEY', key); console.log('thẻ sách:', (await p.innerText('#th-book')).replace(/\n+/g, ' / '));
  await p.screenshot({ path: '/tmp/sh/ckh-list.png', fullPage: false });
  await p.locator('#th-book').screenshot({ path: '/tmp/sh/ckh-book.png' });
  console.log('bài:', await p.$$eval('#th-list [data-thread]', a => a.map(x => x.dataset.thread).join(' ')));
  await p.evaluate(() => document.querySelector('#th-list [data-thread="ckh-b11"]').click()); await p.waitForTimeout(1200);
  console.log('hình:', await p.$$eval('#th-read figure img', a => a.filter(i => i.complete && i.naturalWidth > 0).length + '/' + a.length));
  console.log('đọc:', await p.innerText('#th-title'), '| h3:', await p.$$eval('#th-read h3', a => a.length), '| bảng:', await p.$$eval('#th-read table', a => a.length));
  console.log('tab:', await p.$$eval('[data-thtab]', a => a.filter(x => !x.hidden && x.offsetParent).map(x => x.dataset.thtab + ':' + x.innerText.trim()).join(', ')));
  await p.screenshot({ path: '/tmp/sh/ckh-read.png' });
  for (const u of ['slides/ckh/fig/f080.webp']) {
    const r = await p.request.get('http://localhost:8796/' + u); console.log(u, r.status(), (await r.body()).length);
  }
  console.log('lỗi', errs, bad.filter(x => !/fonts|onesignal|github/.test(x)));
  await b.close();
})();
