# -*- coding: utf-8 -*-
import json, html, re, sys
sys.path.insert(0,'.')
from pages_data import PAGES, BASE
t=open('template.html',encoding='utf-8').read()
# reuse base + nav + footer CSS from the homepage template
base_css = re.search(r'<style>\n/\* Layout idea:.*?</style>', t, re.S).group(0)
by_slug={p['slug']:p for p in PAGES}
E=html.escape

CSS = """<style>
.nav{position:sticky;top:0;z-index:10;background:rgba(255,255,255,.8);backdrop-filter:saturate(180%) blur(20px);-webkit-backdrop-filter:saturate(180%) blur(20px);border-bottom:1px solid rgba(0,0,0,.08)}
.nav .wrap{display:flex;align-items:center;justify-content:space-between;height:52px}
.nav .brand{font-weight:600;font-size:17px;color:var(--ink)}
.nav .brand:hover{text-decoration:none}
.nav ul{display:flex;gap:28px;list-style:none;margin:0;padding:0;font-size:14px}
.nav ul a{color:#424245}
@media(max-width:620px){.nav ul{gap:14px;font-size:13px}}
.crumbs{font-size:14px;color:var(--muted);padding:20px 0 0}
.crumbs a{color:var(--muted)}
.ph{text-align:center;padding:48px 0 40px}
.ph .eyebrow{font-size:19px;font-weight:600;color:var(--muted);margin-bottom:12px}
.ph h1{font-size:clamp(36px,6vw,64px);font-weight:700;line-height:1.06;max-width:14em;margin:0 auto}
.ph .lead{font-size:clamp(18px,2.2vw,24px);line-height:1.3;color:var(--muted);max-width:32em;margin:22px auto 0}
.ph .cta{display:flex;justify-content:center;flex-wrap:wrap;gap:8px;margin-top:28px}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:44px 0 0}
.stat{background:var(--band);border-radius:28px;padding:30px 18px;text-align:center}
.stat b{display:block;font-size:clamp(30px,4.5vw,48px);font-weight:700;letter-spacing:-.04em;line-height:1.05}
.stat span{display:block;margin-top:8px;color:var(--muted);font-size:16px}
@media(max-width:760px){.stats{grid-template-columns:1fr}}
.sec{padding:72px 0}
.sec.band{background:var(--band)}
.sec h2{font-size:clamp(28px,4vw,44px);font-weight:700;line-height:1.1;margin-bottom:28px}
.list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
.list li{background:var(--band);border-radius:18px;padding:16px 20px;font-size:17px}
.band .list li{background:#fff}
@media(max-width:760px){.list{grid-template-columns:1fr}}
.steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:16px;counter-reset:s}
.steps li{background:#fff;border-radius:24px;padding:26px 26px 24px;counter-increment:s}
.steps li::before{content:counter(s);display:inline-flex;width:30px;height:30px;border-radius:50%;background:var(--accent);color:#fff;font-weight:600;font-size:15px;align-items:center;justify-content:center;margin-bottom:12px}
.steps b{display:block;font-size:20px;letter-spacing:-.02em;margin-bottom:6px}
.steps span{color:#424245}
@media(max-width:760px){.steps{grid-template-columns:1fr}}
.faq{max-width:760px}
.faq details{border-top:1px solid var(--line);padding:4px 0}
.faq details:last-child{border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;list-style:none;font-size:20px;font-weight:600;letter-spacing:-.02em;padding:18px 36px 18px 0;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";position:absolute;right:4px;top:14px;font-size:28px;font-weight:400;color:var(--accent)}
.faq details[open] summary::after{content:"\\2212"}
.faq p{color:#424245;font-size:18px;line-height:1.5;padding:0 8px 20px 0}
.cta-box{background:linear-gradient(135deg,#0a2a5e,#0071e3);color:#fff;border-radius:32px;padding:48px 32px;text-align:center}
.cta-box h2{color:#fff;margin-bottom:12px}
.cta-box p{color:rgba(255,255,255,.85);max-width:32em;margin:0 auto 24px;font-size:19px}
.cta-box .btn.primary{background:#fff;color:#0058b0}
.cta-box .btn.ghost{color:#fff;border:1px solid rgba(255,255,255,.6);margin-left:8px}
.rel{display:flex;flex-wrap:wrap;gap:10px}
.rel a{background:var(--band);border-radius:980px;padding:10px 18px;font-size:16px;color:var(--ink)}
.rel a:hover{background:#e8e8ed;text-decoration:none}
.meta{font-size:14px;color:var(--muted);margin-top:24px}
footer{background:var(--band);border-top:1px solid var(--line);padding:24px 0 36px;color:var(--muted);font-size:13px;line-height:1.5}
footer .wrap{display:grid;gap:6px}
footer a{color:var(--muted)}
</style>"""

def wa_link(p):
    txt="Hello Arjun, I found your page on %s. I need help with: %s." % (p['nav'].lower(), p['topic'])
    from urllib.parse import quote
    return "https://wa.me/919999313462?text="+quote(txt)

