# -*- coding: utf-8 -*-
from core import *
from slots import HERO_SLIDES, HOME_TEASERS, AREA_PHOTOS, PAGE_HEROES, gallery_keys, service_recent

def home():
    svc=''.join(svc_card(s,i, slot=f'home.service.{s["slug"]}') for i,s in enumerate(SERVICES))
    why=[('piling','Built to last','Pilings, stringers and framing done right, so the dock you build now is still solid years from now.'),
         ('level','Precise work','Square, level and clean, down to how the roof meets the rafters and the boards meet the bulkhead.'),
         ('clock','Early starts, straight through','Crews start early in the morning and keep at it until the job is done.'),
         ('tag','Fair pricing','Free estimates and honest, competitive pricing, with flexible planning options.')]
    whyh=''.join(f'<div class="board" style="--i:{i}" data-r><span class="scr a" aria-hidden="true"></span><span class="scr b" aria-hidden="true"></span><span class="bd-ic">{ICON[k]}</span><h3>{t}</h3><p>{d}</p></div>' for i,(k,t,d) in enumerate(why))
    revs=''.join(plank_review(RV[k],i) for i,k in enumerate(['walter','ben','john','matt']))
    marq=' · '.join(['Docks','Covered slips','Boat lifts','Bulkheads','Seawalls','Boathouses','Decks','Boardwalks','Custom builds','Rebuilds','Tear-outs'])
    teasers=[('gallery.html','f092','Walk the dock',f'{len(PH)} real photos of finished builds and work in progress.','gallery'),('areas.html','f043','Home waters','Keystone Heights lake country and North Florida waterways.','areas'),('about.html','p01','Family owned','Who we are and how we build.','about')]
    tz=''.join(f'<a class="teaser" href="{h}" data-r style="--i:{i}"><div class="tz-img">{img(k,"","(max-width:700px) 100vw, 33vw", slot=f"home.teaser.{tid}")}</div><div class="tz-tx"><h3>{t}</h3><p>{d}</p><span class="more">Open {ICON["arrow"]}</span></div></a>' for i,(h,k,t,d,tid) in enumerate(teasers))
    steps=''.join(f'<li class="bs" data-step="{i+1}"><span class="bs-n mono">{n}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i,(n,t,d) in enumerate(STEPS))
    body=f'''
<div class="intro" hidden aria-hidden="true"><div class="in-water"></div><div class="in-piles"><i></i><i></i><i></i></div><div class="in-ripples"><i></i><i></i><i></i></div><div class="in-board">{mark_inline("intro",True)}</div><button class="in-skip mono">Skip ▸</button></div>
<section class="hero"><div class="hero-bg" aria-hidden="true"><canvas class="lake" data-lake></canvas><div class="hero-word">ON THE WATER</div></div>
<div class="wrap hero-in">
<div class="hero-tx">
<p class="kick light"><span class="screw" aria-hidden="true"></span>Docks · Boat lifts · Bulkheads · North Florida</p>
<h1><span class="h1l" aria-hidden="true"><span>Protect</span> <span>your boat.</span></span><span class="h1l gold" aria-hidden="true"><span>Elevate your</span> <span>waterfront.</span></span><span class="sr">D.Will Marine LLC: custom docks, boat lifts, boathouses and bulkheads in Keystone Heights and across North Florida</span></h1>
<p class="lead speak">{INTRO} {FLYER.split(". ")[1]}</p>
<div class="ctas"><a class="btn call xl" href="tel:{TEL}">{ic("phone")} Call {PHONE}</a><a class="btn plank xl" href="contact.html#build-sheet">Free estimate</a></div>
<a class="cap-chip" href="reviews.html"><span class="cap-top" aria-hidden="true"></span><span class="cc-v">{RATING}</span><span class="cc-s"><span class="stars" aria-hidden="true">★★★★★</span><span>{RCOUNT} Google reviews</span></span><span class="cc-f mono">FREE<br>ESTIMATES</span></a>
</div>
<div class="hero-prop">{lift_prop(HERO_SLIDES)}</div>
</div></section>
<div class="marq" aria-hidden="true"><div class="mq-track"><span>{marq} · </span><span>{marq} · </span></div></div>
<section class="sec svc"><div class="wrap">{sec_h("Pick your slip","Everything we build on the water","Five kinds of work, one crew. Tap a slip to see the builds.")}<div class="slips">{svc}</div></div></section>
<section class="sec why"><div class="wrap">{sec_h("Built to last","Why waterfront owners call D.Will",light=True)}<div class="boards">{whyh}</div>
<div class="gauge-wrap">{gauge()}<p class="gauge-note mono">Read the staff gauge: every mark is a real number.</p></div></div></section>
<section class="sec process" id="build"><div class="wrap">{sec_h("Piling to roof","How a dock goes up","Scroll and watch it build, the same order we work on site.")}
<div class="bp"><div class="bp-stage" data-build>{build_elev()}</div><ol class="bsteps">{steps}</ol></div></div></section>
<section class="sec revs"><div class="wrap">{sec_h("Carved in the planks","What our customers say",f"{RATING} stars from {RCOUNT} Google reviews.")}<div class="planks">{revs}</div><p class="center"><a class="btn ghost" href="reviews.html">Read every review {ICON["arrow"]}</a></p></div></section>
<section class="sec tz"><div class="wrap">{sec_h("Down the dock","See more")}<div class="teasers">{tz}</div></div></section>
{cta_band("Ready to get on the water?","Tell us what you want to build. We will come look at your shoreline and give you a free estimate.")}'''
    faqs=FAQS_GENERAL
    return page('index.html',f'{NAME} | Custom Docks, Boat Lifts & Bulkheads | Keystone Heights, FL',
        f'D.Will Marine LLC builds custom docks, boathouses, boat lifts and bulkheads in Keystone Heights and across North Florida. Free estimates: {PHONE}.',body,'index.html',ld=[jsonld_faq(faqs)],home=True)

def services_hub():
    cards=''.join(svc_card(s,i, slot=f'services.card.{s["slug"]}') for i,s in enumerate(SERVICES))
    rows=''.join(f'<li><a href="services/{s["slug"]}.html"><span class="mono">SLIP {s["n"]}</span><b>{s["name"]}</b><span>{s["tag"]}</span></a></li>' for s in SERVICES)
    match=[('Cracks, leaning or washouts along the shore','bulkheads-seawalls'),('A boat that sits in the water','boat-lifts'),('No dock yet, or no shade over the boat','docks-boathouses'),('Woods, swamp or lily pads between you and the water','walkways-boardwalks'),('Soft boards or an old dock past its prime','rebuilds-repairs')]
    mt=''.join(f'<a class="match" href="services/{s}.html"><span>{t}</span><b>{SV[s]["short"]} {ICON["arrow"]}</b></a>' for t,s in match)
    body=phero('All services','Docks, lifts &amp; bulkheads, built to last','From the first piling to the metal roof, here is everything D.Will Marine builds on North Florida waterways.','f095',[('Home','index.html'),('Services','services.html')],tag='ALL SLIPS', slot='services.hero')+f'''
<section class="sec"><div class="wrap">{sec_h("Pick your slip","Five kinds of work, one crew")}<div class="slips">{cards}</div></div></section>
<section class="sec match-sec"><div class="wrap narrow">{sec_h("Match the problem","Not sure what you need?",light=True)}<div class="matches" data-r>{mt}</div></div></section>
<section class="sec"><div class="wrap narrow">{sec_h("The full list","What we do on the water")}<ul class="svc-list" data-r>{rows}</ul><p class="speak small-note">We also take on custom builds. If it is on the water, call us at {PHONE}.</p></div></section>
{cta_band("Got a project in mind?","Call for a free estimate and we will walk the shoreline with you.")}'''
    return page('services.html','Dock, Boat Lift & Bulkhead Services | D.Will Marine LLC',f'Custom docks, boathouses, boat lifts, bulkheads, boardwalks, rebuilds and tear-outs in North Florida. Free estimates from D.Will Marine: {PHONE}.',body,'services.html',
        ld=[crumbs_ld([('Home','index.html'),('Services','services.html')]),{'@context':'https://schema.org','@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'url':BASE+'services/'+s['slug']+'.html','name':s['name']} for i,s in enumerate(SERVICES)]}])

def service_page(s):
    gal=service_recent(s)
    gh=''.join(f'<button class="gi" data-photo-item="service.{s["slug"]}.recent.{i}" data-full="{src(k)}" data-alt="{esc(PH[k]["alt"])}" aria-label="Open photo: {esc(PH[k]["alt"])}">{img(k,"","(max-width:700px) 50vw, 25vw", slot=f"service.{s["slug"]}.recent.{i}")}</button>' for i,k in enumerate(gal))
    incl=''.join(f'<li>{x}</li>' for x in s['incl'])
    fits=''.join(f'<li>{x}</li>' for x in s['fits'])
    body_p=''.join(f'<p>{x}</p>' for x in s['body'])
    revs=''.join(plank_review(RV[k],i) for i,k in enumerate(s['reviews']))
    sib=''.join(f'<a class="sib" href="services/{o["slug"]}.html"><span class="mono">SLIP {o["n"]}</span>{o["name"]} {ICON["arrow"]}</a>' for o in SERVICES if o['slug']!=s['slug'])
    steps=''.join(f'<li><span class="mono">{n}</span><b>{t}</b> {d}</li>' for n,t,d in STEPS)
    seawall=''
    if s['slug']=='bulkheads-seawalls':
        seawall=f'''<section class="sec seawall"><div class="wrap narrow">{sec_h("Seawall check","Three signs you need a new seawall",light=True)}
<div class="swc" data-r><label><input type="checkbox" data-sw> Cracks or leaning in the existing wall</label><label><input type="checkbox" data-sw> Soil or lawn disappearing near the water</label><label><input type="checkbox" data-sw> Water pooling in your yard after rain</label>
<p class="sw-out" aria-live="polite">Check any you are seeing.</p><a class="btn call" href="tel:{TEL}">{ic("phone")} Talk to D.Will Marine</a></div></div></section>'''
    crumb=[('Home','index.html'),('Services','services.html'),(s['name'],f'services/{s["slug"]}.html')]
    body=phero(f'SLIP {s["n"]} · {s["short"]}',s['name'],s['lead'],s['hero'],crumb,h1sr=f' in Keystone Heights and North Florida',tag=f'SLIP {s["n"]}', slot=f'service.{s["slug"]}.hero')+f'''
<section class="sec"><div class="wrap two">
<div class="prose speak" data-r>{sec_h("How we build it","What goes into it")}{body_p}</div>
<aside class="spec" data-r><p class="spec-h mono">BUILD SHEET · SLIP {s["n"]}</p><h3>What is included</h3><ul class="checks">{incl}</ul><a class="btn plank" href="contact.html?type={s["slug"]}#build-sheet">Add to my build sheet</a></aside>
</div></section>
<section class="sec fits"><div class="wrap two">
<div data-r>{sec_h("Sound familiar?","When to call us",light=True)}<ul class="ticks">{fits}</ul></div>
<div class="fit-img" data-r>{img(s["photo"],"","(max-width:900px) 100vw, 45vw", slot=f'service.{s["slug"]}.feature')}</div></div></section>
{seawall}
<section class="sec"><div class="wrap">{sec_h("Walk the dock","Recent work")}<div class="mini-gal" data-gal data-photo-list="service.{s["slug"]}.recent">{gh}</div><p class="center"><a class="btn ghost" href="gallery.html">See the full gallery {ICON["arrow"]}</a></p></div></section>
<section class="sec mini-steps"><div class="wrap narrow">{sec_h("Piling to roof","How the job goes")}<ol class="msteps" data-r>{steps}</ol></div></section>
{f'<section class="sec revs"><div class="wrap">{sec_h("Carved in the planks","From customers")}<div class="planks">{revs}</div></div></section>' if revs else ''}
{faq_block(s["faqs"],title=f'{s["short"].capitalize()}: common questions')}
<section class="sec sibs"><div class="wrap">{sec_h("Next slip over","Other work we do")}<div class="sib-row">{sib}</div></div></section>
{cta_band(f'Ready to talk {s["short"].lower()}?','Call for a free estimate. We will look at your shoreline and lay out your options.')}'''
    ld=[crumbs_ld(crumb),jsonld_faq(s['faqs']),{'@context':'https://schema.org','@type':'Service','name':s['name'],'serviceType':s['name'],'description':s['lead'],'provider':{'@id':BASE+'#business'},'areaServed':[{'@type':'AdministrativeArea','name':c+', Florida'} for c in COUNTIES],'url':BASE+f'services/{s["slug"]}.html','image':BASE+src(s['hero'])}]
    return page(f'services/{s["slug"]}.html',f'{s["name"]} in Keystone Heights & North Florida | D.Will Marine',f'{s["tag"]} D.Will Marine LLC, Keystone Heights, FL. Free estimates: {PHONE}.',body,'services.html',ld=ld)

def gallery():
    chips=''.join(f'<button class="chip{" on" if i==0 else ""}" data-f="{k}" aria-pressed="{"true" if i==0 else "false"}">{t} <span class="mono">{len(PH) if k=="all" else sum(1 for v in PH.values() if v["cat"]==k)}</span></button>' for i,(k,t) in enumerate(CATS))
    keys=gallery_keys()
    items=''.join(f'<button class="gi g-{PH[k]["cat"]}" data-photo-item="gallery.item.{k}" data-c="{PH[k]["cat"]}" data-full="{src(k)}" data-alt="{esc(PH[k]["alt"])}" aria-label="Open photo: {esc(PH[k]["alt"])}">{img(k,"","(max-width:600px) 50vw, (max-width:1100px) 33vw, 25vw", slot=f"gallery.item.{k}")}</button>' for k in keys)
    body=phero('Walk the dock','Gallery: real D.Will Marine builds',f'{len(PH)} photos straight from the job site: covered docks, boathouses, boat lifts, boardwalks, bulkheads and work in progress.','f033',[('Home','index.html'),('Gallery','gallery.html')],tag=f'{len(PH)} PHOTOS', slot='gallery.hero')+f'''
<section class="sec gal-sec"><div class="wrap"><div class="chips" role="group" aria-label="Filter photos">{chips}</div><p class="gal-count mono" aria-live="polite">Showing {len(PH)} photos</p><div class="gallery" data-gal data-photo-list="gallery">{items}</div></div></section>
{cta_band("See something you like?","Point us at the photo and we will talk through building it on your shoreline.")}'''
    ld=[crumbs_ld([('Home','index.html'),('Gallery','gallery.html')]),{'@context':'https://schema.org','@type':'ImageGallery','name':'D.Will Marine project gallery','image':[{'@type':'ImageObject','contentUrl':BASE+src(k),'description':PH[k]['alt']} for k in keys[:40]]}]
    return page('gallery.html','Dock & Boathouse Photo Gallery | D.Will Marine LLC',f'{len(PH)} photos of covered docks, boathouses, boat lifts, boardwalks and bulkheads built by D.Will Marine in North Florida.',body,'gallery.html',ld=ld)

def reviews():
    rv=''.join(plank_review(r,i) for i,r in enumerate(REVIEWS))
    body=phero('Carved in the planks','Reviews',f'{RATING} stars from {RCOUNT} Google reviews. Here is what our customers say, word for word.','f092',[('Home','index.html'),('Reviews','reviews.html')],tag=f'{RATING} ★', slot='reviews.hero')+f'''
<section class="sec"><div class="wrap"><div class="rv-sum" data-r><div class="rs-big"><span class="rs-v">{RATING}</span><span class="stars big" aria-label="5 out of 5 stars">★★★★★</span><span class="mono">{RCOUNT} Google reviews</span></div>
<div class="rs-tags"><p class="mono">What reviewers mention</p><span>Dock construction</span><span>Bulkhead replacement</span><span>Fair pricing</span><span>Workmanship</span></div>
<div class="rs-cta"><a class="btn plank" href="{GMAPS}" target="_blank" rel="noopener">See us on Google {ICON["arrow"]}</a><a class="btn ghost" href="{FB}" target="_blank" rel="noopener">{ic("fb")} Facebook</a></div></div>
<div class="planks all">{rv}</div></div></section>
{cta_band("Want a dock like theirs?","Call for a free estimate.")}'''
    return page('reviews.html',f'Reviews | {RATING} Stars on Google | D.Will Marine LLC',f'D.Will Marine LLC is rated {RATING} stars from {RCOUNT} Google reviews for docks, boat lifts and bulkheads in North Florida.',body,'reviews.html',ld=[crumbs_ld([('Home','index.html'),('Reviews','reviews.html')])],home=True)

def about():
    body=phero('Family owned','About D.Will Marine',f'{INTRO} We are a family-owned company building for North Florida waterways.','p01',[('Home','index.html'),('About','about.html')],tag='SINCE DAY ONE: BUILT TO LAST', slot='about.hero')+f'''
<section class="sec"><div class="wrap two">
<div class="prose speak" data-r>{sec_h("Who we are","A crew that lives on the water")}
<p>D.Will Marine LLC is a family-owned marine construction company based in Keystone Heights, Florida. We build custom docks, covered boat slips and boathouses, boat lifts, bulkheads, boardwalks and decks, and we rebuild the ones that have seen better days.</p>
<p>Our customers talk about the same things again and again: work that is precise and clean, crews that show up early and stay until it is done, and pricing that is fair. One customer had three docks built before ours and called this one the most precise work he had ever seen.</p>
<p>We take on the difficult jobs too: long boardwalks through swampy ground, tear-outs of several old docks at once and shorelines that other outfits pass on.</p></div>
<aside class="spec" data-r><p class="spec-h mono">COMPANY SHEET</p><dl class="facts"><dt>Company</dt><dd>{NAME}</dd><dt>Based in</dt><dd>{CITY}, {REGION} {ZIP}</dd><dt>License</dt><dd>Florida Certified General Contractor {LICENSE}</dd><dt>Ownership</dt><dd>Family owned</dd><dt>Estimates</dt><dd>Free</dd><dt>Phone</dt><dd><a href="tel:{TEL}">{PHONE}</a></dd><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></dl></aside>
</div></section>
<section class="sec why"><div class="wrap">{sec_h("How we work","Piling by piling",light=True)}<div class="bp"><div class="bp-stage" data-build>{build_elev()}</div><ol class="bsteps">{"".join(f'<li class="bs" data-step="{i+1}"><span class="bs-n mono">{n}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i,(n,t,d) in enumerate(STEPS))}</ol></div></div></section>
<section class="sec revs"><div class="wrap">{sec_h("Carved in the planks","In our customers' words")}<div class="planks">{plank_review(RV["bill"],0)}{plank_review(RV["michael"],1)}{plank_review(RV["josh"],2)}</div></div></section>
{cta_band("Let's build something that lasts.","Call for a free estimate.")}'''
    return page('about.html','About | Family-Owned Dock Builder in Keystone Heights | D.Will Marine',f'D.Will Marine LLC is a family-owned dock, boat lift and bulkhead builder in Keystone Heights, FL. Florida CGC {LICENSE}. Free estimates: {PHONE}.',body,'about.html',ld=[crumbs_ld([('Home','index.html'),('About','about.html')])])

def areas():
    secs=''
    photos=AREA_PHOTOS
    for i,a in enumerate(AREAS):
        pts=''.join(f'<li>{p}</li>' for p in a['pts'])
        secs+=f'''<article class="area" id="{a["id"]}" data-r><div class="ar-img">{img(photos[a["id"]],"","(max-width:900px) 100vw, 40vw", slot=f"areas.{a['id']}")}</div><div class="ar-tx"><p class="kick"><span class="screw" aria-hidden="true"></span>Home waters {i+1:02d}</p><h2>{a["name"]}</h2><p class="speak">{a["lead"]}</p><ul class="ticks dark">{pts}</ul><a class="btn plank sm" href="contact.html#build-sheet">Free estimate in {a["name"].split(" &")[0].split(",")[0]}</a></div></article>'''
    faqs=[('Do you build docks in Keystone Heights?',f'Yes. Keystone Heights is our home base. Call {PHONE} for a free estimate.'),
          ('Which counties do you serve?','We build across Clay, Bradford, Alachua and Putnam counties in North Florida.'),
          ('Do you work outside those counties?',f'Call us at {PHONE} and tell us where your waterfront is. We build on North Florida waterways and will let you know.')]
    mapsvg=area_map()
    body=phero('Home waters','Service area: North Florida lake country','Based in Keystone Heights, we build docks, lifts and bulkheads on the lakes, rivers and shorelines of Clay, Bradford, Alachua and Putnam counties.','f043',[('Home','index.html'),('Service area','areas.html')],tag='HOME WATERS', slot='areas.hero')+f'''
<section class="sec"><div class="wrap two map-two"><div data-r>{sec_h("Where we build","Four counties, one crew")}<p class="speak">Our crew works out of Keystone Heights, right in the middle of the lake country where Clay, Bradford, Alachua and Putnam counties meet. That puts the lakes around Keystone Heights, Starke, Hampton and Waldo within easy reach.</p>
<ul class="county-chips">{"".join(f'<li><a href="#{a["id"]}">{a["name"]}</a></li>' for a in AREAS)}</ul></div><figure class="amap" data-r>{mapsvg}<figcaption class="mono">Stylized map, approximate positions, not to scale</figcaption></figure></div></section>
<section class="sec areas-list"><div class="wrap">{secs}</div></section>
{faq_block(faqs,title='Service area questions')}
{cta_band("On the water in our area?","Call for a free estimate.")}'''
    ld=[crumbs_ld([('Home','index.html'),('Service area','areas.html')]),jsonld_faq(faqs)]
    return page('areas.html','Service Area | Docks in Keystone Heights, Starke, Waldo & Putnam | D.Will Marine',f'D.Will Marine builds docks, boat lifts and bulkheads in Keystone Heights, Starke, Hampton, Waldo and across Clay, Bradford, Alachua and Putnam counties, FL.',body,'areas.html',ld=ld)

def area_map():
    # approximate lat/lng -> viewBox (lng -82.3..-81.5, lat 29.45..30.05)
    def P(lat,lng): return ((lng+82.3)/0.8*800, (30.05-lat)/0.6*520)
    towns=[('Keystone Heights',29.786,-82.031,True),('Starke',29.944,-82.110,False),('Hampton',29.865,-82.135,False),('Waldo',29.790,-82.167,False),('Melrose',29.708,-82.050,False),('Palatka',29.648,-81.637,False)]
    towns=[t for t in towns if t[0] in TOWNS]
    lakes=[(29.80,-82.02,26,18),(29.74,-82.09,40,22),(29.97,-82.00,18,16),(29.83,-82.06,14,11),(29.88,-82.13,12,10)]
    lk=''.join(f'<ellipse class="am-lake" cx="{P(a,b)[0]:.0f}" cy="{P(a,b)[1]:.0f}" rx="{rx}" ry="{ry}"/>' for a,b,rx,ry in lakes)
    pins=''.join(f'<g class="am-pin{" home" if h else ""}" transform="translate({P(a,b)[0]:.0f},{P(a,b)[1]:.0f})"><circle r="{9 if h else 6}"/><text x="12" y="5">{n}</text></g>' for n,a,b,h in towns)
    river='M760 0 C 740 120 770 200 720 300 C 690 360 700 440 660 520'
    return f'''<svg viewBox="0 0 800 520" role="img" aria-label="Stylized map of the D.Will Marine service area around Keystone Heights, Starke, Hampton and Waldo">
<rect width="800" height="520" class="am-bg"/><path class="am-grid" d="{" ".join(f"M{x} 0V520" for x in range(0,801,80))} {" ".join(f"M0 {y}H800" for y in range(0,521,65))}"/>
<path class="am-river" d="{river}"/>{lk}
<path class="am-county" d="M90 130 L330 110 L520 140 L560 300 L420 470 L180 460 L110 320Z"/>
<text class="am-cl" x="420" y="120">BRADFORD</text><text class="am-cl" x="470" y="260">CLAY</text><text class="am-cl" x="80" y="300">ALACHUA</text><text class="am-cl" x="560" y="430">PUTNAM</text><text class="am-cl riv" x="690" y="200">ST. JOHNS R.</text>
<g class="am-ring"><circle cx="{P(29.786,-82.031)[0]:.0f}" cy="{P(29.786,-82.031)[1]:.0f}" r="90"/><circle cx="{P(29.786,-82.031)[0]:.0f}" cy="{P(29.786,-82.031)[1]:.0f}" r="170"/></g>{pins}</svg>'''

def faq_page():
    allf=list(FAQS_GENERAL)
    for s in SERVICES: allf+=s['faqs']
    groups=[('General',FAQS_GENERAL)]+[(s['name'],s['faqs']) for s in SERVICES]
    jump=''.join(f'<a href="#fq-{i}">{g}</a>' for i,(g,_) in enumerate(groups))
    sec=''
    for i,(g,fs) in enumerate(groups):
        items=''.join(f'<details class="qa"><summary><span>{esc(q)}</span><i aria-hidden="true"></i></summary><div class="speak"><p>{esc(a)}</p></div></details>' for q,a in fs)
        sec+=f'<div class="fq-g" id="fq-{i}"><h2>{g}</h2><div class="qas">{items}</div></div>'
    body=phero('Questions from the dock','Frequently asked questions','Straight answers about docks, boat lifts, bulkheads, estimates and where we build.','f072',[('Home','index.html'),('FAQ','faq.html')],tag='FAQ', slot='faq.hero')+f'''
<section class="sec"><div class="wrap narrow"><nav class="fq-jump mono" aria-label="FAQ sections">{jump}</nav>{sec}</div></section>
{cta_band("Still have a question?","Call us. We are happy to talk docks.")}'''
    return page('faq.html','Dock, Boat Lift & Bulkhead FAQ | D.Will Marine LLC','Answers about custom docks, boat lifts, bulkheads, seawalls, rebuilds, free estimates and the D.Will Marine service area in North Florida.',body,'',ld=[crumbs_ld([('Home','index.html'),('FAQ','faq.html')]),jsonld_faq(allf)])

def contact():
    types=[('docks-boathouses','New dock or boathouse'),('rebuilds-repairs','Rebuild, redeck or tear-out'),('boat-lifts','Boat lift'),('bulkheads-seawalls','Bulkhead or seawall'),('walkways-boardwalks','Walkway or boardwalk'),('custom','Custom build')]
    tch=''.join(f'<label class="rad"><input type="radio" name="type" value="{v}"{" checked" if i==0 else ""}><span>{t}</span></label>' for i,(v,t) in enumerate(types))
    parts=[('walk','Walkway out to the water'),('roof','Covered slip with metal roof'),('lift','Boat lift'),('upper','Upper deck and stairs'),('room','Enclosed or screened room'),('pav','Gazebo or pavilion'),('bulk','Bulkhead at the shoreline'),('nonwood','Non-wood walking surface')]
    pch=''.join(f'<label class="tog"><input type="checkbox" name="part" value="{v}" data-part="{v}"><span>{t}</span></label>' for v,t in parts)
    body=phero('Build sheet','Contact &amp; free estimate',f'Call {PHONE}, email us, or fill out the build sheet below. It writes the email for you.','f055',[('Home','index.html'),('Contact','contact.html')],tag='FREE ESTIMATE', slot='contact.hero')+f'''
<section class="sec contact-quick"><div class="wrap qc">
<a class="qcard" href="tel:{TEL}">{ICON["phone"]}<span class="mono">CALL</span><b>{PHONE}</b></a>
<a class="qcard" href="mailto:{EMAIL}">{ICON["mail"]}<span class="mono">EMAIL</span><b class="em">{EMAIL.replace("@","@<wbr>")}</b></a>
<a class="qcard" href="{FB}" target="_blank" rel="noopener">{ICON["fb"]}<span class="mono">FACEBOOK</span><b>D.Will Marine</b></a>
<a class="qcard" href="{GMAPS}" target="_blank" rel="noopener">{ICON["g"]}<span class="mono">GOOGLE</span><b>{RATING} ★ · {RCOUNT} reviews</b></a>
</div></section>
<section class="sec sheet-sec" id="build-sheet"><div class="wrap">{sec_h("Build sheet","Sketch your project","Pick what you want. The drawing updates as you go, and the sheet turns into an email to D.Will Marine. Nothing is sent until you hit send in your own email app.")}
<form class="sheet" data-sheet onsubmit="return false">
<div class="sh-draw"><svg viewBox="0 0 640 300" role="img" aria-label="Live sketch of your selected dock parts" class="sk">
<rect class="sk-sky" width="640" height="300"/><path class="sk-shore" d="M0 170 L120 170 L150 215 L0 215Z"/><rect class="sk-water" x="0" y="212" width="640" height="88"/>
<g data-show="bulk"><rect class="sk-bulk" x="112" y="160" width="14" height="80"/></g>
<g data-show="walk"><rect class="sk-deck" x="120" y="176" width="260" height="8"/>{"".join(f'<rect class="sk-pile" x="{140+i*60}" y="184" width="8" height="90"/>' for i in range(4))}</g>
<g class="sk-base"><rect class="sk-deck" x="370" y="176" width="250" height="8"/>{"".join(f'<rect class="sk-pile" x="{380+i*76}" y="184" width="9" height="96"/>' for i in range(4))}</g>
<g data-show="roof"><path class="sk-roof" d="M360 92 L495 62 L630 92 L630 100 L495 70 L360 100Z"/><rect class="sk-post" x="378" y="98" width="7" height="78"/><rect class="sk-post" x="608" y="98" width="7" height="78"/></g>
<g data-show="lift"><line class="sk-cable" x1="440" y1="100" x2="440" y2="196"/><line class="sk-cable" x1="560" y1="100" x2="560" y2="196"/><path class="sk-hull" d="M425 196 L575 196 L560 176 L440 176Z"/></g>
<g data-show="upper"><rect class="sk-deck" x="378" y="96" width="240" height="6"/><path class="sk-stair" d="M300 176 L378 102"/><path class="sk-rail" d="M380 84 H618"/></g>
<g data-show="room"><rect class="sk-room" x="520" y="120" width="94" height="56"/><path class="sk-screen" d="M530 126 v44 M548 126 v44 M566 126 v44 M584 126 v44 M602 126 v44"/></g>
<g data-show="pav"><path class="sk-pav" d="M200 150 L235 128 L270 150Z"/><rect class="sk-post" x="208" y="150" width="5" height="26"/><rect class="sk-post" x="257" y="150" width="5" height="26"/></g>
<g data-show="nonwood"><path class="sk-grate" d="M372 179 H618"/></g>
<text class="sk-lbl" x="12" y="24">YOUR BUILD SHEET</text><text class="sk-len" x="12" y="44" data-lenlbl>Length: not set</text>
</svg></div>
<div class="sh-form">
<fieldset><legend>1 · What are we building?</legend><div class="rads">{tch}</div></fieldset>
<fieldset><legend>2 · Add the parts you want</legend><div class="togs">{pch}</div></fieldset>
<fieldset><legend>3 · Your waterfront</legend><div class="grid2"><label>Type of water<select name="water"><option>Lake</option><option>River</option><option>Creek or canal</option><option>Not sure</option></select></label>
<label>Rough dock length (feet) <output data-lenout>40</output><input type="range" name="len" min="0" max="300" step="10" value="40"></label></div></fieldset>
<fieldset><legend>4 · About you</legend><div class="grid2"><label>Name<input name="name" autocomplete="name"></label><label>Phone<input name="phone" type="tel" autocomplete="tel"></label><label class="full">Town or lake<input name="where" placeholder="e.g. Keystone Heights"></label><label class="full">Anything else?<textarea name="msg" rows="3"></textarea></label></div></fieldset>
<div class="sh-out"><p class="mono">YOUR SHEET</p><pre data-summary></pre></div>
<div class="ctas"><a class="btn plank xl" data-mail href="mailto:{EMAIL}">{ic("mail")} Email this build sheet</a><a class="btn call xl" href="tel:{TEL}">{ic("phone")} Or call {PHONE}</a></div>
</div></form></div></section>
{faq_block(FAQS_GENERAL[:4],title='Before you call')}'''
    return page('contact.html',f'Contact & Free Estimate | D.Will Marine LLC | {PHONE}',f'Get a free estimate from D.Will Marine LLC for docks, boat lifts, boathouses and bulkheads in North Florida. Call {PHONE} or email.',body,'contact.html',ld=[crumbs_ld([('Home','index.html'),('Contact','contact.html')])])

def notfound():
    body=f'''<section class="nf"><div class="wrap nf-in"><svg class="nf-dock" viewBox="0 0 600 200" aria-hidden="true"><rect x="0" y="86" width="380" height="10" class="nf-d"/>{"".join(f'<rect x="{30+i*80}" y="96" width="12" height="90" class="nf-p"/>' for i in range(5))}<defs><linearGradient id="nfg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22a7bd" stop-opacity=".75"/><stop offset="1" stop-color="#0b2236" stop-opacity="0"/></linearGradient><linearGradient id="nfh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".12" stop-color="#fff"/><stop offset=".88" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="nfm"><rect width="600" height="200" fill="url(#nfh)"/></mask></defs><path d="M0 124 Q25 116 50 124 Q75 132 100 124 Q125 116 150 124 Q175 132 200 124 Q225 116 250 124 Q275 132 300 124 Q325 116 350 124 Q375 132 400 124 Q425 116 450 124 Q475 132 500 124 Q525 116 550 124 Q575 132 600 124 L600 200 L0 200Z" fill="url(#nfg)" mask="url(#nfm)"/><rect x="388" y="88" width="10" height="8" class="nf-d" transform="rotate(14 393 92)"/></svg>
<p class="kick light"><span class="screw" aria-hidden="true"></span>404 · End of the dock</p><h1>This walkway stops here.</h1><p class="lead">The page you were looking for is not on this dock. Head back to shore and try again.</p>
<div class="ctas"><a class="btn plank xl" href="index.html">Back to shore</a><a class="btn call xl" href="tel:{TEL}">{ic("phone")} Call {PHONE}</a></div></div></section>'''
    return page('404.html','Page not found | D.Will Marine LLC','This page is not on the dock. Head back to the D.Will Marine homepage.',body,'',speak=False)
