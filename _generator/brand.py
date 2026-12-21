"""D.Will Marine logo system: rebuilt from their own mark (gold D.WILL, navy MARINE LLC, Florida silhouette with waves)."""
import json, math, os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import cairosvg
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'assets','brand'); os.makedirs(OUT,exist_ok=True)
G='/usr/share/fonts/truetype/sand-box/google/'
if not os.path.isfile(G+'Anton/Anton-Regular.ttf'):
    G='/tmp/fonts/'
NAVY='#0b2236'; INK='#07182a'; GOLD='#e8a838'; TEAL='#22a7bd'; CREAM='#f7f1e6'; ORANGE='#f26b1d'
_f={}
def font(name):
    if name not in _f:
        if name=='anton': _f[name]=TTFont(G+'Anton/Anton-Regular.ttf')
        else: _f[name]=instancer.instantiateVariableFont(TTFont(G+'Figtree/Figtree-VariableFont_wght.ttf'),{'wght':800})
    return _f[name]
def text_path(txt,fn,size,x=0,y=0,track=0,width=None):
    f=font(fn); gs=f.getGlyphSet(); cmap=f.getBestCmap(); s=size/f['head'].unitsPerEm; hm=f['hmtx']
    names=[cmap[ord(c)] for c in txt]; nat=sum(hm[n][0] for n in names)*s+track*(len(names)-1)
    if width: track=track+(width-nat)/max(1,len(names)-1); nat=width
    pen=SVGPathPen(gs); cx=x
    for n in names:
        gs[n].draw(TransformPen(pen,(s,0,0,-s,cx,y))); cx+=hm[n][0]*s+track
    return pen.getCommands(), nat
def _fl():
    d=json.load(open('/tmp/us-states.json'))
    g=[f for f in d['features'] if f['properties']['name']=='Florida'][0]['geometry']['coordinates'][0]
    pts=[(lo*math.cos(math.radians(28.5)),-la) for lo,la in g]
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; mx,my=min(xs),min(ys); W=max(xs)-mx; H=max(ys)-my
    return [((x-mx)/W,(y-my)/H) for x,y in pts], W/H
FL,FLR=_fl()
def fl_path(x,y,w):
    h=w/FLR; p=[(x+a*w,y+b*h) for a,b in FL]
    s=f'M{(p[0][0]+p[1][0])/2:.1f},{(p[0][1]+p[1][1])/2:.1f}'
    for i in range(1,len(p)):
        a=p[i]; b=p[(i+1)%len(p)]; s+=f'Q{a[0]:.1f},{a[1]:.1f} {(a[0]+b[0])/2:.1f},{(a[1]+b[1])/2:.1f}'
    return s+'Z', h
def wave(x,y,w,amp,n=3):
    seg=w/n; s=f'M{x:.1f},{y:.1f}'
    for i in range(n):
        x0=x+i*seg; s+=f' C{x0+seg*.25:.1f},{y-amp:.1f} {x0+seg*.75:.1f},{y+amp:.1f} {x0+seg:.1f},{y:.1f}'
    return s
def emblem(x=0,y=0,w=200,fill=NAVY,uid='e',mono=None):
    """Florida silhouette + three dock pilings rising from two waves across the peninsula."""
    d,h=fl_path(x,y,w); cid=f'fl-{uid}'
    wy=y+h*0.60
    waves=(f'<path d="{wave(x+w*0.30,wy,w*0.75,w*0.035)}" fill="none" stroke="{mono or TEAL}" stroke-width="{w*0.05:.1f}" stroke-linecap="round"/>'
           f'<path d="{wave(x+w*0.30,wy+w*0.085,w*0.75,w*0.035)}" fill="none" stroke="{mono or GOLD}" stroke-width="{w*0.04:.1f}" stroke-linecap="round"/>')
    knock = CREAM if fill!=CREAM else NAVY
    return f'<clipPath id="{cid}"><path d="{d}"/></clipPath><path d="{d}" fill="{mono or fill}"/><g clip-path="url(#{cid})">{waves if not mono else ""}</g>', h
def lockup_h(dark=True, uid='h', mono=None):
    fill=CREAM if dark else NAVY
    em,eh=emblem(0,4,120,fill,uid,mono)
    t1,w1=text_path('D.WILL','anton',78,140,86)
    t2,w2=text_path('MARINE LLC','fig',23.5,142,120,width=w1-2)
    W=140+w1+6; H=max(eh+8,132)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}"><title>D.Will Marine LLC</title>{em}<path d="{t1}" fill="{mono or GOLD}"/><path d="{t2}" fill="{mono or (CREAM if dark else NAVY)}"/></svg>'
def lockup_stack(dark=True, uid='s'):
    fill=CREAM if dark else NAVY
    t1,w1=text_path('D.WILL','anton',96,0,0)
    em,eh=emblem((w1-170)/2,0,170,fill,uid)
    t1,_=text_path('D.WILL','anton',96,0,eh+104)
    t2,_=text_path('MARINE LLC','fig',29,2,eh+146,width=w1-4)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 -8 {w1+16:.0f} {eh+166:.0f}"><title>D.Will Marine LLC</title>{em}<path d="{t1}" fill="{GOLD}"/><path d="{t2}" fill="{CREAM if dark else NAVY}"/></svg>'
def fav_svg():
    d,h=fl_path(18,0,164); off=(200-h)/2; d,h=fl_path(18,off,164)
    wy=off+h*0.6
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect width="200" height="200" rx="42" fill="{NAVY}"/>'
            f'<clipPath id="fc"><path d="{d}"/></clipPath><path d="{d}" fill="{CREAM}" stroke="{CREAM}" stroke-width="6" stroke-linejoin="round"/>'
            f'<g clip-path="url(#fc)"><path d="{wave(60,wy,140,9)}" fill="none" stroke="{TEAL}" stroke-width="13" stroke-linecap="round"/><path d="{wave(60,wy+19,140,9)}" fill="none" stroke="{GOLD}" stroke-width="10" stroke-linecap="round"/></g></svg>')
def emblem_svg():
    em,eh=emblem(0,0,200,CREAM,'em'); return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 208 {eh+8:.0f}">{em}</svg>'
def mark_inline(uid, dark=True):
    """Inline header/footer logo (unique clip id per use)."""
    return lockup_h(dark, uid).replace('<svg ','<svg class="logo-svg" role="img" aria-label="D.Will Marine LLC" ',1)
def build():
    F={'logo-h-dark.svg':lockup_h(True,'hd'),'logo-h-light.svg':lockup_h(False,'hl'),'logo-h-white.svg':lockup_h(True,'hw','#ffffff'),
       'logo-stack-dark.svg':lockup_stack(True,'sd'),'logo-stack-light.svg':lockup_stack(False,'sl'),'emblem.svg':emblem_svg(),'favicon.svg':fav_svg()}
    for k,v in F.items(): open(os.path.join(OUT,k),'w').write(v)
    for s in (16,32,48,180,192,512):
        cairosvg.svg2png(bytestring=F['favicon.svg'].encode(),write_to=os.path.join(OUT,f'fav-{s}.png'),output_width=s,output_height=s)
    from PIL import Image
    Image.open(os.path.join(OUT,'fav-48.png')).save(os.path.join(OUT,'favicon.ico'),sizes=[(16,16),(32,32),(48,48)])
    for k in ('logo-h-dark','logo-h-light','logo-stack-dark','logo-stack-light'):
        cairosvg.svg2png(bytestring=F[k+'.svg'].encode(),write_to=os.path.join(OUT,k+'.png'),output_width=900)
    return F
if __name__=='__main__': build(); print('ok')
