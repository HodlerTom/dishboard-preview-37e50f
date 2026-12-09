const { chromium } = require('/usr/local/lib/pnpm/5/.pnpm/playwright-core@1.59.1/node_modules/playwright-core');
const fs = require('fs'), path = require('path');
(async () => {
  const dir = __dirname, out = path.resolve(dir, '..');
  const keys = JSON.parse(fs.readFileSync(path.join(dir,'html/index.json')));
  const only = process.argv[2];
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args:['--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
  for (const k of keys) {
    if (only && k !== only) continue;
    await p.goto('file://' + path.join(dir, 'html', k + '.html'));
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(out, k + '.png') });
  }
  await b.close();
})();
