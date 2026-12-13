// Render a 1200 x 630 social image from the actual static art and type.
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || '/opt/data/workspace/breadcrumb/node_modules/playwright');
const { pathToFileURL } = require('node:url');
const path = require('node:path');
(async () => {
  const browser=await chromium.launch({executablePath:process.env.CHROME || '/opt/hermes/tools/chromium-1248/chrome-linux64/chrome',args:['--no-sandbox']});
  try {
    const page=await browser.newPage({viewport:{width:1200,height:630},offline:true,reducedMotion:'reduce'});
    await page.goto(pathToFileURL(path.resolve('site/index.html')).href);
    await page.addStyleTag({content:`header, footer, .paper, .experience,.actions,.channels,.intro{display:none} .hero{height:630px;padding:0} .role{color:var(--mist)} .identity:before{content:'';display:block;width:82px;height:46px;background:url('assets/zv.svg') center/contain no-repeat;margin-bottom:36px}`});
    await page.evaluate(async()=>{await document.fonts.ready;for(const i of document.querySelectorAll('.display img'))await i.decode()});
    await page.screenshot({path:'site/assets/showcase.jpg',quality:92,animations:'disabled'});
  } finally {await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
