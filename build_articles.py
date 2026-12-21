# -*- coding: utf-8 -*-
import json, html, re, sys
sys.path.insert(0,'.')
from articles_data import ARTICLES, DATE, DATE_HUMAN
from pages_data import BASE
import build_pages as bp
from urllib.parse import quote
E=html.escape
t=open('template.html',encoding='utf-8').read()
base_css=bp.base_css
ART_CSS="""<style>
.art{max-width:760px;margin:0 auto;padding:0 22px}
.ah{padding:40px 22px 8px}
.ah h1{font-size:clamp(32px,5vw,52px);font-weight:700;line-height:1.08}
.ah .lead{font-size:clamp(18px,2.2vw,22px);line-height:1.4;color:var(--muted);margin-top:18px}
.byline{font-size:15px;color:var(--muted);margin-top:18px}
.ab h2{font-size:clamp(24px,3vw,32px);font-weight:700;margin:44px 0 14px;line-height:1.15}
.ab p{font-size:19px;line-height:1.6;color:#1d1d1f;margin:0 0 16px}
.ab ul{padding-left:22px;margin:0 0 18px}.ab li{font-size:19px;line-height:1.55;margin-bottom:8px}
.ab .note{background:var(--band);border-radius:18px;padding:16px 20px;font-size:16px;color:#424245;margin:18px 0}
.tw{overflow-x:auto;margin:18px 0}
.ab table{border-collapse:collapse;width:100%;font-size:16px;min-width:560px}
.ab th,.ab td{text-align:left;padding:12px 14px;border-bottom:1px solid var(--line);vertical-align:top}
.ab th{background:var(--band);font-weight:600}
.src{font-size:15px;color:var(--muted)}.src li{font-size:15px}
.cards{display:grid;gap:16px;margin-top:24px}
.card{display:block;background:var(--band);border-radius:24px;padding:26px;color:var(--ink)}
.card:hover{text-decoration:none;background:#e8e8ed}
.card b{display:block;font-size:22px;letter-spacing:-.02em;margin-bottom:8px}
.card span{color:#424245;font-size:17px}
</style>"""
NAV="""<nav class="nav" aria-label="Primary"><div class="wrap"><a class="brand" href="/">Arjun Chaturvedi</a><ul><li><a href="/#services">Services</a></li><li><a href="/insights">Insights</a></li><li><a href="/tools">Tools</a></li><li><a href="/#contact">Contact</a></li></ul></div></nav>"""
FOOT="""<footer><div class="wrap"><span>Content on this site is general information and not advice for any specific case. Law and rates change; check the current position before acting.</span><span>© 2026 Arjun Chaturvedi, Chartered Accountant · <a href="/">arjunchaturvedi.in</a></span></div></footer>"""
HEAD=lambda title,desc,url,ld,typ:f"""<!DOCTYPE html>
<html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large"><meta name="theme-color" content="#ffffff">
<link rel="icon" href="/favicon.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="/favicon.png">
<meta property="og:type" content="{typ}"><meta property="og:site_name" content="Arjun Chaturvedi"><meta property="og:locale" content="en_IN">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld,indent=1,ensure_ascii=False)}</script>
{base_css}{bp.CSS}{ART_CSS}</head><body>{NAV}"""
def blocks(body):
    o=[]
    for b in body:
        k=b[0]
        if k=="h2":o.append("<h2>%s</h2>"%E(b[1]))
        elif k=="p":o.append("<p>%s</p>"%E(b[1]))
        elif k=="note":o.append('<div class="note">%s</div>'%E(b[1]))
        elif k=="ul":o.append("<ul>%s</ul>"%"".join("<li>%s</li>"%E(i) for i in b[1]))
        elif k=="table":
            h="".join("<th>%s</th>"%E(x) for x in b[1]);r="".join("<tr>%s</tr>"%"".join("<td>%s</td>"%E(c) for c in row) for row in b[2])
            o.append('<div class="tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'%(h,r))
    return "\n".join(o)
