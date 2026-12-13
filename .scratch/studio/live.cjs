const { chromium } = require(process.env.PLAYWRIGHT_MODULE || '/opt/data/workspace/breadcrumb/node_modules/playwright');
const assert = require('node:assert/strict');
const { pathToFileURL } = require('node:url');
const { resolve } = require('node:path');
const url = process.argv[2] ? pathToFileURL(resolve(process.argv[2], 'index.html')).href : 'https://zvanderburgt.netlify.app/';
(async () => {
  const browser = await chromium.launch({executablePath:process.env.CHROME || '/opt/hermes/tools/chromium-1248/chrome-linux64/chrome',args:['--no-sandbox']});
  try {
    for(const width of [390,1440]) {
      const page=await browser.newPage({viewport:{width,height:900},hasTouch:width===390});
      const errors=[];
      page.on('response',r=>{if(r.status()>=400)errors.push(r.url())});
      page.on('pageerror',err=>errors.push(err.message));
      const res=await page.goto(url,{waitUntil:'load'});
      if (!url.startsWith('file:')) assert.equal(res.status(),200);
      assert.equal(page.url(),url);
      assert.equal(await page.locator('meta[property="og:image"]').getAttribute('content'),'https://zvanderburgt.netlify.app/assets/showcase.jpg');
      const measurement=await page.evaluate(async()=>{
        for(const img of document.images) {img.loading='eager';await img.decode()}
        await document.fonts.ready;
        function lum(s){const v=s.match(/\d+/g).map(n=>n/255).map(c=>c<.04045?c/12.92:((c+.055)/1.055)**2.4);return .2126*v[0]+.7152*v[1]+.0722*v[2]}
        const ratios=[...document.querySelectorAll('.channels label,#breadcrumb h2')].map(el=>{let p=el;while(getComputedStyle(p).backgroundColor==='rgba(0, 0, 0, 0)')p=p.parentElement;const pair=[lum(getComputedStyle(p).backgroundColor),lum(getComputedStyle(el).color)].sort((a,b)=>a-b);return Math.round((pair[1]+.05)/(pair[0]+.05)*100)/100});
        return {width:document.documentElement.scrollWidth,ratios,fonts:[...document.fonts].filter(f=>f.status==='loaded').length};
      });
      assert.equal(measurement.width,width);assert.ok(measurement.fonts>=1);assert.ok(measurement.ratios.every(n=>n>=4.5));
      const press=width===390?'tap':'click';
      for (const [label,hash] of [['LAXDB','#laxdb'],['Breadcrumb','#breadcrumb'],['Ghost Hand','#ghost-hand'],['Monitor Match','#monitor-match'],['About me','#work']]) {
        await page.locator('.channels label').filter({hasText:label})[press]();
        const selected=page.locator('.display a:visible');
        assert.equal(await selected.getAttribute('href'),hash);
        const panel = hash === '#work' ? '#about' : hash;
        assert.equal(await page.locator('.paper article:visible').count(), 1);
        assert.ok(await page.locator(panel).isVisible());
        assert.equal(await page.locator('#experience').isVisible(), panel === '#about');
        await selected[press]();
        assert.equal(new URL(page.url()).hash,hash);
      }
      for (const summary of await page.locator('summary:visible').all()) {
        await summary[press]();assert.ok(await summary.evaluate(el=>el.parentElement.open));await summary[press]();
      }
      await page.locator('nav a[href="#contact"]')[press]();
      assert.equal(new URL(page.url()).hash,'#contact');
      assert.equal(await page.locator('a[href^="mailto:"]').getAttribute('href'),'mailto:zvanderburgt@gmail.com');
      assert.deepEqual(errors,[]);
      console.log('Live', measurement,press,'all channels, projects, details, contact OK');
      await page.close();
    }
  } finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exitCode=1});
