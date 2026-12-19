/* =====================================================================
   SOFTANO.EU — MEGA-MENU v1 (Produktions-JS)
   Einfügen in: Ecwid-Admin > Website > Overview > Advanced website
   settings > Custom JavaScript code  (NEUER Block, vorhandene
   Sprach-Detection NICHT überschreiben — einfach darunter einfügen).
   Nur Desktop (>=921px). Mobil bleibt das native Ecwid-Menü aktiv.
   Hängt sich an die ECHTEN Ecwid-Header-Elemente; ersetzt nichts.
   ===================================================================== */
(function(){
  "use strict";
  if (window.__SOF_MEGA__) return; window.__SOF_MEGA__ = true;

  /* ---------- KONFIG ---------- */
  var TREE = [{"en": "Operating Systems & Server Licenses", "de": "Betriebssysteme & Server-Lizenzen", "el": "Λειτουργικά Συστήματα & Άδειες Server", "st": "", "c": [{"en": "Windows", "de": "Windows", "el": "Windows", "st": "", "c": [{"en": "Windows 11", "de": "Windows 11", "el": "Windows 11", "st": ""}, {"en": "Windows 10", "de": "Windows 10", "el": "Windows 10", "st": ""}]}, {"en": "Windows Server", "de": "Windows Server", "el": "Windows Server", "st": "", "c": [{"en": "Windows Server 2025", "de": "Windows Server 2025", "el": "Windows Server 2025", "st": ""}, {"en": "Windows Server 2022", "de": "Windows Server 2022", "el": "Windows Server 2022", "st": ""}, {"en": "Windows Server 2019", "de": "Windows Server 2019", "el": "Windows Server 2019", "st": ""}]}, {"en": "SQL Server", "de": "SQL Server", "el": "SQL Server", "st": "", "c": [{"en": "SQL Server 2025", "de": "SQL Server 2025", "el": "SQL Server 2025", "st": ""}, {"en": "SQL Server 2022", "de": "SQL Server 2022", "el": "SQL Server 2022", "st": ""}, {"en": "SQL Server 2019", "de": "SQL Server 2019", "el": "SQL Server 2019", "st": ""}], "slug": "microsoft-sql-server"}, {"en": "Windows Server CALs", "de": "Windows Server CALs", "el": "Windows Server CALs", "st": "", "c": [{"en": "Windows Server 2025 CALs", "de": "Windows Server 2025 CALs", "el": "Windows Server 2025 CALs", "st": "", "slug": "windows-server-2025-cal"}, {"en": "Windows Server 2022 CALs", "de": "Windows Server 2022 CALs", "el": "Windows Server 2022 CALs", "st": "", "slug": "windows-server-2022-cal"}, {"en": "Windows Server 2019 CALs", "de": "Windows Server 2019 CALs", "el": "Windows Server 2019 CALs", "st": "", "slug": "windows-server-2019-cal"}], "slug": "windows-server-client-access-licenses-cal"}, {"en": "RDS CALs", "de": "RDS CALs", "el": "RDS CALs", "st": "", "c": [{"en": "Remote Desktop 2025 CALs", "de": "Remote Desktop 2025 CALs", "el": "Remote Desktop 2025 CALs", "st": "", "slug": "remote-desktop-2025-cal"}, {"en": "Remote Desktop 2022 CALs", "de": "Remote Desktop 2022 CALs", "el": "Remote Desktop 2022 CALs", "st": "", "slug": "remote-desktop-2022-cal"}, {"en": "Remote Desktop 2019 CALs", "de": "Remote Desktop 2019 CALs", "el": "Remote Desktop 2019 CALs", "st": "", "slug": "remote-desktop-2019-cal"}], "slug": "rds-client-access-licenses-cal"}, {"en": "SQL Server CALs", "de": "SQL Server CALs", "el": "SQL Server CALs", "st": "", "c": [{"en": "SQL Server 2025 CALs", "de": "SQL Server 2025 CALs", "el": "SQL Server 2025 CALs", "st": "", "slug": "sql-server-2025-cal"}, {"en": "SQL Server 2022 CALs", "de": "SQL Server 2022 CALs", "el": "SQL Server 2022 CALs", "st": "", "slug": "sql-server-2022-cal"}, {"en": "SQL Server 2019 CALs", "de": "SQL Server 2019 CALs", "el": "SQL Server 2019 CALs", "st": "", "slug": "sql-server-2019-cal"}], "slug": "sql-client-access-licenses-cal"}]}, {"en": "Office & Productivity", "de": "Office & Produktivität", "el": "Office & Παραγωγικότητα", "st": "", "c": [{"en": "Office for Windows", "de": "Office für Windows", "el": "Office για Windows", "st": "", "c": [{"en": "Office 2024", "de": "Office 2024", "el": "Office 2024", "st": "", "slug": "microsoft-office-2024"}, {"en": "Office 2021", "de": "Office 2021", "el": "Office 2021", "st": "", "slug": "microsoft-office-2021"}, {"en": "Office 2019", "de": "Office 2019", "el": "Office 2019", "st": "", "slug": "microsoft-office-2019"}], "slug": "office-suites-for-windows"}, {"en": "Office for Mac", "de": "Office für Mac", "el": "Office για Mac", "st": "", "c": [{"en": "Office 2024 for Mac", "de": "Office 2024 für Mac", "el": "Office 2024 για Mac", "st": "", "slug": "microsoft-office-2024-for-mac"}, {"en": "Office 2021 for Mac", "de": "Office 2021 für Mac", "el": "Office 2021 για Mac", "st": "", "slug": "microsoft-office-2021-for-mac"}, {"en": "Office 2019 for Mac", "de": "Office 2019 für Mac", "el": "Office 2019 για Mac", "st": "", "slug": "microsoft-office-2019-for-mac"}], "slug": "office-suites-for-mac"}, {"en": "Office Standalone", "de": "Office Standalone", "el": "Office Standalone", "st": "", "c": [{"en": "Word", "de": "Word", "el": "Word", "st": "", "slug": "microsoft-word"}, {"en": "Excel", "de": "Excel", "el": "Excel", "st": "", "slug": "microsoft-excel"}, {"en": "Outlook", "de": "Outlook", "el": "Outlook", "st": "", "slug": "microsoft-outlook"}, {"en": "PowerPoint", "de": "PowerPoint", "el": "PowerPoint", "st": "", "slug": "microsoft-powerpoint"}, {"en": "Access", "de": "Access", "el": "Access", "st": "", "slug": "microsoft-access"}, {"en": "Publisher", "de": "Publisher", "el": "Publisher", "st": "", "slug": "microsoft-publisher"}], "slug": "office-applications"}, {"en": "Microsoft Visio", "de": "Microsoft Visio", "el": "Microsoft Visio", "st": "", "c": [{"en": "Visio 2024", "de": "Visio 2024", "el": "Visio 2024", "st": "", "slug": "microsoft-visio-2024"}, {"en": "Visio 2021", "de": "Visio 2021", "el": "Visio 2021", "st": "", "slug": "microsoft-visio-2021"}, {"en": "Visio 2019", "de": "Visio 2019", "el": "Visio 2019", "st": "", "slug": "microsoft-visio-2019"}]}, {"en": "Microsoft Project", "de": "Microsoft Project", "el": "Microsoft Project", "st": "", "c": [{"en": "Project 2024", "de": "Project 2024", "el": "Project 2024", "st": "", "slug": "microsoft-project-2024"}, {"en": "Project 2021", "de": "Project 2021", "el": "Project 2021", "st": "", "slug": "microsoft-project-2021"}, {"en": "Project 2019", "de": "Project 2019", "el": "Project 2019", "st": "", "slug": "microsoft-project-2019"}]}]}, {"en": "Virtualization & Backup", "de": "Virtualisierung & Backup", "el": "Εικονικοποίηση & Backup", "st": "", "c": [{"en": "VMware", "de": "VMware", "el": "VMware", "st": "", "c": [{"en": "vSphere", "de": "vSphere", "el": "vSphere", "st": ""}, {"en": "Cloud Foundation", "de": "Cloud Foundation", "el": "Cloud Foundation", "st": ""}, {"en": "vSAN", "de": "vSAN", "el": "vSAN", "st": ""}]}, {"en": "Proxmox", "de": "Proxmox", "el": "Proxmox", "st": "", "c": [{"en": "Virtual Environment", "de": "Virtual Environment", "el": "Virtual Environment", "st": ""}, {"en": "Backup Server", "de": "Backup Server", "el": "Backup Server", "st": ""}, {"en": "Mail Gateway", "de": "Mail Gateway", "el": "Mail Gateway", "st": ""}]}, {"en": "Acronis", "de": "Acronis", "el": "Acronis", "st": "", "c": [{"en": "Cyber Protect", "de": "Cyber Protect", "el": "Cyber Protect", "st": ""}, {"en": "Cyber Protect Backup", "de": "Cyber Protect Backup", "el": "Cyber Protect Backup", "st": ""}, {"en": "Cloud Storage", "de": "Cloud Storage", "el": "Cloud Storage", "st": ""}, {"en": "True Image", "de": "True Image", "el": "True Image", "st": ""}]}, {"en": "Veeam", "de": "Veeam", "el": "Veeam", "st": "", "c": [{"en": "Data Platform", "de": "Data Platform", "el": "Data Platform", "st": ""}, {"en": "Backup for Microsoft 365", "de": "Backup for Microsoft 365", "el": "Backup for Microsoft 365", "st": ""}]}, {"en": "HPE Aruba", "de": "HPE Aruba", "el": "HPE Aruba", "st": "", "c": [{"en": "Central", "de": "Central", "el": "Central", "st": "", "slug": "aruba-central"}]}]}, {"en": "Server Hardware", "de": "Server-Hardware", "el": "Server Hardware", "st": "", "c": [{"en": "Dell PowerEdge", "de": "Dell PowerEdge", "el": "Dell PowerEdge", "st": "", "c": [{"en": "Rack Servers", "de": "Rack-Server", "el": "Rack Servers", "st": "", "slug": "dell-poweredge-rack-servers"}, {"en": "Tower Servers", "de": "Tower-Server", "el": "Tower Servers", "st": "", "slug": "dell-poweredge-tower-servers"}]}, {"en": "HPE ProLiant", "de": "HPE ProLiant", "el": "HPE ProLiant", "st": "", "c": [{"en": "Rack Servers", "de": "Rack-Server", "el": "Rack Servers", "st": "", "slug": "hpe-proliant-rack-servers"}, {"en": "Tower Servers", "de": "Tower-Server", "el": "Tower Servers", "st": "", "slug": "hpe-proliant-tower-servers"}]}, {"en": "HPE Apollo & Alletra", "de": "HPE Apollo & Alletra", "el": "HPE Apollo & Alletra", "st": "", "c": [{"en": "Rack Servers", "de": "Rack-Server", "el": "Rack Servers", "st": "", "slug": "hpe-apollo-alletra-rack-servers"}], "slug": "hpe-apollo-alletra"}, {"en": "Lenovo ThinkSystem", "de": "Lenovo ThinkSystem", "el": "Lenovo ThinkSystem", "st": "", "c": [{"en": "Rack Servers", "de": "Rack-Server", "el": "Rack Servers", "st": "", "slug": "lenovo-thinksystem-rack-servers"}, {"en": "Tower Servers", "de": "Tower-Server", "el": "Tower Servers", "st": "", "slug": "lenovo-thinksystem-tower-servers"}]}, {"en": "Lenovo System x", "de": "Lenovo System x", "el": "Lenovo System x", "st": "", "c": [{"en": "Rack Servers", "de": "Rack-Server", "el": "Rack Servers", "st": "", "slug": "lenovo-system-x-rack-servers"}]}, {"en": "Fujitsu PRIMERGY", "de": "Fujitsu PRIMERGY", "el": "Fujitsu PRIMERGY", "st": "", "c": [{"en": "Rack Servers", "de": "Rack-Server", "el": "Rack Servers", "st": "", "slug": "fujitsu-primergy-rack-servers"}, {"en": "Tower Servers", "de": "Tower-Server", "el": "Tower Servers", "st": "", "slug": "fujitsu-primergy-tower-servers"}]}, {"en": "Dell PowerVault", "de": "Dell PowerVault", "el": "Dell PowerVault", "st": "", "c": [{"en": "Disk Arrays", "de": "Disk-Arrays", "el": "Disk Arrays", "st": "", "slug": "dell-powervault-disk-arrays"}, {"en": "Expansion Enclosures", "de": "Erweiterungsgehäuse", "el": "Expansion Enclosures", "st": "", "slug": "dell-powervault-expansion-enclosures"}]}, {"en": "HPE MSA", "de": "HPE MSA", "el": "HPE MSA", "st": ""}, {"en": "HPE Disk Enclosure", "de": "HPE Disk Enclosure", "el": "HPE Disk Enclosure", "st": ""}], "slug": "hardware"}, {"en": "Components & Networking", "de": "Komponenten & Netzwerk", "el": "Εξαρτήματα & Δικτύωση", "st": "", "slug": "server-components", "c": [{"en": "GPUs & Accelerators", "de": "Grafikkarten & Beschleuniger", "el": "Κάρτες γραφικών & επιταχυντές", "st": "", "slug": "gpus-and-accelerators", "c": [{"en": "NVIDIA A2 16 GB", "de": "NVIDIA A2 16 GB", "el": "NVIDIA A2 16 GB", "st": "", "slug": "nvidia-a2-16-gb-compute-accelerator-new"}, {"en": "NVIDIA L4 24 GB", "de": "NVIDIA L4 24 GB", "el": "NVIDIA L4 24 GB", "st": "", "slug": "nvidia-l4-24-gb-compute-accelerator-refurbished"}, {"en": "NVIDIA T4 16 GB", "de": "NVIDIA T4 16 GB", "el": "NVIDIA T4 16 GB", "st": "", "slug": "nvidia-t4-16-gb-compute-accelerator-new"}, {"en": "RTX PRO 6000 Server Edition", "de": "RTX PRO 6000 Server Edition", "el": "RTX PRO 6000 Server Edition", "st": "", "slug": "nvidia-rtx-pro-6000-blackwell-server-edition-96-gb-compute-accelerator-new"}, {"en": "NVIDIA RTX A5000 24 GB", "de": "NVIDIA RTX A5000 24 GB", "el": "NVIDIA RTX A5000 24 GB", "st": "", "slug": "nvidia-rtx-a5000-24-gb-professional-graphics-card-new"}, {"en": "All 9 GPUs →", "de": "Alle 9 Grafikkarten →", "el": "Όλες οι 9 κάρτες →", "st": "", "slug": "gpus-and-accelerators"}]}, {"en": "Switches", "de": "Switches", "el": "Switches", "st": "", "slug": "switches", "c": [{"en": "Juniper EX4300-48P", "de": "Juniper EX4300-48P", "el": "Juniper EX4300-48P", "st": "", "slug": "juniper-ex4300-48p-48-port-poe-switch-refurbished"}, {"en": "Cisco Catalyst 2960X-48FPD-L", "de": "Cisco Catalyst 2960X-48FPD-L", "el": "Cisco Catalyst 2960X-48FPD-L", "st": "", "slug": "cisco-catalyst-ws-c2960x-48fpd-l-48-port-poe-switch-refurbished"}, {"en": "Aruba 2930F 24G (JL259A)", "de": "Aruba 2930F 24G (JL259A)", "el": "Aruba 2930F 24G (JL259A)", "st": "", "slug": "aruba-2930f-24g-4sfp-jl259a-24-port-switch-new"}, {"en": "Dell PowerSwitch S5232F-ON", "de": "Dell PowerSwitch S5232F-ON", "el": "Dell PowerSwitch S5232F-ON", "st": "", "slug": "dell-powerswitch-s5232f-on-32-port-100-gbe-switch-refurbished"}, {"en": "Arista 7060CX-32S", "de": "Arista 7060CX-32S", "el": "Arista 7060CX-32S", "st": "", "slug": "arista-7060cx-32s-32-port-100-gbe-switch-refurbished"}, {"en": "All 16 switches →", "de": "Alle 16 Switches →", "el": "Όλα τα 16 switches →", "st": "", "slug": "switches"}]}]}];
  var FEAT = [{"slug": "windows-server-2025-standard-16-core-volume", "marke": "logo_microsoft", "en": ["Windows Server 2025", "Standard 16-Core"], "de": ["Windows Server 2025", "Standard 16-Core"], "el": ["Windows Server 2025", "Standard 16-Core"], "sku": "33000", "lief": {"en": "Delivered in 5-15 minutes", "de": "Lieferung in 5-15 Minuten", "el": "Παράδοση σε 5-15 λεπτά"}, "bildfest": "kachel-winserver2025.png"}, {"slug": "office-2024-professional-plus", "marke": "logo_microsoft", "en": ["Office 2024 Pro Plus", "Perpetual License"], "de": ["Office 2024 Pro Plus", "Einmalkauf ohne Abo"], "el": ["Office 2024 Pro Plus", "Μόνιμη άδεια χρήσης"], "sku": "20004", "lief": {"en": "Delivered in 5-15 minutes", "de": "Lieferung in 5-15 Minuten", "el": "Παράδοση σε 5-15 λεπτά"}, "bildfest": "kachel-office2024.png"}, {"sku": "63140", "slug": "acronis-cyber-protect-standard-workstation", "marke": "logo_acronis", "en": ["Acronis Cyber Protect", "Standard Workstation"], "de": ["Acronis Cyber Protect", "Standard Workstation"], "el": ["Acronis Cyber Protect", "Standard Workstation"], "lief": {"en": "Delivered in 1-3 business days", "de": "Lieferung in 1-3 Werktagen", "el": "Παράδοση σε 1-3 εργάσιμες"}, "bildfest": "kachel-acronis.png"}, {"slug": "dell-poweredge-r740xd-2u-rack-server-refurbished", "bildfest": "kachel-r740xd.png", "marke": "logo_dell", "tag": {"en": "TOPSELLER", "de": "TOPSELLER", "el": "TOPSELLER"}, "btn": {"en": "Configure now", "de": "Jetzt konfigurieren", "el": "Διαμόρφωση τώρα"}, "en": ["Dell PowerEdge R740xd", "2U rack server · configure it to your needs and request the best price. You always receive three alternative quotes."], "de": ["Dell PowerEdge R740xd", "2U Rack-Server · jetzt nach Wahl konfigurieren und den besten Preis anfragen. Sie erhalten immer drei alternative Angebote."], "el": ["Dell PowerEdge R740xd", "Διακομιστής rack 2U · διαμορφώστε τον όπως τον χρειάζεστε και ζητήστε την καλύτερη τιμή. Λαμβάνετε πάντα τρεις εναλλακτικές προσφορές."]}, {"slug": "nvidia-l4-24-gb-compute-accelerator-refurbished", "bildfest": "kachel-l4.png", "marke": "logo_nvidia", "tag": {"en": "TOPSELLER", "de": "TOPSELLER", "el": "TOPSELLER"}, "btn": {"en": "Request a quotation", "de": "Angebot anfordern", "el": "Ζητήστε προσφορά"}, "de": ["NVIDIA L4 24 GB", "Refurbished · flach, 72 W, passt in fast jeden Server. Für KI-Inferenz und Video."], "en": ["NVIDIA L4 24 GB", "Refurbished · low profile, 72 W, fits almost any server. For AI inference and video."], "el": ["NVIDIA L4 24 GB", "Refurbished · χαμηλού προφίλ, 72 W, ταιριάζει σχεδόν σε κάθε διακομιστή. Για AI inference και βίντεο."]}];
  var I18N = {"btn": {"en": "View offer", "de": "Zum Angebot", "el": "Δείτε την προσφορά"}, "tag": {"en": "TOPSELLER", "de": "TOPSELLER", "el": "TOPSELLER"}};
  // Optionale Slug-Korrekturen (falls ein bestehender Link nicht automatisch
  // gefunden wird): { "Exakter EN-Name": "ecwid-slug" }
  /* SLUG_OVERRIDE wies alle drei CAL-Gruppen auf "access-licenses-cal".
     Diese Kategorie gibt es im Shop nicht; die drei heissen
     windows-server-client-, rds-client- und sql-client-access-licenses-cal.
     Die Slugs stehen jetzt am Knoten selbst (siehe TREE). */
  var SLUG_OVERRIDE = {};
  var DESK_MIN = 921;         // ab dieser Breite Mega-Menu aktiv
  var CLOSE_DELAY = 140;      // ms Puffer beim Wechsel Top-Punkt -> Panel
  var OPEN_DELAY  = 120;      // ms, bis ein Panel beim Drueberwandern aufgeht
  /* ---------------------------- */

  function lang(){
    var p = location.pathname;
    if (/^\/de(\/|$)/.test(p)) return "de";
    if (/^\/el(\/|$)/.test(p)) return "el";
    var h = (document.documentElement.lang||"").toLowerCase();
    if (h.indexOf("de")===0) return "de";
    if (h.indexOf("el")===0) return "el";
    return "en";
  }
  function tx(o){ var L=lang(); return o[L]||o.en; }
  function nwLabel(){ var m={de:"BALD",en:"SOON",el:"\u03A3\u03A5\u039D\u03A4\u039F\u039C\u0391"}; return m[lang()]||m.en; }
  function norm(s){ return (s||"").replace(/\u00a0/g," ").replace(/\s+/g," ").trim().toLowerCase(); }
  function slugify(s){
    return (s||"").toLowerCase().replace(/&/g," ").replace(/[^a-z0-9]+/g,"-").replace(/-+/g,"-").replace(/^-|-$/g,"");
  }
  function desk(){ return window.innerWidth >= DESK_MIN; }

  /* ---------- Link-Index aus dem nativen Menü harvesten ---------- */
  var byLabel={}, bySlug={};
  function harvest(menu){
    byLabel={}; bySlug={};
    var as = menu.querySelectorAll("a[href]");
    for (var i=0;i<as.length;i++){
      var a=as[i], href=a.getAttribute("href"); if(!href) continue;
      var lab=norm(a.textContent); if(lab && !(lab in byLabel)) byLabel[lab]=href;
      var m=href.match(/\/products\/([^\/?#]+)/);
      if(m){ var sg=m[1].toLowerCase(); if(!(sg in bySlug)) bySlug[sg]=href; }
    }
  }
  // liefert href (string) für existierende Kategorie, sonst null (=geplant/NEU)
  function hrefFor(node){
    var sg = node.slug || SLUG_OVERRIDE[node.en] || slugify(node.en);
    var lab = norm(tx(node));
    // 0) Ausdruecklicher Slug am Knoten ist am genauesten. Noetig, seit es
    //    "Rack Servers" zweimal gibt (Dell PowerEdge und HPE ProLiant) und
    //    der englische Name die Adresse nicht mehr eindeutig bestimmt.
    if (node.slug){
      if (bySlug[sg]) return bySlug[sg];
      var L0 = lang();
      return location.origin + (L0==="en" ? "" : "/"+L0) + "/products/" + sg;
    }
    // 1) Harvest (am genauesten, falls vorhanden)
    if (byLabel[lab]) return byLabel[lab];
    if (bySlug[sg]) return bySlug[sg];
    // 2) Bestehende Kategorie (nicht NEU): URL aus bestaetigtem Muster bauen
    if (node.st !== "NEU"){
      var L = lang();
      return location.origin + (L==="en" ? "" : "/"+L) + "/products/" + sg;
    }
    // 3) NEU/geplant: noch keine Seite -> nicht klickbar
    return null;
  }

  /* ---------- Panel-HTML ---------- */
  function esc(s){ return (s||"").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;"); }
  function linkEl(node, cls){
    var label=esc(tx(node)), href=hrefFor(node);
    var nw = node.st==="NEU" ? ' <span class="sof-nw">'+nwLabel()+'</span>' : "";
    if (href) return '<a class="'+cls+'" href="'+href+'">'+label+nw+'</a>';
    return '<span class="'+cls+' sof-soon" title="bald verfügbar">'+label+nw+'</span>';
  }
  function colHTML(l2){
    var kids = l2.c || [];
    var hasV = kids.some(function(l3){ return l3.c && l3.c.length; });
    var head = hrefFor(l2)? '<a class="sof-h" href="'+hrefFor(l2)+'">'+esc(tx(l2))+'</a>'
                          : '<span class="sof-h sof-soon">'+esc(tx(l2))+'</span>';
    var nw = l2.st==="NEU" ? ' <span class="sof-nw">'+nwLabel()+'</span>' : "";
    var body;
    if (hasV){
      var groups="";
      kids.forEach(function(l3){
        if (l3.c && l3.c.length){
          var items="";
          l3.c.forEach(function(l4){ items+='<li class="sof-l4">'+linkEl(l4,"sof-lnk")+'</li>'; });
          groups+='<div class="sof-vgrp"><div class="sof-sub">'+esc(tx(l3))+'</div><ul>'+items+'</ul></div>';
        } else {
          groups+='<div class="sof-vgrp"><ul><li>'+linkEl(l3,"sof-lnk")+'</li></ul></div>';
        }
      });
      body='<div class="sof-vgrps">'+groups+'</div>';
    } else {
      var inner="";
      kids.forEach(function(l3){ inner+='<li>'+linkEl(l3,"sof-lnk")+'</li>'; });
      body='<ul>'+inner+'</ul>';
    }
    return '<div class="sof-col" style="min-width:0">'+'<h4>'+head+nw+'</h4>'+body+'</div>';
  }
  function tileHTML(l2){
    var href=hrefFor(l2), nw=l2.st==="NEU"?' <span class="sof-nw">'+nwLabel()+'</span>':"";
    var body='<span>'+esc(tx(l2))+nw+'</span><span class="sof-ar">&#8594;</span>';
    if (href) return '<a class="sof-tile" href="'+href+'">'+body+'</a>';
    return '<span class="sof-tile sof-soon">'+body+'</span>';
  }
  /* ---- Werbekasten -------------------------------------------------------
     Produktkaesten tragen eine Artikelnummer. Preis, Streichpreis, Rabatt
     und Lieferzeit stehen NICHT im Code — sie werden beim ersten Oeffnen
     des Menues bei Ecwid geholt (siehe preiseHolen) und hier eingesetzt.
     So bleiben sie richtig, auch wenn du Preise aenderst. */
  function featHTML(i){
    var f=FEAT[i]; if(!f) return "";
    /* bildsku holt das Produktbild, ohne den Preisblock auszuloesen. Die
       Hardware laeuft ueber Anfrage und hat keinen Preis -- sie soll aber
       seit dem Freistellen (16.12.) trotzdem ihr Bild zeigen. */
    var txt=f[lang()]||f.en, img=!!(f.bild||f.bildsku||f.bildfest), L=lang();
    var tagT=f.tag?(f.tag[L]||f.tag.en):tx(I18N.tag), btnT=f.btn?(f.btn[L]||f.btn.en):tx(I18N.btn);
    var href = f.anfrage ? (location.origin+(L==="en"?"":"/"+L)+"/b2b?thema=hardware")
             : f.slug    ? (location.origin+(L==="en"?"":"/"+L)+"/products/"+f.slug) : "#";
    /* Bildadresse steht NICHT im Code — sie kommt mit der Preisabfrage aus
       dem Shop. Aenderst du das Produktbild in Ecwid, aendert es sich hier mit. */
    /* bildfest: ein eigenes Bild aus dem Repo statt des Produktbilds aus dem
       Shop. Die Hardwarekachel steht auf dunkelgruenem Grund, dort braucht das
       Geraet einen weissen Schein statt des tuerkisen und kein Wasserzeichen. */
    /* ⚠ data-sof-bild muss mitgehen, auch leer: daran haengt die Regel, die
       das Bild aus der absoluten Lage in den Fluss holt. Ohne sie liegt es
       ueber dem Herstellerlogo statt darueber. Leer bleibt es, damit die
       Preisabfrage es nicht als SKU sucht. */
    var im = f.bildfest
      ? '<img class="sof-fimg sof-fimg--da" data-sof-bild="" alt="" src="'+LOGOBASIS+f.bildfest+'">'
      : img ? '<img class="sof-fimg" data-sof-bild="'+esc(f.bildsku||f.sku)+'" alt="" src="data:image/svg+xml;charset=utf8,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'104\' height=\'150\'%3E%3C/svg%3E">' : '';
    /* Die Herstellermarke steht seit 16.12. hier statt im Band oben:
       in der Kachel sagt sie, von wem das gezeigte Geraet ist. Auf dem
       dunklen Grund braucht sie eine helle Fassung, darum invertiert. */
    if (f.marke) im = '<span class="sof-fmarke">'+im
       +'<img src="'+LOGOBASIS+f.marke+'.webp" alt="" loading="lazy"></span>';
    /* Die Unterzeile steht seit 16.12. AUCH bei Kacheln mit Preis: der Titel
       ist seither auf eine Zeile gekuerzt, und die Variante ("Standard ·
       16-Core Volume") darf darum nicht verlorengehen. */
    var unter = txt[1] ? '<div class="sof-fs">'+esc(txt[1])+'</div>' : '';
    var mitte = f.sku
      ? unter
        +'<div class="sof-fpreis" data-sof-sku="'+esc(f.sku)+'">'
        +'<span class="sof-fp"></span>'
        /* ⚠ Streichpreis und Prozentpille stehen seit 16.12. in einer
           eigenen Gruppe. Vorher waren es zwei Flex-Kinder, und bei
           einem langen Streichpreis (1.499,95 €) rutschte die Pille
           zwischen 440 und 400px Kachelbreite in die naechste Zeile,
           waehrend sie beim kuerzeren Office-Preis (767,95 €) noch
           daneben blieb. Die Gruppe bricht als Ganzes um. */
        +'<span class="sof-fgrp"><s class="sof-fuvp"></s>'
        +'<span class="sof-frab"></span></span></div>'
        +(f.lief?'<div class="sof-flief">'+esc(f.lief[L]||f.lief.en)+'</div>':'')
      : unter;
    var textcol = '<div class="sof-ftext" style="max-width:none;flex:1 1 0%;min-width:0;display:flex;flex-direction:column;align-items:flex-start;">'
      +'<div class="sof-ftag">'+esc(tagT)+'</div>'
      +'<div class="sof-ft'+(txt[0].length>46?' sof-ft--lang':'')+'">'+esc(txt[0])+'</div>'
      +mitte
      +'<span class="sof-fbtn">'+esc(btnT)+'</span></div>';
    /* Die Masse der Karte standen bis 25.11. als Inline-Stil hier im Code.
       Ein Inline-Stil schlaegt jede Regel aus der Stildatei, deshalb liess
       sich die Karte von dort aus nicht mehr anpassen. Jetzt steht alles
       in softano_megamenu.css unter .sof-feat / .sof-feat.sof-hasimg.
       NICHT wieder als Inline-Stil setzen. */
    return '<a class="sof-feat'+(img?' sof-hasimg':'')+(f.anfrage?' sof-fanfrage':'')+'" href="'+href+'">'+textcol+im+'</a>';
  }

  /* ---- Preise holen ------------------------------------------------------
     Laeuft einmal je Browsersitzung und erst, wenn das Menue zum ersten Mal
     geoeffnet wird — wer nie ins Menue geht, loest keine Abfrage aus.
     Das Ergebnis liegt in sessionStorage, damit der naechste Seitenaufruf
     nichts mehr nachlaedt. Schlaegt die Abfrage fehl, bleiben die Zeilen
     leer; der Kasten funktioniert weiter. */
  var PREISE=null, preiseLaeuft=false;
  function preiseEinsetzen(d){
    for (var sku in d){
      var p=d[sku];
      var felder=document.querySelectorAll('.sof-fpreis[data-sof-sku="'+sku+'"]');
      for (var i=0;i<felder.length;i++){
        var e=felder[i];
        e.querySelector(".sof-fp").textContent  = p.preis||"";
        e.querySelector(".sof-fuvp").textContent= p.uvp||"";
        e.querySelector(".sof-frab").textContent= p.rabatt||"";
        if(p.preis) e.classList.add("sof-fpreis--da");
      }
      var bi=document.querySelectorAll('.sof-fimg[data-sof-bild="'+sku+'"]');
      for (var k=0;k<bi.length;k++) if(p.bild){ bi[k].src=p.bild; bi[k].classList.add("sof-fimg--da"); }
    }
  }
  function preiseHolen(){
    /* Die Kaesten werden bei jedem Oeffnen neu aufgebaut, deshalb muss hier
       jedes Mal eingesetzt werden. Geholt wird dagegen nur einmal. */
    if (PREISE){ preiseEinsetzen(PREISE); return; }
    if (preiseLaeuft) return;
    /* Nummer im Schluessel: wird die Abfrage erweitert (16.12. um die
       Bild-SKU der Hardware), holen offene Sitzungen sonst nie neu. */
    var L=lang(), schl="sof-menupreise2-"+L;
    try { var c=sessionStorage.getItem(schl);
          if(c){ PREISE=JSON.parse(c); preiseEinsetzen(PREISE); return; } } catch(e){}
    preiseLaeuft=true;
    var skus=[];
    for (var i=0;i<FEAT.length;i++){
      if(FEAT[i].sku) skus.push(FEAT[i].sku);
    }
    if(!skus.length) return;
    var tok=null;
    try { tok=Ecwid.getAppPublicToken("custom-app-123703327-2"); } catch(e){}
    if(!tok){ preiseLaeuft=false; return; }
    var daten={}, offen=skus.length;
    skus.forEach(function(sku){
      fetch("https://app.ecwid.com/api/v3/123703327/products?keyword="+encodeURIComponent(sku)
            +"&lang="+L+"&token="+tok)
      .then(function(r){ return r.json(); })
      .then(function(j){
        var p=(j.items||[]).filter(function(x){ return x.sku===sku; })[0];
        if(p){
          var uvp = p.compareToPriceFormatted || "";
          /* Ecwid liefert "57%" ohne Vorzeichen. Ohne Minus liest sich die Zahl
             wie ein Anteil, nicht wie ein Nachlass — deshalb hier ergaenzt. */
          var rabRoh = p.compareToPriceDiscountPercentFormatted
                 || (p.compareToPriceDiscountPercent ? p.compareToPriceDiscountPercent+"%" : "");
          var rab = (rabRoh && !/^[-\u2212]/.test(rabRoh)) ? "\u2212"+rabRoh : rabRoh;
          daten[sku]={ preis: p.defaultDisplayedPriceFormatted || "",
                       uvp: uvp, rabatt: uvp?rab:"",
                       bild: p.hdThumbnailUrl || p.imageUrl || p.thumbnailUrl || "" };
        }
      })
      .catch(function(){})
      .then(function(){
        if(--offen===0){
          PREISE=daten; preiseLaeuft=false;
          preiseEinsetzen(daten);
          try { sessionStorage.setItem(schl, JSON.stringify(daten)); } catch(e){}
        }
      });
    });
  }
  function hasKids(top){ return (top.c||[]).some(function(c){return c.c&&c.c.length;}); }

  /* ---------- Markenleiste ---------------------------------------------
     Je Hauptmenue eine Leiste mit den Herstellerlogos, optional einem Satz
     und rechts dem Partnerabzeichen. Die Logos liegen im Repo unter /logos.
     Reihenfolge entspricht TREE: 0 Betriebssysteme, 1 Office,
     2 Virtualisierung, 3 Infrastruktur (dort bewusst keine Leiste). */
  var LOGOBASIS = "https://cdn.jsdelivr.net/gh/Softano/softano-shop@a1d2fba/logos/";   /* 19.12.: + NVIDIA, Cisco, Juniper, kachel-l4 */
  /* *Sternchen* hebt eine Stelle hervor — siehe markenHTML. */
  var MSTEXT = {
    de:"*Neue und Pre-Owned Microsoft-Lizenzen* \u00b7 F\u00fcr Unternehmen und Privatkunden \u00b7 *Lieferung am selben Werktag*",
    en:"*New and Pre-Owned Microsoft licenses* \u00b7 For businesses and individuals \u00b7 *Same-business-day delivery*",
    el:"*\u039d\u03ad\u03b5\u03c2 \u03ba\u03b1\u03b9 Pre-Owned \u03ac\u03b4\u03b5\u03b9\u03b5\u03c2 Microsoft* \u00b7 \u0393\u03b9\u03b1 \u03b5\u03c0\u03b9\u03c7\u03b5\u03b9\u03c1\u03ae\u03c3\u03b5\u03b9\u03c2 \u03ba\u03b1\u03b9 \u03b9\u03b4\u03b9\u03ce\u03c4\u03b5\u03c2 \u00b7 *\u03a0\u03b1\u03c1\u03ac\u03b4\u03bf\u03c3\u03b7 \u03b1\u03c5\u03b8\u03b7\u03bc\u03b5\u03c1\u03cc\u03bd*"
  };
  /* Virtualisierung & Backup: ausschliesslich neu, keine Lieferzusage
     (die gilt dort nicht), dafuer der Partnerstatus. */
  var VTEXT = {
    de:"*Ausschlie\u00dflich neue Lizenzen* f\u00fcr Unternehmen \u00b7 *Autorisierter Partner*",
    en:"*New licenses* for businesses only \u00b7 *Authorized Partner*",
    el:"*\u0391\u03c0\u03bf\u03ba\u03bb\u03b5\u03b9\u03c3\u03c4\u03b9\u03ba\u03ac \u03bd\u03ad\u03b5\u03c2 \u03ac\u03b4\u03b5\u03b9\u03b5\u03c2* \u03b3\u03b9\u03b1 \u03b5\u03c0\u03b9\u03c7\u03b5\u03b9\u03c1\u03ae\u03c3\u03b5\u03b9\u03c2 \u00b7 *\u0395\u03be\u03bf\u03c5\u03c3\u03b9\u03bf\u03b4\u03bf\u03c4\u03b7\u03bc\u03ad\u03bd\u03bf\u03c2 \u03c3\u03c5\u03bd\u03b5\u03c1\u03b3\u03ac\u03c4\u03b7\u03c2*"
  };

  /* [Dateiname, Anzeigehoehe in px, Name des Herstellers im Menuebaum] */

  /* ---- Zeichen fuer Baender ohne eine einzelne Herstellermarke --------
     Bei Betriebssystemen und Office steht links im Band das
     Microsoft-Logo. Virtualisierung fuehrt fuenf Hersteller, Hardware
     vier — ein einzelnes Logo wuerde einen davon hervorheben. Statt
     dessen ein schlichtes Zeichen in den Softano-Farben plus das Thema
     als Wort, damit alle vier Baender gleich gewichtet sind.
     Inline-SVG statt Bilddatei, weil das Wort uebersetzt werden muss. */
  var IKONEN = {
    /* Bildschirm mit Fensterleiste: liest sich unmittelbar als
       Betriebssystem. Vorher stand hier ein Schluessel fuer die Lizenz;
       der sagte mehr ueber die Ware als ueber die Kategorie. */
    bildschirm:'<svg viewBox="0 0 44 30" width="44" height="30" aria-hidden="true">'
      +'<rect x="6" y="2.5" width="32" height="21" rx="2.5" fill="none" stroke="#1E3A8A" stroke-width="2.2"/>'
      +'<path d="M6 8.5 H38" stroke="#1E3A8A" stroke-width="2.2"/>'
      +'<circle cx="9.8" cy="5.5" r="1.1" fill="#23B8A6"/><circle cx="13.4" cy="5.5" r="1.1" fill="#23B8A6"/>'
      +'<rect x="10" y="12" width="13" height="7.5" rx="1.5" fill="#23B8A6"/>'
      +'<path d="M18 23.5 V27 M13 27.5 H31" stroke="#1E3A8A" stroke-width="2.2" stroke-linecap="round"/></svg>',
    blatt:'<svg viewBox="0 0 44 30" width="44" height="30" aria-hidden="true">'
      +'<rect x="9" y="2" width="20" height="26" rx="2.5" fill="none" stroke="#1E3A8A" stroke-width="2.2"/>'
      +'<path d="M13.5 9 H24.5 M13.5 14 H24.5 M13.5 19 H20" stroke="#1E3A8A" stroke-width="1.8" stroke-linecap="round" opacity=".55"/>'
      +'<rect x="26" y="11" width="11" height="14" rx="2" fill="#23B8A6"/></svg>',
    schichten:'<svg viewBox="0 0 44 30" width="44" height="30" aria-hidden="true">'
      +'<path d="M22 2 L41 9 L22 16 L3 9 Z" fill="#23B8A6" opacity=".9"/>'
      +'<path d="M22 12.5 L41 19.5 L22 26.5 L3 19.5 Z" fill="none" stroke="#1E3A8A" stroke-width="2" stroke-linejoin="round"/></svg>',
    chip:'<svg viewBox="0 0 44 30" width="44" height="30" aria-hidden="true">'
      +'<rect x="12" y="5" width="20" height="20" rx="3" fill="none" stroke="#1E3A8A" stroke-width="2.2"/>'
      +'<rect x="17.5" y="10.5" width="9" height="9" rx="1.5" fill="#23B8A6"/>'
      +'<path d="M17 1.5V5 M22 1.5V5 M27 1.5V5 M17 25V28.5 M22 25V28.5 M27 25V28.5 M8.5 10H12 M8.5 15H12 M8.5 20H12 M32 10H35.5 M32 15H35.5 M32 20H35.5" stroke="#1E3A8A" stroke-width="2" stroke-linecap="round"/></svg>',
    server:'<svg viewBox="0 0 44 30" width="44" height="30" aria-hidden="true">'
      +'<rect x="1.5" y="1.5" width="41" height="8" rx="2" fill="none" stroke="#1E3A8A" stroke-width="2"/><circle cx="7" cy="5.5" r="1.5" fill="#23B8A6"/>'
      +'<rect x="1.5" y="11" width="41" height="8" rx="2" fill="none" stroke="#1E3A8A" stroke-width="2"/><circle cx="7" cy="15" r="1.5" fill="#23B8A6"/>'
      +'<rect x="1.5" y="20.5" width="41" height="8" rx="2" fill="none" stroke="#1E3A8A" stroke-width="2"/><circle cx="7" cy="24.5" r="1.5" fill="#23B8A6"/></svg>'
  };
  /* Komponenten & Netzwerk (19.12.2026) */
  var KTEXT = {
    de:"*Neu oder refurbished* Grafikkarten, Beschleuniger & Switches \u00b7 *Angebot binnen eines Werktages*",
    en:"*New or refurbished* GPUs, accelerators & switches \u00b7 *Quotation within one business day*",
    el:"*\u039a\u03b1\u03b9\u03bd\u03bf\u03cd\u03c1\u03b9\u03b1 \u03ae refurbished* \u03ba\u03ac\u03c1\u03c4\u03b5\u03c2 \u03b3\u03c1\u03b1\u03c6\u03b9\u03ba\u03ce\u03bd, \u03b5\u03c0\u03b9\u03c4\u03b1\u03c7\u03c5\u03bd\u03c4\u03ad\u03c2 & switches \u00b7 *\u03a0\u03c1\u03bf\u03c3\u03c6\u03bf\u03c1\u03ac \u03b5\u03bd\u03c4\u03cc\u03c2 \u03bc\u03af\u03b1\u03c2 \u03b5\u03c1\u03b3\u03ac\u03c3\u03b9\u03bc\u03b7\u03c2 \u03b7\u03bc\u03ad\u03c1\u03b1\u03c2*"
  };
  /* Hardware: refurbished und neu, Konfiguration statt Lieferzusage. */
  var HTEXT = {
    de:"*Refurbished und neue* Server, Storage & Infrastruktur \u00b7 *Individuelle Konfiguration (BTO) nach Ihren Vorgaben*",
    en:"*Refurbished and new* servers, storage & infrastructure \u00b7 *Custom-built (BTO) to your specifications*",
    el:"*Refurbished \u03ba\u03b1\u03b9 \u03ba\u03b1\u03b9\u03bd\u03bf\u03cd\u03c1\u03b9\u03bf\u03b9* servers, storage & \u03c5\u03c0\u03bf\u03b4\u03bf\u03bc\u03ad\u03c2 \u00b7 *\u0395\u03be\u03b1\u03c4\u03bf\u03bc\u03b9\u03ba\u03b5\u03c5\u03bc\u03ad\u03bd\u03b7 \u03b4\u03b9\u03b1\u03bc\u03cc\u03c1\u03c6\u03c9\u03c3\u03b7 (BTO) \u03c3\u03c4\u03b1 \u03bc\u03ad\u03c4\u03c1\u03b1 \u03c3\u03b1\u03c2*"
  };

  /* Alle vier Baender tragen dasselbe Muster: Zeichen plus Thema als
     Wort. Bis 16.12. stand bei Betriebssystemen und Office das
     Microsoft-Logo im Band. Es ist dorthin gewandert, wo es etwas
     aussagt — in die Angebotskachel, unter das Produktbild, als Marke
     des dort gezeigten Geraets. */
  var MARKEN = [
    { zeichen:{ikone:"bildschirm", wort:{de:"Betriebssysteme", en:"Operating Systems",
        el:"\u039b\u03b5\u03b9\u03c4\u03bf\u03c5\u03c1\u03b3\u03b9\u03ba\u03ac \u03a3\u03c5\u03c3\u03c4\u03ae\u03bc\u03b1\u03c4\u03b1"}}, logos:[], text:MSTEXT },
    { zeichen:{ikone:"blatt", wort:{de:"Microsoft Office", en:"Microsoft Office", el:"Microsoft Office"}}, logos:[], text:MSTEXT },
    { zeichen:{ikone:"schichten", wort:{de:"Virtualisierung", en:"Virtualization",
        el:"\u0395\u03b9\u03ba\u03bf\u03bd\u03b9\u03ba\u03bf\u03c0\u03bf\u03af\u03b7\u03c3\u03b7 (Virtualization)"}}, logos:[], text:VTEXT },
    { zeichen:{ikone:"server", wort:{de:"Server-Hardware", en:"Server Hardware",
        el:"Server Hardware"}}, logos:[], text:HTEXT },
    /* 19.12.2026: eigener Hauptpunkt (Stergios' Wahl) */
    { zeichen:{ikone:"chip", wort:{de:"Komponenten & Netzwerk", en:"Components & Networking",
        el:"\u0395\u03be\u03b1\u03c1\u03c4\u03ae\u03bc\u03b1\u03c4\u03b1 & \u0394\u03b9\u03ba\u03c4\u03cd\u03c9\u03c3\u03b7"}}, logos:[], text:KTEXT }
  ];

  /* ---- Logoreihe UNTER den Unterkategorien ----------------------------
     Bis 25.11. sass ein einzelnes Partner-Badge oben rechts in der Leiste.
     Es war klein, stand abseits und zeigte nur eine von mehreren
     Auszeichnungen. Jetzt steht eine Reihe unter den Unterkategorien,
     gleichmaessig ueber die Breite verteilt — dort hat sie Platz und der
     Kunde sieht die Microsoft-Expertise auf einen Blick.
     Bei Virtualisierung stehen aus demselben Grund die Herstellerlogos
     hier statt zusammengedraengt in der Kopfleiste.
     [Dateiname, Hoehe in px, Alternativtext] */
  /* Alle drei Badges haben dasselbe Seitenverhaeltnis (rund 1,45) und
     denselben Aufbau, deshalb reicht eine gemeinsame Hoehe. Das frueher
     hier gefuehrte Azure-Badge war quadratisch und fiel aus der Reihe;
     es wurde durch Business Applications ersetzt.
     WER EIN BADGE TAUSCHT: auf dasselbe Verhaeltnis achten, sonst wirkt
     die Reihe unruhig — und LOGOBASIS auf den neuen Commit setzen. */
  var MSPARTNER = [
    ["partner_busapps",     130, "Microsoft Solutions Partner \u2014 Business Applications & Certified Software"],
    ["partner_ai_business", 130, "Microsoft Solutions Partner \u2014 AI Business Solutions"],
    ["partner_ms_cloud",    130, "Microsoft Solutions Partner \u2014 Microsoft Cloud"]
  ];
  /* 15.12.2026 — Die drei Partner-Badges sind aus den beiden
     Microsoft-Menues heraus. Sie waren 145 px hoch; die flachen
     Herstellerlogos bei Virtualisierung brauchen einen Bruchteil davon.
     Auf einem Bildschirm mit 1280 x 600 (Laptop mit 150 % Skalierung)
     blieben fuer das Panel nur rund 400 px — Office brauchte 640. Der
     Ueberschuss lief ueber die Spalten hinaus und die Badges lagen
     mitten im Text. Gemessen: Office 640 -> 479 px ohne die Reihe.
     MSPARTNER bleibt absichtlich stehen: die Badges sollen an eine
     Stelle, wo sie wirken (Fuss oder Markenseite), und von dort koennte
     diese Liste wieder gebraucht werden.
     WER SIE ZURUECKHOLT: vorher die Panelhoehe bei 1280 px Breite
     messen, sonst kommt der Ueberlauf zurueck. */
  /* ⚠ Die Hoehen sind einzeln gerechnet, nicht einheitlich gesetzt: ein
     Logo wirkt so gross, wie es FLAECHE einnimmt, nicht wie hoch es ist.
     Gleiche Hoehe liesse die flache Dell-Wortmarke (Verhaeltnis 6,9)
     doppelt so gross wirken wie das kompakte Supermicro (1,9). Gerechnet
     wird auf rund 2.400 px², den Schnitt der Virtualisierungsreihe:
     Hoehe = Wurzel(2400 / Breitenverhaeltnis). Am 17.12.2026 nachgezogen,
     weil die Hardwarereihe im Schnitt nur 1.504 px² hatte und neben der
     Virtualisierung sichtbar kleiner wirkte.
     WER HIER SCHRAUBT: neue Hoehe nach derselben Formel rechnen, nicht
     vom Nachbarlogo abschauen. */
  var REIHE = [
    /* Betriebssysteme und Office fuehren nur Microsoft, darum steht dort
       ein einzelnes Logo. Bewusst die schlichte Wortmarke und NICHT das
       Abzeichen "Authorized Reseller": das Abzeichen behauptet eine
       Autorisierung durch Microsoft, die auf die noch nicht gegruendete
       Softano-Gesellschaft nicht laeuft und den Pre-Owned-Teil ohnehin
       nicht deckt. Entscheidung von Stergios am 17.12.2026. */
    [["logo_microsoft", 23, null]],
    [["logo_microsoft", 23, null]],
    /* Am 17.12. zurueckgenommen: Acronis, Veeam und HPE Aruba lagen bei
       2.502 / 3.068 / 2.880 px² und damit ueber der Hardwarereihe (2.415).
       Jetzt rund 2.100 px². vmware (2.196) und Proxmox (1.776) bleiben --
       Proxmox ist das kleinste der Reihe und soll nicht noch schrumpfen.
       ⚠ Breite Logos wirken bei GLEICHER Flaeche groesser als kompakte,
       darum liegt die Zielflaeche hier bewusst etwas unter der der
       Hardwarereihe, die schmalere Logos fuehrt. */
    [["logo_vmware",26,"VMware"],["logo_proxmox",38,"Proxmox"],["logo_acronis",22,"Acronis"],
     ["logo_veeam",20,"Veeam"],["logo_hpe_aruba",22,"HPE Aruba"]],
    /* Der dritte Eintrag ist der englische Name im Menuebaum und macht das
       Logo anklickbar. */
    /* ⚠ Die Hoehen sind am 17.12.2026 neu gerechnet, diesmal ueber die
       INHALTSFLAECHE statt ueber die Leinwand: die Logodateien tragen
       unterschiedlich viel Rand (2 bis 15 px), und der zaehlte vorher mit.
       Gemeinsame Zielflaeche 2.215 px², der Schnitt des bisherigen
       Bestands -- die Reihe aendert sich dadurch kaum, sitzt aber genauer.
       Lenovo und Fujitsu tragen seither bessere Logodateien von Stergios
       (720x240 und 494x240 statt 326x120 und 236x120), exakt zugeschnitten;
       ihre Hoehen sind darum angepasst. */
    [["logo_dell",       19, "Dell PowerEdge"],
     ["logo_hpe",        32, "HPE ProLiant"],
     ["logo_lenovo",     27, "Lenovo ThinkSystem"],
     ["logo_fujitsu",    33, "Fujitsu PRIMERGY"],
     ["logo_supermicro", 36, null]],
    /* Komponenten & Netzwerk (19.12.2026): Logos von Stergios, Hoehen wie
       oben ueber die Inhaltsflaeche auf 2.215 px² gerechnet. Ohne Verweis
       -- es gibt keine Herstellerseiten in diesem Bereich. */
    [["logo_nvidia",     20, null],
     ["logo_cisco",      21, null],
     ["logo_juniper",    25, null],
     ["logo_hpe_aruba",  24, null],
     ["logo_dell",       19, null]]
  ];
  function reiheHTML(idx){
    var r=REIHE[idx]; if(!r||!r.length) return "";
    var top=TREE[idx];
    return '<div class="sof-preihe">'+r.map(function(e){
      var bild='<img src="'+LOGOBASIS+e[0]+'.webp" alt="'+esc(e[2]||"")
             +'" loading="lazy" style="height:'+e[1]+'px">';
      /* Herstellerlogos fuehren in ihre Unterkategorie — der dritte Eintrag
         ist der englische Name im Menuebaum. Die Partner-Badges tragen
         keinen solchen Namen und bleiben deshalb ohne Verweis. */
      var knoten=null;
      if(top && top.c) for (var i=0;i<top.c.length;i++) if(top.c[i].en===e[2]) knoten=top.c[i];
      var ziel=knoten?hrefFor(knoten):null;
      return ziel ? '<a class="sof-plogo" href="'+ziel+'">'+bild+'</a>'
                  : '<span class="sof-plogo">'+bild+'</span>';
    }).join("")+'</div>';
  }
  function markenHTML(idx){
    var m=MARKEN[idx]; if(!m) return "";
    var top=TREE[idx], L=lang();
    var teile = "";
    if (m.zeichen){
      teile += '<span class="sof-mzeichen">'+IKONEN[m.zeichen.ikone]
            +  '<span class="sof-mwort">'+esc(m.zeichen.wort[L]||m.zeichen.wort.en)+'</span></span>';
    }
    teile += (m.logos||[]).filter(function(e){ return e[1] > 0; }).map(function(e){
      var datei=e[0], hoehe=e[1], marke=e[2];
      var bild='<img src="'+LOGOBASIS+datei+'.webp" alt="'+esc(marke||"")+'" loading="lazy" style="height:'+hoehe+'px">';
      if(!marke) return '<span class="sof-mlogo">'+bild+'</span>';
      var knoten=null;
      for (var i=0;i<top.c.length;i++) if(top.c[i].en===marke) knoten=top.c[i];
      var ziel=knoten?hrefFor(knoten):null;
      return ziel ? '<a class="sof-mlogo" href="'+ziel+'">'+bild+'</a>'
                  : '<span class="sof-mlogo">'+bild+'</span>';
    }).join("");
    if(m.text){
      var roh=esc(m.text[L]||m.text.en);
      roh=roh.replace(/\*([^*]+)\*/g,'<b class="sof-mstark">$1</b>');
      teile += '<span class="sof-mtext">'+roh+'</span>';
    }
    return '<div class="sof-marken">'+teile+'</div>';
  }

  function panelHTML(idx){
    var top=TREE[idx]; if(!top||!top.c) return "";
    /* Frueher bekamen Panels mit bis zu fuenf Spalten die Klasse
       sof-cols--spread, die sie ueber die volle Breite auseinanderzog.
       Das sah bei Virtualisierung ausgefranst aus, waehrend die beiden
       grossen Kategorien ruhig wirkten. Jetzt gilt ueberall derselbe
       Spaltenabstand. */
    /* data-n traegt die Spaltenzahl ins CSS. Ohne sie bricht Flex die
       Spalten nach Textbreite um, und das ergab ungleiche Reihen: bei
       sechs Spalten 4+2, bei fuenf 4+1 mit einer einzelnen Spalte ganz
       unten. Mit der Zahl kann das CSS je Fall ein Raster setzen --
       sechs Spalten als 3+3 (oben die Produkte, unten die Zugriffs-
       lizenzen), fuenf nebeneinander in einer Reihe. */
    var body = hasKids(top)
      ? '<div class="sof-cols" data-n="'+top.c.length+'">'+top.c.map(colHTML).join("")+'</div>'
      : '<div class="sof-tiles">'+top.c.map(tileHTML).join("")+'</div>';
    body = '<div class="sof-links">'+body+reiheHTML(idx)+'</div>';
    var leiste=markenHTML(idx);
    /* lang gehoert ans Panel, weil die Ueberschriften per CSS in
       Grossbuchstaben stehen. Ohne lang behaelt Griechisch dabei seine
       Akzente ("ΜΕΜΟΝΩΜΈΝΑ" statt "ΜΕΜΟΝΩΜΕΝΑ"), und die Silbentrennung
       langer deutscher Woerter greift nicht. */
    var lg=' lang="'+lang()+'"';
    return leiste
      ? '<div class="sof-mega sof-mega--marken"'+lg+'>'+leiste
        +'<div class="sof-mbody">'+body+featHTML(idx)+'</div></div>'
      : '<div class="sof-mega"'+lg+'>'+body+featHTML(idx)+'</div>';
  }

  /* ---------- Aufbau & Verdrahtung ---------- */
  function ready(cb){
    var n=0;
    (function poll(){
      var menu=document.querySelector(".ins-header__menu-inner") || document.querySelector(".ins-header__menu");
      var tops=menu && menu.querySelectorAll("a.ins-header__menu-link-title");
      if (menu && tops && tops.length){ cb(menu, tops); }
      else if (n++ < 80){ setTimeout(poll, 150); }
    })();
  }

  function init(menu, topLinks){
    var headerTile = document.querySelector(".ins-tile--header") || menu.closest(".ins-tile") || document.querySelector(".ins-header");
    if (!headerTile) return;
    headerTile.classList.add("sof-header");
    /* Unter 1.400 px zeigt das CSS statt der Adresse einen Briefumschlag --
       der title nennt sie beim Darueberfahren (19.12.2026). */
    var post=document.querySelector(".ins-header__email");
    if (post && !post.title) post.title=(post.textContent||"").trim();

    // Host fürs Panel — an BODY (kein Clipping durch Header-overflow)
    var host=document.createElement("div");
    host.className="sof-host"; host.id="sof-host";
    document.body.appendChild(host);
    // Spalten an Inhaltsbreite ausrichten -> gleichmaessige Abstaende (fix: Windows-Spalte)
    (function(){ var s=document.createElement("style"); s.textContent=".sof-mega .sof-col{min-width:0}"; (document.head||document.documentElement).appendChild(s); })();

    harvest(menu);
    hideNative(menu);
    // Top-Labels der umbenannten Punkte DAUERHAFT anzeigen (gegen Ecwid-Re-Render)
    (function(){
      var RL={0:1,2:1,4:1};   /* 4: Komponenten & Netzwerk, Titel im Editor englisch */
      function noTon(s){ return s.replace(/\u0386/g,"\u0391").replace(/\u0388/g,"\u0395").replace(/\u0389/g,"\u0397").replace(/\u038a/g,"\u0399").replace(/\u038c/g,"\u039f").replace(/\u038e/g,"\u03a5").replace(/\u038f/g,"\u03a9").replace(/\u03aa/g,"\u0399").replace(/\u03ab/g,"\u03a5"); }
      function setLbl(el,want){
        var i,n,tail;
        for(i=0;i<el.childNodes.length;i++){ n=el.childNodes[i];
          if(n.nodeType===3 && n.nodeValue.trim()){
            tail=(n.nodeValue.match(/\s+$/)||[""])[0];
            if(n.nodeValue!==want+tail) n.nodeValue=want+tail; return; } }
        el.insertBefore(document.createTextNode(want), el.firstChild);
      }
      function applyLabels(){
        var cur=(headerTile||document).querySelectorAll("a.ins-header__menu-link-title");
        for(var k in RL){ var idx=parseInt(k,10), el=cur[idx]; if(!el) continue;
          var want=noTon(tx(TREE[idx]).toUpperCase()); setLbl(el,want); }
      }
      applyLabels();
      try{ var mo=new MutationObserver(applyLabels);
           mo.observe(headerTile||document.body,{subtree:true,childList:true,characterData:true}); }catch(e){}
      setTimeout(applyLabels,300); setTimeout(applyLabels,1200); setTimeout(applyLabels,3000);
    })();

    // Natives Flyout robust ausblenden (klassen-unabhängig):
    // jedes Element in einem menu-link, das NICHT der Top-Link ist und
    // weitere Links enthält, wird hart versteckt.
    function hideNative(scope){
      var links=scope.querySelectorAll(".ins-header__menu-link");
      for(var i=0;i<links.length;i++){
        var kids=links[i].children;
        for(var j=0;j<kids.length;j++){
          var k=kids[j];
          if(k.matches && k.matches("a.ins-header__menu-link-title")) continue;
          if(k.querySelector && k.querySelector("a[href]")){
            k.style.setProperty("display","none","important");
            k.style.setProperty("visibility","hidden","important");
            k.style.setProperty("pointer-events","none","important");
          }
        }
      }
    }

    var openIdx=-1, timer=null, oeffner=null;
    var perTaste=false;          // wurde das Panel mit der Tastatur geoeffnet?
    function open(idx){
      if(!desk()) return;
      if(idx===openIdx && host.firstChild) return;
      openIdx=idx;
      // Panel-Breite an Header-Container ausrichten + fix unter den Header setzen
      var inner=document.querySelector(".ins-header__inner")||document.querySelector(".ins-header__wrap")||headerTile;
      var ir=inner.getBoundingClientRect();
      var hr=headerTile.getBoundingClientRect();
      host.style.top=Math.round(hr.bottom)+"px";
      host.innerHTML=panelHTML(idx);
      preiseHolen();              // nach dem Aufbau, damit die Felder da sind
      var mega=host.firstChild;
      if(mega){ mega.style.maxWidth=Math.round(ir.width)+"px"; mega.style.marginLeft="auto"; mega.style.marginRight="auto";
        // Notbremse: Panel nie hoeher als der Platz unter dem Header.
        // Sonst wird auf flachen Bildschirmen der untere Teil abgeschnitten.
        mega.style.maxHeight=Math.max(240, window.innerHeight - Math.round(hr.bottom) - 18)+"px"; }
      host.classList.add("sof-show");
      for(var i=0;i<items.length;i++){ items[i].classList.toggle("sof-active", i===idx); }
      for(var k=0;k<taster.length;k++) taster[k].setAttribute("aria-expanded", k===idx?"true":"false");
    }
    function close(){
      openIdx=-1; perTaste=false; cancelOpen();
      host.classList.remove("sof-show"); host.innerHTML="";
      for(var i=0;i<items.length;i++){ items[i].classList.remove("sof-active"); }
      for(var k=0;k<taster.length;k++) taster[k].setAttribute("aria-expanded","false");
    }
    function schedClose(){ clearTimeout(timer); timer=setTimeout(close, CLOSE_DELAY); }
    function cancelClose(){ clearTimeout(timer); }

    /* Oeffnungsverzoegerung: wer nur quer ueber die Menueleiste faehrt,
       soll nicht drei Panels aufblitzen sehen. Ist schon eines offen,
       wird ohne Verzoegerung gewechselt — sonst wirkt es traege. */
    function schedOpen(idx){
      clearTimeout(oeffner);
      if (openIdx>=0){ open(idx); return; }
      oeffner=setTimeout(function(){ open(idx); }, OPEN_DELAY);
    }
    function cancelOpen(){ clearTimeout(oeffner); }

    // Top-Punkte (Reihenfolge = TREE-Reihenfolge)
    var items=[], taster=[];
    for (var i=0;i<topLinks.length && i<TREE.length;i++){
      var li = topLinks[i].closest(".ins-header__menu-link") || topLinks[i].parentNode;
      items.push(li); taster.push(topLinks[i]);
      topLinks[i].setAttribute("aria-haspopup","true");
      topLinks[i].setAttribute("aria-expanded","false");
      (function(idx, a){
        li.addEventListener("mouseenter", function(){ cancelClose(); schedOpen(idx); });
        li.addEventListener("mouseleave", function(){ cancelOpen(); schedClose(); });
        a.addEventListener("keydown", function(e){ topTaste(e, idx, a); });
      })(i, topLinks[i]);
    }
    host.addEventListener("mouseenter", cancelClose);
    host.addEventListener("mouseleave", schedClose);

    /* ---- Tastaturbedienung ------------------------------------------------
       Enter oder Leertaste klappt das Panel auf und setzt den Schreibmarker
       auf den ersten Link darin. Pfeil runter/hoch wandert durch die Liste,
       Pfeil links/rechts durch die Menuepunkte, Esc schliesst und springt
       zum Menuepunkt zurueck. Mit der Maus aendert sich nichts. */
    function panelLinks(){
      return host.firstChild ? [].slice.call(host.querySelectorAll('a[href]')) : [];
    }
    function zumPanel(){
      var l=panelLinks(); if(l.length) l[0].focus();
    }
    function zumTaster(idx){
      if(taster[idx]) taster[idx].focus();
    }
    function topTaste(e, idx, a){
      if(!desk()) return;
      var k=e.key;
      if(k==="Enter" || k===" " || k==="Spacebar" || k==="ArrowDown" || k==="Down"){
        e.preventDefault();
        if(openIdx===idx && host.firstChild){ close(); return; }
        cancelOpen(); cancelClose(); perTaste=true; open(idx);
        setTimeout(zumPanel, 0);
        return;
      }
      if(k==="ArrowRight" || k==="Right" || k==="ArrowLeft" || k==="Left"){
        var vor=(k==="ArrowRight"||k==="Right") ? 1 : -1;
        var ziel=(idx+vor+taster.length)%taster.length;
        e.preventDefault();
        if(openIdx>=0){ perTaste=true; open(ziel); }
        zumTaster(ziel);
        return;
      }
      if(k==="Escape" || k==="Esc"){ if(openIdx>=0){ e.preventDefault(); close(); } }
    }
    host.addEventListener("keydown", function(e){
      var k=e.key;
      if(k==="Escape" || k==="Esc"){
        e.preventDefault(); var zurueck=openIdx; close();
        if(zurueck>=0) zumTaster(zurueck);
        return;
      }
      if(k==="ArrowDown" || k==="Down" || k==="ArrowUp" || k==="Up"){
        var l=panelLinks(); if(!l.length) return;
        var jetzt=l.indexOf(document.activeElement);
        if(jetzt<0) return;
        e.preventDefault();
        var vor=(k==="ArrowDown"||k==="Down") ? 1 : -1;
        l[(jetzt+vor+l.length)%l.length].focus();
      }
    });
    /* Wandert der Schreibmarker aus Menuepunkten und Panel heraus
       (etwa mit der Tabulatortaste), schliesst das Panel. */
    document.addEventListener("focusin", function(e){
      if(openIdx<0 || !perTaste) return;
      var z=e.target;
      if(host.contains(z)) return;
      for(var i=0;i<items.length;i++) if(items[i].contains(z)) return;
      close();
    });
    document.addEventListener("keydown", function(e){ if(e.key==="Escape") close(); });
    window.addEventListener("resize", function(){ if(!desk()) close(); });

    // Sticky-Schatten
    var onScroll=function(){ headerTile.classList.toggle("sof-scrolled", window.scrollY>6); };
    window.addEventListener("scroll", onScroll, {passive:true}); onScroll();
  }

  function boot(){ try{ ready(init); }catch(e){ /* still: natives Menü bleibt */ } }
  if (document.readyState==="loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