GUIDES='<h2 style="margin-top:40px">Guides for NRIs</h2><div class="rel"><a href="/nri-tds-rates-2026-27">NRI TDS rates 2026-27</a><a href="/buying-property-from-nri-no-tan-needed">Buying from an NRI: no TAN</a><a href="/lower-tds-certificate-nri-property-sale-form-128">Lower TDS certificate, Form 128</a><a href="/nri-property-tds-calculator">NRI property TDS calculator</a><a href="/nro-interest-tax-calculator">NRO interest tax calculator</a></div>'

def page(p):
    url=BASE+"/"+p['slug']
    stats="".join('<div class="stat"><b>%s</b><span>%s</span></div>'%(E(a),E(b)) for a,b in p['stats'])
    items="".join("<li>%s</li>"%E(i) for i in p['items'])
    steps="".join("<li><b>%s</b><span>%s</span></li>"%(E(a),E(b)) for a,b in p['steps'])
    faqs="".join("<details><summary>%s</summary><p>%s</p></details>"%(E(q),E(a)) for q,a in p['faqs'])
    rel="".join('<a href="/%s">%s</a>'%(s,E(by_slug[s]['nav'])) for s in p['related'])
    ld={"@context":"https://schema.org","@graph":[
      {"@type":"Service","@id":url+"#service","name":p['nav']+" in Gurgaon","serviceType":p['nav'],
       "description":p['desc'],"url":url,
       "provider":{"@id":BASE+"/#firm"},
       "areaServed":[{"@type":"City","name":"Gurgaon"},{"@type":"AdministrativeArea","name":"Delhi NCR"},{"@type":"Country","name":"India"}]},
      {"@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},
        {"@type":"ListItem","position":2,"name":p['nav'],"item":url}]},
      {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faqs']]}]}
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(p['title'])}</title>
<meta name="description" content="{E(p['desc'])}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#ffffff">

<link rel="icon" href="/favicon.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/favicon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Arjun Chaturvedi">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{E(p['title'])}">
<meta property="og:description" content="{E(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{json.dumps(ld,indent=1,ensure_ascii=False)}
</script>
{base_css}
{CSS}
</head>
<body>
<nav class="nav" aria-label="Primary">
  <div class="wrap">
    <a class="brand" href="/">Arjun Chaturvedi</a>
    <ul>
      <li><a href="/#services">Services</a></li>
      <li><a href="/insights">Insights</a></li>
      <li><a href="/tools">Tools</a></li>
      <li><a href="/#contact">Contact</a></li>
    </ul>
  </div>
</nav>
<main>
<div class="wrap crumbs"><a href="/">Home</a> &rsaquo; {E(p['nav'])}</div>
<header class="ph">
  <div class="wrap">
    <p class="eyebrow">{E(p['eyebrow'])}</p>
    <h1>{E(p['h1'])}</h1>
    <p class="lead">{E(p['lead'])}</p>
    <div class="cta">
      <a class="btn primary" href="{wa_link(p)}" target="_blank" rel="noopener">Message on WhatsApp</a>
      <a class="btn link" href="mailto:carjunchaturvedi@gmail.com">Email us &rsaquo;</a>
    </div>
    <div class="stats">{stats}</div>
  </div>
</header>
<section class="sec">
  <div class="wrap"><h2>{E(p['h2a'])}</h2><ul class="list">{items}</ul></div>
</section>
<section class="sec band">
  <div class="wrap"><h2>{E(p['h2b'])}</h2><ol class="steps">{steps}</ol></div>
</section>
<section class="sec">
  <div class="wrap"><h2>Frequently asked questions</h2><div class="faq">{faqs}</div></div>
</section>
<section class="sec band">
  <div class="wrap">
    <div class="cta-box">
      <h2>Tell us what you are dealing with.</h2>
      <p>Share a few lines on WhatsApp or email. We reply within one working day and suggest a time to talk.</p>
      <a class="btn primary" href="{wa_link(p)}" target="_blank" rel="noopener">Message on WhatsApp</a>
      <a class="btn ghost" href="mailto:carjunchaturvedi@gmail.com">Send an email</a>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <h2>Related services</h2>
    <div class="rel">{rel}<a href="/">All services</a></div>{GUIDES if p['slug']=='nri-tax-services-gurgaon' else ''}
    <p class="meta">NVA & Co, F-10, First Floor, Vinayak Plaza, Sector 15, Gurgaon. Serving Gurgaon, Delhi NCR and clients across India. Page reviewed December 2026.</p>
  </div>
</section>
</main>
<footer>
  <div class="wrap">
    <span>Content on this site is general information and not advice for any specific case.</span>
    <span>© 2026 Arjun Chaturvedi, Chartered Accountant · <a href="/">arjunchaturvedi.in</a></span>
  </div>
</footer>
</body>
</html>
"""

import os
if __name__=='__main__':
  os.makedirs('out',exist_ok=True)
  for p in PAGES:
    open('out/%s.html'%p['slug'],'w',encoding='utf-8').write(page(p))
  print(len(PAGES),'pages')
