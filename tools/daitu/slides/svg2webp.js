// Chuyển hình SVG (out/svgs.json do gendeck.py ghi) thành ảnh webp cho slide. Chạy từ thư mục có playwright:
//   cp svg2webp.js /home/claude/work261/ && cd /home/claude/work261 && D=<repo>/tools/daitu/slides node svg2webp.js
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const D = process.env.D || __dirname, R = path.resolve(D, '../../..');
(async () => {
  const L = JSON.parse(fs.readFileSync(D + '/out/svgs.json', 'utf8'));
  const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 2 });
  for (const [svg, rel] of L) {
    await p.setContent(`<html><body style="margin:0;background:#fff"><div id="w" style="display:inline-block;background:#fff;padding:6px">${svg}</div></body></html>`);
    const png = await p.locator('#w').screenshot({ type: 'png' });
    const out = path.join(R, rel); fs.mkdirSync(path.dirname(out), { recursive: true });
    fs.writeFileSync(out.replace(/\.webp$/, '.png'), png);
  }
  await b.close(); console.log('xong', L.length);
})();