LOCAL=("Need help with this? NVA & Co, F-10, First Floor, Vinayak Plaza, Sector 15, Gurgaon. We also work with clients abroad by WhatsApp, email and video call.")
by={a['slug']:a for a in ARTICLES}
NRI_X='<a class="card" href="/nri-property-tds-calculator"><b>NRI property sale TDS calculator</b><span>Estimate TDS and likely excess deduction.</span></a><a class="card" href="/nri-tax-services-gurgaon"><b>NRI tax services in Gurgaon</b><span>ITR, accounts, lower TDS certificates and remittances.</span></a>'
CREATOR_X='<a class="card" href="/income-tax-notice-ca-gurgaon"><b>Income tax notice help in Gurgaon</b><span>Scrutiny, mismatch and reassessment notices.</span></a><a class="card" href="/tools"><b>Free tax and GST calculators</b><span>GST interest and more.</span></a>'
def article(a):
    url=BASE+"/"+a['slug']
    wa="https://wa.me/919999313462?text="+quote("Hello Arjun, I read your article on %s. I need help with: %s."%(a['topic'],a['topic']))
    ld={"@context":"https://schema.org","@graph":[
     {"@type":"Article","@id":url+"#article","headline":a['h1'],"description":a['desc'],"url":url,"mainEntityOfPage":url,
      "datePublished":a.get("date",DATE),"dateModified":a.get("date",DATE),"inLanguage":"en-IN",
      "author":{"@id":BASE+"/#arjun"},"publisher":{"@id":BASE+"/#firm"},"image":BASE+"/og.jpg"},
     {"@type":"BreadcrumbList","itemListElement":[
       {"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},
       {"@type":"ListItem","position":2,"name":"Insights","item":BASE+"/insights"},
       {"@type":"ListItem","position":3,"name":a['h1'],"item":url}]},
     {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in a['faqs']]}]}
    faqs="".join("<details><summary>%s</summary><p>%s</p></details>"%(E(q),E(x)) for q,x in a['faqs'])
    src="".join('<li><a href="%s" rel="noopener" target="_blank">%s</a></li>'%(E(u),E(n)) for n,u in a['sources'])
    others="".join('<a class="card" href="/%s"><b>%s</b></a>'%(o['slug'],E(o['h1'])) for o in ARTICLES if o['slug']!=a['slug'] and (o.get('crumb') is None)==(a.get('crumb') is None))
    extra=NRI_X if a.get('crumb') is None else CREATOR_X
    return HEAD(a['title'],a['desc'],url,ld,"article")+f"""<main>
<div class="wrap crumbs"><a href="/">Home</a> &rsaquo; <a href="/insights">Insights</a> &rsaquo; {E(a.get('crumb','NRI tax'))}</div>
<header class="art ah"><h1>{E(a['h1'])}</h1><p class="lead">{E(a['lead'])}</p>
<p class="byline">By Arjun Chaturvedi, Chartered Accountant, NVA &amp; Co · Published {a.get("date_human",DATE_HUMAN)} · {a['read']}</p></header>
<article class="art ab">
{blocks(a['body'])}
<h2>Talk to us</h2><p>{E(LOCAL)}</p>
<h2>Frequently asked questions</h2><div class="faq">{faqs}</div>
<h2>Sources</h2><ul class="src">{src}</ul>
<div class="cta-box" style="margin:44px 0 0"><h2>{E(a.get('cta_h','Selling, buying or earning in India from abroad?'))}</h2><p>{E(a.get('cta_p','Send a few lines on WhatsApp and we will tell you what applies in your case.'))}</p>
<a class="btn primary" href="{wa}" target="_blank" rel="noopener">Message on WhatsApp</a><a class="btn ghost" href="mailto:carjunchaturvedi@gmail.com">Send an email</a></div>
<h2>{E(a.get('more_h','More for NRIs'))}</h2><div class="cards">{others}{extra}</div>
</article></main>{FOOT}</body></html>"""
def index():
    url=BASE+"/insights"
    title="Tax Insights: NRI, Creators, GST | Arjun Chaturvedi"
    desc="Plain-language tax guides on NRI TDS, property sales, creator and YouTuber income and the Income-tax Act 2025, by CA Arjun Chaturvedi, Gurgaon."
    ld={"@context":"https://schema.org","@graph":[
      {"@type":"CollectionPage","@id":url+"#page","name":"Insights","url":url,"description":desc,"publisher":{"@id":BASE+"/#firm"},
       "hasPart":[{"@type":"Article","headline":a['h1'],"url":BASE+"/"+a['slug']} for a in ARTICLES]},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},{"@type":"ListItem","position":2,"name":"Insights","item":url}]}]}
    cards="".join('<a class="card" href="/%s"><b>%s</b><span>%s</span></a>'%(a['slug'],E(a['h1']),E(a['desc'])) for a in ARTICLES)
    return HEAD(title,desc,url,ld,"website")+f"""<main><div class="wrap crumbs"><a href="/">Home</a> &rsaquo; Insights</div>
<header class="art ah"><h1>Tax insights</h1><p class="lead">Plain-language notes on Indian tax for NRIs, creators and business owners in Gurgaon and across NCR, written by Arjun Chaturvedi, Chartered Accountant.</p></header>
<section class="art"><div class="cards">{cards}<a class="card" href="/tools"><b>Free tax and GST calculators</b><span>NRI property TDS, NRO interest tax and GST interest.</span></a></div>
<p class="meta">{E(LOCAL)}</p></section></main>{FOOT}</body></html>"""
for a in ARTICLES: open('out/%s.html'%a['slug'],'w',encoding='utf-8').write(article(a))
open('out/insights.html','w',encoding='utf-8').write(index())
print('built',len(ARTICLES)+1)
# creator article: own share card, plus a real /creators short page (no redirect, so link previews work)
_p='out/taxable-income-youtubers-content-creators-india.html'
_h=open(_p,encoding='utf-8').read().replace(BASE+'/og.jpg',BASE+'/og-creators.jpg')
open(_p,'w',encoding='utf-8').write(_h)
open('out/creators.html','w',encoding='utf-8').write(_h.replace('<meta property="og:url" content="%s/taxable-income-youtubers-content-creators-india">'%BASE,'<meta property="og:url" content="%s/creators">'%BASE))
# NRI property article: own share card and /nri-property short page
_p='out/buying-property-from-nri-no-tan-needed.html'
_h=open(_p,encoding='utf-8').read().replace(BASE+'/og.jpg',BASE+'/og-nri-property.jpg')
open(_p,'w',encoding='utf-8').write(_h)
_o='<meta property="og:url" content="%s/buying-property-from-nri-no-tan-needed">'%BASE
assert _o in _h
open('out/nri-property.html','w',encoding='utf-8').write(_h.replace(_o,'<meta property="og:url" content="%s/nri-property">'%BASE))
