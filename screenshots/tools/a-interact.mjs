const task=await taskSpace(3); const page=task.page('p1');
await page.goto('http://127.0.0.1:4321/reviews/');
console.log(await page.evaluate(()=>[...document.querySelectorAll('thead th')].map(x=>({text:x.textContent,color:getComputedStyle(x).color,bg:getComputedStyle(x).backgroundColor}))));
console.log(await page.snapshot());
await page.click('button[aria-label="Search"]');
console.log(await page.snapshot());
await page.screenshot({path:'H:/codex/hairdryingnote/screenshots/evidence/a-search-mobile.png'});
