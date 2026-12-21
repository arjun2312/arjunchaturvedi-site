# -*- coding: utf-8 -*-
import json, html, sys
sys.path.insert(0,'.')
from urllib.parse import quote
import build_articles as ba
from pages_data import BASE
E=html.escape
TOOL_CSS="""<style>
.calc{background:var(--band);border-radius:28px;padding:28px;margin:8px 0 12px}
.fg{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
@media(max-width:620px){.fg{grid-template-columns:1fr}}
.calc label{display:block;font-size:15px;font-weight:600;margin-bottom:6px;color:#1d1d1f}
.calc input,.calc select{width:100%;font:inherit;font-size:17px;padding:12px 14px;border:1px solid #d2d2d7;border-radius:12px;background:#fff;color:#1d1d1f}
.calc .hint{font-size:13px;color:var(--muted);margin-top:4px}
.res{background:#fff;border-radius:20px;padding:22px;margin-top:20px}
.res .row{display:flex;justify-content:space-between;gap:16px;padding:10px 0;border-bottom:1px solid var(--line);font-size:17px}
.res .row:last-child{border-bottom:0}
.res .row b{font-weight:700;white-space:nowrap}
.res .big{font-size:20px}
.res .msg{margin-top:14px;font-size:16px;color:#424245;line-height:1.5}
.calc button{margin-top:18px;font:inherit;font-size:17px;font-weight:600;background:var(--accent);color:#fff;border:0;border-radius:980px;padding:12px 28px;cursor:pointer}
.disc{font-size:14px;color:var(--muted);margin-top:14px;line-height:1.5}
</style>"""
JS_COMMON="""<script>
function $(i){return document.getElementById(i)}
function n(i){var v=parseFloat($(i).value);return isNaN(v)?0:v}
function inr(x){return '\\u20B9'+Math.round(x).toLocaleString('en-IN')}
function row(a,b,c){return '<div class="row'+(c?' big':'')+'"><span>'+a+'</span><b>'+b+'</b></div>'}
</script>"""

