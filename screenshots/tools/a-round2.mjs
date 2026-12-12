const task=await taskSpace(3); const page=task.page('p1');
const routes=[['home','/'],['ranking','/best-hair-dryers/'],['review','/reviews/laifen/'],['comparison','/comparisons/laifen-vs-dyson/'],['guide','/guides/dual-voltage/'],['index','/reviews/'],['trust','/how-we-test/']];
for(const [name,path] of routes){
 for(const [kind,width,height] of [['desktop',1440,1000],['mobile',390,844]]){
 await page.cdp('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:kind==='mobile'});
 await page.goto('http://127.0.0.1:4321'+path);
 await page.screenshot({path:'H:/codex/hairdryingnote/screenshots/evidence/a-'+name+'-'+kind+'-top.png'});
 await page.evaluate(()=>window.scrollTo(0,900));
 await page.screenshot({path:'H:/codex/hairdryingnote/screenshots/evidence/a-'+name+'-'+kind+'-mid.png'});
 }
 console.log(name,await page.evaluate(()=>document.body.innerText.slice(0,19000)));
}
