"""Curated photo list -> responsive WebP (800/1600) + photos.json. Sources: f### = D.Will Marine Facebook Photos tab, g## = Google Business Profile, p01 = Facebook profile photo."""
import json, os
from PIL import Image, ImageOps
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(D)
OUT=os.path.join(D,'assets','img'); os.makedirs(OUT,exist_ok=True)
# key: (category, alt)
P={
# covered docks & boathouses
'f003':('covered','Covered boat slip with a metal roof at the end of a new dock on open lake water'),
'f013':('covered','Pressure-treated covered boathouse frame with heavy timber posts over the water'),
'f015':('covered','Under the roof of a new covered dock looking out over a calm lake at sunset'),
'f017':('covered','Two-level covered dock with metal roofs and a walkway out to open water'),
'f031':('covered','Hip-roof boathouse ceiling with exposed rafters and metal roofing over a new deck'),
'f034':('covered','Covered dock platform with a walkway leading back through the trees to shore'),
'f040':('covered','Dark metal roof boathouse at the end of a fresh pine walkway under blue sky'),
'f041':('covered','Wide covered platform with the walkway continuing out past the boathouse'),
'f051':('covered','Boathouse with a white metal hip roof and steps down from the walkway to the water'),
'f052':('covered','Long gray walkway leading to a covered boat slip on a wide lake'),
'f053':('covered','Covered boat slip with a hip roof standing over clear shallow lake water'),
'f054':('covered','Red metal roof boathouse beside a wooden walkway and lakeside grass'),
'f055':('covered','Covered dock with a dark roof and wood deck over the water on a clear day'),
'f071':('covered','Rain-wet deck under a new covered boathouse looking out over the lake'),
'f073':('covered','Covered boathouse with rope rail walkway on gray morning water'),
'f085':('covered','Covered boathouse with railings at the end of a long dock at dusk'),
'f091':('covered','Boathouse with a metal roof and open slips on dark river water under oaks'),
'f092':('covered','Large open deck with a covered boathouse on dark tannic water'),
'f093':('covered','Pine walkway with pilings leading to a dark-roof boathouse under moss-draped oaks'),
'f095':('covered','Covered slip with boat lift beside a new wood dock on a cloudy day'),
'g07':('covered','Covered dock with a metal roof in front of a white lakefront house and palms'),
'g08':('covered','New wood dock deck with a covered slip under live oaks'),
'f044':('covered','Enclosed boathouse with gray composite decking and a gabled roof'),
'f045':('covered','Waterfront boathouse with an enclosed room standing over the water'),
'f046':('covered','Boathouse with an enclosed room and wraparound deck on a sunny lake'),
'f047':('covered','Gray composite deck around the enclosed room of a new boathouse'),
'f050':('covered','Boathouse with an enclosed room and stairs seen from the shoreline'),
# boat lifts & slips
'f002':('lifts','Inside a covered slip: lift cradle bunks hanging over the water'),
'f012':('lifts','Boat raised on a lift inside a new covered slip'),
'f083':('lifts','Boat lift cradle in an empty covered slip, seen from the walkway'),
'f084':('lifts','Covered slip with lift beams and cables over clear water'),
'f089':('lifts','Covered slip and lift on a lake dock with a deck alongside'),
'f094':('lifts','Lift cradle and bunks in the slip of a new covered dock'),
'f096':('lifts','Covered slip with lift equipment and a wood walkway beside it'),
'g01':('lifts','Walkway between two covered boat slips with lift cradles'),
'g03':('lifts','Lift cradle bunks in a covered slip next to a wood dock'),
'g04':('lifts','Covered lift with a metal roof, jet skis and a grated non-wood walkway'),
'g06':('lifts','View from under a covered slip toward a lakefront lawn and house'),
# walkways & boardwalks
'f032':('walk','Pine boardwalk winding through a shaded Florida hammock'),
'f033':('walk','Long dock across lily pads to a covered boathouse'),
'f035':('walk','Elevated boardwalk curving through palmettos and swamp'),
'f036':('walk','New boardwalk crossing low wetland ground into the woods'),
'f037':('walk','Straight pine boardwalk running through dense woods'),
'f038':('walk','Boardwalk path through tall trees to the water'),
'f042':('walk','Long new dock running straight out over dark water'),
'f043':('walk','Long dock reaching out past cypress trees and Spanish moss'),
'f072':('walk','Walkway with rope rail on posts stretching out over gray water'),
'f074':('walk','Rain-darkened walkway with rope rail out to the lake'),
'f086':('walk','Walkway with wood railings from a sandy shore out to a lift'),
'g10':('walk','Dock across lily pads to a covered slip on a bright lake'),
'f018':('walk','Pilings and stair landing where a new walkway meets the water'),
'f066':('walk','Wood walkway leading from a new bulkhead out over the water'),
# pavilions, decks & stairs
'f057':('deck','Brick path leading to a dock walkway and gazebo by the lake'),
'f058':('deck','Railed walkway out to a gazebo on a green lake'),
'f059':('deck','Railed dock and gazebo seen from the shoreline'),
'f060':('deck','Inside the railed walkway approaching a lakeside gazebo'),
'f061':('deck','Gazebo with benches and railings over the water'),
'f062':('deck','Long railed dock with a white-roof gazebo on a lake'),
'f010':('deck','Upper deck stairs and landing on a new covered dock'),
'f011':('deck','Covered dock with stairs up to an upper deck on a lakefront lawn'),
'f014':('build','Work barge with a crane setting pilings along a palm-lined canal'),
# bulkheads & seawalls
'f007':('bulk','New bulkhead cap running straight along the shoreline'),
'f008':('bulk','Finished bulkhead holding a curved lakefront yard'),
'f027':('bulk','New bulkhead and backfill with a dock running out beside it'),
'f028':('bulk','Seawall along the shore behind a new walkway and dock'),
'f063':('bulk','Freshly built bulkhead with clean sand backfill along a canal'),
'f064':('bulk','Corner of a new bulkhead with sand backfill and steps'),
'f065':('bulk','Sand-filled yard behind a new bulkhead wall'),
'f067':('bulk','Long new bulkhead with level sand backfill'),
'f068':('bulk','Finished bulkhead behind water plants along a lakeshore'),
'f069':('bulk','Bulkhead and walkway along a wooded shoreline'),
'f082':('bulk','Long bulkhead and dock along a lakefront yard'),
'f081':('walk','Long dock running out from a sandy shoreline under Spanish moss'),
# on the build
'f004':('build','Boathouse roof framing going up over a new dock'),
'f005':('build','Rafters set on a new covered dock before the roof goes on'),
'f006':('build','Roof framing casting shadows across a new deck'),
'f016':('build','Framing an upper deck and stairs on a covered dock'),
'f056':('build','Looking up at the framing of a hip-roof boathouse'),
'g02':('build','Crew on the work barge setting pilings in the lake'),
'f029':('build','Metal roof panels staged on a new covered dock'),
'f030':('build','Roofing panels staged beside a new walkway and boathouse'),
# brand photo
'p01':('covered','Screened boathouse with a metal roof beneath a moss-draped cypress on the lake'),
}
CROP={'f081':(0,130,None,None)}
def src_path(k):
    if k=='p01': return os.path.join(R,'src_raw','fb_profile.jpg')
    return os.path.join(R,'work','clean',k+'.jpg')
def run():
    meta={}
    for k,(cat,alt) in P.items():
        im=Image.open(src_path(k)); im=ImageOps.exif_transpose(im).convert('RGB')
        if k in CROP:
            l,t,r,b=CROP[k]; im=im.crop((l,t,r or im.width,b or im.height))
        w,h=im.size; sizes=[]; tws=[]
        for s in (800,1600):
            tw=min(s,w)
            if tws and tw==tws[-1]: continue
            th=round(h*tw/w); x=im.resize((tw,th),Image.LANCZOS) if tw<w else im
            x.save(os.path.join(OUT,f'{k}-{s}.webp'),'WEBP',quality=80,method=5)
            sizes.append(s); tws.append(tw)
        meta[k]={'cat':cat,'alt':alt,'w':w,'h':h,'sizes':sizes,'tw':tws,'src':'google' if k.startswith('g') else 'facebook'}
    json.dump(meta,open(os.path.join(D,'photos.json'),'w'),indent=1)
    print(len(meta),'photos')
if __name__=='__main__': run()
