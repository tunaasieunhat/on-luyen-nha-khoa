// Kiểm thử 4 giáo trình 2.9.2 (Giải phẫu răng, Sinh học miệng, TMH thực hành, Da Liễu thực hành): mở môn, đọc bài, hình tải được, PDF.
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
  console.log(await p.$$eval('#th-subjects [data-thsub]', a => a.map(x => x.innerText.split('\n')[0]).join(' | ')));
  for (const [name, lid] of [['Giải phẫu răng', 'gpr-bai-7'], ['Sinh học miệng', 'shm-bai-2'], ['Tai - Mũi - Họng thực hành', 'tmhth-bai-1'], ['Da Liễu thực hành', 'dlth-bai-2']]) {
    if (name !== 'Giải phẫu răng') {
      await p.goto('http://localhost:8796/' + (process.env.F || 'index.html')); await p.waitForTimeout(1500);
      await p.evaluate(() => { const l = document.getElementById('app-lock'); if (l) l.remove(); });
      if (await p.isVisible('#intro-go')) { await p.click('#intro-go'); await p.waitForTimeout(600); }
      if (await p.isVisible('#v1-ok')) await p.click('#v1-ok');
      if (await p.isVisible('#in-name')) { await p.fill('#in-name', 'Lan'); await p.fill('#in-school', 'DNC'); await p.click('#start-form button[type=submit]'); await p.waitForTimeout(1500); }
      await p.click('#go-learn'); await p.waitForTimeout(800);
      await p.click('#go-theory'); await p.waitForSelector('#th-subjects [data-thsub]'); await p.waitForTimeout(400);
    }
    const key = await p.$$eval('#th-subjects [data-thsub]', (a, n) => { const x = a.find(x => x.innerText.split('\n')[0].trim() === n); return x && x.dataset.thsub; }, name);
    if (!key) { console.log('KHÔNG THẤY', name); continue; }
    await p.evaluate(k => document.querySelector(`[data-thsub="${k}"]`).click(), key); await p.waitForTimeout(600);
    console.log(name, '| sách:', (await p.innerText('#th-book')).replace(/\n+/g, ' / ').slice(0, 140));
    await p.evaluate(l => document.querySelector(`#th-list [data-thread="${l}"]`).click(), lid); await p.waitForTimeout(1500);
    await p.evaluate(async () => { const r = document.querySelector('#th-read'); for (const i of r.querySelectorAll('img')) { i.loading = 'eager'; i.scrollIntoView(); await new Promise(z => setTimeout(z, 30)); } });
    await p.waitForTimeout(1500);
    const im = await p.$$eval('#th-read img', a => [a.length, a.filter(x => x.complete && x.naturalWidth > 0).length, a.filter(x => !(x.complete && x.naturalWidth > 0)).map(x => x.getAttribute('src')).join(',')]);
    console.log('  đọc:', await p.innerText('#th-title'), '| h3', await p.$$eval('#th-read h3', a => a.length), '| hình', im.join(' / '));
    await p.evaluate(() => document.querySelector('#th-read figure') ? document.querySelector('#th-read figure').scrollIntoView() : document.querySelector('#th-read').scrollIntoView());
    await p.screenshot({ path: `/tmp/sh/gtx-${lid}.png` });
  }
  for (const u of ['pdf/GiaoTrinh-Giai-phau-rang.pdf', 'pdf/GiaoTrinh-Sinh-hoc-mieng.pdf', 'pdf/GiaoTrinh-Tai-Mui-Hong-thuc-hanh.pdf', 'pdf/GiaoTrinh-Da-lieu-thuc-hanh.pdf']) {
    const r = await p.request.get('http://localhost:8796/' + u); console.log(u, r.status(), (await r.body()).length);
  }
  console.log('lỗi', errs, bad.filter(x => !/fonts|onesignal|github/.test(x)));
  await b.close();
})();
