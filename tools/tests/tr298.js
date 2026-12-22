// Kiểm thử 2.9.8: Mô Phôi Răng Miệng (môn mới, tab Chuyên ngành, có hình) + TMH thực hành (rà soát + chương Ôn luyện, nút tải PDF)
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
  await p.click('#go-theory'); await p.waitForSelector('#th-subjects [data-thsub]'); await p.waitForTimeout(400);
  await p.screenshot({ path: '/tmp/sh/r0.png', fullPage: true });
  const vis = await p.$$eval('#th-subjects [data-thsub]', a => a.filter(x => x.offsetParent).map(x => x.innerText.split('\n')[0]));
  console.log('tab đang hiện:', vis.join(' | '));
  const open = async re => {
    const k = await p.$$eval('#th-subjects [data-thsub]', (a, s) => a.find(x => new RegExp(s).test(x.innerText)).dataset.thsub, re);
    await p.evaluate(k => document.querySelector(`[data-thsub="${k}"]`).click(), k); await p.waitForTimeout(800);
    await p.click('#th-book [data-gtv].btn-read'); await p.waitForTimeout(1500);
  };
  await open('Mô Phôi');
  console.log(await p.innerText('#th-title'), '|', await p.innerText('#th-meta'), '| bài', await p.$$eval('.gtv-ch', a => a.length), '| ảnh', await p.$$eval('#th-body figure img', a => a.length));
  await p.screenshot({ path: '/tmp/sh/r1.png' });
  for (const n of [5, 60, 120]) {
    await p.evaluate(n => document.querySelectorAll('#th-body figure img')[n].scrollIntoView({ block: 'center' }), n); await p.waitForTimeout(1200);
    console.log('ảnh', n, await p.evaluate(n => { const i = document.querySelectorAll('#th-body figure img')[n]; return [i.getAttribute('src'), i.complete, i.naturalWidth]; }, n));
    await p.screenshot({ path: `/tmp/sh/r-img${n}.png` });
  }
  console.log('cuộn ngang:', await p.evaluate(() => document.documentElement.scrollWidth));
  await p.click('#th-close'); await p.waitForTimeout(600);
  await open('Tai - Mũi - Họng thực hành');
  console.log(await p.innerText('#th-title'), '|', await p.innerText('#th-meta'), '| chương', await p.$$eval('.gtv-ch', a => a.length));
  console.log('mục lục cuối:', await p.$$eval('#th-toc-list li', a => a.slice(-2).map(x => x.innerText.replace(/\n/g, ' '))));
  console.log('có "Escat"/"Holzknecht":', await p.evaluate(() => { const t = document.getElementById('th-body').innerText; return [/Escat/.test(t), /Holzknecht/.test(t), /Chẩn đoán sơ bộ/.test(t)]; }));
  await p.evaluate(() => document.getElementById('gtv-tmhth-on').scrollIntoView({ block: 'start' })); await p.waitForTimeout(600);
  await p.screenshot({ path: '/tmp/sh/r2.png' });
  const btn = await p.$('#gtv-tmhth-on [data-thpdf="tmhth-on"]'); console.log('nút PDF ôn luyện:', !!btn);
  const [dl] = await Promise.all([p.waitForEvent('download', { timeout: 8000 }).catch(() => null), btn.click()]);
  console.log('tải:', dl ? dl.suggestedFilename() : 'không có sự kiện tải (có thể mở tab)');
  await p.evaluate(() => { const h = [...document.querySelectorAll('#gtv-tmhth-on h5')].find(x => /Chẩn đoán sơ bộ/.test(x.innerText)); h.scrollIntoView({ block: 'start' }); }); await p.waitForTimeout(400);
  await p.screenshot({ path: '/tmp/sh/r3.png' });
  console.log('lỗi', errs); await b.close();
})();
