# 1st lesson · iteration 2 (2026-11-27), both flows: make the first lesson feel alive.
# A segmented progress bar that grows with every step, collectible badges (1st phrase, 1st word, 1st lesson)
# that pop in the middle and fly into a badge slot beside the bar, a livelier mic, a richer reading run,
# pronunciation with syllables and a scored reveal, a tile-based grammar quiz, and icons in the recap.
def R(s,a,b,cnt=1):
    assert a in s,'MISSING '+a[:90];return s.replace(a,b,cnt)

CSS=r'''
/* ================= iteration 2 · engagement ================= */
/* ---- progress bar: three parts, each grows with every step ---- */
body.lpOn #title,body.lpOn #prog{opacity:0!important}
#lp{position:absolute;left:64px;top:19px;width:284px;height:10px;display:flex;gap:6px;opacity:0;transition:opacity .5s var(--eio),width .55s var(--ease)}
body.lpOn #lp{opacity:1}
body.slotOn #lp{width:236px}
#lp .sg{position:relative;flex:1;height:8px;margin-top:1px;border-radius:999px;background:#FFFFFF1F;overflow:visible}
#lp .sg b{position:absolute;left:0;top:0;bottom:0;width:calc(var(--f,0)*100%);border-radius:999px;background:linear-gradient(90deg,#6C63FF,#A8A1FF);box-shadow:0 0 10px #8B84FF88;transition:width .9s cubic-bezier(.3,.9,.3,1)}
#lp .sg.full b{background:linear-gradient(90deg,#3FB89F,#86DCC8);box-shadow:0 0 10px #3FB89F77}
#lp .sg b::after{content:"";position:absolute;inset:0;border-radius:inherit;background:linear-gradient(100deg,#FFFFFF00 30%,#FFFFFFAA 50%,#FFFFFF00 70%) no-repeat;background-size:220% 100%;background-position:120% 0;opacity:0}
#lp .sg.shine b::after{animation:lpshine .9s ease-out}
@keyframes lpshine{0%{opacity:1;background-position:120% 0}100%{opacity:1;background-position:-120% 0}}
#lp .st{position:absolute;right:-5px;top:50%;width:14px;height:14px;margin-top:-7px;border-radius:50%;background:#2A2640;box-shadow:inset 0 0 0 1.5px #FFFFFF22;display:grid;place-items:center;transition:all .4s var(--spring);z-index:2}
#lp .st svg{width:8px;height:8px;opacity:.35}
#lp .sg.full .st{background:#3FB89F;box-shadow:0 0 10px #3FB89FAA;transform:scale(1.15)}#lp .sg.full .st svg{opacity:1}
#lp .spk{position:absolute;top:50%;width:4px;height:4px;margin:-2px;border-radius:50%;background:#C9BDFF;pointer-events:none;z-index:3}
/* ---- badge slot beside the bar ---- */
#bslot{position:absolute;left:310px;top:6px;width:36px;height:36px;opacity:0;transform:scale(.4);transition:opacity .35s var(--eio),transform .5s var(--spring);pointer-events:none}
body.slotOn #bslot{opacity:1;transform:none}
#bslot img{position:absolute;inset:0;width:36px;height:38px;object-fit:contain;filter:drop-shadow(0 3px 6px #0008)}
#bslot img+img{left:-8px;transform:scale(.86) rotate(-10deg);filter:brightness(.8) drop-shadow(0 3px 6px #0008);z-index:-1}
#bslot em{position:absolute;right:-6px;bottom:-4px;min-width:17px;height:17px;padding:0 4px;box-sizing:border-box;border-radius:9px;background:#FFC96E;color:#2A1B05;font:700 10px/17px var(--F);font-style:normal;text-align:center;box-shadow:0 0 0 2px #0D0B16}
#bslot.bump{animation:slotbump .55s var(--spring)}
@keyframes slotbump{0%{transform:scale(1)}35%{transform:scale(1.35)}100%{transform:scale(1)}}
/* ---- badge unlock overlay ---- */
#bov{position:absolute;inset:0;z-index:60;pointer-events:none;opacity:0;transition:opacity .45s var(--eio)}
#bov.on{opacity:1;pointer-events:auto}
#bov .bk{position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,#2A2350E6 0%,#0D0B16F2 62%)}
#bov .ry{position:absolute;left:50%;top:40%;width:560px;height:560px;margin:-280px;opacity:.5;animation:spin 30s linear infinite}
#bov .bw{position:absolute;left:106px;top:250px;width:200px;height:212px;transform-origin:50% 50%}
#bov.on .bw.in{animation:bdgin .9s cubic-bezier(.2,1.4,.4,1) both}
@keyframes bdgin{0%{transform:scale(.2) rotate(-24deg);opacity:0}60%{transform:scale(1.08) rotate(6deg);opacity:1}100%{transform:none}}
#bov .bw img{position:absolute;inset:0;width:200px;height:212px}
#bov .bw .n{position:absolute;left:0;right:0;top:86px;text-align:center;font:italic 800 42px/40px var(--F);letter-spacing:-.03em;color:#fff;text-shadow:0 2px 0 #0004,0 0 18px #FFFFFF55}
#bov .bw .n sup{font-size:20px;vertical-align:14px;margin-left:1px}
#bov .bw .l{position:absolute;left:0;right:0;top:132px;text-align:center;font:700 10px/12px var(--F);letter-spacing:.12em;color:var(--lc,#E4FA9E)}
#bov .tx{position:absolute;left:24px;right:24px;top:496px;text-align:center;opacity:0;transform:translateY(12px);transition:all .5s var(--ease) .35s}
#bov.on .tx{opacity:1;transform:none}
#bov .tx small{display:block;font:600 12px/16px var(--F);letter-spacing:.1em;text-transform:uppercase;color:#FFC96E}
#bov .tx b{display:block;margin-top:8px;font:600 26px/32px var(--F);letter-spacing:-.02em;color:#F5F4FA}
#bov .tx span{display:block;margin-top:6px;font:400 15px/21px var(--F);color:#A29EB8}
#bov .cf{position:absolute;left:50%;top:356px;width:8px;height:8px;border-radius:2px;pointer-events:none}
#bov.fly .tx,#bov.fly .ry{opacity:0;transition:opacity .3s}
#bov.fly .bk{opacity:0;transition:opacity .6s .1s}
/* ---- the mic: idle orbit, live ring while you speak, a burst when it lands ---- */
#mfx{position:absolute;width:200px;height:200px;margin:-100px 0 0 -100px;pointer-events:none;z-index:8;opacity:0;transition:opacity .35s}
#mfx.on{opacity:1}
#mfx .orb{position:absolute;inset:44px;border-radius:50%;animation:spin 3.4s linear infinite;opacity:0;transition:opacity .4s}
#mfx .orb::before{content:"";position:absolute;left:50%;top:-3px;width:7px;height:7px;margin-left:-3.5px;border-radius:50%;background:#E6E1FF;box-shadow:0 0 10px #B9B2FF,0 0 22px #8B84FF}
#mfx.idle .orb{opacity:1}
#mfx .eqr{position:absolute;inset:0;opacity:0;transition:opacity .3s}
#mfx.rec .eqr{opacity:1}
#mfx .eqr i{position:absolute;left:50%;top:50%;width:3px;height:16px;margin:-8px 0 0 -1.5px;border-radius:2px;background:linear-gradient(#C9BDFF,#8B84FF);transform-origin:50% 50%;transform:rotate(var(--a)) translateY(-64px) scaleY(.3);animation:eqb .5s ease-in-out infinite alternate;animation-delay:var(--d)}
@keyframes eqb{0%{transform:rotate(var(--a)) translateY(-64px) scaleY(.25)}100%{transform:rotate(var(--a)) translateY(-66px) scaleY(var(--h))}}
#mfx .rp{position:absolute;inset:58px;border-radius:50%;border:2px solid #8B84FF;opacity:0}
#mfx.rec .rp{animation:rpl 1.5s ease-out infinite}#mfx.rec .rp+.rp{animation-delay:.5s}#mfx.rec .rp+.rp+.rp{animation-delay:1s}
@keyframes rpl{0%{transform:scale(.7);opacity:.7}100%{transform:scale(1.55);opacity:0}}
#mfx .bp{position:absolute;left:50%;top:50%;width:8px;height:8px;margin:-4px;border-radius:50%;opacity:0}
#mfx.burst .bp{animation:bpf .75s cubic-bezier(.2,.8,.3,1) both}
@keyframes bpf{0%{transform:translate(0,0) scale(1.2);opacity:1}100%{transform:translate(var(--x),var(--y)) scale(.2);opacity:0}}
#mfx .fl{position:absolute;inset:56px;border-radius:50%;border:3px solid #5BE3A6;opacity:0}
#mfx.burst .fl{animation:fl .7s ease-out both}
@keyframes fl{0%{transform:scale(.8);opacity:1}100%{transform:scale(1.7);opacity:0}}
#mfx .tp{position:absolute;inset:58px;border-radius:50%;background:#FFFFFF33;opacity:0}
#mfx.tap .tp{animation:tpp .45s ease-out}
@keyframes tpp{0%{transform:scale(.6);opacity:.8}100%{transform:scale(1.3);opacity:0}}
/* ---- reading: gems instead of dots, a score chip, cards that deal in ---- */
#exF i{width:11px!important;height:11px!important;border-radius:3px!important;transform:rotate(45deg);margin-right:6px;background:#FFFFFF1A!important;box-shadow:inset 0 0 0 1.5px #FFFFFF26;transition:all .4s var(--spring)}
#exF i.done{background:linear-gradient(135deg,#86DCC8,#3FB89F)!important;box-shadow:0 0 8px #3FB89F88}
#exF i.on{background:#6C63FF33!important;box-shadow:inset 0 0 0 1.5px #A8A1FF;animation:gemp 1.4s ease-in-out infinite}
#exF i.got{background:linear-gradient(135deg,#86DCC8,#3FB89F)!important;box-shadow:0 0 12px #3FB89FAA;animation:gemget .6s var(--spring)}
@keyframes gemp{50%{box-shadow:inset 0 0 0 1.5px #A8A1FF,0 0 10px #8B84FF88}}
@keyframes gemget{0%{transform:rotate(45deg) scale(.6)}50%{transform:rotate(225deg) scale(1.5)}100%{transform:rotate(405deg) scale(1)}}
#exS2{position:absolute;right:16px;top:-16px;height:28px;padding:0 12px 0 8px;border-radius:999px;background:#3FB89F;color:#05221B;display:flex;align-items:center;gap:6px;font:700 12px/16px var(--F);opacity:0;transform:translateY(8px) scale(.7);transition:all .45s var(--spring);z-index:3}
#exS2 svg{width:14px;height:14px}
body.success #exS2{opacity:1;transform:none}
body.dealR #exc{animation:dealR .7s cubic-bezier(.2,.9,.3,1.05) both}
@keyframes dealR{0%{transform:translateX(120px) rotate(4deg);opacity:0}100%{transform:none;opacity:1}}
.gfly{position:absolute;width:12px;height:12px;border-radius:3px;background:linear-gradient(135deg,#86DCC8,#3FB89F);box-shadow:0 0 12px #3FB89F;transform:rotate(45deg);z-index:61;pointer-events:none}
/* ---- pronunciation: syllables, a verdict, sounds ---- */
html body #pWord:has(.sy){background:none!important;-webkit-text-fill-color:initial!important;color:inherit!important;filter:none!important}
#pWord .sy{display:inline-block;position:relative;transition:transform .3s var(--spring),filter .3s;background:linear-gradient(90deg,#6C63FF,#A8A1FF);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;filter:drop-shadow(0 0 5px #A8A1FF4D)}
#pWord .sy+.sy{margin-left:.32em}
#pWord .sy+.sy::before{content:"·";position:absolute;left:-.3em;-webkit-text-fill-color:#A8A1FF88}
#pWord .sy.st::after{content:"";position:absolute;left:50%;top:-6px;width:6px;height:6px;margin-left:-3px;border-radius:50%;background:#FFC96E;box-shadow:0 0 8px #FFC96E}
#pWord .sy.hop{transform:translateY(-8px) scale(1.08)}
#pWord .sy.lit{filter:drop-shadow(0 0 12px #C9BDFF) brightness(1.35)}
.pw{cursor:pointer}
#pVer{position:absolute;left:50%;top:600px;transform:translateX(-50%) scale(.6);height:34px;padding:0 14px 0 10px;border-radius:999px;display:flex;align-items:center;gap:7px;font:700 14px/18px var(--F);white-space:nowrap;opacity:0;transition:all .5s var(--spring);z-index:5}
#pVer.on{opacity:1;transform:translateX(-50%) scale(1)}
#pVer.ex{background:#3FB89F;color:#05221B;box-shadow:0 0 24px #3FB89F66}
#pVer.gd{background:#5B9BF0;color:#06142E;box-shadow:0 0 24px #5B9BF066}
#pVer.ok{background:#FFC96E;color:#2A1B05;box-shadow:0 0 24px #FFC96E55}
#pVer svg{width:16px;height:16px}
/* ---- grammar quiz: tap a word tile into the blank ---- */
#qO.tiles{display:flex!important;flex-direction:row!important;flex-wrap:wrap;align-content:flex-start;justify-content:center;gap:12px!important;padding:0 24px}
#qO.tiles .qo{width:auto!important;min-width:84px;height:54px!important;padding:0 22px;border-radius:16px!important;background:linear-gradient(180deg,#2A2745,#211E36)!important;
  box-shadow:inset 0 1px 0 #FFFFFF1F,inset 0 0 0 1px #FFFFFF14,0 4px 0 #120F22,0 10px 18px -8px #000A!important;font:600 18px/24px var(--F)!important;color:#F5F4FA;transition:transform .2s,opacity .25s,box-shadow .25s!important}
#qO.tiles .qo:active{transform:translateY(3px)}
#qO.tiles .qo.placed{color:transparent!important;background:#FFFFFF08!important;box-shadow:inset 0 0 0 1.5px #FFFFFF1F!important;border:0}
#qO.tiles .qo.placed{outline:1.5px dashed #FFFFFF26;outline-offset:-1.5px}
#qO.tiles .qo.fade{opacity:.35}
#qO.tiles .qo.hint{animation:hintp 1s ease-in-out 2}
@keyframes hintp{50%{box-shadow:inset 0 0 0 2px #5BE3A6,0 0 20px #5BE3A666,0 4px 0 #120F22!important;transform:translateY(-3px)}}
#qS u.bl{display:inline-block;min-width:74px;height:38px;margin:0 2px;padding:0 10px;vertical-align:middle;border-radius:12px;text-decoration:none;border-bottom:0;
  background:#FFFFFF0A;box-shadow:inset 0 0 0 1.5px #8B84FF66;line-height:38px;text-align:center;transition:background .3s,box-shadow .3s;color:#F5F4FA;cursor:pointer}
#qS u.bl.empty{animation:blk 1.6s ease-in-out infinite}
@keyframes blk{50%{box-shadow:inset 0 0 0 1.5px #A8A1FF,0 0 12px #8B84FF55}}
#qS u.bl.fill{background:linear-gradient(180deg,#2A2745,#211E36);box-shadow:inset 0 1px 0 #FFFFFF1F,inset 0 0 0 1px #A8A1FF88}
#qS u.bl.right{background:#3FB89F33;box-shadow:inset 0 0 0 1.5px #5BE3A6,0 0 18px #3FB89F55;color:#B8F2DF;animation:okb .5s var(--spring)}
#qS u.bl.wrong{background:#E06A5A26;box-shadow:inset 0 0 0 1.5px #F0907F;color:#F7B7AC;animation:shk .45s}
@keyframes okb{0%{transform:scale(1)}40%{transform:scale(1.15)}100%{transform:scale(1)}}
@keyframes shk{20%{transform:translateX(-7px)}40%{transform:translateX(6px)}60%{transform:translateX(-4px)}80%{transform:translateX(3px)}}
.tfly{position:absolute;z-index:61;pointer-events:none;display:grid;place-items:center;border-radius:14px;background:linear-gradient(180deg,#2A2745,#211E36);box-shadow:inset 0 0 0 1px #A8A1FF88,0 12px 24px -8px #000C;font:600 18px/24px var(--F);color:#F5F4FA}
#qCombo{position:absolute;right:24px;top:118px;height:30px;padding:0 12px 0 8px;border-radius:999px;background:linear-gradient(180deg,#3A2A16,#2A1F12);box-shadow:inset 0 0 0 1px #F0A32F66;display:flex;align-items:center;gap:5px;font:700 13px/16px var(--F);color:#FFC96E;opacity:0;transform:scale(.6);transition:all .45s var(--spring);z-index:6}
#qCombo.on{opacity:1;transform:none}#qCombo.bump{animation:slotbump .5s var(--spring)}
#qCombo svg{width:15px;height:15px}
.sc[data-sc=quiz].swap .qimg,.sc[data-sc=quiz].swap #qS{animation:qin .55s cubic-bezier(.2,.9,.3,1) both}
@keyframes qin{0%{transform:translateX(60px);opacity:0}100%{transform:none;opacity:1}}
.qsp{position:absolute;width:6px;height:6px;border-radius:50%;z-index:61;pointer-events:none}
/* ---- recap: icons instead of illustrations ---- */
.tyl2 .pt .im.ic{width:56px!important;height:56px!important;border-radius:16px;display:grid;place-items:center;flex-shrink:0;background:var(--ib);box-shadow:inset 0 1px 0 #FFFFFF1A}
.tyl2 .pt .im.ic svg{width:26px;height:26px}
'''

