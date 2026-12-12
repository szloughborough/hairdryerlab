const task=await taskSpace(3); const page=task.page('p1');
const routes=[['home','/'],['ranking','/best-hair-dryers/'],['review','/reviews/laifen/'],['comparison','/comparisons/laifen-vs-dyson/'],['guide','/guides/dual-voltage/'],['index','/reviews/'],['trust','/how-we-test/']];
for(const [name,path] of routes){
 await page.cdp('Emulation.setDeviceMetricsOverride',{width:1440,height:1000,deviceScaleFactor:1,mobile:false});
 await page.goto('http://127.0.0.1:4321'+path);
 await page.screenshot({path:'H:/codex/hairdryingnote/screenshots/evidence/a-'+name+'-desktop.png',fullPage:true});
 console.log(name,await page.evaluate(()=>({title:document.title,heads:[...document.querySelectorAll('h1,h2')].map(x=>x.textContent),text:document.querySelector('main')?.innerText.slice(0,15000)})));
 await page.cdp('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
 await page.screenshot({path:'H:/codex/hairdryingnote/screenshots/evidence/a-'+name+'-mobile.png',fullPage:true});
}
