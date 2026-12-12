const task = await taskSpace('Assessment A independent visual review');
const page = task.page('p1');
await page.goto('http://127.0.0.1:4321');
console.log({space:task.spaceId});
console.log(await page.snapshot({scope:'full_page'}));
console.log(await page.screenshot({path:'H:/codex/hairdryingnote/screenshots/evidence/a-home.png'}));
