// Kiểm thử Ôn Luyện OSCE: mở từ menu, chọn môn/bài, luyện tập + thi trạm, xem kết quả.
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
  await p.screenshot({ path: '/tmp/sh/os-menu.png' });
  await p.click('#go-osce'); await p.waitForTimeout(500);
  console.log('mở:', await p.isVisible('#osce'));
  const sub = process.env.S || 'bhm2', les = process.env.L || 'bhm2-b1';
  await p.click(`[data-ossub="${sub}"]`); await p.click(`[data-osl="${les}"]`); await p.click('[data-osmode="learn"]'); await p.click('[data-oscount="10"]').catch(() => p.click('[data-oscount="all"]'));
  await p.screenshot({ path: '/tmp/sh/os-home.png', fullPage: true });
  await p.click('#os-start'); await p.waitForTimeout(400);
  await p.screenshot({ path: '/tmp/sh/os-st1.png', fullPage: true });
  let n = 0;
  while (true) {
    await p.click('[data-oso="0"]'); await p.waitForTimeout(150); n++;
    if (n === 1) await p.screenshot({ path: '/tmp/sh/os-st1b.png', fullPage: true });
    if (await p.$('#os-end')) { await p.click('#os-end'); break; }
    await p.click('#os-next');
  }
  await p.waitForTimeout(300); console.log('kết quả:', (await p.textContent('.os-res')).replace(/\s+/g, ' ').slice(0, 120));
  await p.screenshot({ path: '/tmp/sh/os-res.png', fullPage: true });
  await p.click('#os-home'); await p.click('[data-osmode="exam"]'); await p.click('#os-start'); await p.waitForTimeout(1200);
  console.log('đồng hồ:', await p.textContent('#os-clock'));
  await p.click('[data-oso="1"]'); await p.waitForTimeout(1200); console.log('sau chọn:', await p.textContent('#os-clock'));
  await p.screenshot({ path: '/tmp/sh/os-exam.png', fullPage: true });
  console.log('lỗi', errs);
  await b.close();
})();
