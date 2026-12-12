const task = await taskSpace(2); const page=task.page('p1');
const fs=await import('node:fs/promises');
const routes=[['home','/'],['ranking','/best-hair-dryers/'],['review','/reviews/laifen/'],['comparison','/comparisons/laifen-vs-dyson/'],['hair-type','/hair-types/curly-hair/'],['guide','/guides/how-long-does-a-hair-dryer-last/'],['index','/reviews/'],['methodology','/how-we-test/'],['policy','/privacy-policy/'],['contact','/contact/'],['author','/authors/hair-dryer-lab-editorial/'],['404','/404.html']];
const results=[];
for(const [name,route] of routes){
 for(const [width,height] of [[1440,1000],[768,1024],[390,844]]){
  await page.cdp('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false});
  await page.goto('http://127.0.0.1:4321'+route);
  await page.evaluate(async()=>{await document.fonts.ready;await Promise.all(Array.from(document.images).map(i=>i.complete?Promise.resolve():new Promise(r=>{i.onload=r;i.onerror=r;setTimeout(r,5000)})));});
  const m=await page.evaluate(()=>({title:document.title,width:innerWidth,scrollWidth:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight,h1:document.querySelector('h1')?.textContent,images:[...document.images].map(i=>({src:i.getAttribute('src'),loaded:i.complete&&i.naturalWidth>0})),cta:[...document.querySelectorAll('a.cta')].slice(0,3).map(a=>({text:a.textContent,y:a.getBoundingClientRect().y}))}));
  const file=`${name}-${width}.png`;await page.screenshot({path:'H:/codex/hairdryingnote/screenshots/before/'+file,fullPage:true}); results.push({name,route,file,viewport:{width,height},...m});console.log(name,width,m.height,m.scrollWidth);
 }
}
await fs.writeFile('H:/codex/hairdryingnote/screenshots/before/manifest.json',JSON.stringify(results,null,2));
