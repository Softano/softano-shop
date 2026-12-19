import os, sys
R='/home/claude/softano-shop/'
def seite(lang, sku, name):
    return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>T</title></head><body>
<div class="product-details">
 <div class="product-details__gallery"><img src="data:image/gif;base64,R0lGODlhAQABAAAAACw="></div>
 <div class="product-details__sidebar">
  <h1 class="product-details__product-title">{name}</h1>
  <div class="product-details__product-sku">SKU {sku}</div>
  <div class="product-details__product-price-row"><span class="details-product-price__value">0,00 €</span></div>
  <div class="details-product-purchase__add-to-bag"><button>In den Warenkorb</button></div>
 </div>
 <div class="product-details__description"><div class="product-details__product-description">
   <p>Text</p><a href="https://www.juniper.net/x">Herstellerseite anzeigen</a></div></div>
</div>
<div class="grid-product"><div class="grid-product__wrap"><div class="grid-product__wrap-inner">
 <div class="grid-product__title">{name}</div><div class="grid-product__sku"><span class="grid-product__sku-inner">SKU {sku}</span></div>
 <div class="grid-product__price"><span class="grid-product__price-value">0,00 €</span></div>
 <div class="grid-product__button"><button>Kaufen</button></div></div></div></div>
<script>window.__fehler=[];window.addEventListener('error',e=>window.__fehler.push(String(e.message)));
window.__pakete=[];window.fetch=(u,o)=>{{window.__pakete.push({{u:String(u),b:o&&o.body}});return Promise.resolve({{json:()=>Promise.resolve({{ok:true,nummer:'AN-TEST'}})}});}};
window.Ecwid={{OnAPILoaded:{{add:f=>setTimeout(f,60)}},OnPageLoaded:{{add:f=>setTimeout(f,120)}},OnPageSwitch:{{add:()=>{{}}}}}};</script>
<script src="/s/softano_trust.js"></script><script src="/s/softano_anfrage.js"></script>
<script src="/s/softano_konfigurator.js"></script><script src="/s/softano_bauteil.js"></script>
<script src="/s/softano_cat_cards.js"></script>
</body></html>'''
for l in ('de','en','el'):
    d = l if l!='en' else 'p'
    os.makedirs(d, exist_ok=True)
    open(f'{d}/sw.html','w').write(seite(l,'55101','Juniper EX4300-48P – 48-Port-PoE+-Switch (Refurbished)'))
    open(f'{d}/gpu.html','w').write(seite(l,'59101','NVIDIA A2 – Tensor Core GPU 16 GB (Refurbished)'))
    open(f'{d}/srv.html','w').write(seite(l,'50129','Dell PowerEdge R760 – 2U Rack-Server (Refurbished)'))
if not os.path.exists('s'): os.symlink(R,'s')
