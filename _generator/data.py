# -*- coding: utf-8 -*-
NAME='D.Will Marine LLC'; SHORT='D.Will Marine'
PHONE='(904) 536-1493'; TEL='+19045361493'
EMAIL='D.will.marineconstruction@gmail.com'
CITY='Keystone Heights'; REGION='FL'; ZIP='32656'
LICENSE='CGC1535302'
FB='https://www.facebook.com/daniel.will44'
GMAPS='https://maps.google.com/?cid=15746084883178266579'
GREVIEWS='https://search.google.com/local/reviews?placeid=' # not used (no place id); link to maps instead
RATING='5.0'; RCOUNT=13
TAGLINE='Custom docks, boat lifts and bulkheads built to last on North Florida waterways.'
INTRO='We specialize in custom built docks that are built to last. From boat lifts to bulkheads, we do it all on the water.'
FLYER='Custom boat lifts and covered docks built for North Florida waterways. Family owned, built to last.'
SERVICE_LIST=['Docks','Covered docks & boathouses','Boat lifts','Bulkheads & seawalls','Decks','Custom builds','Rebuilds','Tear-outs']
COUNTIES=['Clay County','Bradford County','Alachua County','Putnam County']
TOWNS=['Keystone Heights','Starke','Hampton','Waldo']
SAMEAS=[FB,GMAPS]

REVIEWS=[
 dict(id='walter',name='Walter Drane',src='Google review',text='Dan and his team are great.... Dock went up fast... some of the most precise work I\'ve ever seen... I\'ve had 3 docks built before and now as "perfect" as this dock... Meticulous and lovely work. They are great to work with ... Pricing was reasonable (hey! docks are expensive, but they were extremely competitive). EXCELLENT!!!',tags=['docks']),
 dict(id='stuart',name='Stuart LaHaise',src='Google review',text='Highly skilled team that built the exact dock I wanted with non wood walking surface and metal roof!\nBravo D Will!\nI\'m thinking about replacing the bulkhead with them also!',tags=['docks','covered']),
 dict(id='william',name='William Beck II',src='Google review',text='Dan is really good to work with and highly recommend if your considering dock or bulkhead work. Started the job early and worked straight through until completed, only two rain days were they not able to work. Started on November 3 and completed the demolition of our old dock and built the new replacement with both a covered and open boat slips with two Tide Tamer lifts on November 30, 2026. Now contracted for a bulkhead for spring of 2027. Looking forward to getting electric to the dock and some lighting installed under a separate contract with my electrician. Highly recommend D.Will Marine LLC.',tags=['lifts','rebuild','docks']),
 dict(id='matt',name='MATT Comerford',src='Google review',text='These guys are the best.  I had a difficult job that other outfits were not interested in taking on but D.Will got it done beautifully.  Im really happy with the finished product and highly recommend.',tags=['docks','walk']),
 dict(id='ben',name='Ben Sparacin',src='Google review',text='Highly recommend, very thankful for the work! Two projects installed, covered boat lift and a sea wall replacement, both done with quality materials and workmanship.',tags=['lifts','bulk']),
 dict(id='john',name='John Watt',src='Google review',text='Redecked my dock and did repairs on my bulkhead.  Got on it quickly and did an excellent job.  Good and responsible workers who cared about the quality of their work.  Highly recommended!  Very fair cost also.',tags=['rebuild','bulk']),
 dict(id='david',name='David Bauer',src='Google review',text='Dan and his crew did a great job installing the pilings and stringers for my new dock. I was able to install the custom decking and boathouse pretty quickly and I\u2019m very happy with the result. Thanks Dan',tags=['docks','walk']),
 dict(id='bill',name='Bill Scaife',src='Google review',text='First of all, Daniel and his crew are extremely professional. They are hard workers who understand a clients vision and help bring it to pass. I found D Will Marine to be extremely cost competitive as well.\nI would definitely recommend',tags=['docks']),
 dict(id='josh',name='josh davis',src='Google review',text='1 Clear and easy to communicate with.\n2 Excellent quality\n3 Timely work performance\n4 Fair pricing, flexibility in planning options\n5 Overall outstanding job, I would recommend highly without reservation.',tags=['docks']),
 dict(id='jsmith',name='J Smith',src='Google review',text='We couldn\'t be happier with our newly remodeled deck with roof! After years of little use, we are now enjoying this space daily. D. Will Marine\u2019s craftsmanship and attention to detail really show.',tags=['rebuild','deck']),
 dict(id='michael',name='Michael Andrews',src='Facebook',text='Daniel and his team were here every single morning at 6:50 to start at 7:00 am\nThey were always professional and polite...\nWe had the guys completely disassembled 3 old docks we had and assembled 2 new docks a\n8-30 feet at our rental house and a 8-40 feet at our guest vrbo cabin rental log cabin here on the lake ..\nWould highly recommended these men',tags=['rebuild','docks']),
]
RV={r['id']:r for r in REVIEWS}
GOOGLE_REVIEWS=[r for r in REVIEWS if r['src']=='Google review']

