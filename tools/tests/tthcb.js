// Kiểm thử giáo trình "Tin học cơ bản": ở tab Chuyên ngành khác, đọc trọn bộ 26 bài (19 lý thuyết + 7 thực hành), ảnh chụp thật tải được.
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
  await p.click('#go-learn'); await p.waitForTimeout(800);
  await p.click('#go-theory'); await p.waitForSelector('#th-subjects [data-thsub]'); await p.waitForTimeout(400);
  const k = await p.$$eval('#th-subjects [data-thsub]', a => a.find(x => /Tin học cơ bản/.test(x.innerText)).dataset.thsub);
  await p.evaluate(k => document.querySelector(`[data-thsub="${k}"]`).click(), k); await p.waitForTimeout(800);
  await p.screenshot({ path: '/tmp/sh/t0.png' });
  await p.click('#th-book [data-gtv].btn-read'); await p.waitForTimeout(1500);
  console.log(await p.innerText('#th-title'), '|', await p.innerText('#th-meta'), '| bài', await p.$$eval('.gtv-ch', a => a.length), '| ảnh', await p.$$eval('#th-body figure img', a => a.length));
  await p.evaluate(() => document.querySelectorAll('#th-body figure img')[60].scrollIntoView({ block: 'center' })); await p.waitForTimeout(1500);
  const ok = await p.evaluate(() => { const i = document.querySelectorAll('#th-body figure img')[60]; return [i.getAttribute('src'), i.complete, i.naturalWidth]; });
  console.log('ảnh 60:', ok);
  await p.screenshot({ path: '/tmp/sh/t1.png' });
  console.log('cuộn ngang trang:', await p.evaluate(() => document.documentElement.scrollWidth));
  console.log('lỗi', errs); await b.close();
})();
