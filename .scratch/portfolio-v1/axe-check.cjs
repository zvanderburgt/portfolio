const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || '/opt/data/workspace/breadcrumb/node_modules/playwright');
const chrome = process.env.CHROME || '/opt/hermes/tools/chromium-1248/chrome-linux64/chrome';
(async () => {
  const browser = await chromium.launch({ executablePath: chrome, args: ['--no-sandbox'] });
  try {
    for (const width of [390, 1440]) {
      const page = await browser.newPage({ viewport: { width, height: 900 }, offline: true });
      await page.goto(pathToFileURL(path.resolve(process.argv[2] || 'site', 'index.html')).href);
      await page.addScriptTag({path: path.join(__dirname, 'axe.min.js')});
      const result = await page.evaluate(() => axe.run({runOnly: {type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']}}));
      console.log(`${width}px: ${result.violations.length} axe violations, ${result.incomplete.length} manual checks`);
      for (const issue of [...result.violations, ...result.incomplete]) console.log(issue.id, issue.nodes.map(n => n.target.join(' ')).join(', '));
      if (result.violations.length) process.exitCode = 1;
      await page.close();
    }
  } finally { await browser.close(); }
})().catch(e => { console.error(e); process.exitCode = 1; });
