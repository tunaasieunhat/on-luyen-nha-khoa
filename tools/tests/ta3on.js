// Kiểm thử AVCN3 bản ôn thi cuối học phần: đọc trọn bộ 12 bài (Bài 0–11), môn AVCN3 không còn câu hỏi, Ôn luyện không lỗi.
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
  const k = await p.$$eval('#th-subjects [data-thsub]', a => a.find(x => /AVCN3|chuyên ngành 3/.test(x.innerText)).dataset.thsub);
  await p.evaluate(k => document.querySelector(`[data-thsub="${k}"]`).click(), k); await p.waitForTimeout(800);
  await p.screenshot({ path: '/tmp/sh/a3on0.png' });
  await p.click('#th-book [data-gtv].btn-read'); await p.waitForTimeout(1500);
  console.log(await p.innerText('#th-title'), '|', await p.innerText('#th-meta'), '| bài', await p.$$eval('.gtv-ch', a => a.length));
  console.log('tên bài:', await p.$$eval('.gtv-ch', a => a.map(x => x.innerText.split('\n').slice(0, 2).join(' ').slice(0, 50))));
  await p.evaluate(() => document.querySelector('.gtv-ch:nth-of-type(3)').scrollIntoView()); await p.waitForTimeout(300);
  await p.screenshot({ path: '/tmp/sh/a3on1.png' });
  console.log('cuộn ngang trang:', await p.evaluate(() => document.documentElement.scrollWidth));
  const nq = await p.evaluate(() => JSON.parse(document.getElementById('fixed-data').textContent).questions.filter(q => q.subject === 'AVCN3').length);
  console.log('câu hỏi AVCN3 còn lại:', nq);
  console.log('lỗi', errs); await b.close();
})();
