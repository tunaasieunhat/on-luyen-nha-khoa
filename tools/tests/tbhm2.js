// Kiểm thử môn Bệnh học miệng - Hàm mặt 2. Máy chủ: rserve.py <repo> 8796
const { chromium } = require('playwright');
const SHOT = process.env.SHOT || '/tmp/sh/';
(async () => {
  const b = await chromium.launch();
  for (const [name, vp] of [['m', { width: 390, height: 844, mob: true }], ['d', { width: 1360, height: 900 }]]) {
    const p = await b.newPage({ viewport: { width: vp.width, height: vp.height }, isMobile: !!vp.mob, hasTouch: !!vp.mob });
    const errs = [], bad = []; p.on('pageerror', e => errs.push(e.message)); p.on('response', r => { if (r.status() >= 400) bad.push(r.status() + ' ' + r.url()); });
    await p.route(/fonts\.(googleapis|gstatic)\.com|onesignal|github/, r => r.abort());
    await p.goto('http://localhost:8796/index.html'); await p.waitForTimeout(1200);
    await p.click('#intro-go'); await p.waitForTimeout(600); if (await p.isVisible('#v1-ok')) await p.click('#v1-ok');
    await p.fill('#in-name', 'Lan'); await p.fill('#in-school', 'DNC'); await p.click('#start-form button[type=submit]'); await p.waitForTimeout(1500);
    await p.click('#go-learn'); await p.waitForTimeout(800);
    await p.click('#go-theory'); await p.waitForSelector('#th-subjects [data-thsub]'); await p.waitForTimeout(300);
    const k = await p.$eval('#th-subjects', el => [...el.querySelectorAll('[data-thsub]')].map(x => x.dataset.thsub).find(k => /Bệnh học miệng/.test(k)));
    await p.click(`[data-thsub="${k}"]`); await p.waitForTimeout(500);
    console.log(name, 'môn:', k, '| bài:', await p.locator('#th-list li.lesson.has').count(), '| sách:', (await p.textContent('#th-book').catch(() => '')).replace(/\s+/g, ' ').slice(0, 100));
    await p.screenshot({ path: SHOT + `bhm-list-${name}.png`, fullPage: true });
    for (const id of ['bhm2-b1', 'bhm2-b6', 'bhm2-b9']) {
      await p.click(`#th-list [data-thread="${id}"]`); await p.waitForTimeout(1200);
      const imgs = await p.$$eval('#th-body img', a => a.map(i => [i.getAttribute('src'), i.complete && i.naturalWidth > 0]));
      await p.evaluate(async () => { for (const i of document.querySelectorAll('#th-body img')) { i.loading = 'eager'; i.scrollIntoView(); await new Promise(r => setTimeout(r, 60)); } });
      await p.waitForTimeout(500);
      const ok = await p.$$eval('#th-body img', a => a.filter(i => i.naturalWidth > 0).length);
      console.log(name, id, await p.textContent('#th-title'), '| mục:', await p.locator('#th-toc-list li').count(), '| hình:', imgs.length, 'tải được', ok, '| bảng:', await p.locator('#th-body table').count());
      await p.evaluate(() => document.querySelector('#th-body').scrollIntoView()); await p.screenshot({ path: SHOT + `bhm-${id}-${name}.png` });
      await p.click('#th-close').catch(() => {}); await p.waitForTimeout(400);
    }
    const files = await p.evaluate(async () => { const out = []; for (const u of ['pdf/GiaoTrinh-Benh-hoc-mieng-ham-mat-2.pdf', 'pdf/BHM2-Bai-09-Thuoc-Khang-Sinh-Khang-Nam-Khang-Virus-Trong-Rang-Ham-Mat.pdf', 'slides/bhm2/fig/f90.webp']) { const r = await fetch(u, { method: 'HEAD' }); out.push(r.status); } return out; });
    console.log(name, 'file:', files, '| lỗi', errs, bad.filter(x => !/fonts|onesignal|github/.test(x)));
    await p.close();
  }
  await b.close();
})();
