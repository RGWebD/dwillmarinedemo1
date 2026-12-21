# -*- coding: utf-8 -*-
import json, os, re, html as H
from data import *
from brand import mark_inline
PREVIEW=os.environ.get('DW_PREVIEW')=='1'
REPO='dwillmarinedemo1'
BASE=f'https://rgwebd.github.io/{REPO}/'
D=os.path.dirname(os.path.abspath(__file__))
PH=json.load(open(os.path.join(D,'photos.json')))
def esc(s): return H.escape(s, quote=True)

def img(k, cls='', sizes='(max-width:900px) 100vw, 50vw', eager=False, alt=None, extra='', slot=None):
    p=PH[k]; a=esc(alt if alt is not None else p['alt'])
    srcs=', '.join(f'img/{k}-{s}.webp {tw}w' for s,tw in zip(p['sizes'],p['tw']))
    big=p['sizes'][-1]; w=p['tw'][-1]; h=round(p['h']*w/p['w'])
    ld='fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    c=f' class="{cls}"' if cls else ''
    sl=f' data-photo-slot="{esc(slot)}" data-photo-key="{esc(k)}"' if slot else f' data-photo-key="{esc(k)}"'
    return f'<img{c} src="img/{k}-{big}.webp" srcset="{srcs}" sizes="{sizes}" width="{w}" height="{h}" alt="{a}" {ld}{sl}{extra}>'
def src(k,s=1600):
    p=PH[k]; s=s if s in p['sizes'] else p['sizes'][-1]; return f'img/{k}-{s}.webp'

ICON={
 'phone':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.5 15.5 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z" fill="currentColor"/></svg>',
 'mail':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18v14H3z" fill="none" stroke="currentColor" stroke-width="2"/><path d="m3 6 9 7 9-7" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
 'arrow':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15m-6-6 6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 'up':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 15l7-7 7 7" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 'down':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 9l7 7 7-7" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 'fb':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8h3V4h-3c-2.8 0-4 1.7-4 4v2H7v4h3v8h4v-8h3l1-4h-4V8.5c0-.3.2-.5.5-.5z" fill="currentColor"/></svg>',
 'g':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12.2c0-.7-.1-1.3-.2-1.9H12v3.6h5a4.3 4.3 0 0 1-1.9 2.8v2.3h3A9 9 0 0 0 21 12.2z" fill="currentColor"/><path d="M12 21c2.4 0 4.5-.8 6-2.2l-3-2.3c-.8.6-1.9.9-3 .9a5.3 5.3 0 0 1-5-3.6H4v2.4A9 9 0 0 0 12 21zM7 13.8a5.3 5.3 0 0 1 0-3.6V7.8H4a9 9 0 0 0 0 8.4z" fill="currentColor" opacity=".75"/><path d="M12 6.6c1.3 0 2.5.5 3.4 1.3l2.6-2.6A9 9 0 0 0 4 7.8l3 2.4a5.3 5.3 0 0 1 5-3.6z" fill="currentColor" opacity=".55"/></svg>',
 'roof':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M4 20 24 8l20 12" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linejoin="round"/><path d="M10 20v20M38 20v20M24 20v20" stroke="currentColor" stroke-width="3.5"/><path d="M2 40c4-3 8 3 12 0s8 3 12 0 8 3 12 0 6 2 8 1" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/></svg>',
 'lift':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M8 6v36M40 6v36M8 10h32" stroke="currentColor" stroke-width="3.5"/><path d="M16 10v12M32 10v12" stroke="currentColor" stroke-width="2" stroke-dasharray="3 2"/><path d="M12 24h24l-4 7H16z" fill="currentColor"/><path d="M2 38c4-3 8 3 12 0s8 3 12 0 8 3 12 0 6 2 8 1" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/></svg>',
 'wall':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M6 12h10v28H6zM19 12h10v28H19zM32 12h10v28H32z" fill="none" stroke="currentColor" stroke-width="3"/><path d="M4 12h40" stroke="currentColor" stroke-width="4"/><path d="M2 34c4-3 8 3 12 0" fill="none" stroke="currentColor" stroke-width="2.5"/></svg>',
 'walk':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M18 44 22 4M30 44 26 4" stroke="currentColor" stroke-width="3"/><path d="M20 36h10M21 28h8M22 20h6M23 12h4" stroke="currentColor" stroke-width="2.5"/><path d="M6 40c3-2 5 2 8 0M36 40c3-2 5 2 8 0" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/></svg>',
 'hammer':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M10 10h18l6 6-4 4-4-4h-6z" fill="currentColor"/><path d="M22 18 8 40" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><path d="M30 34h14M30 40h14M37 28v18" stroke="currentColor" stroke-width="2.5"/></svg>',
 'piling':'<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="16" y="6" width="16" height="36" rx="2" fill="none" stroke="currentColor" stroke-width="3"/><ellipse cx="24" cy="6" rx="8" ry="3" fill="currentColor"/><path d="M2 34c4-3 8 3 12 0M34 34c4-3 8 3 12 0" fill="none" stroke="currentColor" stroke-width="2.5"/></svg>',
 'level':'<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="4" y="18" width="40" height="12" rx="3" fill="none" stroke="currentColor" stroke-width="3"/><rect x="19" y="21" width="10" height="6" rx="3" fill="currentColor"/><path d="M24 21v6" stroke="#0b2236" stroke-width="1.5"/></svg>',
 'clock':'<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="18" fill="none" stroke="currentColor" stroke-width="3"/><path d="M24 13v12l8 5" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>',
 'tag':'<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M6 24 24 6h16v16L22 40z" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round"/><circle cx="33" cy="15" r="3" fill="currentColor"/></svg>',
}
def ic(k): return f'<span class="ic">{ICON[k]}</span>'

