import freemarker.template.*; import java.util.*; import java.io.*; import java.nio.file.*;
public class T{
 static Map<String,Object> m(Object... a){Map<String,Object> r=new HashMap<>();for(int i=0;i<a.length;i+=2)if(a[i+1]!=null)r.put((String)a[i],a[i+1]);return r;}
 static List<Object> datei(String st,String[] d,String x){List<Object> l=new ArrayList<>();String[] s={"de","en","el"};for(int i=0;i<3;i++)l.add(m("name",st+"_"+s[i]+".pdf","description",d[i],"type","pdf","url","https://dl/"+st+"_"+s[i]));if(x!=null)l.add(m("name",x,"description","Konfigurationsdatei","type","xml","url","https://dl/x"));return l;}
 public static void main(String[] a)throws Exception{
  Configuration c=new Configuration(Configuration.VERSION_2_3_32);c.setDirectoryForTemplateLoading(new File("out"));c.setDefaultEncoding("UTF-8");c.setTemplateExceptionHandler(TemplateExceptionHandler.RETHROW_HANDLER);c.setLogTemplateExceptions(false);c.setNumberFormat("computer");
  String[] anl={"Installationsanleitung (Deutsch)","Installation guide (English)","Οδηγός εγκατάστασης (Ελληνικά)"},kurz={"Kurzanleitung mit Zuordnungsliste (Deutsch)","Quick guide with assignment list (English)","Σύντομος οδηγός με λίστα εκχώρησης (Ελληνικά)"};
  String PB="https://d2j6dbq0eux0bg.cloudfront.net/images/123703327/products/";
  Map<String,String[]> rt=new HashMap<>();rt.put("de",new String[]{"Vielen Dank für Ihre Bestellung"});rt.put("en",new String[]{"Thank you for your order"});rt.put("el",new String[]{"Ευχαριστούμε για την παραγγελία"});
  String[][] fall={{"de","ueb"},{"en","ueb"},{"el","ueb"},{"de","bez"},{"en","bez"},{"el","wart"},{"de","leer"}};
  for(String[] f:fall){String l=f[0],s=f[1];boolean leer=s.equals("leer");
   Map<String,Object> adr=leer?m("name","M. <Test>"):m("name","Thomas Weber","companyName","Weber & Söhne GmbH","street","Musterstraße 12","city","Stuttgart","postalCode","70173","country","Deutschland","phone","+49 171 1234567");
   List<Object> it=new ArrayList<>();it.add(m("name","Microsoft Windows Server 2022 Standard 16-Core Volume 64-Bit Mehrsprachige Dauerlizenz","sku","33100","quantity",1,"subtotal","483,83 €","imageUrl",PB+"841678435/6428529184.png","files",datei("Softano_Anleitung_Windows_Server_2022_Standard_16-Core_Volume",anl,null)));
   if(!leer){it.add(m("name","Microsoft Windows Server 2022 User-CAL 10er-Pack","sku","33312","quantity",2,"subtotal","191,90 €","imageUrl",PB+"880281367/6472138328.png","files",datei("Softano_Kurzanleitung_Windows_Server_2022",kurz,null)));it.add(m("name","Microsoft Office LTSC Standard 2024","sku","22000","quantity",1,"subtotal","249,95 €","files",datei("Softano_Anleitung_Office",anl,"Office2024.xml")));}
   Map<String,Object> o=m("number","SOF-10023","total","675,73 €","subtotal","675,73 €","dateCreated","25.12.2026","totalDiscount",leer?null:(l.equals("de")?"20,00 €":"0,00 €"),"items",it,"isPaid",s.equals("bez"),"isShippingRequired",false,"billingAddress",adr,"customerUrl","https://softano.eu/account","taxes",leer?null:Arrays.asList(m("name","VAT 24%","value","0,00 €")),"paymentMethod",m("name",s.equals("ueb")||leer?"Banküberweisung":"Kreditkarte","isOnline",!(s.equals("ueb")||leer)));
   Map<String,Object> d=m("order",o,"customer",leer?m("email","a@b.de"):m("name","Thomas Weber","email","t.weber@example.com"),"store",m("storeUrl","https://softano.eu"));
   d.put("getOrderExtraFieldValue",(TemplateMethodModelEx)x->null);
   d.put("rosetta",m("message",(TemplateDirectiveModel)(env,p,lv,b)->env.getOut().write(rt.get(l)[0])));
   for(String t:new String[]{"bestellbestaetigung","zahlung"}){if(t.equals("zahlung"))((Map)o).put("isPaid",true);
    try(Writer w=new OutputStreamWriter(new FileOutputStream("html/"+t+"_"+l+"_"+s+".html"),"UTF-8")){c.getTemplate(t+".ftl").process(d,w);}
    StringWriter b=new StringWriter();c.getTemplate(t+"_betreff.ftl").process(d,b);System.out.println(t+" "+l+" "+s+": "+b);}
  }}}
