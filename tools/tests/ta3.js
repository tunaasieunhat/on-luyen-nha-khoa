// Kiểm thử AVCN3 + nút Ôn Luyện OSCE. Máy chủ: rserve.py <repo> 8796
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
    // menu chính: OSCE
    console.log(name, 'menu chính:', await p.$$eval('#menu-main > button', a => a.map(x => x.innerText.replace(/\s+/g, ' ').trim())));
    await p.screenshot({ path: SHOT + `a3-lobby-${name}.png` });
    await p.locator('#go-osce').scrollIntoViewIfNeeded(); await p.waitForTimeout(500); await p.click('#go-osce', { force: true }); await p.waitForTimeout(400);
    console.log(name, 'OSCE → màn:', await p.evaluate(() => document.body.dataset.scr), '| toast:', (await p.textContent('#toast').catch(() => '')).trim());
    await p.click('#go-learn'); await p.waitForTimeout(800);
    await p.click('#go-theory'); await p.waitForSelector('#th-subjects [data-thsub]'); await p.waitForTimeout(300);
    const k = await p.$eval('#th-subjects', el => [...el.querySelectorAll('[data-thsub]')].map(x => x.dataset.thsub).find(k => /avcn3/i.test(k)));
    console.log(name, 'môn:', await p.$$eval('#th-subjects [data-thsub]', a => a.map(x => x.innerText.replace(/\n/g, ' | '))));
    await p.click(`[data-thsub="${k}"]`); await p.waitForTimeout(500);
    console.log(name, 'AVCN3 bài:', await p.locator('#th-list li.lesson.has').count(), '| sách:', (await p.textContent('#th-book').catch(() => '')).replace(/\s+/g, ' ').slice(0, 120));
    await p.screenshot({ path: SHOT + `a3-list-${name}.png`, fullPage: true });
    await p.click('#th-list [data-thread="avcn3-b8"]'); await p.waitForTimeout(1200);
    console.log(name, 'bài 8:', await p.textContent('#th-title'), '| mục:', await p.locator('#th-toc-list li').count(), '| thẻ từ:', await p.locator('#th-body .vw').count(), '| nút loa:', await p.locator('#th-body [data-say]').count());
    await p.screenshot({ path: SHOT + `a3-b8-${name}.png` });
    await p.locator('#th-body .a3-read').scrollIntoViewIfNeeded(); await p.screenshot({ path: SHOT + `a3-read-${name}.png` });
    // Luyện từ 5 bậc
    await p.locator('#th-body [data-vt]').first().scrollIntoViewIfNeeded();
    await p.click('#th-body [data-vt]'); await p.waitForTimeout(600);
    console.log(name, 'VT:', await p.textContent('#vt-h'));
    for (let i = 0; i < 10; i++) {
      const q = await p.evaluate(() => { const R = __vt.VT.run; return R && !R.done ? { ans: R.q[R.i].ans, u: R.q[R.i].w.u, opts: R.q[R.i].opts.map(o => o.u) } : null; });
      if (!q) break; if (i === 0) console.log(name, 'câu 1 u:', q.u, 'lựa chọn u:', q.opts);
      await p.$eval(`#vt-main [data-vtopt="${i % 3 ? q.ans : (q.ans + 1) % 4}"]`, x => x.click()); await p.waitForTimeout(150); await p.$eval('#vt-next', x => x.click()); await p.waitForTimeout(150);
    }
    console.log(name, 'VT kết thúc:', await p.evaluate(() => __vt.VT.run && [__vt.VT.run.done, __vt.VT.run.i, __vt.VT.run.q.length]), (await p.textContent('#vt-main .vt-score').catch(() => '?')).trim());
    await p.screenshot({ path: SHOT + `a3-vt-${name}.png` });
    await p.$eval('#vt [data-vtx]', x => x.click()); await p.waitForTimeout(400);
    console.log(name, 'tiến độ trong bài:', (await p.textContent('#th-body .vt-prog')).trim());
    await p.click('#th-close').catch(() => {}); await p.waitForTimeout(400);
    // bài 0
    await p.click('#th-list [data-thread="avcn3-b0"]'); await p.waitForTimeout(1000);
    console.log(name, 'bài 0:', await p.textContent('#th-title'), '| mục:', await p.$$eval('#th-toc-list li', a => a.map(x => x.textContent.trim()).join(' / ')));
    await p.$eval('#th-body [data-vt="300"]', x => x.click()); await p.waitForTimeout(500);
    console.log(name, 'VT bài 0:', await p.textContent('#vt-h'), '| pool:', await p.evaluate(() => __vt.VT.run.q.every(x => x.w.u > 300)));
    await p.$eval('#vt [data-vtx]', x => x.click()); await p.waitForTimeout(300);
    // AVCN2 vẫn đúng phạm vi
    const a2 = await p.evaluate(() => { const st = __vt.stats(0); return st.all; });
    console.log(name, 'AVCN2 tất cả Unit:', a2, '| AVCN3 cả 10 bài:', await p.evaluate(() => __vt.stats(300).all));
    const files = await p.evaluate(async () => { const out = []; for (const u of ['pdf/AVCN3-Bai-08-Orthodontics.pdf', 'pdf/GiaoTrinh-Anh-van-chuyen-nganh-3.pdf', 'pdf/AVCN3-Bang-tu-tom-tat.pdf', 'pdf/AVCN3-Bai-00-Bat-dau-tu-day.pdf']) { const r = await fetch(u, { method: 'HEAD' }); out.push(r.status); } return out; });
    console.log(name, 'file:', files);
    await p.click('#th-close').catch(() => {}); await p.waitForTimeout(300);
    // Câu hỏi hệ thống
    await p.click('[data-back]:visible'); await p.waitForTimeout(800);
    if (await p.isVisible('#go-learn')) await p.click('#go-learn'); await p.waitForTimeout(400);
    await p.click('#go-quiz'); await p.waitForTimeout(1800);
    await p.click('#pick-mode-sys'); await p.waitForTimeout(500);
    console.log(name, 'hệ thống:', (await p.innerText('#pick-panel-sys')).replace(/\s+/g, ' ').match(/AVCN3[^A-Z]{0,80}/g));
    await p.screenshot({ path: SHOT + `a3-quiz-${name}.png`, fullPage: true });
    console.log(name, 'lỗi', errs, bad.filter(x => !/fonts|onesignal|github/.test(x))); await p.close();
  }
  await b.close();
})();
