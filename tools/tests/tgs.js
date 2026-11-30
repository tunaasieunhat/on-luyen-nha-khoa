// Kiểm thử slide sinh mới (@@GS-JS): mở bài, chụp vài slide, trả lời trắc nghiệm.
const { chromium } = require('playwright');
const SHOT = '/tmp/sh/';
const SUBS = (process.env.L || 'vat-lieu-nha-khoa:vlnk-bai-14').split(',');
(async () => {
  const b = await chromium.launch();
  const vp = process.env.D ? { width: 1360, height: 900 } : { width: 390, height: 844, mob: true };
  const p = await b.newPage({ viewport: { width: vp.width, height: vp.height }, isMobile: !!vp.mob, hasTouch: !!vp.mob });
  const errs = [], bad = []; p.on('pageerror', e => errs.push(e.message)); p.on('response', r => { if (r.status() >= 400) bad.push(r.status() + ' ' + r.url()); });
  await p.route(/fonts\.(googleapis|gstatic)\.com|onesignal|github/, r => r.abort());
  await p.goto('http://localhost:8796/index.html'); await p.waitForTimeout(1500);
  await p.evaluate(() => { const l = document.getElementById('app-lock'); if (l) l.remove(); });
  await p.click('#intro-go'); await p.waitForTimeout(600); if (await p.isVisible('#v1-ok')) await p.click('#v1-ok');
  await p.fill('#in-name', 'Lan'); await p.fill('#in-school', 'DNC'); await p.click('#start-form button[type=submit]'); await p.waitForTimeout(1500);
  await p.click('#go-learn'); await p.waitForTimeout(800);
  await p.click('#go-theory'); await p.waitForSelector('#th-subjects [data-thsub]'); await p.waitForTimeout(400);
  for (const pair of SUBS) {
    const [sub, id] = pair.split(':');
    await p.evaluate(k => document.querySelector(`[data-thsub="${k}"]`).click(), sub); await p.waitForTimeout(500);
    console.log(await p.$$eval("[data-thread]", a => a.map(x => x.dataset.thread).slice(0, 30).join(" "))); await p.evaluate(id => document.querySelector(`[data-thread="${id}"]`).click(), id); await p.waitForTimeout(1200);
    await p.evaluate(() => document.querySelector('[data-thtab="sl"]').click()); await p.waitForTimeout(600);
    const n = await p.evaluate(id => (__gs.decks[id] || __gs.a3[id]).length, id);
    console.log(id, 'slide:', await p.textContent('#sl-count'), '| nút tải hiện:', await p.$$eval('[data-sldl]', a => a.filter(x => !x.hidden).length));
    const pick = (process.env.I || '0,1,2,3,5,8').split(',').map(Number).filter(x => x < n);
    const qi = await p.evaluate(id => (__gs.decks[id] || __gs.a3[id]).findIndex(s => s.k === 'quiz'), id); pick.push(qi, n - 2);
    for (const i of pick) {
      await p.evaluate(i => document.querySelector(`[data-slto="${i}"]`).click(), i); await p.waitForTimeout(500);
      await p.locator('#sl-stage').scrollIntoViewIfNeeded();
      await p.locator('#sl-stage').screenshot({ path: `${SHOT}gs-${id}-${i}.png` }); if (process.env.FULL) { await p.evaluate(() => document.querySelector('#sl-stage').scrollIntoView({block:'center'})); await p.screenshot({ path: `${SHOT}gsf-${id}-${i}.png` }); console.log(i, await p.evaluate(() => { const st = document.querySelector('#sl-stage'), a = st.querySelector('.avs'); return [st.clientHeight, st.scrollHeight, a && a.scrollHeight, getComputedStyle(st).overflow]; })); }
    }
  }
  console.log('lỗi', errs, bad.filter(x => !/fonts|onesignal|github/.test(x)));
  await b.close();
})();
