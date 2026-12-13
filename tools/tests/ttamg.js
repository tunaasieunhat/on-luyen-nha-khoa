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
  // bài tập bấm: làm hết quiz bài 1 (chọn đáp án đầu), gõ đáp án bài 5
  const q1 = await p.$$('#gtv-tamg-bai-1 .tg-q');
  for (const li of q1) { const b = await li.$('.tg-op'); await b.click(); }
  console.log('điểm bài 1:', await p.innerText('#gtv-tamg-bai-1 .tg-score'));
  const g = await p.$('#gtv-tamg-bai-5 .tg-gap input'); if (g) { await g.fill('my'); await g.press('Enter'); console.log('gõ "my":', await p.$eval('#gtv-tamg-bai-5 .tg-gap input', x => x.className)); }
  console.log('tiến độ:', (await p.innerText('#tg-prog')).split('\n').slice(0, 3).join(' | '));
  const vb = await p.$('#gtv-tamg-bai-5 .tg-vi'); if (vb) { await vb.click(); console.log('hiện nghĩa:', await p.$eval('#gtv-tamg-bai-5 .tg-dlg', x => x.classList.contains('vi-on'))); }
  // bài kiểm tra Chặng 1: làm đúng hết → huy hiệu
  await p.evaluate(() => document.querySelectorAll('#gtv-tamg-bai-20 .tg-test .tg-q').forEach(li => li.querySelectorAll('.tg-op')[+li.dataset.a].click()));
  await p.waitForTimeout(300);
  console.log('kiểm tra chặng 1:', await p.innerText('#gtv-tamg-bai-20 .tg-test .tg-score'));
  console.log('huy hiệu:', (await p.innerText('#tg-prog')).split('\n').filter(x => /huy hiệu/i.test(x)).slice(0, 2).join(' | '));
  await p.evaluate(() => document.querySelector('#gtv-tamg-bai-21').scrollIntoView()); await p.waitForTimeout(300);
  await p.screenshot({ path: '/tmp/sh/tamg-5.png' });
  await p.evaluate(() => document.querySelector('#gtv-tamg-bai-1 .tg-qz').scrollIntoView()); await p.waitForTimeout(300);
  await p.screenshot({ path: '/tmp/sh/tamg-3.png' });
  await p.evaluate(() => document.querySelector('#gtv-tamg-bai-5 .tg-dlg').scrollIntoView()); await p.waitForTimeout(300);
  await p.screenshot({ path: '/tmp/sh/tamg-4.png' });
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
