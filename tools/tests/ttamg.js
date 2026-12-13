// Kiểm thử mục riêng "Tiếng Anh mất gốc → B2": nút ở menu chính mở thẳng giáo trình 40 bài,
// nút quay lại về menu chính, môn bị ẩn khỏi danh sách môn của mục Giáo trình.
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
  await p.screenshot({ path: '/tmp/sh/tamg-menu.png' });
  await p.click('#go-tamg'); await p.waitForTimeout(2000);
  console.log(await p.innerText('#th-title'), '|', await p.innerText('#th-meta'), '| bài', await p.$$eval('.gtv-ch', a => a.length), '| nút:', await p.innerText('#th-close'));
  await p.screenshot({ path: '/tmp/sh/tamg-1.png' });
  await p.evaluate(() => document.getElementById('gtv-tamg-bai-2').scrollIntoView()); await p.waitForTimeout(400);
  await p.screenshot({ path: '/tmp/sh/tamg-2.png' });
  console.log('cuộn ngang trang:', await p.evaluate(() => document.documentElement.scrollWidth));
  await p.click('#th-close'); await p.waitForTimeout(1200);
  console.log('về:', await p.evaluate(() => document.body.dataset.scr), '| menu chính hiện:', await p.isVisible('#go-tamg'));
  await p.click('#go-learn'); await p.waitForTimeout(800);
  await p.click('#go-theory'); await p.waitForSelector('#th-subjects [data-thsub]'); await p.waitForTimeout(400);
  const vis = await p.$$eval('#th-subjects [data-thsub]', a => a.filter(x => x.offsetParent && /mất gốc/.test(x.innerText)).length);
  const tabs = await p.$$eval('.sj-tab b', a => a.map(x => x.textContent));
  console.log('môn tamg hiện trong danh sách Giáo trình:', vis, '| số môn tab:', tabs);
  await p.fill('.sjbar input', 'tieng anh'); await p.waitForTimeout(300);
  console.log('tìm "tieng anh" ra tamg:', await p.$$eval('#th-subjects [data-thsub]', a => a.filter(x => x.offsetParent && /mất gốc/.test(x.innerText)).length));
  console.log('lỗi', errs); await b.close();
})();
