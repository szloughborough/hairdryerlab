import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
const html=fs.readFileSync(new URL('../site/dist/index.html',import.meta.url),'utf8');
const script=[...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]).find(s=>s.includes("includes(location.hostname)")&&s.includes('clarityId'));
assert.ok(script,'runtime host guard must exist');
for(const hostname of ['localhost','127.0.0.1','preview.example','hairdryerlab.ca','www.hairdryerlab.ca']){
  const appended=[];const window={};
  vm.runInNewContext(script,{window,location:{hostname},document:{createElement:()=>({}),head:{appendChild:s=>appended.push(s)}}});
  const production=['hairdryerlab.ca','www.hairdryerlab.ca'].includes(hostname);
  assert.equal(appended.length,production?2:0,hostname);
  assert.equal(!!window.gtag,production,hostname);
  if(production){assert.equal(window.dataLayer.length,2);assert.ok(appended[0].src.startsWith('https://www.googletagmanager.com/'));assert.ok(appended[1].src.startsWith('https://www.clarity.ms/'));}
}
console.log('Analytics runtime: production hosts initialize vendors; local and preview hosts do not. No network requests made.');
