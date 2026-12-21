(()=>{
const start=()=>{
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const root=document.documentElement;
/* header, scroll meter, mobile bar */
const hdr=$('.hdr'),mbar=$('.mbar');
let ticking=false;
function onScroll(){const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;
 root.style.setProperty('--sp',h>0?(y/h).toFixed(4):0);
 hdr&&hdr.classList.toggle('scrolled',y>40);
 mbar&&mbar.classList.toggle('show',y>innerHeight*.6);
 const hero=$('.hero');if(hero&&!RM){root.style.setProperty('--p',Math.min(1,y/innerHeight).toFixed(3))}
 buildStages();ticking=false}
addEventListener('scroll',()=>{if(!ticking){ticking=true;requestAnimationFrame(onScroll)}},{passive:true});
/* burger */
const bur=$('.burger'),mnav=$('#mnav');
bur&&bur.addEventListener('click',()=>{const o=bur.getAttribute('aria-expanded')==='true';bur.setAttribute('aria-expanded',!o);mnav.hidden=o;bur.setAttribute('aria-label',o?'Open menu':'Close menu')});
/* dropdown */
$$('.has-dd').forEach(li=>{const b=$('.dd-btn',li);b.addEventListener('click',e=>{e.stopPropagation();const o=li.classList.toggle('open');b.setAttribute('aria-expanded',o)});
 document.addEventListener('click',e=>{if(!li.contains(e.target)){li.classList.remove('open');b.setAttribute('aria-expanded','false')}});
 li.addEventListener('keydown',e=>{if(e.key==='Escape'){li.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus()}})});
/* reveals */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);if(e.target.classList.contains('gauges'))odo(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('[data-r]').forEach(el=>RM?el.classList.add('in'):io.observe(el));
if(RM)$$('.gauges').forEach(odo);
function odo(g){$$('.od-d',g).forEach((d,i)=>{const v=+d.dataset.v;const s=d.firstElementChild;s.style.transitionDelay=(i*120)+'ms';s.style.transform=`translateY(-${v}em)`})}
/* lake canvas */
$$('canvas[data-lake]').forEach(cv=>{const ctx=cv.getContext('2d');let W,H,dpr,t=0,vis=true,raf;
 const pads=[];function size(){dpr=Math.min(2,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);
  pads.length=0;const n=Math.round(W/160);for(let i=0;i<n;i++)pads.push({x:Math.random()*W,y:H*(.35+Math.random()*.6),r:8+Math.random()*16,a:Math.random()*6})}
 function draw(){ctx.clearRect(0,0,W,H);const g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,'rgba(34,167,189,0)');g.addColorStop(.25,'rgba(34,167,189,.16)');g.addColorStop(1,'rgba(7,24,42,.55)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
  ctx.lineWidth=1.4;for(let r=0;r<16;r++){const y=H*(.18+r*.055);const amp=2+r*.5;ctx.strokeStyle=`rgba(180,230,240,${.05+r*.012})`;ctx.beginPath();
   for(let x=0;x<=W;x+=14){const yy=y+Math.sin(x*.012+t*(.6+r*.04)+r)*amp;x?ctx.lineTo(x,yy):ctx.moveTo(x,yy)}ctx.setLineDash([18+r*3,26+r*4]);ctx.lineDashOffset=-t*(10+r*2);ctx.stroke()}
  ctx.setLineDash([]);pads.forEach(p=>{ctx.fillStyle='rgba(60,120,80,.35)';ctx.beginPath();const a=p.a+Math.sin(t*.3+p.x)*.05;ctx.moveTo(p.x,p.y);ctx.arc(p.x,p.y,p.r,a,a+Math.PI*1.8);ctx.closePath();ctx.fill()})}
 function loop(){t+=.016;draw();if(vis)raf=requestAnimationFrame(loop)}
 size();addEventListener('resize',size);draw();
 if(!RM){new IntersectionObserver(es=>{vis=es[0].isIntersecting;cancelAnimationFrame(raf);if(vis)loop()}).observe(cv)}});
/* boat-lift carousel */
$$('.lift').forEach(L=>{const sl=$$('.lf-slide',L),cap=$('.lf-cap',L),num=$('.lf-n',L);let i=0,busy=false,timer=null,hover=false;
 if(!sl.length)return;
 const pre=num?num.textContent.split(' ')[0]:'SLIP';
 function go(d){if(busy||!sl.length)return;const n=(i+d+sl.length)%sl.length;const im=$('img',sl[n]);if(im)im.loading='eager';
  if(RM){sl[i].classList.remove('on');sl[n].classList.add('on');i=n;label();return}
  busy=true;L.classList.add('moving');L.style.setProperty('--drop',1);
  setTimeout(()=>{sl[i].classList.remove('on');sl[n].classList.add('on');i=n;label();L.style.setProperty('--drop',0)},680);
  setTimeout(()=>{busy=false;L.classList.remove('moving')},1400)}
 function label(){if(cap)cap.textContent='';if(num)num.textContent=pre+' '+String(i+1).padStart(2,'0')}
 $('.sw-up',L).addEventListener('click',()=>{go(-1);reset()});$('.sw-dn',L).addEventListener('click',()=>{go(1);reset()});
 L.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowDown'){go(1);reset()}if(e.key==='ArrowLeft'||e.key==='ArrowUp'){go(-1);reset()}});
 L.addEventListener('mouseenter',()=>hover=true);L.addEventListener('mouseleave',()=>hover=false);L.addEventListener('focusin',()=>hover=true);L.addEventListener('focusout',()=>hover=false);
 function reset(){clearInterval(timer);if(!RM)timer=setInterval(()=>{if(!hover&&!document.hidden)go(1)},5600)}
 setTimeout(()=>sl.forEach(s=>{const im=$('img',s);if(im)im.loading='eager'}),1500);reset()});
/* scroll-built dock */
const stages=$$('[data-build]');
function buildStages(){stages.forEach(st=>{const bp=st.closest('.bp');const r=bp.getBoundingClientRect();const vh=innerHeight;
 let p=(vh*.75-r.top)/(r.height*.85);p=Math.max(0,Math.min(1,p));let s=Math.min(5,Math.floor(p*5)+1);if(RM)s=5;
 const cur=+(st.dataset.s||0);if(s>cur){st.dataset.s=s;for(let k=1;k<=s;k++)st.classList.add('s'+k);$$('.bs',bp).forEach(b=>{if(+b.dataset.step<=s)b.classList.add('on')})}})}
buildStages();
/* lightbox */
let tlb=null,list=[],li=0,lastF=null;
function openLB(items,idx){list=items;li=idx;lastF=document.activeElement;
 tlb=document.createElement('div');tlb.className='tlb';tlb.setAttribute('role','dialog');tlb.setAttribute('aria-modal','true');tlb.setAttribute('aria-label','Photo viewer');
 tlb.innerHTML='<img alt=""><p class="tl-c"></p><button class="tl-p" aria-label="Previous photo">‹</button><button class="tl-n" aria-label="Next photo">›</button><button class="tl-x" aria-label="Close">×</button>';
 document.body.appendChild(tlb);document.body.style.overflow='hidden';show();
 $('.tl-x',tlb).onclick=closeLB;$('.tl-p',tlb).onclick=()=>step(-1);$('.tl-n',tlb).onclick=()=>step(1);
 tlb.addEventListener('click',e=>{if(e.target===tlb)closeLB()});
 let sx=null;tlb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});tlb.addEventListener('touchend',e=>{if(sx==null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)step(dx<0?1:-1);sx=null});
 $('.tl-x',tlb).focus()}
function show(){const b=list[li];const im=$('img',tlb);im.src=b.dataset.full;im.alt=b.dataset.alt;$('.tl-c',tlb).textContent=(li+1)+' / '+list.length}
function step(d){li=(li+d+list.length)%list.length;show()}
function closeLB(){tlb.remove();tlb=null;document.body.style.overflow='';lastF&&lastF.focus()}
document.addEventListener('keydown',e=>{if(!tlb)return;if(e.key==='Escape')closeLB();if(e.key==='ArrowRight')step(1);if(e.key==='ArrowLeft')step(-1);
 if(e.key==='Tab'){const f=$$('button',tlb);const a=f.indexOf(document.activeElement);e.preventDefault();f[(a+(e.shiftKey?-1:1)+f.length)%f.length].focus()}});
$$('[data-gal]').forEach(g=>g.addEventListener('click',e=>{const b=e.target.closest('.gi');if(!b)return;const items=$$('.gi',g).filter(x=>!x.classList.contains('hide'));openLB(items,items.indexOf(b))}));
/* gallery filter */
const chips=$$('.chip');chips.forEach(c=>c.addEventListener('click',()=>{chips.forEach(x=>{x.classList.toggle('on',x===c);x.setAttribute('aria-pressed',x===c)});
 const f=c.dataset.f;let n=0;$$('.gallery .gi').forEach(g=>{const on=f==='all'||g.dataset.c===f;g.classList.toggle('hide',!on);if(on){n++;const im=$('img',g);}});
 const gc=$('.gal-count');if(gc)gc.textContent='Showing '+n+' photos'}));
/* seawall check */
const sw=$$('[data-sw]');if(sw.length){const out=$('.sw-out');sw.forEach(c=>c.addEventListener('change',()=>{const n=sw.filter(x=>x.checked).length;
 out.textContent=n===0?'Check any you are seeing.':n===1?'One sign checked. Worth a free look before it gets worse.':`${n} signs checked. Time to talk to D.Will Marine about a new seawall.`}))}
/* build sheet */
const sheet=$('[data-sheet]');if(sheet){const sum=$('[data-summary]',sheet),mail=$('[data-mail]',sheet),len=$('input[name=len]',sheet),lo=$('[data-lenout]',sheet),ll=$('[data-lenlbl]',sheet);
 const q=new URLSearchParams(location.search).get('type');if(q){const r=$(`input[name=type][value="${q}"]`,sheet);if(r)r.checked=true;
  const pre={'docks-boathouses':['walk','roof'],'boat-lifts':['roof','lift'],'bulkheads-seawalls':['bulk'],'walkways-boardwalks':['walk'],'rebuilds-repairs':['walk']}[q]||[];pre.forEach(v=>{const c=$(`input[data-part="${v}"]`,sheet);if(c)c.checked=true})}
 function upd(){const fd=new FormData(sheet);const parts=$$('input[name=part]:checked',sheet).map(c=>c.value);
  $$('[data-show]',sheet).forEach(g=>g.classList.toggle('on',parts.includes(g.dataset.show)));
  const L=+len.value;lo.textContent=L?L+' ft':'Not sure';ll.textContent='Length: '+(L?'about '+L+' ft':'not sure');
  const type=$('input[name=type]:checked',sheet).nextElementSibling.textContent;
  const pl=$$('input[name=part]:checked',sheet).map(c=>'  [x] '+c.nextElementSibling.textContent);
  const txt=`Project: ${type}\nParts:\n${pl.length?pl.join('\n'):'  (none picked yet)'}\nWater: ${fd.get('water')}\nRough length: ${L?L+' ft':'not sure'}\nWhere: ${fd.get('where')||''}\nName: ${fd.get('name')||''}\nPhone: ${fd.get('phone')||''}\nNotes: ${fd.get('msg')||''}`;
  sum.textContent=txt;mail.href='mailto:'+mail.getAttribute('href').replace('mailto:','').split('?')[0]+'?subject='+encodeURIComponent('Free estimate request: '+type)+'&body='+encodeURIComponent('Hi D.Will Marine,\n\nHere is my build sheet:\n\n'+txt+'\n\nThanks!')}
 sheet.addEventListener('input',upd);sheet.addEventListener('change',upd);upd()}
/* intro */
const intro=$('.intro');if(intro){if(!RM&&!sessionStorage.getItem('dw-intro')){sessionStorage.setItem('dw-intro','1');intro.hidden=false;
 const end=()=>{if(!intro.isConnected)return;intro.classList.add('out');setTimeout(()=>intro.remove(),500);removeEventListener('keydown',end)};
 intro.addEventListener('click',end);addEventListener('keydown',end);setTimeout(end,2300)}else intro.remove()}
/* demo pill */
const demo=$('.demo');demo&&$('button',demo).addEventListener('click',()=>demo.remove());
/* easter egg: SPLASH */
let buf='';addEventListener('keydown',e=>{if(e.target.matches('input,textarea,select'))return;buf=(buf+e.key.toUpperCase()).slice(-6);if(buf==='SPLASH'){buf='';splash()}});
function splash(){const b=document.createElement('div');b.className='egg-badge';b.textContent='SPLASH!';document.body.appendChild(b);
 if(!RM){const f=document.createElement('div');f.className='mullet';f.setAttribute('aria-hidden','true');
  f.innerHTML='<svg viewBox="0 0 140 50"><path d="M10 25 Q40 4 90 14 Q112 18 122 25 Q112 32 90 36 Q40 46 10 25Z" fill="#8fa3ad"/><path d="M10 25 Q40 12 90 18 L120 25" fill="none" stroke="#c9d6dc" stroke-width="3"/><path d="M10 25 L-2 12 L2 25 L-2 38Z" fill="#6f8590"/><circle cx="110" cy="23" r="3" fill="#0b2236"/></svg>';
  document.body.appendChild(f);[-160,160].forEach((x,k)=>setTimeout(()=>{const r=document.createElement('div');r.className='splash-ring';r.style.left=`calc(50% + ${x-80}px)`;document.body.appendChild(r);setTimeout(()=>r.remove(),1300)},k*1500));setTimeout(()=>f.remove(),1700)}
 setTimeout(()=>b.remove(),1800)}
onScroll();
};
if(window.__dwPhotosReady&&typeof window.__dwPhotosReady.then==='function')window.__dwPhotosReady.then(start);else start();
})();
