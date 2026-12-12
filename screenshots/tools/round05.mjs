const task=await taskSpace(2),page=task.page('p1');const fs=await import('node:fs/promises');
await page.goto('http://127.0.0.1:4321/best-hair-dryers/');await page.cdp('Emulation.setDeviceMetricsOverride',{width:1440,height:1000,deviceScaleFactor:1,mobile:false});
console.log(await page.evaluate(()=>({w:innerWidth,h:document.documentElement.scrollHeight})));
const shot=await page.cdp('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y:0,width:1440,height:2000,scale:1}});await fs.writeFile('H:/codex/hairdryingnote/screenshots/evidence/test-tile.png',Buffer.from(shot.data,'base64'));
