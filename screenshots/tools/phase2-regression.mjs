const task=await taskSpace(5),page=task.page('p1');const fs=await import('node:fs/promises');
const baseline=JSON.parse(await fs.readFile('H:/codex/hairdryingnote/screenshots/evidence/phase2-baseline.json','utf8'));const out=[];
for(const file of Object.keys(baseline)){
 const route=file==='index.html'?'/':'/'+file.replace(/index\.html$/,'');
 await page.goto('http://127.0.0.1:4321'+route);
 for(const width of [1440,390,320]){
  await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});
  out.push({route,width,...await page.evaluate(()=>({h1:document.querySelectorAll('h1').length,canonical:document.querySelector('link[rel=canonical]')?.getAttribute('href'),client:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth,main:!!document.querySelector('#main-content'),unnamedButtons:[...document.querySelectorAll('button')].filter(e=>e.getBoundingClientRect().height&&!e.getAttribute('aria-label')&&!e.textContent.trim()).length}))});
 }
}
await page.goto('http://127.0.0.1:4321/');await page.click('.search-control');await page.evaluate(()=>{window.__originalFetch=window.fetch;window.fetch=()=>Promise.reject(new Error('controlled transport failure'));});await page.fill('#search-query','Laifen');await page.waitForFunction(()=>document.querySelector('.search-status').textContent.startsWith('Search could not load'));const networkError=await page.evaluate(()=>document.querySelector('.search-status').textContent);await page.evaluate(()=>window.fetch=window.__originalFetch);await page.press('#search-query','Enter');await page.waitForFunction(()=>document.querySelectorAll('.search-results li').length>0);const retry=await page.evaluate(()=>document.querySelector('.search-status').textContent);
const notFound=await page.fetch('/__redesign_regression_missing__');
const issues=out.filter(r=>r.scroll>r.client||r.h1!==1||!r.main||r.unnamedButtons);
await fs.writeFile('H:/codex/hairdryingnote/screenshots/after/browser-regression.json',JSON.stringify({pages:Object.keys(baseline).length,viewports:out.length,issues,measurements:out,networkError,retry,missingRouteStatus:notFound.status},null,2));console.log({pages:Object.keys(baseline).length,viewports:out.length,issues,networkError,retry,missingRouteStatus:notFound.status});