LP='''<div id="lp"><i class="sg"><b></b><span class="st"><svg viewBox="0 0 24 24"><path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#05221B" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg></span></i><i class="sg"><b></b><span class="st"><svg viewBox="0 0 24 24"><path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#05221B" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg></span></i><i class="sg"><b></b><span class="st"><svg viewBox="0 0 24 24"><path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#05221B" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg></span></i></div><div id="bslot"></div>'''

JS=r'''
/* ===== iteration 2 · engagement ===== */
const EG=(()=>{
  const scr=$('#screen'),A={};
  const snd=(k,vol=.8)=>{let a=A[k];if(!a){a=A[k]=new Audio(`assets/sfx/${k}.m4a`);a.preload='auto'}a.volume=vol;try{a.currentTime=0;a.play().catch(()=>{})}catch(e){}};
  ['badge_unlock','badge_pop','whoosh','prog_tick','tile_tap','score_tick','gem'].forEach(k=>{A[k]=new Audio(`assets/sfx/${k}.m4a`);A[k].preload='auto'});
  const P=e=>{const S=scr.getBoundingClientRect(),r=e.getBoundingClientRect(),k=S.width/412;return{x:(r.left-S.left)/k,y:(r.top-S.top)/k,w:r.width/k,h:r.height/k}};
  const say=t=>{try{if(!('speechSynthesis' in window))return;speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang='en-US';u.rate=.92;const vs=speechSynthesis.getVoices().filter(v=>/en[-_]US/i.test(v.lang));if(vs.length)u.voice=vs.find(v=>/Samantha|Google US|Jenny|Aria/i.test(v.name))||vs[0];speechSynthesis.speak(u)}catch(e){}};

  /* ---------- progress bar ---------- */
  const ids=B.map(b=>b.id),i0=ids.indexOf('hello'),i1=ids.indexOf('next');
  const P1=ids.slice(i0,i1+1),P2=['practice','w1','w2','w3'],P3=['challenge','quiz','why','streak3','qdone'];
  const lp=$('#lp'),sg=[...lp.querySelectorAll('.sg')];let F=[0,0,0];
  function spark(seg){const b=sg[seg].querySelector('b'),w=sg[seg].offsetWidth*F[seg];
    for(let i=0;i<5;i++){const p=document.createElement('i');p.className='spk';p.style.left=w+'px';sg[seg].appendChild(p);
      const a=(-90+(Math.random()*160-80))*Math.PI/180,d=8+Math.random()*10;
      p.animate([{transform:'translate(0,0)',opacity:1},{transform:`translate(${Math.cos(a)*d}px,${Math.sin(a)*d}px)`,opacity:0}],{duration:600,easing:'cubic-bezier(.2,.8,.3,1)'}).onfinish=()=>p.remove()}}
  function setLP(part,f,loud){f=Math.max(0,Math.min(1,f));const nf=[0,0,0].map((_,i)=>i<part?1:i===part?f:0);
    nf.forEach((v,i)=>{const grew=v>F[i]+.001;F[i]=v;sg[i].style.setProperty('--f',v);sg[i].classList.toggle('full',v>=.999);
      if(grew){sg[i].classList.remove('shine');void sg[i].offsetWidth;sg[i].classList.add('shine');setTimeout(()=>spark(i),500);if(loud)snd('prog_tick',.5)}})}
  function partOf(id){if(P1.includes(id))return[0,(P1.indexOf(id))/P1.length];if(P2.includes(id))return[1,P2.indexOf(id)/P2.length];
    if(P3.includes(id))return[2,id==='qdone'?1:id==='challenge'?0:(typeof QS!=='undefined'?QS.i:0)/QZ.length];return null}
  HOOK.enter.push(b=>{const p=partOf(b.id);body.classList.toggle('lpOn',!!p);if(p)setLP(p[0],p[1],false)});
  const bump=(loud=true)=>{const b=B[cur];const p=partOf(b.id);if(!p)return;const n=p[0]===0?P1.length:p[0]===1?P2.length:QZ.length;
    const step=p[0]===2?((typeof QS!=='undefined'?QS.i:0)+1)/QZ.length:(p[0]===0?(P1.indexOf(b.id)+1)/P1.length:(P2.indexOf(b.id)+1)/P2.length);setLP(p[0],step,loud)};

  /* ---------- badges ---------- */
  const BD={phrase:{n:'1<sup>st</sup>',l:'PHRASE',lc:'#E4FA9E',t:'First phrase spoken',s:'You said your first English sentence in the app.'},
            word:{n:'1<sup>st</sup>',l:'WORD',lc:'#FFE7A8',t:'First word saved',s:'“confidence” is now in your dictionary.'},
            lesson:{n:'1<sup>st</sup>',l:'LESSON',lc:'#D8FFF1',t:'First lesson complete',s:'You finished your first Stimuler lesson.'}};
  const got=[],slot=$('#bslot');let busy=0;
  scr.insertAdjacentHTML('beforeend','<div id="bov"><div class="bk"></div><img class="ry" src="assets/d1/rays-burst.png" alt=""><div class="bw"><img alt=""><div class="n"></div><div class="l"></div></div><div class="tx"><small>Badge unlocked</small><b></b><span></span></div></div>');
  const ov=$('#bov'),bw=ov.querySelector('.bw');
  function confetti(){const C=['#FFC96E','#8B84FF','#5BE3A6','#F5F4FA','#E58FB5'];
    for(let i=0;i<26;i++){const c=document.createElement('i');c.className='cf';c.style.background=C[i%5];ov.appendChild(c);
      const a=Math.random()*Math.PI*2,d=120+Math.random()*120;c.animate([{transform:'translate(0,0) rotate(0)',opacity:1},{transform:`translate(${Math.cos(a)*d}px,${Math.sin(a)*d+90}px) rotate(${Math.random()*540}deg)`,opacity:0}],{duration:1300+Math.random()*500,easing:'cubic-bezier(.15,.7,.3,1)'}).onfinish=()=>c.remove()}}
  function award(k){if(got.includes(k)||busy)return 0;busy=1;got.push(k);const d=BD[k];
    bw.querySelector('img').src=`assets/d1/badge_${k}.png`;bw.querySelector('.n').innerHTML=d.n;bw.querySelector('.l').textContent=d.l;bw.style.setProperty('--lc',d.lc);
    ov.querySelector('.tx b').textContent=d.t;ov.querySelector('.tx span').textContent=d.s;
    bw.style.transform='';bw.style.opacity='';ov.classList.remove('fly');bw.classList.remove('in');void bw.offsetWidth;bw.classList.add('in');ov.classList.add('on');
    snd('badge_unlock',.85);setTimeout(confetti,250);
    setTimeout(()=>{ /* fly into the slot beside the progress bar */
      body.classList.add('slotOn');ov.classList.add('fly');snd('whoosh',.45);
      const s=P(slot),dx=s.x+18-(106+100),dy=s.y+19-(250+106);
      bw.classList.remove('in');
      bw.animate([{transform:'translate(0,0) scale(1) rotate(0)'},{transform:`translate(${dx*.45}px,${dy*.55-40}px) scale(.55) rotate(-8deg)`,offset:.45},{transform:`translate(${dx}px,${dy}px) scale(.18) rotate(0)`}],{duration:850,easing:'cubic-bezier(.5,0,.3,1)',fill:'forwards'});
      setTimeout(()=>{ov.classList.remove('on','fly');bw.getAnimations().forEach(a=>a.cancel());bw.style.opacity=0;
        slot.innerHTML=got.slice(-2).reverse().map(x=>`<img src="assets/d1/badge_${x}.png" alt="">`).join('')+`<em>${got.length}</em>`;
        slot.classList.remove('bump');void slot.offsetWidth;slot.classList.add('bump');snd('badge_pop',.7);bump(false);busy=0;
        setTimeout(()=>body.classList.remove('slotOn'),2600)},830)},2300);
    return 3300}
  HOOK.jump.push(b=>{if(b&&B.indexOf(b)<=ids.indexOf('turn')){got.length=0;slot.innerHTML=''}});
  HOOK.enter.push(b=>{if(b.id==='first')setTimeout(()=>{if(B[cur].id==='first')award('phrase')},900);
    if(b.id==='done')setTimeout(()=>{if(B[cur].id==='done')award('lesson')},1900)});

  /* ---------- the mic ---------- */
  scr.insertAdjacentHTML('beforeend','<div id="mfx"><i class="tp"></i><i class="rp"></i><i class="rp"></i><i class="rp"></i><i class="orb"></i><i class="fl"></i><div class="eqr"></div></div>');
  const mfx=$('#mfx'),eqr=mfx.querySelector('.eqr');
  for(let i=0;i<32;i++){const e=document.createElement('i');e.style.setProperty('--a',(i*360/32)+'deg');e.style.setProperty('--d',(-Math.random()*.5).toFixed(2)+'s');e.style.setProperty('--h',(.6+Math.random()*1.1).toFixed(2));eqr.appendChild(e)}
  for(let i=0;i<14;i++){const p=document.createElement('i');p.className='bp';const a=i/14*Math.PI*2,d=70+Math.random()*30;p.style.setProperty('--x',Math.cos(a)*d+'px');p.style.setProperty('--y',Math.sin(a)*d+'px');p.style.background=['#5BE3A6','#FFC96E','#C9BDFF'][i%3];mfx.appendChild(p)}
  const mburst=()=>{mfx.classList.remove('burst');void mfx.offsetWidth;mfx.classList.add('burst');setTimeout(()=>mfx.classList.remove('burst'),900)};
  const mtap=()=>{mfx.classList.remove('tap');void mfx.offsetWidth;mfx.classList.add('tap')};
  let lastSt='';
  HOOK.tick.push(()=>{const b=B[cur];if(!b)return;let m=null,st='';
    if(b.ex!==undefined&&body.classList.contains('mic')){m=$('#mic');st=body.classList.contains('rec')?'rec':body.classList.contains('success')?'ok':waiting?'idle':''}
    else if(b.wi!==undefined){m=$('#pMic');st={idle:'idle',rec:'rec'}[pst]||''}
    if(!m||!st){mfx.classList.remove('on','idle','rec');lastSt='';return}
    const r=P(m);mfx.style.left=(r.x+r.w/2)+'px';mfx.style.top=(r.y+r.h/2)+'px';mfx.classList.add('on');
    mfx.classList.toggle('idle',st==='idle');mfx.classList.toggle('rec',st==='rec');
    if(st!==lastSt){if(st==='rec')mtap();if(st==='ok'&&lastSt==='rec'){mburst();snd('gem',.7)}lastSt=st}});

  /* ---------- reading: gems and a score chip ---------- */
  const SCORE={0:null,1:'Clear · 96%',2:'Great retry · 88%',3:'Fluent · 93%'};
  const ck='<svg viewBox="0 0 24 24"><path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#05221B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  $('#exc').insertAdjacentHTML('beforeend','<div id="exS2"></div>');
  HOOK.enter.push(b=>{if(b.ex>=1){$('#exS2').innerHTML=ck+SCORE[b.ex];if(b.ex>1){body.classList.remove('dealR');void body.offsetWidth;body.classList.add('dealR');snd('whoosh',.3)}}
    else body.classList.remove('dealR')});
  new MutationObserver(()=>{if(!body.classList.contains('success'))return;const b=B[cur];if(!b||b.ex===undefined)return;
    bump(true);if(b.ex>=1){const g=$('#exF i.on');if(g){g.classList.remove('on');g.classList.add('got');
      const s=P(g),t=P(sg[0]);const f=document.createElement('i');f.className='gfly';f.style.left=s.x+'px';f.style.top=s.y+'px';scr.appendChild(f);
      f.animate([{transform:'rotate(45deg) scale(1)'},{transform:`translate(${(t.x+t.w*F[0])-s.x}px,${t.y-s.y}px) rotate(225deg) scale(.6)`,opacity:.9}],{duration:750,delay:250,easing:'cubic-bezier(.5,0,.3,1)',fill:'forwards'}).onfinish=()=>f.remove()}}})
    .observe(body,{attributes:true,attributeFilter:['class']});

  /* ---------- pronunciation ---------- */
  const SY={fluent:[['flu',1],['ent',0]],speaker:[['speak',1],['er',0]],practice:[['prac',1],['tice',0]]};
  scr.querySelector('.sc[data-sc="pron"]').insertAdjacentHTML('beforeend','<div id="pVer"></div>');
  const _pron=pron;pron=function(b){_pron(b);const w=PW[b.wi][0];$('#pWord').innerHTML=(SY[w]||[[w,1]]).map(([x,s])=>`<span class="sy${s?' st':''}">${x}</span>`).join('');$('#pVer').className=''};
  setTimeout(()=>{if(typeof APP!=='undefined'){APP.w1=APP.w2=APP.w3=pron}},0);
  const hop=()=>$$('#pWord .sy').forEach((e,i)=>setTimeout(()=>{e.classList.add('hop','lit');snd('tile_tap',.4);setTimeout(()=>e.classList.remove('hop','lit'),320)},i*260));
  $('.sc[data-sc="pron"] .pw').addEventListener('click',e=>{if(e.target.closest('#ltp'))return;const b=B[cur];if(b.wi===undefined)return;say(PW[b.wi][0]);hop()});
  $('#ltp').addEventListener('click',()=>{const b=B[cur];if(b.wi===undefined)return;say(PW[b.wi][0]);hop()});
  const _setP=setP;setP=function(st,pct){_setP(st,pct);
    if(st==='rec'){$$('#pWord .sy').forEach((e,i)=>setTimeout(()=>e.classList.add('lit'),300+i*500))}
    if(st==='ok'){const b=B[cur],sc=PW[b.wi][2],v=$('#pVer');setTimeout(()=>{$$('#pWord .sy').forEach(e=>e.classList.remove('lit'));
      const [c,t,ic]=sc>=90?['ex','Excellent!','<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z" fill="#05221B"/>']:sc>=70?['gd','Good job','<path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#06142E" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>']:['ok','Nearly there','<path d="M12 5v8M12 17h.01" fill="none" stroke="#2A1B05" stroke-width="3" stroke-linecap="round"/>'];
      v.className=c+' on';v.innerHTML=`<svg viewBox="0 0 24 24">${ic}</svg>${t}`;snd(sc>=90?'badge_pop':'gem',.7);mfx.style.left='206px';mfx.style.top='560px';mfx.classList.add('on');mburst();setTimeout(()=>mfx.classList.remove('on'),900);bump(true)},800)}};
  let lt=0;new MutationObserver(()=>{const n=performance.now();if(n-lt>70){lt=n;snd('score_tick',.35)}}).observe($('#gPct'),{childList:true,characterData:true,subtree:true});

  /* ---------- grammar quiz: tiles into the blank ---------- */
  $('.sc[data-sc="quiz"]').insertAdjacentHTML('beforeend','<div id="qCombo"><svg viewBox="0 0 24 24"><path d="M12 3c1 3.5 5 5.5 5 10a5 5 0 0 1-10 0c0-2 1-3.5 2-4.5.2 1.5 1 2.5 2 2.5-1-3 .5-6 1-8z" fill="#F0A32F"/></svg><span></span></div>');
  const _renderQ=renderQ;renderQ=function(){_renderQ();const q=$('.sc[data-sc="quiz"]');q.classList.remove('swap');void q.offsetWidth;q.classList.add('swap');
    $('#qO').classList.add('tiles');const u=$('#qS u');if(u){u.className='bl empty';u.textContent=' ';u.onclick=()=>{if(QS.lock||QS.sel===null)return;QS.sel=null;$$('#qO .qo').forEach(x=>x.classList.remove('sel','placed'));u.className='bl empty';u.textContent=' ';$('#qBtn').disabled=true;snd('tile_tap',.5)}}
    $$('#qO .qo').forEach(e=>e.addEventListener('click',()=>{if(QS.lock)return;const u=$('#qS u');if(!u)return;
      $$('#qO .qo').forEach(x=>x.classList.toggle('placed',x===e));snd('tile_tap',.6);
      const s=P(e),f=document.createElement('div');f.className='tfly';f.textContent=e.textContent;Object.assign(f.style,{left:s.x+'px',top:s.y+'px',width:s.w+'px',height:s.h+'px'});scr.appendChild(f);
      u.className='bl fill';u.style.visibility='hidden';u.textContent=e.textContent;const t=P(u);
      f.animate([{transform:'none'},{transform:`translate(${t.x-s.x+(t.w-s.w)/2}px,${t.y-s.y+(t.h-s.h)/2}px) scale(${Math.min(1,t.h/s.h)})`}],{duration:320,easing:'cubic-bezier(.3,.9,.3,1.1)'}).onfinish=()=>{f.remove();u.style.visibility=''}}));
    const cb=$('#qCombo');cb.classList.toggle('on',QS.streak>=2);cb.querySelector('span').textContent=QS.streak+' in a row'};
  $('#qBtn').addEventListener('click',()=>{setTimeout(()=>{const u=$('#qS u');if(!u||!QS.lock)return;const ok=!!$('#qO .qo.right');
    u.className='bl '+(ok?'right':'wrong');
    if(ok){const q=QZ[QS.i];say(q.s.replace(/<u>.*?<\/u>/,q.o[q.a]).replace(/<[^>]+>/g,''));bump(true);
      const t=P(u);for(let i=0;i<12;i++){const p=document.createElement('i');p.className='qsp';p.style.background=['#5BE3A6','#FFC96E','#C9BDFF'][i%3];p.style.left=(t.x+t.w/2)+'px';p.style.top=(t.y+t.h/2)+'px';scr.appendChild(p);
        const a=i/12*Math.PI*2,d=40+Math.random()*30;p.animate([{transform:'translate(0,0)',opacity:1},{transform:`translate(${Math.cos(a)*d}px,${Math.sin(a)*d}px) scale(.3)`,opacity:0}],{duration:700,easing:'cubic-bezier(.2,.8,.3,1)'}).onfinish=()=>p.remove()}
      const cb=$('#qCombo');if(QS.streak>=2){cb.classList.add('on');cb.querySelector('span').textContent=QS.streak+' in a row';cb.classList.remove('bump');void cb.offsetWidth;cb.classList.add('bump')}}
    else{$('#qCombo').classList.remove('on');const q=QZ[QS.i];const r=$$('#qO .qo')[q.a];if(r)setTimeout(()=>r.classList.add('hint'),300)}},40)});

  return{award,bump,setLP,snd}})();
window.award=EG.award;
'''

