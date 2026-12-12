const task=await taskSpace(2),page=task.page('p1');const fs=await import('node:fs/promises');
const routes=[['home','/'],['ranking','/best-hair-dryers/'],['review','/reviews/laifen/'],['comparison','/comparisons/laifen-vs-dyson/'],['hair-type','/hair-types/curly-hair/'],['guide','/guides/how-long-does-a-hair-dryer-last/'],['index','/reviews/'],['methodology','/how-we-test/'],['policy','/privacy-policy/'],['contact','/contact/'],['author','/authors/hair-dryer-lab-editorial/'],['404','/404.html']];const out=[];await fs.mkdir('H:/codex/hairdryingnote/screenshots/evidence/tiles',{recursive:true});
for(const [name,route] of routes)for(const [width,height] of [[1440,1000],[768,1024],[390,844]]){
 await page.goto('http://127.0.0.1:4321'+route);await page.cdp('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false});
 await page.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.complete?Promise.resolve():new Promise(r=>{i.onload=r;i.onerror=r;setTimeout(r,5000)})));});
 const m=await page.evaluate(()=>({title:document.title,width:innerWidth,scrollWidth:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight,h1:document.querySelector('h1')?.textContent,brokenImages:[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)}));
 const file=`${name}-${width}.png`;const tiles=[];
 for(let y=0;y<m.height;y+=2000){const h=Math.min(2000,m.height-y);const shot=await page.cdp('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y,width,height:h,scale:1}});const tile=`H:/codex/hairdryingnote/screenshots/evidence/tiles/${name}-${width}-${y}.png`;await fs.writeFile(tile,Buffer.from(shot.data,'base64'));tiles.push({path:tile,y,height:h});}
 m.tiles=tiles;out.push({name,route,file,viewport:{width,height},...m});await fs.writeFile('H:/codex/hairdryingnote/screenshots/before/manifest.json',JSON.stringify(out,null,2));console.log(name,width,m.height,m.scrollWidth);
}
