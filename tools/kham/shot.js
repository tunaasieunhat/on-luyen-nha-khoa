// node shot.js <html> <png 2x> <png 1x>   (chạy từ thư mục có playwright)
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const [h, p2, p1] = process.argv.slice(2);
  for (const [sc, out] of [[2, p2], [1, p1]]) { const p = await b.newPage({ viewport: { width: 600, height: 850 }, deviceScaleFactor: sc });
    await p.goto('file://' + h); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(250); await p.screenshot({ path: out }); await p.close(); }
  await b.close(); })();