def apply(s):
    s=R(s,"</style>",CSS+"</style>")
    s=R(s,'<div id="prog"><b></b></div>','<div id="prog"><b></b></div>'+LP)
    s=R(s,"/* ---------- Build ---------- */",JS+"/* ---------- Build ---------- */")
    # recap: icons instead of illustrations
    IC={'n1':('#6C63FF2E','<path d="M8 11.5a3 3 0 1 0 0-6 3 3 0 0 0 0 6ZM2.5 19c.5-3 2.8-4.8 5.5-4.8s5 1.8 5.5 4.8M16 11a2.5 2.5 0 1 0 0-5M17.5 14.4c2 .4 3.4 2 3.8 4.6" fill="none" stroke="#C9BDFF" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'),
        'n3':('#5B9BF02E','<path d="M4 10v4M8 7v10M12 4v16M16 8v8M20 11v2" fill="none" stroke="#9CCBFF" stroke-width="1.6" stroke-linecap="round"/>'),
        'n2':('#3FB89F2E','<path d="M5 5.5A1.5 1.5 0 0 1 6.5 4H19v14H6.5A1.5 1.5 0 0 0 5 19.5v-14ZM5 19.5A1.5 1.5 0 0 0 6.5 21H19M9 8.5h6M9 11.5h4" fill="none" stroke="#86DCC8" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>')}
    for n,(bg,p) in IC.items():
        import re
        s,c=re.subn(rf'<div class="im"><img src="assets/d1/{n}\.jpg" alt=""><em>\d</em></div>',f'<div class="im ic" style="--ib:{bg}"><svg viewBox="0 0 24 24">{p}</svg></div>',s)
    return s
