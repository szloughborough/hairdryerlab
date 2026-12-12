const task=await taskSpace(6);const page=task.page('p1');await page.goto('http://127.0.0.1:4321/best-hair-dryers/');
console.log(await page.snapshot());await page.selectOption('[data-budget]','100');console.log('filter',await page.evaluate(()=>({count:document.querySelector('[data-count]').textContent,visible:[...document.querySelectorAll('.roster-row')].filter(x=>!x.hidden).map(x=>x.querySelector('h3').textContent)})));
await page.click('[data-reset]');await page.click('.search-control');await page.fill('#search-query','Laifen');await page.waitForFunction(()=>document.querySelector('.search-status').textContent.includes('found'));console.log(await page.snapshot());
await page.screenshot({path:'H:/codex/hairdryingnote/screenshots/after/a/search.png'});await page.press('#search-query','Escape');
console.log('search closed',await page.evaluate(()=>({hidden:document.querySelector('#site-search').hidden,focus:document.activeElement.className})));
