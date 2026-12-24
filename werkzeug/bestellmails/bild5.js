const p=require('/opt/npm-tools/node_modules/puppeteer');(async()=>{const b=await p.launch({args:['--no-sandbox']});const s=await b.newPage();
for(const n of ['zahlung','lizenz','nachfrage','erinnerung','storno'])for(const l of ['de','en','el'])for(const w of [660,390]){await s.setViewport({width:w,height:900,deviceScaleFactor:2});await s.goto(`file:///home/claude/mail_gs/best/${n}_${l}.html`,{waitUntil:'networkidle0'});
const r=await s.evaluate(()=>[document.documentElement.scrollWidth,[...document.images].filter(i=>!i.naturalWidth).length]);if(r[0]!=w||r[1])console.log('!',l,n,w,r);
await s.screenshot({path:`${n}_${l}_${w}.png`,fullPage:true});}await b.close();console.log('fertig');})();
