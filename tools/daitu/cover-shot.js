// node cover-shot.js  (chạy từ thư mục có playwright) -> print/cover-<book>.png (1200x1700) + print/cover-<book>-1x.png (600x850)
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const C = __dirname + '/cover', P = __dirname + '/print'; fs.mkdirSync(P, { recursive: true });
  const list = JSON.parse(fs.readFileSync(C + '/list.json'));
  const b = await chromium.launch();
  for (const [sc, suf] of [[2, ''], [1, '-1x']]) {
    const p = await b.newPage({ viewport: { width: 600, height: 850 }, deviceScaleFactor: sc });
    for (const k of list) {
      await p.goto('file://' + C + '/' + k + '.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(250);
      await p.screenshot({ path: `${P}/cover-${k}${suf}.png` });
    }
    await p.close();
  }
  await b.close(); console.log(list.length);
})();
