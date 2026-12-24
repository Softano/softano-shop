const p=require('/opt/npm-tools/node_modules/puppeteer');(async()=>{const b=await p.launch({args:['--no-sandbox']});const s=await b.newPage();
for(const l of ['de','en','el'])for(const [n,w] of [['bank',660],['online',660],['bank',390]]){await s.setViewport({width:w,height:900,deviceScaleFactor:2});await s.goto(`file:///home/claude/mail_gs/best/${n}_${l}.html`,{waitUntil:'networkidle0'});
console.log(l,n,w,JSON.stringify(await s.evaluate(()=>[document.documentElement.scrollWidth,[...document.images].filter(i=>!i.naturalWidth).length])));
await s.screenshot({path:`${n}_${l}_${w}.png`,fullPage:true});}await b.close();})();