def sec_h(kick, title, sub='', light=False, center=False):
    c=' center' if center else ''
    s=f'<p class="sub">{sub}</p>' if sub else ''
    return f'<div class="sec-h{c}" data-r><p class="kick{" light" if light else ""}"><span class="screw" aria-hidden="true"></span>{kick}</p><h2>{title}</h2>{s}</div>'

NAV=[('services.html','Services'),('gallery.html','Gallery'),('reviews.html','Reviews'),('areas.html','Service area'),('about.html','About'),('contact.html','Contact')]
def header(cur):
    dd=''.join(f'<a href="services/{s["slug"]}.html"><span class="ddn mono">SLIP {s["n"]}</span>{s["name"]}</a>' for s in SERVICES)
    items=''
    for h,t in NAV:
        a=' aria-current="page"' if cur==h else ''
        if h=='services.html':
            items+=f'<li class="has-dd"><a href="{h}"{a}>{t}</a><button class="dd-btn" aria-expanded="false" aria-label="Show services">{ICON["down"]}</button><div class="dd-panel">{dd}<a class="dd-all" href="services.html">All services {ICON["arrow"]}</a></div></li>'
        else: items+=f'<li><a href="{h}"{a}>{t}</a></li>'
    mob=''.join(f'<a href="{h}">{t}</a>' for h,t in [('index.html','Home')]+NAV)
    mobs=''.join(f'<a class="sub" href="services/{s["slug"]}.html">{s["name"]}</a>' for s in SERVICES)
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="deckbar" aria-hidden="true"><i></i></div>
<header class="hdr"><div class="hdr-in">
<a class="brand" href="index.html" aria-label="D.Will Marine LLC home">{mark_inline("hdr-"+cur.replace(".","-").replace("/","-"))}</a>
<nav class="nav" aria-label="Main"><ul>{items}</ul></nav>
<div class="hdr-cta"><a class="btn plank sm est" href="contact.html#build-sheet"><span>Free estimate</span></a><a class="btn call sm" href="tel:{TEL}">{ic("phone")}<span>{PHONE}</span></a>
<button class="burger" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><i></i><i></i><i></i></button></div></div>
<div class="mnav" id="mnav" hidden>{mob}<div class="msubs">{mobs}</div><a class="btn call" href="tel:{TEL}">{ic("phone")} Call {PHONE}</a></div></header>'''

def footer():
    svcs=''.join(f'<li><a href="services/{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)
    pages=''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in [('index.html','Home')]+NAV+[('faq.html','FAQ')])
    return f'''<footer class="foot"><div class="foot-boards" aria-hidden="true"></div><div class="wrap foot-in">