CATS=[('all','All work'),('covered','Covered docks & boathouses'),('lifts','Boat lifts & slips'),('walk','Walkways & boardwalks'),('deck','Pavilions, decks & stairs'),('bulk','Bulkheads & seawalls'),('build','On the build')]

SERVICES=[
 dict(slug='docks-boathouses',n='01',name='Docks & Boathouses',short='Docks & boathouses',icon='roof',photo='f040',hero='f093',cat='covered',
  tag='Custom docks, covered slips and boathouses with metal roofs, upper decks and stairs.',
  lead='A dock is the front porch of a waterfront home. We build custom docks from the pilings up: open platforms, covered boat slips, boathouses with metal roofs, upper decks with stairs and enclosed rooms over the water.',
  body=['Every dock starts with pilings set to suit your water and your shoreline, then stringers, framing and decking, then the roof and lift if you want them. You choose the layout: a single covered slip, covered and open slips side by side, a wide platform for fishing and sunsets, or a two-level boathouse with stairs to an upper deck.',
        'Decking can be pressure-treated pine or a non-wood walking surface, and roofs are metal. We also build gazebo-style pavilions with benches and railings at the end of the walk.'],
  incl=['Pilings, stringers and framing','Open docks and fishing platforms','Covered boat slips (single or double)','Boathouses with metal roofs','Upper decks and stairs','Enclosed and screened rooms over the water','Gazebos and pavilions with benches and railings','Wood or non-wood walking surfaces','Railings, rope rails and finger piers'],
  fits=['You are building on a lot that has never had a dock','Your old dock is tired and you want a bigger, covered layout','You want shade and storage over your boat','You want a place on the water to sit, fish and watch the sunset'],
  faqs=[('Can you build a dock with a non-wood walking surface?','Yes. We have built docks with a non-wood walking surface and a metal roof, and we can talk through decking options at your free estimate.'),
        ('Do you build covered boat slips and boathouses?','Yes. Covered slips and boathouses with metal roofs are some of our most requested builds, including two-level boathouses with stairs to an upper deck.'),
        ('Can you add a boat lift to a new covered dock?','Yes. Covered slips are often built with a boat lift in place, and we install lifts on new and existing docks.'),
        ('Do you build gazebos or pavilions on the water?','Yes. We build gazebo-style pavilions with benches and railings at the end of a railed walkway.')],
  reviews=['walter','stuart','david']),
 dict(slug='boat-lifts',n='02',name='Boat Lifts',short='Boat lifts',icon='lift',photo='f094',hero='f083',cat='lifts',
  tag='Covered boat lifts installed in new and existing slips.',
  lead='Protect your boat. Elevate your waterfront. We install boat lifts in covered and open slips, on new docks and on docks we rebuild, so your boat sits up out of the water and ready to go.',
  body=['A lift keeps your hull out of the water between trips, which means less growth to clean and less wear. We size the slip and the lift together, set the beams and cables under the roof, and build the walkway and finger pier so getting on and off is easy.',
        'On a recent rebuild we demolished the old dock and built a new one with both a covered and an open boat slip, each fitted with a Tide Tamer lift.'],
  incl=['Boat lifts for covered and open slips','Lifts built into new covered docks','Lifts added to existing slips','Lift beams and cables set under the roof','Walkways and finger piers beside the slip','Covered slip roofs in metal'],
  fits=['You are tired of cleaning your hull','You are building a new covered slip','Your current slip has no lift','You want a second slip with its own lift'],
  faqs=[('Do you install boat lifts on docks you did not build?','Yes. We add lifts to existing slips as well as building them into new docks.'),
        ('What lifts have you installed?','Our recent work includes covered boat lifts and a new dock with two Tide Tamer lifts, one in a covered slip and one in an open slip.'),
        ('Can a lift go under a covered roof?','Yes. Covered boat lifts are one of our specialties: the lift beams and cables hang under the boathouse roof.')],
  reviews=['william','ben']),
 dict(slug='bulkheads-seawalls',n='03',name='Bulkheads & Seawalls',short='Bulkheads & seawalls',icon='wall',photo='f063',hero='f067',cat='bulk',
  tag='New bulkheads, seawall replacement and repairs that stop shoreline erosion.',
  lead='Want to improve your shoreline and prevent erosion? A bulkhead holds your yard where it belongs. We build new bulkheads, replace failing seawalls and repair the ones that still have life in them.',
  body=['A good wall is set straight, tied back and backfilled so the yard behind it stays level. We tear out the old wall when it is past saving, build the new one, backfill it with clean fill and finish the cap so it lines up with your dock.',
        'If you are planning a new dock too, building the bulkhead and dock together makes the shoreline and the walkway meet cleanly.'],
  incl=['New bulkheads','Seawall replacement','Bulkhead repairs','Tear-out of failing walls','Backfill behind the new wall','Bulkhead caps that tie into the dock'],
  fits=['Cracks or leaning in the existing wall','Soil or lawn disappearing near the water','Water pooling in your yard after rain','You are rebuilding your dock and want the shoreline done at the same time'],
  faqs=[('How do I know I need a new seawall?','Three signs to watch for: cracks or leaning in the existing wall, soil or lawn disappearing near the water, and water pooling in your yard after rain. If you see any of them, call us for a free estimate.'),
        ('Do you repair bulkheads or only replace them?','Both. We repair bulkheads that still have life in them and replace walls that are past saving.'),
        ('Can you build a bulkhead and a dock together?','Yes. Building both together lets the bulkhead cap and the dock walkway meet cleanly.')],
  reviews=['ben','john','stuart']),
 dict(slug='walkways-boardwalks',n='04',name='Walkways & Boardwalks',short='Walkways & boardwalks',icon='walk',photo='f037',hero='f032',cat='walk',
  tag='Long dock walkways and elevated boardwalks through woods, wetlands and lily pads.',
  lead='Some of the best waterfront lots sit behind a strip of woods, swamp or lily pads. We build long dock walkways and elevated boardwalks that get you from the yard to the water, dry and level the whole way.',
  body=['A boardwalk through low ground is built a lot like a dock: pilings or posts, stringers and decking, kept level as the ground drops away. We work around trees and roots, follow the natural line of the land and finish with railings where they are needed.',
        'Out over the water, long walkways cross lily pads and shallows to reach a covered slip or platform in deeper water.'],
  incl=['Long dock walkways out to deeper water','Elevated boardwalks through woods and wetlands','Walkways across lily pads and shallows','Railings and rope rails','Stairs and landings down to the water','Walkways that tie into a new bulkhead'],
  fits=['Your lot has a strip of woods or swamp between the house and the water','The shoreline is shallow and the boat needs deeper water','You want a safe, level path for the whole family'],
  faqs=[('Can you build a boardwalk through a swampy or wooded lot?','Yes. We build elevated boardwalks through woods and wetland ground and work around the trees along the way.'),
        ('How long can a dock walkway be?','It depends on your shoreline and water depth. We build long walkways out across lily pads and shallows to reach a slip in deeper water, and we will measure your site at the free estimate.')],
  reviews=['matt','david']),
 dict(slug='rebuilds-repairs',n='05',name='Rebuilds, Redecks & Tear-Outs',short='Rebuilds & tear-outs',icon='hammer',photo='f071',hero='f092',cat='build',
  tag='Tear-outs, full rebuilds, redecking, deck remodels and repairs.',
  lead='Old dock past its prime? We tear out docks that are done, rebuild them from the pilings up, redeck the ones with good bones and remodel decks and roofs so you actually use the space again.',
  body=['A tear-out removes the old dock, walkway or boathouse so the new build starts clean. Where the structure is sound, a redeck and repairs can give you years more for less. And a remodel can turn a deck nobody used into a covered space you enjoy every day.',
        'We work straight through until the job is done, starting early in the morning.'],
  incl=['Tear-outs and demolition of old docks','Full rebuilds from the pilings up','Redecking','Dock and bulkhead repairs','Deck remodels','New roofs that blend with the existing structure'],
  fits=['Boards are soft, split or loose','The dock is too small or in the wrong spot','You want to add a roof, lift or upper deck to what you have','You have several old docks you want replaced with fewer, better ones'],
  faqs=[('Should I repair or rebuild my dock?','If the pilings and framing are sound, redecking and repairs may be all you need. If they are not, a rebuild from the pilings up is the better investment. We will tell you which at the free estimate.'),
        ('Do you remove the old dock?','Yes. Tear-outs are part of what we do, including removing several old docks and replacing them with new ones.'),
        ('Can you add a roof to my existing deck?','Yes. We have remodeled decks with a new roof built to blend with the existing structure.')],
  reviews=['john','jsmith','michael']),
]
SV={s['slug']:s for s in SERVICES}

