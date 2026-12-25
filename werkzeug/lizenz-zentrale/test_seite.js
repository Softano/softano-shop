const P=require('/opt/npm-tools/node_modules/puppeteer'),fs=require('fs'),path=require('path'),assert=require('assert'),http=require('http');
const dir='/home/claude/softano-shop/werkzeug/lizenz-zentrale',nm='/home/claude/lz/node_modules/';
const M={'.html':'text/html','.js':'text/javascript','.json':'application/json','.ttf':'font/ttf','.png':'image/png','.jpg':'image/jpeg'};
http.createServer((q,r)=>{const f=path.join(dir,q.url==='/'?'index.html':q.url.split('?')[0]);if(!fs.existsSync(f)){r.writeHead(q.url==='/favicon.ico'?204:404);return r.end()}r.writeHead(200,{'content-type':M[path.extname(f)]});r.end(fs.readFileSync(f))}).listen(8124);
(async()=>{const b=await P.launch({args:['--no-sandbox']}),g=await b.newPage(),err=[];g.on('pageerror',e=>err.push('PE '+e.message));g.on('console',m=>m.type()==='error'&&err.push('C '+m.text()));
await g.setRequestInterception(true);g.on('request',r=>{const u=r.url();let f;const m=/cdn\.jsdelivr\.net\/npm\/((?:@[^/]+\/)?[^@/]+)@[^/]+\/(.*)/.exec(u);if(m)f=nm+m[1]+'/'+m[2];else if(/pdf\.js\/3\.11\.174\//.test(u))f=nm+'pdfjs-dist/build/'+/174\/(.*)/.exec(u)[1];if(f)return r.respond({status:200,contentType:'text/javascript',headers:{'access-control-allow-origin':'*'},body:fs.readFileSync(f)});r.continue()});
const voll=n=>g.screenshot({path:`/tmp/z_${n}.png`,fullPage:true}),bild=n=>g.screenshot({path:`/tmp/z_${n}.png`}),kl=s=>g.evaluate(s=>{const x=document.querySelector(s);if(!x)throw Error('fehlt '+s);x.click()},s),tx=s=>g.evaluate(s=>document.querySelector(s)?.textContent,s),w=ms=>new Promise(r=>setTimeout(r,ms)),aus=()=>g.$eval('#los',x=>x.disabled);
const dok=async(s,n)=>{await kl(s);await g.waitForSelector('#blatt canvas',{timeout:20000});await w(500);if(n)await bild(n);await kl('#dz')};
await g.setViewport({width:1280,height:900});await g.goto('http://localhost:8124/');await g.waitForSelector('.pos');await w(300);await voll('1');
// 1001: gesperrt ohne Einkauf, unvollstaendiger Einkauf sperrt
await kl('[data-pk="0"]');assert(await aus());assert(/Einkauf/.test(await tx('#sm')));await g.select('#ek0','EK-001');await g.select('#ek1','EK-002');assert(await aus());assert(/Vernichtungserklärung bei EK-001/.test(await tx('#sm')),await tx('#sm'));await voll('2');
// Einkauf ergaenzen mit Upload (griechischer Dateiname)
fs.writeFileSync('/tmp/Δήλωση καταστροφής.txt','Δοκιμή');await kl('[data-ekauf="EK-001"]');await w(100);await bild('3');await g.evaluate(()=>{const i=document.querySelector('[data-ef="ve"]'),d=new DataTransfer();d.items.add(new File(['Δοκιμή'],'Δήλωση καταστροφής.txt',{type:'text/plain'}));i.files=d.files;i.dispatchEvent(new Event('input',{bubbles:true}));});await w(100);assert(await g.$eval('#eove',x=>x.checked));await kl('[data-espeich]');assert(!(await aus()),await tx('#sm'));
await dok('[data-an="0"][data-w="l"]','4');await kl('#los');await g.waitForSelector('.fertig',{timeout:20000});await bild('5');
// Akte
await kl('.fertig [data-akte]');await w(100);assert(!/PROBE-/.test(await tx('#akte .mono')));await kl('[data-auge]');assert(/PROBE-\w{5}/.test(await g.$$eval('#akte .mono',x=>x.map(y=>y.textContent).join())));assert(/angezeigt/.test(await tx('.log')));
await kl('#akte .gelbk [data-dat="EK-001"][data-n="1"]');await w(200);assert(/Δοκιμή/.test(await tx('#blatt pre')));await kl('#dz');await kl('[data-noch="sms"]');await voll('6');
const altNr=await g.$eval('#akte h2',x=>x.textContent.trim().split(/\s/)[0]);await kl('[data-ers]');await kl('[data-kep]');await kl('#keg');await w(1500);assert(!(await tx('#akte h2')).includes(altNr));assert(/gültig/.test(await tx('#akte h2')));await kl(`#akte [data-akte], [data-akte="${altNr}"]`);
await kl('#t-pruef');await g.$eval('#pnr',(x,n)=>{x.value=n},altNr);await kl('#pgo');assert(/ersetzt/.test(await tx('#perg')));await bild('7');
// 1007: Volumen-Key mit Vorrat 20, 5 vergeben
await kl('#t-best');await kl('[data-b="6"]');await kl('[data-pk="0"]');assert(/12 von 20 frei/.test(await tx('#m0')),await tx('#m0'));await g.$eval('#g0',x=>{x.value='6';x.dispatchEvent(new Event('input',{bubbles:true}))});assert(/reicht nicht|mindestens 8/.test(await tx('#m0')));await g.$eval('#g0',x=>{x.value='20';x.dispatchEvent(new Event('input',{bubbles:true}))});await g.select('#ek0','EK-002');await voll('8');assert(!(await aus()));await kl('#los');await g.waitForSelector('.fertig');
await kl('#t-ek');assert(/noch 12 von 20 frei/.test(await tx('#ekl')));await voll('9');
// neuer Volumen-Key 1x, spaeter wieder: verlangt Gesamtzahl
await kl('#t-best');await kl('[data-b="0"]');
// OEM/Retail-Key bleibt einmalig
await kl('[data-b="1"]');await g.type('#k0','ABCDE-FGHJK-23456-MNPQR-STVW1\nABCDE-FGHJK-23456-MNPQR-STVW2\nABCDE-FGHJK-23456-MNPQR-STVW3');await kl('#los');await g.waitForSelector('.fertig');
for(const i of[2,3,4,5]){await kl(`[data-b="${i}"]`);if(i===2){assert(await aus());await kl('#be0')}if(i===3){await kl('[data-pk="0"]');await g.select('#ek0','EK-002');assert(/Handynummer/.test(await tx('#sm')));await g.type('#mob','+49 170 0000004')}if(i===4){await kl('[data-pk="0"]')}if(i===5){await kl('[data-pd="0"]');await g.select('#ek0','EK-002')}await w(50);assert(!(await aus()),i+await tx('#sm'));await kl('#los');await g.waitForSelector('.fertig',{timeout:20000});for(const s of await g.$$eval('.fertig [data-dok]',x=>x.map(y=>`.fertig [data-dok="${y.dataset.dok}"][data-w="${y.dataset.w}"]`)))await dok(s)}
await kl('#t-reg');await w(50);await voll('10');for(const [q,n] of[['ιωαννου',1],['ΠΑΠΑΔΟΠΟΥΛΟΣ',2],['nordlicht',6],['9kd3p',2]]){await g.$eval('#suche',(x,q)=>{x.value=q;x.dispatchEvent(new Event('input',{bubbles:true}))},q);assert.equal((await g.$$('#tab tbody tr')).length,n,q+(await g.$$('#tab tbody tr')).length)}
// alte Akte oeffnen, ihre Dokumente entstehen erst jetzt
await kl('#tab [data-akte="SOF-H7RM-2KQD"]');for(const x of['z','l'])await dok(`[data-dok="SOF-H7RM-2KQD"][data-w="${x}"]`);await kl('#t-hilfe');await voll('11');
for(const s of['A','B']){await kl(`[data-stil="${s}"]`)}
await kl('#t-best');await g.setViewport({width:390,height:844,isMobile:true});await g.waitForSelector('.pos');await w(400);await voll('m1');for(const t of['best','reg','ek','pruef','hilfe']){await kl('#t-'+t);if(t==='reg'){await kl('#tab [data-akte]');await voll('m2')}assert.equal(await g.evaluate(()=>document.documentElement.scrollWidth),390,t)}
console.log('Fehler:',err);await b.close();process.exit(err.length?1:0)})().catch(e=>{console.error(e);process.exit(1)});
