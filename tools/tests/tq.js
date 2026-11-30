// Kiểm thử ngân hàng câu hỏi đại tu: số câu/mức theo môn, Phòng thi mọi môn sẵn sàng, đề 30 câu chia 15/9/6.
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
  const st = await p.evaluate(() => { const F = JSON.parse(document.getElementById('fixed-data').textContent); const m = {};
    for (const q of F.questions) { const k = q.subject; m[k] = m[k] || { n: 0, cb: 0, vd: 0, nc: 0, pos: [0, 0, 0, 0] }; const r = m[k]; r.n++; r[q.level || 'cb']++; r.pos[q.answer]++; }
    return m; });
  for (const [k, r] of Object.entries(st)) console.log(k.padEnd(34), r.n, 'Hiểu', r.cb, 'VD', r.vd, 'VDC', r.nc, 'vị trí', r.pos.join('/'));
  await p.evaluate(() => document.getElementById('go-exam').click()); await p.waitForTimeout(1200);
  const subs = await p.$$eval('#ex-subjects button', a => a.map(x => (x.dataset.exsub ? 'OK ' : 'KHÓA ') + x.textContent.replace(/\s+/g, ' ').trim().slice(0, 40)));
  console.log(subs.join(' | '));
  await p.evaluate(() => document.querySelector('#ex-subjects [data-exsub]').click()); await p.waitForTimeout(600);
  const info = (await p.textContent('#view-exam').catch(() => '')).replace(/\s+/g, ' ');
  console.log((info.match(/Đề gồm.{0,90}/) || [''])[0]); console.log((info.match(/\d+ câu · \d+ phút.{0,120}/) || [''])[0]);
  await p.screenshot({ path: '/tmp/sh/exam.png', fullPage: false });
  console.log('lỗi', errs);
  await b.close();
})();
