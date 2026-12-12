const task=await taskSpace('Phase2 independent final A'); const page=task.page('p1'); console.log({space:task.spaceId});
const fs=await import('node:fs/promises'); await fs.mkdir('H:/codex/hairdryingnote/screenshots/after/a',{recursive:true});
for(const [name,path] of [['home','/'],['ranking','/best-hair-dryers/'],['review','/reviews/laifen/'],['comparison','/comparisons/laifen-vs-dyson/'],['index','/reviews/'],['guide','/guides/dual-voltage/']]){
 for(const [kind,width,height] of [['desktop',1440,1000],['tablet',768,1024],['mobile',390,844]]){
 await page.cdp('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:kind==='mobile'});await page.goto('http://127.0.0.1:4321'+path);
 await page.screenshot({path:`H:/codex/hairdryingnote/screenshots/after/a/${name}-${kind}-top.png`});
 await page.evaluate(()=>scrollTo(0,750)); await page.screenshot({path:`H:/codex/hairdryingnote/screenshots/after/a/${name}-${kind}-mid.png`});
 }
 console.log(name,await page.evaluate(()=>({text:document.body.innerText.slice(0,9000),overflow:document.documentElement.scrollWidth>innerWidth})));
}