<div class="fcol fbrand"><a href="index.html" class="brand" aria-label="D.Will Marine LLC home">{mark_inline("ftr",True)}</a><p>{INTRO}</p>
<p class="mono small">Florida Certified General Contractor · {LICENSE}</p>
<div class="socials"><a href="{FB}" rel="noopener" target="_blank" aria-label="D.Will Marine on Facebook">{ICON["fb"]}</a><a href="{GMAPS}" rel="noopener" target="_blank" aria-label="D.Will Marine on Google Maps">{ICON["g"]}</a></div></div>
<div class="fcol"><h3>Services</h3><ul>{svcs}</ul></div>
<div class="fcol"><h3>Pages</h3><ul>{pages}</ul></div>
<div class="fcol"><h3>Get on the water</h3><p><a class="fphone" href="tel:{TEL}">{PHONE}</a></p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p>Based in {CITY}, {REGION} {ZIP}<br>Serving {", ".join(COUNTIES[:-1])} and {COUNTIES[-1]}</p><p class="mono small">Free estimates · Family owned</p></div>
</div><div class="wrap foot-base"><p>© 2026 {NAME}. All rights reserved.</p><p class="egg-hint mono">Type <kbd>SPLASH</kbd> anywhere</p></div></footer>
<div class="mbar"><a class="btn call" href="tel:{TEL}">{ic("phone")} Call</a><a class="btn plank" href="contact.html#build-sheet">Free estimate</a></div>
<div class="demo" role="note"><span>Design preview by <b>RGWebD</b></span><button aria-label="Dismiss design preview note">×</button></div>'''

def jsonld_business(full=False):
    d={'@context':'https://schema.org','@type':'GeneralContractor','@id':BASE+'#business','name':NAME,'alternateName':SHORT,
       'url':BASE,'telephone':TEL,'email':EMAIL,'description':INTRO+' '+FLYER,'slogan':'Built to last.',
       'logo':BASE+'brand/logo-h-light.png','image':[BASE+src('f040'),BASE+src('f093'),BASE+src('p01')],
       'address':{'@type':'PostalAddress','addressLocality':CITY,'addressRegion':REGION,'postalCode':ZIP,'addressCountry':'US'},
       'areaServed':[{'@type':'AdministrativeArea','name':c+', Florida'} for c in COUNTIES]+[{'@type':'City','name':t+', Florida'} for t in TOWNS],
       'sameAs':SAMEAS,'hasCredential':{'@type':'EducationalOccupationalCredential','credentialCategory':'license','name':f'Florida Certified General Contractor {LICENSE}','recognizedBy':{'@type':'GovernmentOrganization','name':'Florida Department of Business and Professional Regulation'}},
       'aggregateRating':{'@type':'AggregateRating','ratingValue':RATING,'reviewCount':RCOUNT,'bestRating':'5'},
       'knowsAbout':SERVICE_LIST,
       'hasOfferCatalog':{'@type':'OfferCatalog','name':'Marine construction services','itemListElement':[{'@type':'Offer','itemOffered':{'@type':'Service','name':s['name'],'url':BASE+'services/'+s['slug']+'.html'}} for s in SERVICES]}}
    if full:
        d['review']=[{'@type':'Review','author':{'@type':'Person','name':r['name']},'reviewBody':r['text'].replace('\n',' '),'reviewRating':{'@type':'Rating','ratingValue':'5','bestRating':'5'},'publisher':{'@type':'Organization','name':'Google'}} for r in GOOGLE_REVIEWS]
    return d
def jsonld_faq(faqs):
    return {'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in faqs]}
def crumbs_ld(items):
    return {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':BASE+u} for i,(n,u) in enumerate(items)]}
def crumbs(items):
    out=[]
    for i,(n,u) in enumerate(items):
        out.append(f'<li><a href="{u}">{esc(n)}</a></li>' if i<len(items)-1 else f'<li aria-current="page">{esc(n)}</li>')
    return f'<nav class="crumbs mono" aria-label="Breadcrumb"><ol>{"".join(out)}</ol></nav>'

def trim_desc(s, n=158):
    if len(s)<=n: return s
    cut=s[:n]; p=max(cut.rfind('. '),cut.rfind('! '))
    return (cut[:p+1] if p>80 else cut[:cut.rfind(' ')]+'…')

def page(path, title, desc, body, cur='', ld=None, og=None, speak=True, home=False):
    desc=trim_desc(desc)
    canon=BASE+('' if path=='index.html' else path)
    ogimg=BASE+'brand/og.jpg'
    lds=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in ([jsonld_business(home)]+(ld or [])))
    rob='<meta name="robots" content="noindex,nofollow">' if PREVIEW else '<meta name="robots" content="index,follow,max-image-preview:large">'
    sp=('<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@type':'WebPage','name':title,'url':canon,'speakable':{'@type':'SpeakableSpecification','cssSelector':['h1','.speak']}})+'</script>') if speak else ''
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">{rob}
<link rel="canonical" href="{canon}"><meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{ogimg}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{ogimg}">
<meta name="theme-color" content="#0b2236"><link rel="icon" href="brand/favicon.svg" type="image/svg+xml"><link rel="icon" href="brand/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="brand/fav-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=DM+Mono:wght@400;500&family=Figtree:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">{lds}{sp}</head>
<body class="{"home" if home else "inner"}">{header(cur)}<main id="main">{body}</main>{footer()}<script src="photo-store.js" defer></script><script src="photo-runtime.js" defer></script><script src="script.js" defer></script></body></html>'''

