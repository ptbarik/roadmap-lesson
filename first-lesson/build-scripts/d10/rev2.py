# Revision 2b (baseline only): one continuous yellow thread drawn across three screens like a pen,
# spiral ("confidence") → a loose cursive loop that runs off the page ("fluency") → the rising graph ("a few weeks").
def R(s,a,b,cnt=1):
    assert a in s,'MISSING '+a[:90];return s.replace(a,b,cnt)
CSS='''
/* ===== rev2b · one thread across three screens ===== */
#thrV{position:absolute;left:0;top:0;width:412px;height:917px;overflow:hidden;pointer-events:none;opacity:0;transition:opacity .7s var(--eio);z-index:0}
#thrV.on{opacity:1}
#thrW{position:absolute;left:0;top:0;width:1236px;height:917px;will-change:transform}
#thrW svg{position:absolute;left:0;top:0;overflow:visible}
#thrW .tl{fill:none;stroke:#F2C94C;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
#thrW .ga{fill:url(#gaF);stroke:none;transition:opacity 1.2s var(--eio)!important}
#thrW .gd{stroke:#FFFFFF12;stroke-dasharray:3 6}
#thrW .dot{opacity:0;transition:opacity .4s}#thrW .dot.in{opacity:1}
.pin{position:absolute;width:0;height:0;opacity:0;transition:opacity .45s var(--eio),filter .45s}
.pin>span{position:absolute;left:0;top:0;transform:translate(-50%,-50%) scale(.85);transition:transform .6s var(--spring);white-space:nowrap}
.pin.in{opacity:1}.pin.in>span{transform:translate(-50%,-50%)}
.pin.la>span{transform:translate(0,-50%) scale(.85);transform-origin:0 50%}.pin.la.in>span{transform:translate(0,-50%)}
.pin.ra>span{transform:translate(-100%,-50%) scale(.85);transform-origin:100% 50%}.pin.ra.in>span{transform:translate(-100%,-50%)}
.pin.gone{opacity:0;filter:blur(5px)}
.tc{padding:9px 15px;border-radius:14px;background:#15131FF0;box-shadow:inset 0 0 0 1px #FFFFFF26,0 10px 24px -10px #000;font:500 16px var(--F);color:#fff}
.tc.hz2{color:#CFCAE3;background:#1B1830F2;box-shadow:inset 0 0 0 1px #FFFFFF33;font-size:15px;animation:hzw 2.4s ease-in-out infinite;animation-delay:var(--w,0s)}
.tc.ok{background:#1E1A33F2;box-shadow:inset 0 0 0 1px #F2C94C88;font-weight:600}
.tc.lv{background:#F5F4FA;color:#0D0B16;font-weight:600}
.tp{display:inline-flex;align-items:center;gap:10px;padding:7px 16px 7px 7px;border-radius:999px;background:linear-gradient(180deg,#2C2943F2,#1B1830F2);box-shadow:inset 0 0 0 1px #FFFFFF2E,0 14px 28px -14px #000;font:600 16px var(--F);color:#fff}
.tp i svg{position:static!important;display:block}
.tp i{width:30px;height:30px;border-radius:50%;display:grid;place-items:center;background:#4B44A8;color:#E9E6FF;font-style:normal;font-size:15px;flex:none}
.tp.hz{color:#CFCAE3;font-weight:500;animation:hzw 2.4s ease-in-out infinite}.tp.hz i{background:#36324F;color:#A9A4C8}
.tp.ok i{background:#4B44A8}
.tp.gold{background:linear-gradient(180deg,#3A3121F2,#241F16F2);box-shadow:inset 0 0 0 1.5px #F2C94C,0 14px 28px -14px #000;color:#FFF3D6}.tp.gold i{background:#F2C94C;color:#2A1B05}
.tp.lv{background:#F5F4FA;color:#0D0B16}.tp.sm{font-size:15px;padding:6px 14px 6px 6px}.tp.sm i{width:26px;height:26px;font-size:14px}.tp.lv i{background:#E6E3F5}
.tc.gold{background:#2A2416F2;box-shadow:inset 0 0 0 1.5px #F2C94C;font-weight:600;color:#FFF3D6}
'''
JS=r'''
/* ===== rev2b · the thread ===== */
const bez=(a,b,c,d,n)=>Array.from({length:n},(_,i)=>{const t=i/(n-1),m=1-t;return[m*m*m*a[0]+3*m*m*t*b[0]+3*m*t*t*c[0]+t*t*t*d[0],m*m*m*a[1]+3*m*m*t*b[1]+3*m*t*t*c[1]+t*t*t*d[1]]});
// 1 · a bigger spiral, wound clockwise from the centre; it ends at its left side, heading up
const SCX=206,SCY=540,SR=142;
const SP=Array.from({length:600},(_,i)=>{const u=i/599,a=Math.PI+(u-1)*2.6*2*Math.PI,r=6+u*(SR-6);return[SCX+r*Math.cos(a),SCY+r*Math.sin(a)]});
// 2 · the pen keeps going, drawn the way the spiral is: by steering. The line's curvature changes smoothly along its length
// (it eases out of the spiral, sweeps over the top, curls once into a loop, settles, then rises), so there are no dents anywhere.
function even(P,step){const d=[0];for(let i=1;i<P.length;i++)d.push(d[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));const L=d[d.length-1],n=Math.round(L/step),o=[];let j=0;
  for(let k=0;k<=n;k++){const s=L*k/n;while(j<d.length-2&&d[j+1]<s)j++;const u=(s-d[j])/((d[j+1]-d[j])||1);o.push([P[j][0]+(P[j+1][0]-P[j][0])*u,P[j][1]+(P[j+1][1]-P[j][1])*u])}return o}
// after the loop the pen dips lower, so the graph on page 3 rises up out of a low 'Today'
const KB=[[-0.0030,520,150],[-0.0185,840,450],[0.0040,1130,150],[-0.0105,1400,220],[0.0062,1680,190]],K0=0.0070,KD=640,KL=1740;
const REST=(()=>{const a=SP[SP.length-3],b=SP[SP.length-1];let th=Math.atan2(b[1]-a[1],b[0]-a[0]),x=b[0],y=b[1];const o=[];
  const bump=u=>Math.abs(u)>=1?0:Math.pow(Math.cos(u*Math.PI/2),4);
  for(let s=1;s<=KL;s++){let k=K0*Math.pow(Math.cos(Math.min(1,s/KD)*Math.PI/2),2);for(const[A,c,w]of KB)k+=A*bump((s-c)/w);th+=k;x+=Math.cos(th);y+=Math.sin(th);o.push([x,y])}return o})();
const LOOPPTS=REST.filter(p=>p[0]>470&&p[0]<790);const LT=Math.min(...LOOPPTS.map(p=>p[1])),LX=LOOPPTS.reduce((m,p)=>p[1]===LT?p[0]:m,620);
const GTi=(()=>{let bi=0,by=-1;REST.forEach((p,i)=>{if(p[0]>824&&p[0]<1040&&p[1]>by){by=p[1];bi=i}});return bi})();
const GT=REST[GTi],GE=REST[REST.length-1];
const GRAPH=REST.slice(GTi);
const LOOPc=REST,IN=[],OUT=[],GR=[];
const THR=even([...SP,...REST],1.4),NSP=Math.round(even(SP,1.4).length);
const cum=[0];for(let i=1;i<THR.length;i++)cum.push(cum[i-1]+Math.hypot(THR[i][0]-THR[i-1][0],THR[i][1]-THR[i-1][1]));const TL=cum[cum.length-1];
const fAt=i=>cum[i]/TL;
const firstX=(from,x)=>THR.findIndex((p,i)=>i>from&&p[0]>=x);
const F1=fAt(NSP-1);
const iLoopOut=firstX(NSP,770);const F2=fAt(firstX(NSP,826));
const iToday=THR.reduce((bi,p,i)=>p[0]>824&&p[0]<1040&&p[1]>THR[bi][1]?i:bi,firstX(NSP,826));const TODAY=THR[iToday],END=THR[THR.length-1];
const CA=fAt(firstX(NSP,170)),CB=fAt(firstX(NSP,640)),CC=fAt(firstX(NSP,760)),CD=fAt(firstX(NSP,1010));
const sm=u=>u<=0?0:u>=1?1:u*u*u*(u*(6*u-15)+10);
// one smooth speed curve through the keyframes (monotone cubic): no stops between screens
function mono(K){const n=K.length,d=[],m=[];for(let i=0;i<n-1;i++)d.push((K[i+1][1]-K[i][1])/(K[i+1][0]-K[i][0]));
  m.push(0);for(let i=1;i<n-1;i++)m.push(d[i-1]*d[i]<=0?0:2/(1/d[i-1]+1/d[i]));m.push(0);
  return t=>{if(t<=K[0][0])return K[0][1];if(t>=K[n-1][0])return K[n-1][1];let i=0;while(t>K[i+1][0])i++;const h=K[i+1][0]-K[i][0],u=(t-K[i][0])/h,u2=u*u,u3=u2*u;
    return(2*u3-3*u2+1)*K[i][1]+(u3-2*u2+u)*h*m[i]+(-2*u3+3*u2)*K[i+1][1]+(u3-u2)*h*m[i+1]}}
// paced to Sarah: spiral ends on "confidence", page 2 runs through "fluency to speak English naturally", the pan lands on "With a few weeks", the graph tops out on "surprise people"
const REV=mono([[9.15,0],[11.3,F1],[13.5,CC],[14.95,CD],[16.1,1]]);
// when does the pen pass a point? (so chips land as the line reaches them)
function tAt(pt){let bi=0,bd=1e9;THR.forEach((p,i)=>{const dd=Math.hypot(p[0]-pt[0],p[1]-pt[1]);if(dd<bd){bd=dd;bi=i}});const f=fAt(bi);let t=9.15;while(t<18&&REV(t)<f)t+=.01;return t}
function thrAt(t){const b=B[cur];const on=b&&(b.id==='conf'||b.id==='weeks');
  const rev=REV(t);const cam=-412*sm((rev-CA)/(CB-CA))-412*sm((rev-CC)/(CD-CC));return{on,rev,cam}}
// a smooth clock: video time only updates in steps, so interpolate between them
let ckT=0,ckW=0;function clock(t){const now=performance.now()/1000;if(v.paused||Math.abs(ckT+(now-ckW)*v.playbackRate-t)>.25){ckT=t;ckW=now;return t}
  const p=ckT+(now-ckW)*v.playbackRate;if(Math.abs(p-t)>.06){ckT=p+(t-p)*.15;ckW=now}return p}
HOOK.tick.push(t0=>{const t=clock(t0),s=thrAt(t),V=$('#thrV');V.classList.toggle('on',!!s.on);if(!s.on)return;
  $('#thrW').style.transform=`translate3d(${s.cam.toFixed(2)}px,0,0)`;const el=$('#thrW .tl');el.style.strokeDashoffset=(TL*(1-s.rev)).toFixed(2);
  $$('#thrW [data-on]').forEach(e=>{const a=+e.dataset.on,z=e.dataset.off?+e.dataset.off:9e9;e.classList.toggle('in',t>=a&&t<z);e.classList.toggle('gone',t>=z)})});
function rev2Scenes(){
 $('#thrW .tl').setAttribute('d','M'+THR.map(p=>p[0].toFixed(1)+','+p[1].toFixed(1)).join('L'));$('#thrW .tl').style.strokeDasharray=TL;
 const IC={dots:'<svg width="14" height="14" viewBox="0 0 24 24"><circle cx="5" cy="12" r="2.2" fill="currentColor"/><circle cx="12" cy="12" r="2.2" fill="currentColor"/><circle cx="19" cy="12" r="2.2" fill="currentColor"/></svg>',
  wave:'<svg width="14" height="14" viewBox="0 0 24 24"><path d="M2 12c3-5 5 5 8 0s5 5 8 0 3-3 4-2" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>',
  q:'<svg width="14" height="14" viewBox="0 0 24 24"><path d="M9 9a3 3 0 1 1 4.5 2.6c-.9.5-1.5 1.2-1.5 2.4M12 18h.01" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>',
  rep:'<svg width="14" height="14" viewBox="0 0 24 24"><path d="M4 12a8 8 0 1 0 2.3-5.7M4 4v4h4" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  chat:'<svg width="14" height="14" viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',
  bulb:'<svg width="14" height="14" viewBox="0 0 24 24"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',
  mic:'<svg width="14" height="14" viewBox="0 0 28 28"><rect x="10" y="3" width="8" height="14" rx="4" fill="none" stroke="currentColor" stroke-width="2.6"/><path d="M6 13.5a8 8 0 0 0 16 0M14 21.5v4" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></svg>',
  pin:'<svg width="14" height="14" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4" fill="currentColor"/></svg>',
  star:'<svg width="14" height="14" viewBox="0 0 24 24"><path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z" fill="currentColor"/></svg>'};
 const pill=(x,y,on,off,cls,ic,txt,al='')=>`<div class="pin ${al}" data-on="${on}" ${off?`data-off="${off}"`:''} style="left:${x}px;top:${y}px"><span class="tp ${cls}"><i>${ic}</i>${txt}</span></div>`;
 const HZ=[[122,432,'wave','umm…'],[296,454,'dots','uhh…'],[92,606,'rep','I… I…'],[318,620,'wave','ehm…'],[206,702,'q','how do I say…']];
 const OK=(CONF2[GOAL]||CONF2.career),OKI=['chat','bulb','mic'];
 let h='';
 HZ.forEach((z,i)=>h+=pill(z[0],z[1],(9.45+i*.32).toFixed(2),11.3,'hz',IC[z[2]],z[3]));
 const near=pt=>{let bi=0,bd=1e9;THR.forEach((p,i)=>{const dd=Math.hypot(p[0]-pt[0],p[1]-pt[1]);if(dd<bd){bd=dd;bi=i}});return THR[bi]};
 [[[LX,LT],436,LT+4,'la'],[[480,470],800,LT+232,'ra']].forEach((c,i)=>h+=pill(c[1],c[2],Math.max(11.4,tAt(c[0])-.05).toFixed(2),0,'ok',IC[OKI[1-i]],OK[1-i],c[3]));
 h+=pill(TODAY[0],TODAY[1]+30,Math.max(13.8,tAt(TODAY)).toFixed(2),0,'txt',IC.pin,'Today','');
 h+=pill(END[0]+14,END[1]-30,'16.1',0,'gold txt',IC.star,'In 4 weeks','ra');
 h+=pill(848,END[1]+4,'16.45',0,'lv sm','😮','Is that you?','la');
 h+=pill(848,END[1]+54,'16.9',0,'lv sm','👏','So clear!','la');
 $('#thrW .pins').innerHTML=h;
 $('#thrW .ga').setAttribute('d','M'+GRAPH.map(p=>p[0].toFixed(1)+','+p[1].toFixed(1)).join('L')+`L${GE[0].toFixed(1)},720L${GT[0].toFixed(1)},720Z`);
 {const tt=tAt(TODAY);$('#dT').dataset.on=tt.toFixed(2);$('#thrW .ga').dataset.on='15.8';$('#dE').dataset.on='16.05'}$('#dT').setAttribute('cx',TODAY[0]);$('#dT').setAttribute('cy',TODAY[1]);$('#dE').setAttribute('cx',END[0]);$('#dE').setAttribute('cy',END[1]);
 $('.sc[data-sc="conf"]').innerHTML='';$('.sc[data-sc="weeks"]').innerHTML='';
}
'''
SVG='''<div id="thrV"><div id="thrW"><svg width="1236" height="917" viewBox="0 0 1236 917"><defs><linearGradient id="gaF" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2C94C" stop-opacity=".22"/><stop offset="1" stop-color="#F2C94C" stop-opacity="0"/></linearGradient></defs><line class="gd" x1="848" x2="1212" y1="460" y2="460"/><line class="gd" x1="848" x2="1212" y1="560" y2="560"/><line class="gd" x1="848" x2="1212" y1="660" y2="660"/><path class="ga dot" data-on="15.2"/><path class="tl"/><circle class="dot" id="dT" data-on="13.8" r="6" fill="#0D0B16" stroke="#F2C94C" stroke-width="2.2"/><circle class="dot" id="dE" data-on="15.85" r="8" fill="#F2C94C"/></svg><div class="pins"></div></div></div>'''
def apply(s):
    s=R(s,"</style>",CSS+"</style>")
    s=R(s,'<div id="stage">','<div id="stage">\n    '+SVG)
    s=R(s,"/* ---------- Build ---------- */",JS+"/* ---------- Build ---------- */")
    s=R(s,"buildGoal();rev1Scenes();applyLayout(LAY,false);","buildGoal();rev1Scenes();rev2Scenes();applyLayout(LAY,false);")
    s=R(s,"buildGoal();rev1Scenes();if(hasRun&&cur>=0)","buildGoal();rev1Scenes();rev2Scenes();if(hasRun&&cur>=0)")
    return s
