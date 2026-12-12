const task=await taskSpace(6); const page=task.page('p1');
await page.goto('http://127.0.0.1:4321/guides/dual-voltage/');console.log('table',await page.evaluate(()=>[...document.querySelectorAll('thead th')].slice(0,3).map(x=>({text:x.textContent,color:getComputedStyle(x).color,bg:getComputedStyle(x).backgroundColor}))));
await page.cdp('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});await page.evaluate(()=>scrollTo(0,1450));await page.screenshot({path:'H:/codex/hairdryingnote/screenshots/after/a/guide-mobile-table.png'});
await page.goto('http://127.0.0.1:4321/reviews/');console.log(await page.snapshot());await page.fill('[data-directory-search]','zzzzzz');console.log(await page.snapshot());
