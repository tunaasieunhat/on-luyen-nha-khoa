// Kiểm thử nhánh ui299: vào thẳng sảnh (không intro/form/nhạc), Phòng Thi dạng tờ đề, giáo trình dạng tờ A4
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [W, H, tag] of [[390, 844, 'm'], [1280, 900, 'd']]) {
    const p = await b.newPage({ viewport: { width: W, height: H }, isMobile: W < 500, hasTouch: W < 500 });
    const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.route(/fonts\.(googleapis|gstatic)\.com|onesignal|github/, r => r.abort());
    await p.goto('http://localhost:8796/' + (process.env.F || 'index.html')); await p.waitForTimeout(2000);
    await p.evaluate(() => { const l = document.getElementById('app-lock'); if (l) l.remove(); });
    if (await p.isVisible('#v1-ok')) await p.click('#v1-ok');
    console.log(tag, 'lobby:', await p.isVisible('#scr-lobby'), '| start:', await p.isVisible('#scr-start'), '| intro:', await p.isVisible('#intro'), '| nhạc nút:', await p.$$eval('.music-btn', a => a.filter(x => x.offsetParent).length));
    await p.screenshot({ path: `/tmp/sh/u-lobby-${tag}.png` });
    // Phòng Thi
    await p.click('#go-exam'); await p.waitForTimeout(1200);
    const sub = await p.$$eval('#ex-subjects [data-exsub]', a => (a.find(x => /Vật liệu/.test(x.innerText)) || a[0]).dataset.exsub);
    await p.evaluate(k => document.querySelector(`[data-exsub="${k}"]`).click(), sub); await p.waitForTimeout(400);
    await p.click('#ex-go'); await p.waitForTimeout(1200);
    console.log(tag, 'tờ đề:', await p.isVisible('#ex-paper'), '| câu:', await p.$$eval('.exp-q', a => a.length), '| thẻ cũ ẩn:', await p.isHidden('.ex-card'));
    await p.screenshot({ path: `/tmp/sh/u-exam-${tag}.png` });
    await p.click('[data-expk="0"][data-expj="2"]'); await p.click('[data-expk="3"][data-expj="1"]'); await p.click('[data-expflag="4"]');
    await p.waitForTimeout(200);
    console.log(tag, 'tô:', await p.$$eval('.exp-opt.pick', a => a.length), '| ô xong:', await p.$$eval('.exp-cell.done', a => a.length), '| đã làm:', await p.innerText('#ex-done'), '| đánh dấu:', await p.$$eval('.exp-q.flag', a => a.length));
    await p.evaluate(() => document.getElementById('exq-3').scrollIntoView({ block: 'center' })); await p.waitForTimeout(300);
    await p.screenshot({ path: `/tmp/sh/u-exam2-${tag}.png` });
    await p.click('[data-expsubmit]'); await p.click('[data-expsubmit]'); await p.waitForTimeout(800);
    console.log(tag, 'kết quả:', await p.isVisible('#ex-result'), await p.innerText('#exr-line'));
    // Giáo trình
    await p.evaluate(() => document.querySelector('#scr-exam [data-back]').click()); await p.waitForTimeout(600);
    await p.click('#go-learn'); await p.waitForTimeout(600); await p.click('#go-theory'); await p.waitForSelector('#th-subjects [data-thsub]');
    const k = await p.$$eval('#th-subjects [data-thsub]', a => a.find(x => /Mô Phôi/.test(x.innerText)).dataset.thsub);
    await p.evaluate(k => document.querySelector(`[data-thsub="${k}"]`).click(), k); await p.waitForTimeout(600);
    await p.click('#th-book [data-gtv].btn-read'); await p.waitForTimeout(1500);
    await p.evaluate(() => document.getElementById('gtv-mprm-bai-1').scrollIntoView({ block: 'start' })); await p.waitForTimeout(800);
    await p.screenshot({ path: `/tmp/sh/u-gt-${tag}.png` });
    await p.evaluate(() => document.querySelectorAll('#th-body figure img')[8].scrollIntoView({ block: 'center' })); await p.waitForTimeout(800);
    await p.screenshot({ path: `/tmp/sh/u-gt2-${tag}.png` });
    console.log(tag, 'cuộn ngang:', await p.evaluate(() => document.documentElement.scrollWidth), '| trang số:', await p.$eval('#gtv-mprm-bai-2', e => e.dataset.pg));
    console.log(tag, 'lỗi', errs); await p.close();
  }
  await b.close();
})();
