# -*- coding: utf-8 -*-
import os, re, shutil, sys, json
import pages as P
from core import PREVIEW, BASE, PH, REPO
from data import *
from slots import catalog
import admin as ADMIN
try:
    import brand
except Exception:
    brand = None
D=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(D,'site-preview' if PREVIEW else 'site')
def fix_rel(html, depth):
    if depth==0: return html
    pre='../'*depth
    def rp(m):
        attr,q,u=m.group(1),m.group(2),m.group(3)
        if re.match(r'(https?:|#|mailto:|tel:|sms:|data:|\.\./|/)',u): return m.group(0)
        return f'{attr}={q}{pre}{u}'
    html=re.sub(r'\b(href|src|data-full)=(["\'])([^"\']*)',lambda m: rp(m)+'',html)
    html=re.sub(r'srcset="([^"]*)"',lambda m:'srcset="'+', '.join((pre+x.strip()) if not x.strip().startswith(('http','../')) else x.strip() for x in m.group(1).split(','))+'"',html)
    return html
def main():
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT+'/services'); 
    try:
        if brand: brand.build()
        else: print('brand.build skipped: brand module unavailable')
    except Exception as e:
        print('brand.build skipped:', e)
    img_src=os.path.join(D,'assets','img')
    brand_src=os.path.join(D,'assets','brand')
    docs=os.path.join(D,'..','docs')
    if not os.path.isdir(img_src): img_src=os.path.join(docs,'img')
    if not os.path.isdir(brand_src): brand_src=os.path.join(docs,'brand')
    shutil.copytree(img_src,OUT+'/img')
    shutil.copytree(brand_src,OUT+'/brand')
    shutil.copy(os.path.join(D,'src','styles.css'),OUT); shutil.copy(os.path.join(D,'src','script.js'),OUT)
    shutil.copy(os.path.join(D,'src','photo-store.js'),OUT); shutil.copy(os.path.join(D,'src','photo-runtime.js'),OUT)
    files={'index.html':P.home(),'services.html':P.services_hub(),'gallery.html':P.gallery(),'reviews.html':P.reviews(),'about.html':P.about(),'areas.html':P.areas(),'faq.html':P.faq_page(),'contact.html':P.contact(),'404.html':P.notfound()}
    for s in SERVICES: files[f'services/{s["slug"]}.html']=P.service_page(s)
    for path,h in files.items():
        depth=path.count('/')
        if path=='404.html':
            root=f'/{REPO}-preview/' if PREVIEW else f'/{REPO}/'
            h=re.sub(r'\b(href|src)="(?!https?:|#|mailto:|tel:|/)([^"]*)"',lambda m:f'{m.group(1)}="{root}{m.group(2)}"',h)
            h=re.sub(r'srcset="([^"]*)"',lambda m:'srcset="'+', '.join(root+x.strip() for x in m.group(1).split(','))+'"',h)
        else: h=fix_rel(h,depth)
        open(os.path.join(OUT,path),'w').write(h)
    os.makedirs(OUT+'/admin', exist_ok=True)
    open(os.path.join(OUT,'admin','index.html'),'w').write(ADMIN.admin_page())
    open(os.path.join(OUT,'admin.html'),'w').write(ADMIN.admin_redirect())
    shutil.copy(os.path.join(D,'src','admin.css'), os.path.join(OUT,'admin','admin.css'))
    shutil.copy(os.path.join(D,'src','admin.js'), os.path.join(OUT,'admin','admin.js'))
    shutil.copy(os.path.join(D,'src','admin-gate.js'), os.path.join(OUT,'admin','admin-gate.js'))
    json.dump(catalog(), open(os.path.join(OUT,'photos-manifest.json'),'w'), indent=1)
    ov=os.path.join(docs,'photo-overrides.json')
    if os.path.isfile(ov): shutil.copy(ov, os.path.join(OUT,'photo-overrides.json'))
    else: open(os.path.join(OUT,'photo-overrides.json'),'w').write('{"version":1,"slots":{},"lists":{}}\n')
    uploads=os.path.join(docs,'img','uploads')
    if os.path.isdir(uploads): shutil.copytree(uploads, os.path.join(OUT,'img','uploads'), dirs_exist_ok=True)
    # sitemap / robots / llms
    urls=[p for p in files if p!='404.html']
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if u=="index.html" else u}</loc><lastmod>2026-12-08</lastmod><priority>{"1.0" if u=="index.html" else ("0.8" if u.startswith("services") else "0.6")}</priority></url>' for u in urls)+'</urlset>\n'
    open(OUT+'/sitemap.xml','w').write(sm)
    open(OUT+'/robots.txt','w').write('User-agent: *\nDisallow: /\n' if PREVIEW else f'User-agent: *\nAllow: /\nDisallow: /{REPO}/admin\nDisallow: /{REPO}/admin/\nDisallow: /{REPO}/admin.html\nSitemap: {BASE}sitemap.xml\n')
    llms=f'''# {NAME}

> {INTRO} {FLYER}

- Phone: {PHONE}
- Email: {EMAIL}
- Based in: {CITY}, {REGION} {ZIP} (service-area business, no storefront)
- Serves: {", ".join(COUNTIES)}, Florida (Keystone Heights, Starke, Hampton, Waldo and surrounding lakes and shorelines)
- Florida Certified General Contractor license: {LICENSE}
- Google rating: {RATING} from {RCOUNT} reviews
- Free estimates. Family owned.
- Facebook: {FB}
- Google Maps: {GMAPS}

## Services
''' + ''.join(f'- [{s["name"]}]({BASE}services/{s["slug"]}.html): {s["tag"]}\n' for s in SERVICES) + f'''
## Pages
- [Home]({BASE})
- [Services]({BASE}services.html)
- [Gallery: {len(PH)} project photos]({BASE}gallery.html)
- [Reviews]({BASE}reviews.html)
- [Service area]({BASE}areas.html)
- [About]({BASE}about.html)
- [FAQ]({BASE}faq.html)
- [Contact and free estimate]({BASE}contact.html)

## FAQ
''' + ''.join(f'- Q: {q}\n  A: {a}\n' for q,a in FAQS_GENERAL)
    open(OUT+'/llms.txt','w').write(llms)
    # OG image
    og_src=os.path.join(D,'..','work','clean','f040.jpg')
    og_fallback=os.path.join(docs,'brand','og.jpg')
    try:
        from PIL import Image, ImageDraw
        import cairosvg, io
        im=Image.open(og_src).convert('RGB')
        W,Hh=1200,630; r=max(W/im.width,Hh/im.height); im=im.resize((int(im.width*r),int(im.height*r))); t=(im.height-Hh)//2; im=im.crop((0,int(t*0.7),W,int(t*0.7)+Hh))
        ov=Image.new('RGBA',(W,Hh)); d=ImageDraw.Draw(ov)
        for x in range(W): d.line([(x,0),(x,Hh)],fill=(11,34,54,int(235*max(0,1-x/760))))
        im=Image.alpha_composite(im.convert('RGBA'),ov)
        lg=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=open(OUT+'/brand/logo-h-dark.svg').read().encode(),output_width=520))).convert('RGBA')
        im.alpha_composite(lg,(60,190)); im.convert('RGB').save(OUT+'/brand/og.jpg',quality=86)
    except Exception as e:
        print('og image fallback:', e)
        if os.path.isfile(og_fallback): shutil.copy(og_fallback, os.path.join(OUT,'brand','og.jpg'))
    if not PREVIEW: open(OUT+'/.nojekyll','w').write('')
    check(files)
    print('built',len(files),'pages ->',OUT)
