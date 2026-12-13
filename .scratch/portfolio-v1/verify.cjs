const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || '/opt/data/workspace/breadcrumb/node_modules/playwright');
const chrome = process.env.CHROME || '/opt/hermes/tools/chromium-1248/chrome-linux64/chrome';
const site = path.resolve(process.argv[2] || 'site');
const captures = process.argv[3] && path.resolve(process.argv[3]);
const expected = [
  'https://laxdb.netlify.app', 'https://github.com/zvanderburgt/laxdb',
  'https://breadcrumbapp.netlify.app', 'https://github.com/zvanderburgt/breadcrumb',
  'https://github.com/zvanderburgt', 'https://www.linkedin.com/in/zachary-vanderburgt',
  'mailto:zvanderburgt@gmail.com',
  'https://github.com/zvanderburgt/ghost-hand', 'https://github.com/zvanderburgt/monitor-match',
];

(async () => {
  if (captures) await fs.mkdir(captures, { recursive: true });
  const browser = await chromium.launch({ executablePath: chrome, args: ['--no-sandbox'] });
  try {
    for (const width of [320, 390, 768, 1024, 1440]) {
      const mobile = width <= 390;
      const page = await browser.newPage({ viewport: { width, height: mobile ? 844 : 900 }, javaScriptEnabled: false, offline: true, reducedMotion: 'reduce' });
      const problems = [];
      page.on('pageerror', e => problems.push(e.message));
      page.on('requestfailed', r => problems.push(`${r.failure().errorText} ${r.url()}`));
      const url = pathToFileURL(path.join(site, 'index.html')).href;
      await page.goto(url, { waitUntil: 'load' });
      assert.match(await page.title(), /Zachary VanderBurgt/i);
      assert.equal(await page.getByRole('heading', { level: 1 }).count(), 1);
      await page.evaluate(async () => {
        await document.fonts.ready;
        for (const image of document.images) {
          image.loading = 'eager';
          await image.decode();
        }
      });
      const content = await page.evaluate(() => ({
        pageWidth: document.documentElement.scrollWidth,
        brokenAnchors: Array.from(document.querySelectorAll('a[href^="#"]')).map(a => a.hash).filter(h => !h || !document.getElementById(decodeURIComponent(h.slice(1)))),
        localLinks: Array.from(document.querySelectorAll('a[href]')).map(a => a.href).filter(h => h.startsWith('file:') && !h.includes('#')),
        externalLinks: Array.from(document.querySelectorAll('a[href]')).map(a => a.href.replace(/\/$/, '')),
        imgAlts: Array.from(document.images).every(i => i.alt.trim() || i.getAttribute('role') === 'presentation'),
        imgCurrent: Array.from(document.images, i => i.currentSrc.split('/').pop()),
        fonts: Array.from(document.fonts, f => ({ family: f.family, status: f.status })),
        index: document.querySelector('meta[name="robots"]')?.content,
      }));
      assert.equal(content.pageWidth, width, `horizontal overflow at ${width}`);
      assert.equal(content.brokenAnchors.length, 0);
      assert.equal(content.imgAlts, true);
      assert.ok(content.imgCurrent.length >= 2);
      assert.ok(content.fonts.some(f => f.family.includes('Manrope') && f.status === 'loaded'));
      assert.match(content.index, /noindex/);
      const breadcrumb = page.getByRole('heading', { name: 'Breadcrumb', exact: true });
      const demoLink = page.getByRole('link', { name: 'Try Breadcrumb' });
      const breadcrumbImage = page.getByRole('img', { name: /Breadcrumb shopping list/i });
      const [project, demo, image] = await Promise.all([breadcrumb.boundingBox(), demoLink.boundingBox(), breadcrumbImage.boundingBox()]);
      if (width <= 768) {
        assert.ok(demo.y + demo.height <= image.y, `Breadcrumb description and demo link must precede its screenshot at ${width}px`);
      } else {
        assert.ok(image.x >= project.x + project.width && image.y < demo.y + demo.height, `Breadcrumb screenshot must sit beside the paired stories at ${width}px`);
      }
      for (const href of content.localLinks) await fs.access(new URL(href));
      for (const href of expected) assert.ok(content.externalLinks.includes(href), `missing ${href}`);
      const channel = page.getByRole('radio', { name: 'About me', exact: true });
      assert.equal(await channel.isChecked(), true);
      assert.equal(await page.getByRole('radio').count(), 5);
      assert.equal(await page.locator('.display a:visible').getAttribute('href'), '#work');
      await channel.focus();
      for (const [label, href] of [['LAXDB', '#laxdb'], ['Breadcrumb', '#breadcrumb'], ['Ghost Hand', '#ghost-hand'], ['Monitor Match', '#monitor-match'], ['About me', '#work']]) {
        await page.keyboard.press('ArrowRight');
        assert.equal(await page.getByRole('radio', { name: label, exact: true }).isChecked(), true);
        const target = page.locator('.display a:visible');
        assert.equal(await target.count(),1);
        assert.equal(await target.getAttribute('href'),href);
        await page.keyboard.press('Tab');
        assert.ok(await target.evaluate(el => document.activeElement === el && el.matches(':focus-visible')));
        await page.keyboard.press('Enter');
        await page.waitForURL(u => u.hash === href, { timeout: 3000 });
        assert.equal(new URL(page.url()).hash,href);
        await page.getByRole('radio',{checked:true}).focus();
      }
      await page.goto('about:blank');
      await page.goto(url);
      const primary = page.getByRole('link', { name: /about me/i });
      assert.equal(await primary.getAttribute('href'), '#work');
      const skip = page.getByRole('link', { name: /skip/i });
      await page.keyboard.press('Tab');
      assert.equal(await skip.evaluate(e => document.activeElement === e), true, 'first keyboard stop is skip link');
      await skip.press('Enter');
      assert.notEqual(new URL(page.url()).hash, '', 'skip link navigates');
      const disclosure = page.locator('summary').filter({ hasText: /how offline capture works/i });
      assert.equal(await disclosure.count(), 1);
      await disclosure.focus();
      assert.equal(await disclosure.evaluate(e => e.matches(':focus-visible')), true);
      assert.ok(await disclosure.evaluate(e => getComputedStyle(e).outlineStyle !== 'none' && parseFloat(getComputedStyle(e).outlineWidth) > 0));
      assert.equal(await disclosure.evaluate(e => e.parentElement.open), false);
      await page.keyboard.press('Enter');
      assert.equal(await disclosure.evaluate(e => e.parentElement.open), true);
      await page.keyboard.press('Space');
      assert.equal(await disclosure.evaluate(e => e.parentElement.open), false);
      await primary.click();
      assert.equal(new URL(page.url()).hash, '#work');
      const contact = page.locator('a[href="#contact"]').first();
      await contact.click();
      assert.equal(new URL(page.url()).hash, '#contact');
      const portrait = page.getByRole('img', { name: 'Portrait of Zachary VanderBurgt', exact: true });
      assert.equal(await portrait.evaluate(img => img.naturalWidth), 720);
      assert.ok(await portrait.locator('xpath=ancestor::footer').count());
      const imageLink = page.locator('a[href="assets/breadcrumb.webp"]').first();
      await imageLink.click();
      assert.match(page.url(), /\/assets\/breadcrumb\.webp$/);
      assert.equal(await page.locator('img').evaluate(i => i.naturalHeight), 2412);
      assert.deepEqual(problems, []);
      console.log(`${width}px: offline render, focus, skip/work/contact, disclosure, full screenshot, ${content.imgCurrent.join(', ')}`);
      if (captures && (width === 390 || width === 1440)) {
        await page.goto(url);
        await page.evaluate(async () => { await document.fonts.ready; for (const i of document.images) { i.loading = 'eager'; await i.decode(); } });
        const name = mobile ? 'mobile' : 'desktop';
        await page.mouse.move(0, 0);
        await page.screenshot({ path: path.join(captures, `${name}.png`), animations: 'disabled' });
        await page.screenshot({ path: path.join(captures, `${name}-full.png`), animations: 'disabled', fullPage: true });
        await page.locator('footer').screenshot({ path: path.join(captures, `${name}-contact.png`), animations: 'disabled' });
      }
      await page.close();
    }
  } finally {
    await browser.close();
  }
})().catch(e => { console.error(e); process.exitCode = 1; });