# ---------------- themed components ----------------
def lift_prop(keys, cls='lift', label_prefix='SLIP', list_id='home.hero'):
    slides=''
    for i,k in enumerate(keys):
        slides+=f'<figure class="lf-slide{" on" if i==0 else ""}" data-photo-item="{esc(list_id)}.{i}" data-label="{esc(PH[k]["alt"])}">{img(k,"", "(max-width:900px) 80vw, 420px", eager=(i==0), slot=f"{list_id}.{i}")}</figure>'
    return f'''<div class="{cls}" role="region" aria-roledescription="carousel" aria-label="Recent D.Will Marine builds">
<div class="lf-roof" aria-hidden="true"></div>
<div class="lf-beam" aria-hidden="true"></div>
<div class="lf-pile l" aria-hidden="true"></div><div class="lf-pile r" aria-hidden="true"></div>
<div class="lf-well"><div class="lf-cables" aria-hidden="true"><i></i><i></i></div>
<div class="lf-cradle"><div class="lf-frame" data-photo-list="{esc(list_id)}">{slides}</div><div class="lf-bunks" aria-hidden="true"></div></div></div>
<div class="lf-water" aria-hidden="true"><svg viewBox="0 0 600 60" preserveAspectRatio="none"><path class="w1" d="M0 20 Q 37.5 8 75 20 T 150 20 T 225 20 T 300 20 T 375 20 T 450 20 T 525 20 T 600 20 V60 H0Z"/><path class="w2" d="M0 30 Q 37.5 20 75 30 T 150 30 T 225 30 T 300 30 T 375 30 T 450 30 T 525 30 T 600 30 V60 H0Z"/></svg></div>
<div class="lf-switch"><span class="sw-h mono">LIFT</span><button class="sw-up" aria-label="Previous photo (lift up)">{ICON["up"]}<span>UP</span></button><button class="sw-dn" aria-label="Next photo (lift down)">{ICON["down"]}<span>DOWN</span></button><span class="sw-led" aria-hidden="true"></span></div>
<p class="lf-tag mono"><b class="lf-n">{label_prefix} 01</b></p>
</div>'''

