const t=await taskSpace(7),p=t.page('p1');console.log(await p.snapshot());console.log(await p.evaluate(()=>({url:location.href,ready:document.readyState})));
