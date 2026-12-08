// Kiểm thử giáo trình "Tai - Mũi - Họng thực hành" (bản viết lại 8/12/2026): thẻ giáo trình, đọc bài, PDF. Chạy: node ttmhth.js (server cổng 8796).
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
  const key = await p.$$eval('#th-subjects [data-thsub]', a => a.find(x => /Họng thực hành/.test(x.innerText)).dataset.thsub);
  await p.evaluate(k => document.querySelector(`[data-thsub="${k}"]`).click(), key); await p.waitForTimeout(600);
  console.log('thẻ sách:', (await p.innerText('#th-book')).replace(/\n+/g, ' / '));
  await p.screenshot({ path: '/tmp/sh/nth-list.png', fullPage: false });
  await p.locator('#th-book').screenshot({ path: '/tmp/sh/nth-book.png' });
  console.log('bài:', await p.$$eval('#th-list [data-thread]', a => a.map(x => x.dataset.thread).join(' ')));
  await p.evaluate(() => document.querySelector('#th-list [data-thread="tmhth-bai-7"]').click()); await p.waitForTimeout(1200);
  console.log('đọc:', await p.innerText('#th-title'), '| h3:', await p.$$eval('#th-read h3', a => a.length), '| bảng:', await p.$$eval('#th-read table', a => a.length));
  console.log('tab:', await p.$$eval('[data-thtab]', a => a.filter(x => !x.hidden && x.offsetParent).map(x => x.dataset.thtab + ':' + x.innerText.trim()).join(', ')));
  await p.screenshot({ path: '/tmp/sh/nth-read.png' });
  for (const u of ['pdf/GiaoTrinh-Tai-Mui-Hong-thuc-hanh.pdf', 'pdf/TMHTH-Bai-07-Viem-tai-giua.pdf']) {
    const r = await p.request.get('http://localhost:8796/' + u); console.log(u, r.status(), (await r.body()).length);
  }
  console.log('lỗi', errs, bad.filter(x => !/fonts|onesignal|github/.test(x)));
  await b.close();
})();
