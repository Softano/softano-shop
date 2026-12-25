// Spielt die Automatik Tag fuer Tag mit nachgebautem Google und Ecwid durch.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const RD=Date; let jetzt=RD.UTC(2026,11,24,8);
function welt(props,bestellungen,opt={}){
  const mails=[],rows=[],puts=[],K=class extends RD{constructor(...a){a.length?super(...a):super(jetzt)}static now(){return jetzt}};
  const sheet={appendRow:r=>rows.push(r.map((x,i)=>i===1&&typeof x==='string'?x.replace(/^'/,''):x)),setFrozenRows(){},getLastRow:()=>rows.length,getRange:(z,s,n,m)=>({getValues:()=>rows.slice(z-1,z-1+n).map(r=>r.slice()),setValue:v=>{rows[z-1][s-1]=v}})};
  let da=false; const tab={getId:()=>'T',getSheetByName:()=>da?sheet:null,insertSheet:()=>{da=true;return sheet}};
  const P={getProperty:k=>props[k]??null,setProperty:(k,v)=>{props[k]=v}};
  const c={console:{log(){}},Date:K,JSON,Math,Number,String,RegExp,Error,encodeURIComponent,
    Session:{getEffectiveUser:()=>({getEmail:()=>'intern@example.com'})},PropertiesService:{getScriptProperties:()=>P},LockService:{getScriptLock:()=>({tryLock:()=>true,releaseLock(){}})},
    SpreadsheetApp:{openById:()=>tab,create:()=>tab,flush(){}},
    Utilities:{formatDate:(d,z)=>new Intl.DateTimeFormat('sv-SE',{timeZone:z}).format(d)},
    MailApp:{sendEmail:(a,b,t)=>{const m=typeof a==='object'?a:{to:a,subject:b,body:t};if(opt.mailFehler&&m.htmlBody)throw new Error('Mail kaputt');mails.push({tag:new RD(jetzt).toISOString().slice(0,10),...m})}},
    UrlFetchApp:{fetch:(u,o)=>{assert(o.headers.Authorization==='Bearer geheim');const x=new URL(u),id=decodeURIComponent(x.pathname.split('/orders')[1].slice(1));let r;
      if(o.method==='put'){const b=bestellungen.find(q=>q.id===id);puts.push(JSON.parse(o.payload));if(!opt.putStumm)Object.assign(b,JSON.parse(o.payload));r={updateCount:1}}
      else if(id)r=bestellungen.find(q=>q.id===id);
      else{const g=k=>x.searchParams.get(k);let l=bestellungen.filter(q=>q.paymentStatus===g('paymentStatus')&&(!g('fulfillmentStatus')||q.fulfillmentStatus===g('fulfillmentStatus')));const of=+g('offset');r={total:l.length,items:l.slice(of,of+100).map(q=>({...q}))};r.count=r.items.length}
      return{getResponseCode:()=>opt.http||200,getContentText:()=>JSON.stringify(r)}}}};
  vm.createContext(c);for(const f of['Vorlagen.gs','Automatik.gs'])vm.runInContext(fs.readFileSync(__dirname+'/'+f,'utf8'),c);
  return{c,mails,rows,puts,lauf(tage,f){for(let i=0;i<tage;i++){if(f)f(new RD(jetzt).toISOString().slice(0,10));c.taeglich();c.taeglich();jetzt+=864e5}}};
}
const B=(id,o={})=>({id,createTimestamp:RD.UTC(2026,11,24,9)/1000,lang:'de',email:id+'@kunde.de',total:675.73,paymentMethod:'Banküberweisung',paymentStatus:'AWAITING_PAYMENT',fulfillmentStatus:'AWAITING_PROCESSING',billingPerson:{name:'Thomas <Weber>'},...o});
const P=(m)=>({MODUS:m,ECWID_TOKEN:'geheim',BANK_NAME:'Softano IKE',BANK_IBAN:'GR00',BANK_BIC:'XXX'});
const start=()=>{jetzt=RD.UTC(2026,11,24,8)};
const kurz=w=>w.mails.map(m=>m.tag.slice(5)+' '+m.to+' '+m.subject);
let n=0;const t=(name,f)=>{start();f();n++;console.log('ok  '+name)};

t('aus und ohne Eintrag: nichts passiert',()=>{for(const m of['aus','',undefined]){start();const w=welt({...P(m)},[B('A')]);w.lauf(30);assert(!w.mails.length&&!w.puts.length)}});
t('live: Erinnerung, Hinweis, Stornierung je genau einmal',()=>{const b=[B('A')],w=welt(P('live'),b);w.lauf(40);console.log('     '+kurz(w).join('\n     '));
  assert.deepEqual(w.mails.map(m=>[m.tag,m.to]),[['2026-12-29','A@kunde.de'],['2027-01-08','intern@example.com'],['2027-01-12','A@kunde.de']]);
  assert(w.mails[0].htmlBody.includes('bis 07.01.2027')&&w.mails[0].htmlBody.includes('675,73 €')&&w.mails[0].htmlBody.includes('Thomas &lt;Weber&gt;')&&!w.mails[0].htmlBody.includes('GiroCode'));
  assert(w.puts.length===1&&w.puts[0].disableAllCustomerNotifications===true&&b[0].paymentStatus==='CANCELLED')});
t('bezahlt nach der Erinnerung: keine weitere Mail',()=>{const b=[B('A')],w=welt(P('live'),b);w.lauf(40,d=>{if(d==='2027-01-05')b[0].paymentStatus='PAID'});assert(w.mails.length===1&&!w.puts.length)});
t('bezahlt am Tag nach dem Hinweis: keine Stornierung',()=>{const b=[B('A')],w=welt(P('live'),b);w.lauf(40,d=>{if(d==='2027-01-11')b[0].paymentStatus='PAID'});assert(w.mails.length===2&&!w.puts.length)});
t('Notiz "Frist: 20.01.2027" verlaengert',()=>{const b=[B('A')],w=welt(P('live'),b);w.lauf(50,d=>{if(d==='2027-01-08')b[0].privateAdminNotes='Kunde bittet um Zeit. Frist: 20.01.2027'});const s=w.mails.filter(m=>/storniert$/.test(m.subject)&&m.htmlBody);assert(s.length===1&&s[0].tag==='2027-01-25'&&s[0].htmlBody.includes('20.01.2027'),kurz(w).join())});
t('Notiz "Automatik aus": Ruhe',()=>{const w=welt(P('live'),[B('A',{privateAdminNotes:'automatik aus'})]);w.lauf(40);assert(!w.mails.length)});
t('Karte, Viva, 0 Euro: nicht betroffen',()=>{const w=welt(P('live'),[B('A',{paymentMethod:'Kreditkarte'}),B('B',{paymentModule:'VivaWallet'}),B('C',{total:0})]);w.lauf(40);assert(!w.mails.length&&!w.puts.length)});
t('probe: alles an INTERN, Bestellung unveraendert',()=>{const b=[B('A')],w=welt(P('probe'),b);w.lauf(40);assert(w.mails.length===3&&w.mails.every(m=>m.to==='intern@example.com')&&!w.puts.length&&b[0].paymentStatus==='AWAITING_PAYMENT')});
t('spaet eingeschaltet: erst Erinnerung, mindestens 7 Tage Zeit',()=>{const w=welt(P('live'),[B('A')]);jetzt=RD.UTC(2027,1,1,8);w.lauf(30);assert.deepEqual(w.mails.map(m=>m.tag),['2027-02-01','2027-02-09','2027-02-11'],kurz(w).join());assert(w.mails[0].htmlBody.includes('08.02.2027'))});
t('Bankdaten fehlen: keine Kundenmail, Warnung intern',()=>{const p=P('live');delete p.BANK_IBAN;const w=welt(p,[B('A')]);w.lauf(7);assert(w.mails.length&&w.mails.every(m=>m.to==='intern@example.com'&&/bitte ansehen/.test(m.subject)))});
t('Ecwid nicht erreichbar: Warnung, keine Kundenmail',()=>{const w=welt(P('live'),[B('A')],{http:503});w.lauf(1);assert(w.mails.every(m=>m.to==='intern@example.com')&&/503/.test(w.mails[0].body))});
t('Stornierung greift nicht: Kunde bekommt keine Stornomail',()=>{const w=welt(P('live'),[B('A')],{putStumm:true});w.lauf(22);assert(!w.mails.some(m=>m.to==='A@kunde.de'&&/storniert/.test(m.subject)))});
t('Mailversand bricht ab: nie doppelt, Warnung',()=>{const w=welt(P('live'),[B('A')],{mailFehler:true});w.lauf(8);assert(w.rows.filter(r=>r[2]==='Erinnerung').length===1&&w.mails.every(m=>/bitte ansehen/.test(m.subject)))});
t('Nachfrage 7 Tage nach "Lizenz geliefert", einmal, je Sprache',()=>{const b=['de','en','el','fr'].map(l=>B('L'+l,{lang:l,paymentStatus:'PAID',fulfillmentStatus:'CUSTOM_FULFILLMENT_STATUS_2'})),w=welt(P('live'),b);w.lauf(20);console.log('     '+kurz(w).join('\n     '));assert(w.mails.length===4&&w.mails.every(m=>m.tag==='2026-12-31')&&w.mails[0].body.length>200)});
t('250 offene Bestellungen: alle erfasst',()=>{const w=welt(P('live'),Array.from({length:250},(_,i)=>B('N'+i)));w.lauf(6);assert(w.mails.length===250&&new Set(w.mails.map(m=>m.to)).size===250)});
t('Betraege und Daten je Sprache',()=>{const {c}=welt(P('live'),[]);assert(c.geld(12345.6,'de')==='12.345,60 €'&&c.geld(1234567.8,'en')==='€1,234,567.80'&&c.geld(5,'el')==='5,00 €');assert(c.datum(new RD(RD.UTC(2027,0,7,12)),'en')==='7 January 2027');assert(c.anrede({},'en')==='Hello,'&&c.anrede({},'de')==='Guten Tag,')});
t('Musterseiten bauen',()=>{const w=welt({...P('live'),QR_DIENST:'https://qr.example/x'},[]);w.c.musterSenden();assert(w.mails.length===9);fs.mkdirSync('/tmp/auto',{recursive:true});w.mails.forEach((m,i)=>fs.writeFileSync('/tmp/auto/'+i+'.html',m.htmlBody));fs.writeFileSync('/tmp/auto/0.txt',w.mails[0].body);assert(w.mails[0].htmlBody.includes('n=MUSTER1')&&!w.mails[2].htmlBody.includes('qr.example'))});
console.log(n+' Pruefungen bestanden');
