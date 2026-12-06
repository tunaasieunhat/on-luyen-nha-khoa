// Kiểm thử mục Giáo trình (bỏ bài rời, đọc trọn bộ trong app, nút Slide/Luyện từ theo bài) – bản 2.9.3
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.route(/fonts\.(googleapis|gstatic)\.com|onesignal|github/, r => r.abort());
  await p.goto('http://localhost:8796/' + (process.env.F || 'index.html')); await p.waitForTimeout(1500);
  await p.evaluate(() => { const l = document.getElementById('app-lock'); if (l) l.remove(); });
  await p.click('#intro-go'); await p.waitForTimeout(600); if (await p.isVisible('#v1-ok')) await p.click('#v1-ok');
  await p.fill('#in-name', 'Lan'); await p.fill('#in-school', 'DNC'); await p.click('#start-form button[type=submit]'); await p.waitForTimeout(1500);
  await p.click('#go-learn'); await p.waitForTimeout(800);
  console.log('menu:', await p.innerText('#go-theory'));
  await p.click('#go-theory'); await p.waitForSelector('#th-subjects [data-thsub]'); await p.waitForTimeout(400);
  const k = await p.$$eval('#th-subjects [data-thsub]', a => { const x = a.find(x => /Giải phẫu răng/.test(x.innerText)); return x.dataset.thsub; });
  await p.evaluate(k => document.querySelector(`[data-thsub="${k}"]`).click(), k); await p.waitForTimeout(800);
  console.log('list visible:', await p.isVisible('#th-list'));
  await p.screenshot({ path: '/tmp/sh/g0.png', fullPage: true });
  await p.click('#th-book [data-gtv].btn-read'); await p.waitForTimeout(1500);
  console.log('title:', await p.innerText('#th-title'), '|', await p.innerText('#th-meta'), '| ch', await p.$$eval('.gtv-ch', a => a.length), '| toc', await p.$$eval('#th-toc-list li', a => a.length), '| img', await p.$$eval('#th-body img', a => a.length));
  await p.screenshot({ path: '/tmp/sh/g1.png' });
  // nút nổi Mục lục
  console.log('nút mục lục lúc đầu ẩn:', await p.evaluate(() => document.getElementById('gtv-tocbtn').classList.contains('off')));
  await p.evaluate(() => window.scrollTo(0, 40000)); await p.waitForTimeout(500);
  console.log('cuộn xuống → hiện:', await p.evaluate(() => !document.getElementById('gtv-tocbtn').classList.contains('off')));
  await p.screenshot({ path: '/tmp/sh/gbtn.png' });
  await p.click('#gtv-tocbtn'); await p.waitForTimeout(1200);
  console.log('bấm → mục lục mở, trong màn hình:', await p.evaluate(() => { const t = document.getElementById('th-toc'), r = t.getBoundingClientRect(); return t.open && r.top > -5 && r.top < 300; }));
  await p.screenshot({ path: '/tmp/sh/gbtn2.png' });
  // nhảy tới bài 7 từ mục lục
  await p.evaluate(() => { document.getElementById('th-toc').open = true; });
  await p.click('#th-toc-list a[data-thjump="gtv-gpr-bai-7"]'); await p.waitForTimeout(1200);
  await p.screenshot({ path: '/tmp/sh/g2.png' });
  await p.click('#th-close'); await p.waitForTimeout(800);
  console.log('back browse:', await p.isVisible('#th-browse'), '| nút ẩn:', await p.evaluate(() => document.getElementById('gtv-tocbtn').classList.contains('off')));
  // mục lục trong quyển → nhảy tới bài
  await p.evaluate(() => { document.querySelector('.tb-toc').open = true; });
  await p.click('.tb-toc [data-gtvat="gpr-bai-12"]'); await p.waitForTimeout(1200);
  // môn có slide: VLNK
  await p.click('#th-close'); await p.waitForTimeout(500);
  const v = await p.$$eval('#th-subjects [data-thsub]', a => a.find(x => /Vật liệu/.test(x.innerText)).dataset.thsub);
  await p.evaluate(k => document.querySelector(`[data-thsub="${k}"]`).click(), v); await p.waitForTimeout(600);
  await p.click('#th-book [data-gtv].btn-read'); await p.waitForTimeout(1500);
  const sl = await p.$$eval('#th-body [data-thsl]', a => a.length); console.log('slide chips', sl);
  await p.evaluate(() => document.querySelector('#th-body [data-thsl="vlnk-bai-3"]').scrollIntoView({block:'center'}));
  await p.screenshot({ path: '/tmp/sh/g3.png' });
  await p.click('#th-body [data-thsl="vlnk-bai-3"]'); await p.waitForTimeout(1500);
  console.log('slide open:', await p.isVisible('#th-sl'), 'sumtab hidden', await p.isHidden('#th-tab-sum'), 'close:', await p.innerText('#th-close'));
  await p.screenshot({ path: '/tmp/sh/g4.png' });
  await p.click('#th-close'); await p.waitForTimeout(1000);
  const t3 = await p.evaluate(() => { const e = document.getElementById('gtv-vlnk-bai-3'); return e ? Math.round(e.getBoundingClientRect().top) : 'none'; });
  console.log('back to book, bai3 top', t3, 'gtv?', await p.evaluate(() => document.getElementById('th-read').classList.contains('gtv')));
  // AVCN2 luyện từ
  await p.click('#th-close'); await p.waitForTimeout(500);
  const a2 = await p.$$eval('#th-subjects [data-thsub]', a => a.find(x => /AVCN2|Anh văn chuyên ngành 2/.test(x.innerText)).dataset.thsub);
  await p.evaluate(k => document.querySelector(`[data-thsub="${k}"]`).click(), a2); await p.waitForTimeout(600);
  await p.click('#th-book [data-gtv].btn-read'); await p.waitForTimeout(1500);
  console.log('avcn2 ch', await p.$$eval('.gtv-ch', a => a.length), 'vt chips', await p.$$eval('#th-body [data-vt]', a => a.length), 'sl', await p.$$eval('#th-body [data-thsl]', a => a.length));
  console.log('errors', errs);
  await b.close();
})();
