const task = await taskSpace('Hair Dryer Lab Phase1 baseline');
const page = task.page('p1');
console.log({space:task.spaceId});
await page.goto('http://127.0.0.1:4321/');
help('page.screenshot');
console.log(await page.snapshot());