FAQS_GENERAL=[
 ('Do you offer free estimates?',f'Yes. Give us a call at {PHONE} for a free estimate.'),
 ('What does D.Will Marine build?','Docks, covered docks and boathouses, boat lifts, bulkheads and seawalls, decks, walkways and boardwalks, custom builds, rebuilds and tear-outs. If it is on the water, we build it.'),
 ('Where do you work?','We are based in Keystone Heights and build on North Florida waterways, including lakes and shorelines across Clay, Bradford, Alachua and Putnam counties.'),
 ('Are you a licensed contractor?',f'Yes. D.Will Marine LLC holds Florida Certified General Contractor license {LICENSE}.'),
 ('Is D.Will Marine family owned?','Yes. We are a family-owned company that builds docks to last.'),
 ('How do I get started?',f'Call {PHONE} or email {EMAIL} with a few details about your shoreline and what you want to build. We will set up a time to look at your site.'),
]
AREAS=[
 dict(id='clay',name='Keystone Heights & Clay County',lead='Home base. Keystone Heights sits in the lake country of southwest Clay County, where sandy-bottom lakes and tea-colored water make docks, lifts and bulkheads part of everyday life.',
      pts=['Lakefront docks and covered slips','Bulkheads where sandy shorelines wash out','Boardwalks across low ground to the water']),
 dict(id='bradford',name='Starke, Hampton & Bradford County',lead='North and west of Keystone Heights, Bradford County lakes around Starke and Hampton have lots that range from grassy banks to wooded shorelines.',
      pts=['Boathouses, including screened rooms over the water','Dock repairs and alterations','Walkways out past the shallows']),
 dict(id='alachua',name='Waldo & Alachua County',lead='Around Waldo, the lakes on the Alachua County side are big, open water where a covered slip and a lift keep your boat ready.',
      pts=['Tear-out and replacement of old boathouses','Pavilions and platforms beside the slip','Boat lifts in new covered docks']),
 dict(id='putnam',name='Putnam County',lead='East toward the St. Johns River, Putnam County waterfront often means wooded, swampy ground between the yard and the water.',
      pts=['Elevated boardwalks through swamp and woods','Pavilions at the end of the walk','Docks on lakes and river shorelines']),
]
STEPS=[
 ('01','Free estimate','We walk your shoreline, talk through what you want and measure the site.'),
 ('02','Tear-out','If there is an old dock or wall in the way, we take it out and haul it off so the new build starts clean.'),
 ('03','Pilings','Pilings go in first. Everything above them depends on getting this right.'),
 ('04','Stringers & decking','Stringers and framing tie the pilings together, then the decking goes down, wood or non-wood.'),
 ('05','Roof & lift','Metal roof, boat lift, stairs and railings finish the build. Then it is time to get on the water.'),
]
