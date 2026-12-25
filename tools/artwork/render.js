// Renders the two README images. Usage:
//   npm i playwright @fontsource/frank-ruhl-libre @fontsource/old-standard-tt @fontsource/libre-franklin
//   node tools/artwork/render.js path/to/node_modules/@fontsource
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const fonts = 'file://' + path.resolve(process.argv[2] || 'node_modules/@fontsource');
  const out = path.join(__dirname, '../../docs/images');
  const browser = await chromium.launch();
  const page = await browser.newPage({
    viewport: { width: 1280, height: 640 },
    deviceScaleFactor: 2,
  });
  for (const name of ['banner', 'method']) {
    const html = fs.readFileSync(path.join(__dirname, name + '.html'), 'utf8');
    const temp = path.join(__dirname, `.${name}.tmp.html`);
    fs.writeFileSync(temp, html.replaceAll('FONTS', fonts));
    await page.goto('file://' + temp);
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.join(out, name + '.png') });
    fs.unlinkSync(temp);
  }
  await browser.close();
})();
