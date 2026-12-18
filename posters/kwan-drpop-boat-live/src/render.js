// usage: node render.js <bg image> <subject: show|hide> <out.png> [scale]
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
(async () => {
  const [bg, subj, out, scale] = process.argv.slice(2);
  const dir = __dirname;
  let html = fs.readFileSync(path.join(dir, 'poster.html'), 'utf8')
    .replace('BG_SRC', bg).replace('SUBJECT_DISPLAY', subj === 'show' ? 'block' : 'none');
  const tmp = path.join(dir, '_render.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: Number(scale || 1) });
  await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: out, type: out.endsWith('.jpg') ? 'jpeg' : 'png', ...(out.endsWith('.jpg') ? { quality: 92 } : {}) });
  await b.close(); console.log('wrote', out);
})();