def phero(kick, title, lead, k, crumb_items, h1sr=None, tag='SLIP', slot=None):
    sr=f'<span class="sr">{esc(h1sr)}</span>' if h1sr else ''
    return f'''<section class="phero"><div class="ph-bg" aria-hidden="true"><canvas class="lake" data-lake></canvas></div><div class="wrap ph-in">
<div class="ph-tx">{crumbs(crumb_items)}<p class="kick light"><span class="screw" aria-hidden="true"></span>{kick}</p><h1>{title}{sr}</h1><p class="lead speak">{lead}</p>
<div class="ctas"><a class="btn call" href="tel:{TEL}">{ic("phone")} Call {PHONE}</a><a class="btn plank" href="contact.html#build-sheet">Free estimate</a></div></div>
<div class="ph-prop"><div class="slipframe"><div class="sf-roof" aria-hidden="true"></div><div class="sf-pile l" aria-hidden="true"></div><div class="sf-pile r" aria-hidden="true"></div>{img(k,"sf-img","(max-width:900px) 90vw, 460px",eager=True, slot=slot)}<p class="sf-tag mono">{tag}</p></div></div>
</div></section>'''

def cta_band(title, sub, word='BUILT TO LAST'):
    return f'''<section class="cta-band"><div class="cb-word" aria-hidden="true">{word}</div><div class="cb-water" aria-hidden="true"><i></i><i></i></div>
<div class="cb-piles" aria-hidden="true"><i></i><i></i><i></i></div>
<div class="wrap cb-in" data-r><p class="kick light"><span class="screw" aria-hidden="true"></span>Set the first piling</p><h2>{title}</h2><p>{sub}</p>
<div class="ctas"><a class="btn call xl" href="tel:{TEL}">{ic("phone")} Call {PHONE}</a><a class="btn plank xl" href="contact.html#build-sheet">Start a build sheet</a></div>
<p class="cb-meta mono">Free estimates · <a href="mailto:{EMAIL}">{EMAIL.replace("@","@<wbr>")}</a></p></div></section>'''

def faq_block(faqs, kick='Questions from the dock', title='What waterfront owners ask'):
    items=''.join(f'<details class="qa"><summary><span>{esc(q)}</span><i aria-hidden="true"></i></summary><div class="speak"><p>{esc(a)}</p></div></details>' for q,a in faqs)
    return f'<section class="sec faq"><div class="wrap narrow">{sec_h(kick,title)}<div class="qas" data-r>{items}</div></div></section>'

def plank_review(r, i=0):
    t=esc(r['text']).replace('\n','<br>')
    stars='<span class="stars" aria-label="5 out of 5 stars">★★★★★</span>' if r['src']=='Google review' else ''
    return f'''<figure class="plank-rv" style="--i:{i}"><span class="scr a" aria-hidden="true"></span><span class="scr b" aria-hidden="true"></span><blockquote class="rq">{t}</blockquote><figcaption><span class="sig">{esc(r["name"])}</span><span class="src mono">{r["src"]} {stars}</span></figcaption></figure>'''

def svc_card(s, i=0, slot=None):
    return f'''<a class="slip-card" href="services/{s["slug"]}.html" style="--i:{i}" data-r><span class="sc-cap mono" aria-hidden="true">SLIP {s["n"]}</span><div class="sc-img">{img(s["photo"],"","(max-width:700px) 100vw, 33vw", slot=slot)}</div><div class="sc-tx"><span class="sc-ic">{ICON[s["icon"]]}</span><h3>{s["name"]}</h3><p>{s["tag"]}</p><span class="more">See the work {ICON["arrow"]}</span></div></a>'''

