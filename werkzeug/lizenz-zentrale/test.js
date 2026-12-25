// Aufruf: NODE_PATH=<node_modules> node test.js <ausgabe>  -- baut jeden Fall in jeder Sprache und prueft ihn mit qpdf/pdftotext
const fs=require('fs'),path=require('path'),assert=require('assert'),{execFileSync:X}=require('child_process');
const D=require('./dokumente.js'),aus=process.argv[2];fs.mkdirSync(aus,{recursive:true});
const L=n=>fs.readFileSync(path.join(__dirname,n)),hy=require('hyphen'),P={de:require('hyphen/patterns/de-1996'),en:require('hyphen/patterns/en-gb'),el:require('hyphen/patterns/el-monoton')},H={};
for(const l in P)H[l]=hy(P[l],{hyphenChar:'\u00AD'});
const w={PDFLib:require('@cantoo/pdf-lib'),fontkit:(m=>m.default||m)(require('@cantoo/fontkit')),qrcode:require('qrcode-generator'),trenne:(l,t)=>H[l](t),dateien:{regular:L('SofRoboto-Regular.ttf'),semibold:L('SofRoboto-SemiBold.ttf'),bold:L('SofRoboto-Bold.ttf'),logoHell:L('logo-hell.png'),logoDunkel:L('logo-dunkel.png'),kopf:L('kopf.jpg')}};
const A=JSON.parse(L('artikel.json')),art=(s,l)=>{const a=A.find(x=>x.sku===s),t=v=>typeof v==='string'?v:v[l];return Object.assign({},a,{produkt:t(a.produkt),ausf:t(a.ausf)})};
const K={de:{firma:'Weber Maschinenbau GmbH',ansprech:'Thomas Weber',strasse:'Musterstraße 1',plz:'70173',ort:'Stuttgart',land:'Deutschland'},en:{firma:'Collins & Partners Ltd',ansprech:'Sarah Collins',strasse:'Sample Street 12',plz:'D02 XY45',ort:'Dublin',land:'Ireland'},el:{firma:'Παπαδόπουλος Τεχνική Α.Ε.',ansprech:'Νικόλαος Παπαδόπουλος',strasse:'Οδός Δείγματος 5',plz:'546 24',ort:'Θεσσαλονίκη',land:'Ελλάδα'}};
const key=i=>['PROBE','XXXXX','XXXXX','XXXXX',('0000'+i).slice(-5)].join('-');
(async()=>{let n=0;
 for(const l of['de','en','el'])for(const [s,m,o] of[['11010',1],['33100',1],['33100',5],['33100',12],['33100',250],['33100',50,{ein:1}],['20101',2,{datei:'Microsoft_Office_LTSC_2024_VL_Serializer.pkg'}],['31440',5],['33290',10],['21002',5],['64400',1,{abo:1}],['65100',64],['31000',1],['33300',3]]){
  const a=art(s,l);if(!A.find(x=>x.sku===s))throw s;o_=o||{};
  const d={sprache:l,bestellnr:'PROBE-1001',bestelldatum:new Date(2026,11,24),datum:new Date(2026,11,25),nummer:'SOF-7K4M-Q2XD',nummerL:'LOE-9RTC-W3HF',kunde:K[l],artikel:a,menge:m,probe:true,stil:process.env.STIL||'A',keys:['A','B','F'].includes(a.fall)&&!o_.datei?Array.from({length:o_.ein?1:m},(_,i)=>key(i+1)):[],datei:o_.datei};
  if(o_.abo){d.von=new Date(2026,11,25);d.bis=new Date(2027,11,24)} if(d.keys.length)d.passwort='abc234xyz9';
  const f=path.join(aus,`${l}_${s}_${m}${o_.ein?'_mak':''}`);fs.writeFileSync(f+'.pdf',await D.zertifikat(d,w));
  if(d.passwort){const e=X('qpdf',['--password=abc234xyz9','--show-encryption',f+'.pdf']).toString();assert(/R = 6/.test(e)&&/AESv3/.test(e),e);assert.throws(()=>X('qpdf',['--password=falsch','--check',f+'.pdf'],{stdio:'pipe'}));}
  const t=X('pdftotext',['-layout','-upw','abc234xyz9',f+'.pdf','-']).toString();d.keys.forEach(k=>assert(t.includes(k),k+' '+f));assert(!/undefined|\{\w+\}|\*\*|NaN/.test(t),f);
  assert.equal(+/Pages:\s+(\d+)/.exec(X('pdfinfo',['-upw','abc234xyz9',f+'.pdf']))[1],m===250?4:1);
  if(a.zustand==='po'){fs.writeFileSync(f+'_L.pdf',await D.loeschung(d,w));const q=X('pdftotext',['-layout',f+'_L.pdf','-']).toString();d.keys.forEach(k=>assert(!q.includes(k)));assert(!/undefined|\{\w+\}|\*\*|NaN/.test(q));assert.equal(+/Pages:\s+(\d+)/.exec(X('pdfinfo',[f+'_L.pdf']))[1],1)} else await assert.rejects(D.loeschung(d,w));n++}
 // jeder Artikel in jeder Sprache muss auf eine Seite passen
 for(const x of A)for(const l of['de','en','el']){const d={sprache:l,bestellnr:'PROBE-1001',bestelldatum:new Date(),datum:new Date(),nummer:'SOF-7K4M-Q2XD',nummerL:'LOE-9RTC-W3HF',kunde:K[l],artikel:art(x.sku,l),menge:20,stil:process.env.STIL||'A',keys:'ABF'.includes(x.fall)&&x.akt!=='datei'?Array.from({length:20},(_,i)=>key(i+1)):[],datei:x.akt==='datei'?'Microsoft_Office_LTSC_2024_VL_Serializer.pkg':''};if(x.laufzeit){d.von=new Date(2026,11,25);d.bis=new Date(2031,11,24)}await D.zertifikat(d,w);if(x.zustand==='po')await D.loeschung(d,w);n++}
 console.log(n,'Dokumentfaelle ok')})().catch(e=>{console.error(e);process.exit(1)});
