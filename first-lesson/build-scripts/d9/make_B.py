# Direction B · "See it": visual-first, concept-led. One big visual idea per line, kinetic karaoke captions, tap-to-reveal meaning.
import sys;sys.path.insert(0,'d9');from base import base,R
s=base('b','See it','visual-first, concept-led')
CSS='''
/* ================= Direction B · See it ================= */
/* Sarah small at the top, one caption line under her that lights up word by word */
body[data-s=corner] #bubble{left:24px;width:364px;top:206px;padding:0;background:none;box-shadow:none;transform-origin:50% 0}
body[data-s=corner] .bt{left:0;right:0;top:0;text-align:center;font:600 19px/27px var(--F);letter-spacing:-.01em}
body[data-s=corner] .bt small{font:500 13px/18px var(--F)}
.kw{color:#FFFFFF4D;transition:color .25s}.kw.said{color:#fff}
.bt em .kw.said,.cap em .kw.said{color:var(--v2)}
body[data-coach=john] .bt em .kw.said{color:#8EC5FF}body[data-coach=lisa] .bt em .kw.said{color:var(--mint)}
.bt em{cursor:pointer;border-bottom:1.5px dotted #A79BFF88;padding-bottom:1px}
#gloss{position:absolute;z-index:22;padding:8px 12px;border-radius:12px;background:#F5F4FA;color:#0D0B16;font:600 15px/20px var(--F);box-shadow:0 12px 30px -8px #000;opacity:0;transform:translateY(6px) scale(.96);transition:all .3s var(--ease);pointer-events:none;white-space:nowrap}
#gloss small{display:block;font:500 11px/14px var(--F);color:#615C78;letter-spacing:.04em}
#gloss.on{opacity:1;transform:none}
#glossTip{position:absolute;left:0;right:0;top:262px;text-align:center;font:500 12px var(--F);color:var(--t3);z-index:15;opacity:0;transition:opacity .5s}
body[data-s=corner][data-b=conf] #glossTip{opacity:1}
/* the stage is a calm canvas with one visual idea */
.big{left:0;right:0;text-align:center}
.vb{position:absolute;left:56px;width:300px;height:300px}
.vb svg{overflow:visible}
/* confidence: shaky dashed bubble → solid, calm bubble */
#cb .sh{stroke-dasharray:6 8;animation:shake .14s linear infinite;transform-origin:150px 150px}
@keyframes shake{25%{transform:translate(1.5px,-1px) rotate(.6deg)}50%{transform:translate(-1px,1px)}75%{transform:translate(1px,1.5px) rotate(-.5deg)}}
#cb .sm{opacity:0;transform-origin:150px 150px;transform:scale(.9);transition:opacity .8s,transform 1.2s var(--spring)}
#cb.hl .sh{opacity:0;transition:opacity .4s}#cb.hl .sm{opacity:1;transform:none}
#cb .ww path{stroke-dasharray:4 5;transition:all 1s}
#cb .wl{fill:none;stroke:#A79BFF;stroke-width:4;stroke-linecap:round}
#cb .w2{opacity:0;stroke-dasharray:1 1;stroke-dashoffset:1;transition:stroke-dashoffset 1.4s var(--ease) .2s,opacity .3s}
#cb.hl .w1{opacity:0;transition:opacity .4s}#cb.hl .w2{opacity:1;stroke-dashoffset:0}
.lab2{position:absolute;left:0;right:0;text-align:center;font:600 13px/16px var(--F);letter-spacing:.14em;text-transform:uppercase;color:var(--t2);transition:all .6s}
/* weeks: your voice grows */
.grow{display:flex;align-items:flex-end;justify-content:center;gap:12px;height:120px}
.grow span{font:700 var(--fs) var(--F);letter-spacing:-.03em;color:#fff;opacity:0;transform:translateY(20px) scale(.6);transition:opacity .5s var(--d),transform .9s var(--spring) var(--d);line-height:1}
.sc.on .grow span{opacity:var(--o);transform:none}
.grow+.wkl{display:flex;justify-content:center;gap:14px;margin-top:14px}.wkl span{width:72px;text-align:center;font:500 12px var(--F);color:var(--t3)}.wkl span:last-child{color:var(--v2)}
.ping{position:absolute;padding:8px 12px;border-radius:14px;background:#F5F4FA;color:#0D0B16;font:600 14px var(--F);box-shadow:0 12px 30px -10px #000;--from:scale(.4) translateY(10px);transition:opacity .3s var(--d),transform .6s var(--spring) var(--d)!important}
/* work / life: two windows into real moments */
.win2{position:absolute;width:170px;height:230px;border-radius:26px;overflow:hidden;box-shadow:0 0 0 1px #FFFFFF26,0 30px 50px -20px #000}
.win2 img{width:100%;height:100%;object-fit:cover}
.win2 b{position:absolute;left:12px;bottom:12px;padding:6px 12px;border-radius:999px;background:#0D0B16B3;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);font:600 14px var(--F)}
/* translate: the word flips */
.flipw{position:absolute;left:56px;width:300px;height:150px;perspective:800px}
.flipw .fi{position:absolute;inset:0;transform-style:preserve-3d;transition:transform 1s var(--ease)}
.flipw .fa,.flipw .fb{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;border-radius:26px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;background-image:linear-gradient(180deg,#1C1930,#15131F);box-shadow:inset 0 0 0 1px #FFFFFF1A,0 30px 50px -24px #000}
.flipw .fb{transform:rotateY(180deg);box-shadow:inset 0 0 0 1.5px var(--v),0 30px 50px -24px #000}
.flipw b{font:600 40px/46px var(--F);letter-spacing:-.02em}.flipw small{font:500 13px var(--F);color:var(--t2)}
.flipw.hl .fi,body.hion .flipw .fi{transform:rotateY(180deg)}
/* speaking: eye, ear, mouth */
.sen{display:flex;justify-content:center;align-items:center;gap:22px}
.sen div{display:flex;flex-direction:column;align-items:center;gap:10px;transition:all .8s var(--ease)}
.sen img{width:64px;height:64px;filter:drop-shadow(0 12px 16px #000a)}
.sen span{font:600 13px var(--F);color:var(--t2)}
.sen.hl div{opacity:.25;transform:scale(.8)}.sen.hl div.k{opacity:1;transform:scale(1.7)}.sen.hl div.k span{color:var(--mint)}
/* speak a lot: a counter that keeps climbing */
.ctr{font:700 92px/96px var(--F);letter-spacing:-.04em;background:linear-gradient(180deg,#fff,#A79BFF);-webkit-background-clip:text;background-clip:text;color:transparent}
.ctrl{font:500 15px/20px var(--F);color:var(--t2)}
.eq3{display:flex;justify-content:center;gap:5px;height:44px;align-items:center;margin-top:16px}.eq3 i{width:5px;border-radius:3px;background:var(--v);animation:eq .5s ease-in-out infinite alternate;animation-delay:calc(var(--i)*70ms)}
/* first phrase: your sentence lights up */
.yours{left:24px;right:24px;text-align:center;font:600 32px/42px var(--F);letter-spacing:-.02em}
.yours span{color:#FFFFFF33;transition:color .3s var(--d)}.sc.on .yours span{color:var(--mint)}
/* John: one picture, the words pinned to it */
.pin{position:absolute;left:24px;width:364px;height:300px;border-radius:26px;overflow:hidden;box-shadow:0 0 0 1px #FFFFFF26,0 30px 50px -24px #000}
.pin img{width:100%;height:100%;object-fit:cover}
.tagp{position:absolute;display:flex;align-items:center;gap:6px;padding:6px 11px 6px 8px;border-radius:999px;background:#F5F4FA;color:#0D0B16;font:600 13px var(--F);box-shadow:0 10px 20px -8px #000;--from:scale(.3);transition:opacity .3s var(--d),transform .6s var(--spring) var(--d)!important}
.tagp i{width:8px;height:8px;border-radius:50%;background:#6FA8F0;box-shadow:0 0 0 4px #6FA8F044}
.scn3{display:flex;justify-content:center;gap:8px}
.scn3 span{padding:8px 14px;border-radius:999px;background:#FFFFFF0D;box-shadow:inset 0 0 0 1px #FFFFFF1A;font:600 14px var(--F);color:var(--t2);transition:all .4s}
.scn3 span.hl{background:#8EC5FF26;box-shadow:inset 0 0 0 1.5px #8EC5FF;color:#fff}
/* Lisa: the wrong word morphs into the right one */
.morph{left:0;right:0;text-align:center;font:600 30px/40px var(--F);letter-spacing:-.02em}
.mw{position:relative;display:inline-block;width:128px;height:40px;vertical-align:top}
.mw span{position:absolute;left:0;right:0;top:0;transition:all .7s var(--ease)}
.mw .x{color:#FF9A9A;text-decoration:line-through;text-decoration-thickness:3px}
.mw .y{color:var(--mint);opacity:0;transform:translateY(24px)}
.morph.hl .x{opacity:0;transform:translateY(-24px)}.morph.hl .y{opacity:1;transform:none}
.rule{left:0;right:0;display:flex;justify-content:center}.rule span{padding:8px 14px;border-radius:12px;background:#5BE3A61A;box-shadow:inset 0 0 0 1px #5BE3A666;font:600 14px var(--F);color:var(--mint)}
/* done */
.chk{position:absolute;left:146px;width:120px;height:120px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#7DF2BF,#2FA874);display:grid;place-items:center;box-shadow:0 0 60px #5BE3A655;--from:scale(.3)}
.chk path{stroke-dasharray:1 1;stroke-dashoffset:1;transition:stroke-dashoffset .6s var(--ease) .5s}.sc.on .chk path{stroke-dashoffset:0}
.path3{position:absolute;left:40px;width:332px;height:120px}
.path3 path{stroke-dasharray:1 1;stroke-dashoffset:1;transition:stroke-dashoffset 2s var(--ease) .4s}.sc.on .path3 path{stroke-dashoffset:0}
.path3 circle{opacity:0;transform-box:fill-box;transform-origin:center;transform:scale(.3);transition:all .5s var(--spring) var(--d)}.sc.on .path3 circle{opacity:1;transform:none}
'''
s=R(s,"</style>",CSS+"</style>")
s=R(s,'<div id="bubble">','<div id="gloss"></div><div id="glossTip">Tap a highlighted word for its meaning</div>\n  <div id="bubble">')
ICON=lambda n:f'assets/3d-stim/{n}.png'
JS=r'''
/* ================= Direction B logic ================= */
LAYS.y={corner:[164,108,84],up:[164,108,84],exit:[-120,108,84],shift:0};
/* Karaoke: words light up as Sarah says them (spread across the caption's time). */
let kws=[],kwA=0,kwB=1;
HOOK.caption=[el=>{if(!el.closest('#bubble'))return;kws=[];const walk=nd=>{[...nd.childNodes].forEach(c=>{if(c.nodeType===3){const parts=c.textContent.split(/(\s+)/);const f=document.createDocumentFragment();parts.forEach(p=>{if(!p)return;if(/^\s+$/.test(p))f.appendChild(document.createTextNode(p));else{const sp=document.createElement('span');sp.className='kw';sp.textContent=p;f.appendChild(sp);kws.push(sp)}});c.replaceWith(f)}else if(c.nodeType===1&&c.tagName!=='SMALL')walk(c)})};walk(el);
  const t=v.currentTime;let a=-1,b=9e9;for(const x of CAP){if(x[0]<=t)a=x[0];else{b=x[0];break}}kwA=a;kwB=Math.min(b,a+Math.max(1.6,kws.length*.34))-.25}];
HOOK.tick.push(t=>{if(!kws.length)return;const p=(t-kwA)/(kwB-kwA);const n=Math.floor(p*kws.length+.6);kws.forEach((k,i)=>k.classList.toggle('said',i<n))});
/* Meaning on tap: highlighted words open a small gloss. */
const GL={confidence:'आत्मविश्वास',fluency:'धाराप्रवाह',naturally:'स्वाभाविक रूप से','few weeks':'कुछ हफ़्ते','surprise people':'लोगों को हैरान करना','at work':'काम पर','personal life':'निजी ज़िंदगी',understanding:'समझना',translate:'अनुवाद',speaking:'बोलना','speak a lot':'खूब बोलना','fluent together':'साथ में धाराप्रवाह','first phrase':'पहला वाक्य',meaning:'मतलब','tap on it':'उस पर टैप करें','personal dictionary':'अपनी डिक्शनरी',team:'टीम',vocab:'शब्दावली',roleplay:'अभिनय अभ्यास','real-life scenarios':'असली परिस्थितियाँ',work:'काम',meetings:'मीटिंग','social life':'सामाजिक जीवन',grammar:'व्याकरण',correctly:'सही तरीके से',together:'साथ मिलकर','personal learning journey':'सीखने की यात्रा','three sentences':'तीन वाक्य','English level':'इंग्लिश स्तर',simple:'आसान'};
$('#bubble').addEventListener('click',e=>{const em=e.target.closest('em');if(!em)return;e.stopPropagation();const w=em.textContent.replace(/["“”]/g,'').trim().toLowerCase();const g=GL[w];if(!g)return;const r=em.getBoundingClientRect(),S=$('#screen').getBoundingClientRect(),k=S.width/412;const el=$('#gloss');el.innerHTML=`<small>${em.textContent}</small>${g}`;el.style.left=Math.max(12,Math.min(300,(r.left-S.left)/k-10))+'px';el.style.top=((r.bottom-S.top)/k+8)+'px';el.classList.add('on');clearTimeout(el._t);el._t=setTimeout(()=>el.classList.remove('on'),2400)});
function buildB(){
 const S=k=>$(`.sc[data-sc="${k}"]`);
 S('conf').innerHTML=`<div id="cb" class="vb a" data-at="9.2" data-hl="11.3" style="top:300px"><svg width="300" height="300" viewBox="0 0 300 300">
   <path class="sh" d="M60 70h180a24 24 0 0 1 24 24v92a24 24 0 0 1-24 24H130l-40 34v-34H60a24 24 0 0 1-24-24V94a24 24 0 0 1 24-24z" fill="none" stroke="#FFFFFF66" stroke-width="3"/>
   <path class="sm" d="M60 70h180a24 24 0 0 1 24 24v92a24 24 0 0 1-24 24H130l-40 34v-34H60a24 24 0 0 1-24-24V94a24 24 0 0 1 24-24z" fill="#8B84FF22" stroke="#A79BFF" stroke-width="3"/>
   <path class="wl w1" d="M70 140h14l6-22 8 40 6-26 6 14h10l5-30 7 46 6-20h12l6 12 6-24 8 34 6-12h14" stroke="#FFFFFF66"/>
   <path class="wl w2" pathLength="1" d="M70 140c20-30 40 30 60 0s40 30 60 0 40 30 60 0"/></svg>
   <div class="lab2" style="top:262px">hesitant → fluent</div></div>`;
 S('weeks').innerHTML=`<div class="big a" style="top:420px"><div class="grow">${[['hi','16px',.35],['hello','22px',.55],['Hello!','30px',.8],['Hi, I’m…','38px',1]].map((w,i)=>`<span style="--fs:${w[1]};--o:${w[2]};--d:${.4+i*.6}s">${w[0]}</span>`).join('')}</div><div class="wkl"><span>Week 1</span><span>Week 2</span><span>Week 3</span><span>Week 4</span></div></div>
   <div class="ping a" data-at="16.3" style="left:250px;top:330px;--d:0s">😮 Is that you?</div><div class="ping a" data-at="16.9" style="left:40px;top:360px;--d:0s">👏 So clear!</div>`;
 S('life').innerHTML=`<div class="win2 a" data-at="18.6" style="left:34px;top:330px;rotate:-4deg"><img src="assets/scenes/work.jpg" alt=""><b>At work</b></div>
   <div class="win2 a" data-at="20.0" style="left:208px;top:350px;rotate:4deg"><img src="assets/scenes/life.jpg" alt=""><b>In life</b></div>`;
 S('tip').innerHTML=`<div class="flipw a" data-at="23.9" data-hl="27.6" style="top:360px"><div class="fi"><div class="fa"><b>confidence</b><small>Don’t know it? Tap translate.</small></div><div class="fb"><b>आत्मविश्वास</b><small>confidence</small></div></div></div>`;
 S('speak').innerHTML=`<div class="big a" data-at="30.4" style="top:390px"><div class="sen" data-hl="32.85"><div><img src="${'assets/3d-stim/learn.png'}" alt=""><span>Reading</span></div><div><img src="assets/3d/headphone.png" alt=""><span>Listening</span></div><div class="k"><img src="assets/3d-stim/speak.png" alt=""><span>Speaking</span></div></div></div>`;
 S('lots').innerHTML=`<div class="big a" data-at="34.4" style="top:360px"><div class="ctr" id="ctr">0</div><div class="ctrl">phrases you’ll say this month</div><div class="eq3">${Array.from({length:18},(_,i)=>`<i style="--i:${i};height:${10+((i*37)%30)}px"></i>`).join('')}</div></div>`;
 S('first').innerHTML=`<div class="yours" style="top:390px">${'Hi Sarah, my name is Padmini'.split(' ').map((w,i)=>`<span style="--d:${(.4+i*.22).toFixed(2)}s">${w}</span>`).join(' ')}</div><div class="rule a" data-at="63.2" style="top:500px"><span>✓ Your first English phrase</span></div>`;
 S('dict').innerHTML=`<div class="flipw a" style="top:380px"><div class="fi"><div class="fa"><b>confidence</b><small>🔖 Saved to My dictionary</small></div><div class="fb"></div></div></div>`;
 S('john').innerHTML=`<div class="pin a" data-at="102.9" style="top:300px"><img src="assets/scenes/cafe.jpg" alt="">
   <span class="tagp a" data-at="104.6" style="left:46px;top:120px;--d:0s"><i></i>menu</span><span class="tagp a" data-at="104.6" style="left:200px;top:70px;--d:.3s"><i></i>order</span><span class="tagp a" data-at="104.6" style="left:150px;top:200px;--d:.6s"><i></i>the bill</span></div>
   <div class="scn3 big a" data-at="107.1" style="top:626px"><span data-hl="107.5" data-hle="108.15">Work</span><span data-hl="108.15" data-hle="108.95">Meetings</span><span data-hl="109.0">Social life</span></div>`;
 S('lisa').innerHTML=`<div class="morph a" data-at="114.2" data-hl="116.7" style="top:400px">I will <span class="mw"><span class="x">becomes</span><span class="y">become</span></span> fluent.</div><div class="rule a" data-at="117.3" style="top:470px"><span>will + base verb</span></div>`;
 S('done').innerHTML=`<div class="chk a" data-at="142.0" style="top:330px"><svg width="56" height="56" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#062014" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" pathLength="1"/></svg></div><div class="big a" data-at="143.3" style="top:480px;font:600 22px/28px var(--F)">You spoke English on Day 1.</div>`;
 S('next').innerHTML=`<svg class="path3" style="top:400px" viewBox="0 0 332 120"><path d="M10 100C80 100 90 30 166 40S260 20 322 14" fill="none" stroke="#A79BFF" stroke-width="3" stroke-linecap="round" stroke-dasharray="1 1" pathLength="1"/>${[[10,100,'.4s'],[166,40,'1.2s'],[322,14,'2s']].map(c=>`<circle cx="${c[0]}" cy="${c[1]}" r="8" fill="#0D0B16" stroke="#A79BFF" stroke-width="3" style="--d:${c[2]}"/>`).join('')}</svg>
   <div class="big a" data-at="146.5" style="top:540px;font:500 14px var(--F);color:var(--t2)">Exercises → Your journey</div>`;
}
let ctrT;HOOK.enter.push(b=>{clearInterval(ctrT);if(b.id==='lots'){let n=0;ctrT=setInterval(()=>{n=Math.min(1200,n+37);const e=$('#ctr');if(e)e.textContent=n.toLocaleString()+(n>=1200?'+':'');if(n>=1200)clearInterval(ctrT)},40)}});
'''
s=R(s,"/* ---------- Build ---------- */",JS+"/* ---------- Build ---------- */")
s=R(s,"buildGoal();applyLayout(LAY,false);","buildGoal();buildB();applyLayout(LAY,false);")
open('prototype/dir-b.html','w',encoding='utf-8').write(s);print('B built',len(s))
