const {chromium}=require('/opt/data/workspace/breadcrumb/node_modules/playwright');
const {pathToFileURL}=require('node:url');
const assert=require('node:assert/strict');
(async()=>{
const b=await chromium.launch({executablePath:'/opt/hermes/tools/chromium-1248/chrome-linux64/chrome',args:['--no-sandbox']});
try {
for (const width of [320,390,769,1440]){
const p=await b.newPage({viewport:{width,height:800}});await p.goto(pathToFileURL(process.cwd()+'/site/index.html').href); await p.addStyleTag({content:'html{font-size:200%}'});
const bad=await p.evaluate(async()=>{await document.fonts.ready;return [...document.querySelectorAll('a:not(.skip),label,h1,h2,h3,dt,dd,summary')].filter(e=>{const r=e.getBoundingClientRect();return r.left < -1 ||r.right>innerWidth+1 || e.scrollWidth>e.clientWidth+1}).map(e=>[e.nodeName,e.textContent.trim().slice(0,25),e.offsetWidth,e.scrollWidth])});console.log(width,bad,await p.evaluate(()=>document.documentElement.scrollWidth)); if(bad.length)process.exitCode=1;await p.close()}
}finally{await b.close()}
})();