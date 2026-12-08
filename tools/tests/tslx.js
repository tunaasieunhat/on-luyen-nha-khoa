// Chụp slide mới (8/12/2026) bằng phím mũi tên: L="sub:id:i,j;..." 
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const D = !!process.env.D;
  const p = await b.newPage(D ? { viewport: { width: 1360, height: 900 } } : { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.route(/fonts\.(googleapis|gstatic)\.com|onesignal|github/, r => r.abort());
  await p.goto('http://localhost:8796/index.html'); await p.waitForTimeout(1500);
  await p.evaluate(() => { const l = document.getElementById('app-lock'); if (l) l.remove(); });
  await p.click('#intro-go'); await p.waitForTimeout(600); if (await p.isVisible('#v1-ok')) await p.click('#v1-ok');
  await p.fill('#in-name', 'Lan'); await p.fill('#in-school', 'DNC'); await p.click('#start-form button[type=submit]'); await p.waitForTimeout(1500);
  await p.click('#go-learn'); await p.waitForTimeout(800);
  await p.click('#go-theory'); await p.waitForSelector('#th-subjects [data-thsub]'); await p.waitForTimeout(400);
  for (const item of process.env.L.split(';')) {
    const [sub, id, idx] = item.split(':');
    await p.evaluate(() => { const x = document.querySelector('#th-back,[data-thback]'); if (x && x.offsetParent) x.click(); });
    await p.evaluate(k => document.querySelector(`[data-thsub="${k}"]`).click(), sub); await p.waitForTimeout(500);
    await p.evaluate(id => document.querySelector(`[data-thread="${id}"]`).click(), id); await p.waitForTimeout(1000);
    await p.evaluate(() => document.querySelector('[data-thtab="sl"]').click()); await p.waitForTimeout(600);
    let cur = 0;
    console.log(id, await p.textContent('#sl-count'));
    for (const t of idx.split(',').map(Number)) {
      while (cur < t) { await p.keyboard.press('ArrowRight'); cur++; } await p.waitForTimeout(400);
      await p.locator('#sl-stage').scrollIntoViewIfNeeded();
      await p.locator('#sl-stage').screenshot({ path: `/tmp/sh/x-${id}-${t}.png` });
      const ov = await p.evaluate(() => { const st = document.querySelector('#sl-stage'), a = st.querySelector('.avs'); return a ? [a.scrollHeight, a.clientHeight] : null; });
      console.log(' ', t, await p.textContent('#sl-count'), ov);
    }
    await p.keyboard.press('Escape'); await p.waitForTimeout(300);
  }
  console.log('lỗi', errs); await b.close();
})();