def check(files):
    bad=[]
    hedge=re.compile(r'per their|from their site|their website|according to|please confirm|call to confirm|unconfirmed|as listed|dwillmarineconstruction\.com',re.I)
    for p in files:
        h=open(os.path.join(OUT,p)).read()
        body=re.sub(r'<script.*?</script>','',h,flags=re.S)
        if hedge.search(body): bad.append((p,'hedge',hedge.search(body).group(0)))
        if re.search(r'\{[A-Z_]+\}',body): bad.append((p,'placeholder'))
        ids=re.findall(r'\sid="([^"]+)"',h); dup={i for i in ids if ids.count(i)>1}
        if dup: bad.append((p,'dup ids',dup))
        if PREVIEW and 'noindex' not in h: bad.append((p,'missing noindex'))
        if not PREVIEW and 'noindex' in h: bad.append((p,'noindex in live'))
        if '-preview' in ''.join(re.findall(r'<link rel="canonical"[^>]*>',h)): bad.append((p,'preview canonical'))
        for m in re.findall(r'(?:href|src)="([^"#?]+)',h):
            if m.startswith(('http','mailto','tel','sms','data','/')): continue
            if not os.path.exists(os.path.normpath(os.path.join(OUT,os.path.dirname(p),m))): bad.append((p,'missing',m))
        if re.search(r'Ranchet|7730|James|Williams|Taylor|Gary',re.sub(r'<blockquote.*?</blockquote>','',body,flags=re.S)): bad.append((p,'banned name/address'))
    for extra in ('admin/index.html','admin.html'):
        h=open(os.path.join(OUT,extra)).read()
        if 'noindex' not in h: bad.append((extra,'missing noindex'))
        for m in re.findall(r'(?:href|src)="([^"#?]+)',h):
            if m.startswith(('http','mailto','tel','sms','data','/')): continue
            if not os.path.exists(os.path.normpath(os.path.join(OUT,os.path.dirname(extra),m))): bad.append((extra,'missing',m))
    gate=os.path.join(OUT,'admin','admin-gate.js')
    if not os.path.isfile(gate): bad.append(('admin/admin-gate.js','missing'))
    else:
        g=open(gate).read()
        if 'ecc5b3c33593e0ccd9e57a50b0c384a6a5f32401590dd5d6329b09db5950cb29' not in g: bad.append(('admin/admin-gate.js','missing digest'))
        if "crypto.subtle.digest('SHA-256'" not in g: bad.append(('admin/admin-gate.js','missing subtle digest'))
        if 'sha256Fallback' not in g: bad.append(('admin/admin-gate.js','missing fallback'))
        if 'sessionStorage' not in g: bad.append(('admin/admin-gate.js','missing sessionStorage'))
    allt=' '.join(open(os.path.join(OUT,p)).read() for p in files)
    for s in SERVICE_LIST:
        if s.split(' &')[0].lower().rstrip('s') not in allt.lower(): bad.append(('site','service missing',s))
    if bad:
        for b in bad[:40]: print('CHECK FAIL',b)
        sys.exit(1)
if __name__=='__main__': main()
