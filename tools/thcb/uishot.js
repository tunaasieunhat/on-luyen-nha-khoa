// node uishot.js <list.json>   (chạy từ thư mục có playwright) – chụp phần tử #s của từng trang HTML
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const L = JSON.parse(fs.readFileSync(process.argv[2])); const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1300, height: 900 }, deviceScaleFactor: 2 });
  for (const it of L) { await p.goto('file://' + it.html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(60);
    const el = await p.$('#s'); await el.screenshot({ path: it.png, omitBackground: false }); }
  await b.close(); console.log('chụp', L.length); })();