TOOLS=[
{"slug":"nri-property-tds-calculator",
 "title":"NRI Property Sale TDS Calculator (India, FY 2026-27)",
 "desc":"Estimate the TDS a buyer deducts when an NRI sells property in India, compare it with the tax on the actual gain, and see the likely excess TDS.",
 "h1":"NRI property sale TDS calculator",
 "lead":"See how much TDS a buyer is likely to deduct when an NRI sells property in India, how that compares with the tax on the actual gain, and how much could be excess.",
 "form":"""<div class="fg">
<div><label for="sale">Sale price (Rs)</label><input id="sale" type="number" min="0" inputmode="numeric" value="10000000"></div>
<div><label for="term">Holding period</label><select id="term"><option value="lt">More than 24 months (long-term)</option><option value="st">24 months or less (short-term)</option></select></div>
<div><label for="cost">Cost of acquisition (Rs)</label><input id="cost" type="number" min="0" inputmode="numeric" value="6000000"></div>
<div><label for="imp">Cost of improvement (Rs)</label><input id="imp" type="number" min="0" inputmode="numeric" value="0"></div>
<div><label for="exp">Expenses on sale, such as brokerage (Rs)</label><input id="exp" type="number" min="0" inputmode="numeric" value="100000"></div>
<div><label for="sur">Surcharge on your actual tax</label><select id="sur"><option value="0">None</option><option value="10">10%</option><option value="15">15%</option></select><div class="hint">Depends on your total Indian income. Long-term gains: surcharge is capped at 15%.</div></div>
</div><button type="button" onclick="calc()">Calculate</button><div class="res" id="out"></div>""",
 "js":"""<script>
function calc(){
 var sale=n('sale'),cost=n('cost'),imp=n('imp'),exp=n('exp'),lt=$('term').value==='lt',sur=parseFloat($('sur').value);
 var rate=lt?12.5:30, ts=0;
 if(lt){ if(sale>10000000) ts=15; else if(sale>5000000) ts=10; }
 var tds=sale*rate/100*(1+ts/100)*1.04;
 var gain=Math.max(sale-cost-imp-exp,0);
 var tax=gain*rate/100*(1+(lt?sur:0)/100)*1.04;
 var diff=tds-tax, h='';
 h+=row('Base rate used',rate+'%');
 h+=row('TDS surcharge on this sale price',lt?(ts+'%'):'not computed');
 h+=row('TDS on whole sale price (with 4% cess)',inr(tds),1);
 h+=row('Capital gain (sale price less cost, improvement, expenses)',inr(gain));
 h+=row('Estimated tax on the actual gain',inr(tax),1);
 if(diff>0){h+=row('Likely excess TDS',inr(diff),1);
  h+='<div class="msg">If nothing is done, the excess comes back only as a refund after the return is filed. A lower or nil deduction certificate in Form 128, applied for before the payments, can reduce the deduction up front.</div>';}
 else{h+=row('TDS is lower than the estimated tax by',inr(-diff),1);
  h+='<div class="msg">The balance would be paid when the return is filed.</div>';}
 if(!lt)h+='<div class="msg">For short-term gains the actual tax follows your slab rates and surcharge depends on total income, so the figures above are indicative only.</div>';
 $('out').innerHTML=h;}
calc();
</script>""",
 "how":[
  "For property held more than 24 months, the long-term rate of 12.5% (no indexation) is used. For property held 24 months or less, the buyer generally deducts at 30% for an individual.",
  "TDS is generally deducted on the whole sale price, not on the gain, unless the seller holds a lower or nil deduction certificate.",
  "Surcharge on the TDS is applied by the amount paid: none up to Rs 50 lakh, 10% above that up to Rs 1 crore, and 15% above Rs 1 crore. Health and education cess of 4% is added.",
  "The estimated tax on the gain uses the same rate on the gain, with the surcharge you select and 4% cess. Exemptions, such as reinvestment, and other income are not considered.",
 ],
 "faqs":[("Is this the exact TDS?","No. It is an estimate for planning. The buyer's deduction depends on the certificate held, the seller's details and the law on the date of payment."),
         ("Why is TDS so much higher than the tax on the gain?","Because it is deducted on the whole consideration. The seller claims the difference as a refund unless a lower deduction certificate is obtained."),
         ("Does this apply to a buyer who is not a resident individual?","The calculation is the same. Only the way the buyer deposits the tax differs. See our note on PAN-based TDS for resident individual buyers.")],
 "links":[("TDS rates for NRIs","/nri-tds-rates-2026-27"),("Lower TDS certificate (Form 128)","/lower-tds-certificate-nri-property-sale-form-128"),("Buying from an NRI: no TAN","/buying-property-from-nri-no-tan-needed")],
 "topic":"NRI property sale TDS"},
{"slug":"nro-interest-tax-calculator",
 "title":"NRO Interest TDS Calculator with Treaty Rate Comparison",
 "desc":"Estimate the TDS on NRO account interest at 30% plus cess and compare it with a lower tax treaty rate you can claim with a tax residency certificate and Form 41.",
 "h1":"NRO interest TDS calculator",
 "lead":"Work out the tax deducted on interest earned in an NRO account, and see what you could save if a tax treaty rate applies to you.",
 "form":"""<div class="fg">
<div><label for="int">NRO interest for the year (Rs)</label><input id="int" type="number" min="0" inputmode="numeric" value="500000"></div>
<div><label for="trt">Treaty rate on interest, if any (%)</label><input id="trt" type="number" min="0" max="100" step="0.5" inputmode="decimal" value="15"><div class="hint">Enter the rate in your country's treaty with India, or 0 to skip. Check the treaty before relying on it.</div></div>
</div><button type="button" onclick="calc()">Calculate</button><div class="res" id="out"></div>""",
 "js":"""<script>
function calc(){
 var i=n('int'),t=n('trt'),h='';
 var std=i*0.30*1.04, tr=i*t/100;
 h+=row('TDS at 30% plus 4% cess (31.2%)',inr(std),1);
 h+=row('Net interest after standard TDS',inr(i-std));
 if(t>0){h+=row('Tax at your treaty rate ('+t+'%)',inr(tr),1);
  h+=row('Net interest at treaty rate',inr(i-tr));
  if(std>tr)h+=row('Possible saving',inr(std-tr),1);
  h+='<div class="msg">The treaty rate applies only if you give the bank a valid tax residency certificate and Form 41. Otherwise the standard deduction is made and the difference can be claimed back as a refund through your Indian return.</div>';}
 h+='<div class="msg">Surcharge may apply on large amounts and is not included. Interest on NRE and FCNR deposits is exempt, so no tax is deducted on it.</div>';
 $('out').innerHTML=h;}
calc();
</script>""",
 "how":[
  "Banks deduct tax on NRO interest at 30%, and 4% health and education cess is added, so the effective rate is 31.2% before any surcharge.",
  "A tax treaty may allow a lower rate. To claim it, you need a valid tax residency certificate from your country of residence and Form 41, which replaces Form 10F.",
  "The treaty column simply applies the rate you enter. It does not say whether a treaty rate is available to you or whether cess is added on top, which depends on the treaty and the facts.",
 ],
 "faqs":[("Is NRE account interest taxed?","No. Interest on NRE and FCNR deposits is exempt in the hands of an NRI, so no TDS is deducted."),
         ("Can I get the extra TDS back?","Yes. If more tax was deducted than your actual liability, you can claim the excess as a refund by filing your Indian income tax return."),
         ("What do I need to claim a treaty rate?","A valid tax residency certificate and Form 41. Without both, treaty benefit is not available.")],
 "links":[("TDS rates for NRIs","/nri-tds-rates-2026-27"),("NRI tax services","/nri-tax-services-gurgaon")],
 "topic":"NRO interest tax"},
{"slug":"gst-interest-calculator",
 "title":"GST Interest Calculator for Late Payment (Section 50)",
 "desc":"Calculate GST interest on delayed payment at 18% a year on net cash liability, or 24% for excess input tax credit, with the cash ledger balance considered.",
 "h1":"GST interest calculator",
 "lead":"Estimate interest on GST paid after the due date. It follows section 50 of the CGST Act and rule 88B, with interest charged only on the net cash shortfall.",
 "form":"""<div class="fg">
<div><label for="liab">Net tax payable in cash (Rs)</label><input id="liab" type="number" min="0" inputmode="numeric" value="150000"><div class="hint">Output tax less input tax credit used.</div></div>
<div><label for="ecl">Minimum cash ledger balance during the delay (Rs)</label><input id="ecl" type="number" min="0" inputmode="numeric" value="0"><div class="hint">The lowest balance in your electronic cash ledger between the due date and the date of payment.</div></div>
<div><label for="due">Due date</label><input id="due" type="date"></div>
<div><label for="paid">Date of payment</label><input id="paid" type="date"></div>
<div><label for="rt">Case</label><select id="rt"><option value="18">Late payment of tax (18% a year)</option><option value="24">Excess input tax credit or reduced output tax (24% a year)</option></select></div>
</div><button type="button" onclick="calc()">Calculate</button><div class="res" id="out"></div>""",
 "js":"""<script>
(function(){var d=new Date(),y=d.getFullYear(),m=('0'+(d.getMonth()+1)).slice(-2);
$('due').value=y+'-'+m+'-20';var p=new Date(d.getTime()+0);$('paid').value=y+'-'+m+'-'+('0'+Math.min(28,Math.max(21,d.getDate()))).slice(-2);})();
function calc(){
 var a=new Date($('due').value),b=new Date($('paid').value),r=parseFloat($('rt').value),h='';
 if(isNaN(a)||isNaN(b)){$('out').innerHTML='<div class="msg">Choose both dates.</div>';return;}
 var days=Math.round((b-a)/86400000);
 if(days<=0){$('out').innerHTML='<div class="msg">The payment date is not after the due date, so no interest arises.</div>';return;}
 var base=r===18?Math.max(n('liab')-n('ecl'),0):n('liab');
 var it=base*r/100*days/365;
 h+=row('Days of delay',days);
 h+=row('Amount on which interest is charged',inr(base));
 h+=row('Interest at '+r+'% a year',inr(it),1);
 h+='<div class="msg">Interest runs from the day after the due date until the date of payment. For excess input tax credit, the period normally runs from the date the credit was availed or utilised, so enter the amount and dates that apply to your case. Late fee is separate and is not included.</div>';
 $('out').innerHTML=h;}
</script>""",
 "how":[
  "Interest on delayed payment is 18% a year under section 50(1) of the CGST Act, and 24% a year for excess input tax credit or excess reduction in output tax.",
  "Under rule 88B, interest on late filing is charged only on the tax paid in cash, after reducing the minimum balance that stood in your electronic cash ledger during the delay.",
  "Interest = (net cash liability less minimum cash ledger balance) x 18% x days of delay / 365.",
  "The GST portal also computes interest in the return. Compare this estimate with the figure shown there.",
 ],
 "faqs":[("Is interest charged on the whole tax or only the cash part?","Only the part paid in cash. Tax set off against input tax credit does not attract interest for late payment."),
         ("Does this include the late fee?","No. Late fee for late filing is separate and depends on the return and the turnover category."),
         ("Can I reduce or waive interest?","Interest under section 50 is generally payable by law. If a notice has been issued on it, get the facts reviewed before replying.")],
 "links":[("GST notices and litigation","/gst-notice-litigation-gurgaon"),("GST return filing","/gst-return-filing-gurgaon")],
 "topic":"GST interest"},
]
def page(t):
    url=BASE+"/"+t['slug']
    wa="https://wa.me/919999313462?text="+quote("Hello Arjun, I used your %s. I need help with: %s."%(t['h1'].lower(),t['topic']))
    ld={"@context":"https://schema.org","@graph":[
     {"@type":"WebApplication","@id":url+"#app","name":t['h1'],"url":url,"description":t['desc'],"applicationCategory":"FinanceApplication","operatingSystem":"Any","inLanguage":"en-IN","isAccessibleForFree":True,"offers":{"@type":"Offer","price":"0","priceCurrency":"INR"},"author":{"@id":BASE+"/#arjun"},"publisher":{"@id":BASE+"/#firm"}},
     {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},{"@type":"ListItem","position":2,"name":"Tools","item":BASE+"/tools"},{"@type":"ListItem","position":3,"name":t['h1'],"item":url}]},
     {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in t['faqs']]}]}
    head=ba.HEAD(t['title'],t['desc'],url,ld,"website").replace("</head>",TOOL_CSS+"</head>")
    how="".join("<li>%s</li>"%E(x) for x in t['how'])
    faqs="".join("<details><summary>%s</summary><p>%s</p></details>"%(E(q),E(a)) for q,a in t['faqs'])
    rel="".join('<a class="card" href="%s"><b>%s</b></a>'%(u,E(n)) for n,u in t['links'])
    return head+f"""<main><div class="wrap crumbs"><a href="/">Home</a> &rsaquo; <a href="/tools">Tools</a> &rsaquo; {E(t['h1'])}</div>
<header class="art ah"><h1>{E(t['h1'])}</h1><p class="lead">{E(t['lead'])}</p></header>
<section class="art"><div class="calc">{t['form']}</div>
<p class="disc">This calculator gives an estimate for general information. It is not tax advice. Rates, thresholds and rules change, and your actual position depends on your facts. Check the current law or speak to a professional before you act.</p></section>
<article class="art ab"><h2>How it is calculated</h2><ul>{how}</ul>
<h2>Frequently asked questions</h2><div class="faq">{faqs}</div>
<div class="cta-box" style="margin:44px 0 0"><h2>Want this checked for your case?</h2><p>Send the details on WhatsApp and we will tell you what applies.</p><a class="btn primary" href="{wa}" target="_blank" rel="noopener">Message on WhatsApp</a><a class="btn ghost" href="mailto:carjunchaturvedi@gmail.com">Send an email</a></div>
<h2>Related</h2><div class="cards">{rel}</div></article></main>{ba.FOOT}{JS_COMMON}{t['js']}</body></html>"""
def index():
    url=BASE+"/tools"; title="Free Tax and GST Calculators for NRIs and Businesses"
    desc="Free calculators by CA Arjun Chaturvedi: NRI property sale TDS, NRO interest tax with treaty comparison and GST interest on late payment."
    ld={"@context":"https://schema.org","@graph":[{"@type":"CollectionPage","name":"Tools","url":url,"description":desc,"publisher":{"@id":BASE+"/#firm"}},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},{"@type":"ListItem","position":2,"name":"Tools","item":url}]}]}
    cards="".join('<a class="card" href="/%s"><b>%s</b><span>%s</span></a>'%(t['slug'],E(t['h1']),E(t['lead'])) for t in TOOLS)
    return ba.HEAD(title,desc,url,ld,"website")+f"""<main><div class="wrap crumbs"><a href="/">Home</a> &rsaquo; Tools</div>
<header class="art ah"><h1>Free tax and GST calculators</h1><p class="lead">Simple estimators for NRIs and businesses. They are for general information, not tax advice.</p></header>
<section class="art"><div class="cards">{cards}</div></section></main>{ba.FOOT}</body></html>"""
for t in TOOLS: open('out/%s.html'%t['slug'],'w',encoding='utf-8').write(page(t))
open('out/tools.html','w',encoding='utf-8').write(index())
print('tools built',len(TOOLS)+1)