def gauge():
    rows=[('5.0','Google rating','rating',100),(str(RCOUNT),'Google reviews','reviews',86),('7','Services on the water','services',70),('$0','Estimate visit','free',55)]
    cols=''
    for v,l,k,lvl in rows:
        digits=''.join(f'<span class="od-d" data-v="{c}"><span>0123456789</span></span>' if c.isdigit() else f'<span class="od-s">{c}</span>' for c in v)
        cols+=f'''<div class="gg" style="--lvl:{lvl}"><div class="gg-staff" aria-hidden="true"><div class="gg-marks"></div><div class="gg-water"></div></div><p class="gg-v"><span class="odo" aria-hidden="true">{digits}</span><span class="sr">{v}</span></p><p class="gg-l mono">{l}</p></div>'''
    return f'<div class="gauges" data-r>{cols}</div>'

def build_elev():
    """Scroll-built side elevation: water, pilings, stringers, deck boards, roof, lift."""
    piles=''.join(f'<rect class="be-pile" style="--i:{i}" x="{80+i*150}" y="150" width="22" height="250" rx="3"/>' for i in range(6))
    boards=''.join(f'<rect class="be-board" style="--i:{i}" x="{70+i*21.5}" y="206" width="19" height="10"/>' for i in range(40))
    rafters=''.join(f'<line class="be-raf" style="--i:{i}" x1="{455+i*28}" y1="70" x2="{455+i*28}" y2="200"/>' for i in range(10))
    return f'''<svg class="build-elev" viewBox="0 0 960 420" role="img" aria-label="Illustration of a dock being built: pilings, stringers, decking, a metal roof and a boat lift">
<defs><linearGradient id="be-w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c6f86"/><stop offset="1" stop-color="#0b2236"/></linearGradient></defs>
<path class="be-shore" d="M0 260 C60 250 40 220 0 210Z"/>
<g class="st st1"><rect class="be-water" x="0" y="268" width="960" height="152" fill="url(#be-w)"/><path class="be-wl" d="M0 268 Q 30 262 60 268 T 120 268 T 180 268 T 240 268 T 300 268 T 360 268 T 420 268 T 480 268 T 540 268 T 600 268 T 660 268 T 720 268 T 780 268 T 840 268 T 900 268 T 960 268"/></g>
<g class="be-old"><rect x="150" y="190" width="18" height="190" transform="rotate(-9 159 285)"/><rect x="300" y="200" width="18" height="180" transform="rotate(7 309 290)"/><rect x="230" y="214" width="120" height="9" transform="rotate(-4 290 218)"/></g>
<g class="st st3">{piles}</g>
<g class="st st4"><rect class="be-str" x="60" y="216" width="880" height="12" rx="2"/>{boards}</g>
<g class="st st5"><path class="be-roofline" d="M420 78 L700 40 L960 78"/><rect class="be-beam" x="440" y="200" width="460" height="8"/>{rafters}<path class="be-roof" d="M420 80 L700 40 L960 80 L960 92 L700 52 L420 92Z"/>
<g class="be-lift"><line x1="600" y1="92" x2="600" y2="236"/><line x1="800" y1="92" x2="800" y2="236"/><rect x="570" y="236" width="260" height="12" rx="3"/><path class="be-hull" d="M590 234 L820 234 L800 206 L612 206Z"/></g></g>
<g class="be-labels mono"><text x="40" y="410">01 SURVEY</text><text x="230" y="410">02 TEAR-OUT</text><text x="420" y="410">03 PILINGS</text><text x="600" y="410">04 DECK</text><text x="800" y="410">05 ROOF &amp; LIFT</text></g>
</svg>'''
