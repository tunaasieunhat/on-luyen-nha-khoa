// Kiểm thử giáo trình (đại tu): mỗi môn có thẻ giáo trình, file PDF tải được. Máy chủ: rserve.py <repo> 8796
const { chromium } = require('playwright');
const SHOT = process.env.SHOT || '/tmp/sh/';
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.route(/fonts\.(googleapis|gstatic)\.com|onesignal|github/, r => r.abort());
  await p.goto('http://localhost:8796/index.html'); await p.waitForTimeout(1200);
  await p.evaluate(() => { const l = document.getElementById('app-lock'); if (l) l.remove(); });
  await p.click('#intro-go'); await p.waitForTimeout(600); if (await p.isVisible('#v1-ok')) await p.click('#v1-ok');
  await p.fill('#in-name', 'Lan'); await p.fill('#in-school', 'DNC'); await p.click('#start-form button[type=submit]'); await p.waitForTimeout(1500);
  await p.click('#go-learn'); await p.waitForTimeout(800);
  await p.click('#go-theory'); await p.waitForSelector('#th-subjects [data-thsub]'); await p.waitForTimeout(300);
  const subs = await p.$$eval('#th-subjects [data-thsub]', a => a.map(x => x.dataset.thsub));
  for (const k of subs) {
    await p.evaluate(k => document.querySelector(`[data-thsub="${k}"]`).click(), k); await p.waitForTimeout(500);
    const t = (await p.textContent('#th-book').catch(() => '')).replace(/\s+/g, ' ').slice(0, 90);
    console.log(k, '|', t);
    if (/Tai/.test(k)) await p.screenshot({ path: SHOT + 'gt-tmh.png', fullPage: true });
  }
  const pdfs = await p.evaluate(async () => { const T = JSON.parse(document.getElementById('theory-data').textContent); const out = []; for (const b of Object.values(T.books)) { const r = await fetch(b.pdf, { method: 'HEAD' }); out.push(b.file + ':' + r.status); } return out; });
  console.log(pdfs.join(' '), '| lỗi', errs);
  await b.close();
})();
