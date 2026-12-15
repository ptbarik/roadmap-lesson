# Direction A · "Step inside": immersive, story-led. Full-bleed scenes, Sarah as a floating guide, cinematic subtitles.
import sys;sys.path.insert(0,'d9');from base import base,R
s=base('a','Step inside','immersive, story-led')
CK='<svg width="18" height="18" viewBox="0 0 20 20"><circle cx="10" cy="10" r="9" fill="#5BE3A633"/><path d="M6 10.3l2.7 2.7L14.3 7.4" fill="none" stroke="#5BE3A6" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLAY='<svg width="12" height="12" viewBox="0 0 12 12"><path d="M3 1.8v8.4L10 6z" fill="#fff"/></svg>'
BARS=''.join(f'<i style="height:{h}px"></i>' for h in [5,9,14,8,12,18,10,6,13,16,8,5,11,7])
CSS='''
/* ================= Direction A · Step inside ================= */
#stage{z-index:2}
#scn{position:absolute;inset:0;z-index:1;overflow:hidden;background:#0D0B16}
#scn .si{position:absolute;inset:-4%;width:108%;height:108%;object-fit:cover;opacity:0;transition:opacity 1.3s var(--eio);transform:scale(1.04)}
#scn .si.on{opacity:1;animation:kb 16s ease-in-out infinite alternate}
@keyframes kb{0%{transform:scale(1.04) translate(0,0)}100%{transform:scale(1.14) translate(-1.5%,-1%)}}
#scn .scrim{position:absolute;inset:0;background:linear-gradient(180deg,#0D0B16E6 0%,#0D0B1666 22%,#0D0B1600 40%,#0D0B1600 52%,#0D0B16B3 72%,#0D0B16F2 100%);transition:background 1s}
body[data-s=full] #scn .scrim,body[data-s=top] #scn .scrim{background:linear-gradient(180deg,#0D0B16E6 0%,#0D0B16AA 40%,#0D0B16CC 70%,#0D0B16F5 100%)}
#scn .si.blur{filter:blur(14px) saturate(.9)}
.glo{display:none}
/* chapter bar: stories-style */
#chap{position:absolute;left:20px;right:20px;top:48px;height:3px;display:flex;gap:4px;z-index:21}
#chap i{flex:1;border-radius:2px;background:#FFFFFF33;overflow:hidden;position:relative}
#chap i::after{content:"";position:absolute;inset:0;background:#fff;transform-origin:left;transform:scaleX(var(--p,0))}
#chap i:nth-child(1){--p:var(--c0)}#chap i:nth-child(2){--p:var(--c1)}#chap i:nth-child(3){--p:var(--c2)}
body.bk #chap{opacity:0}
#title{text-shadow:0 1px 8px #0008}
#ctitle{position:absolute;inset:0;z-index:25;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;background:radial-gradient(circle at 50% 48%,#0D0B16CC,#0D0B16F2 70%);opacity:0;pointer-events:none;transition:opacity .6s var(--eio)}
#ctitle.on{opacity:1}
#ctitle span{font:600 12px/16px var(--F);letter-spacing:.18em;text-transform:uppercase;color:var(--v2);opacity:0;transform:translateY(8px);transition:all .7s var(--ease) .15s}
#ctitle b{font:600 34px/40px var(--F);letter-spacing:-.02em;opacity:0;transform:translateY(14px);transition:all .8s var(--ease) .3s}
#ctitle small{font:400 15px/22px var(--F);color:var(--t2);opacity:0;transition:opacity .8s .6s}
#ctitle.on span,#ctitle.on b{opacity:1;transform:none}#ctitle.on small{opacity:1}
/* Sarah: a floating guide; the scene does the talking */
body[data-s=corner] #sarah .ph{box-shadow:0 0 0 3px #FFFFFF22,0 12px 30px #0009}
/* cinematic subtitles, one line at a time */
body[data-s=corner] #bubble{top:auto;bottom:128px;left:22px;width:368px;padding:0;background:none;box-shadow:none;border-radius:0;transform-origin:50% 100%}
body[data-s=corner] .bt{left:0;right:0;top:0;text-align:center;font:600 21px/29px var(--F);letter-spacing:-.01em;color:#fff;text-shadow:0 2px 14px #000c,0 0 2px #0008}
body[data-s=corner] .bt.hi{font-size:19px;line-height:30px}
body[data-s=corner] .bt small{font:500 13px/18px var(--F);color:#E9E6F2CC;margin-top:6px}
body[data-s=corner] .bt em{color:#FFE08A;background:linear-gradient(#FFE08A,#FFE08A) no-repeat 0 100%/0 2px;padding-bottom:2px;transition:background-size .8s var(--ease) .35s}
body[data-s=corner] .bt.on em{background-size:100% 2px}
.bt .ww{display:inline-block;opacity:0;transform:translateY(6px);filter:blur(4px)}
.bt.on .ww{animation:wwin .5s var(--eo) both;animation-delay:calc(var(--i)*55ms)}
@keyframes wwin{to{opacity:1;transform:none;filter:none}}
body[data-s=corner] #caps{transform:translateY(240px) scale(.86)}
/* hero words and in-scene cards */
.hero{left:0;right:0;text-align:center;font:600 46px/52px var(--F);letter-spacing:-.03em;background:linear-gradient(180deg,#FFFFFF,#E9E3FF);-webkit-background-clip:text;background-clip:text;color:transparent;text-shadow:none;filter:drop-shadow(0 6px 24px #0009)}
.hero.sm{font-size:30px;line-height:36px}
.kick{left:0;right:0;text-align:center;font:600 12px/16px var(--F);letter-spacing:.18em;text-transform:uppercase;color:#FFFFFFCC;text-shadow:0 1px 10px #000}
.glass{background:#120F22A6;-webkit-backdrop-filter:blur(18px) saturate(1.2);backdrop-filter:blur(18px) saturate(1.2);box-shadow:inset 0 0 0 1px #FFFFFF26,0 24px 50px -20px #000;border-radius:22px}
.note{left:28px;width:356px;padding:12px 14px;display:flex;gap:12px;align-items:center;--from:translateY(-24px) scale(.97)}
.note .ap{width:38px;height:38px;border-radius:10px;background:#5BE3A6;display:grid;place-items:center;flex:none;font:700 15px var(--F);color:#062014}
.note b{display:block;font:600 14px/18px var(--F)}.note span{font:400 14px/19px var(--F);color:#E9E6F2}.note time{margin-left:auto;align-self:flex-start;font:500 11px var(--F);color:#FFFFFF99}
.chipx{display:inline-flex;align-items:center;gap:8px;padding:8px 14px;border-radius:999px;font:600 14px var(--F)}
.chipw{left:0;right:0;display:flex;justify-content:center}
.vnx{height:44px;display:flex;align-items:center;gap:10px;padding:0 14px 0 10px;border-radius:18px;background:var(--v5);box-shadow:0 10px 24px -8px #000}
.vnx .pl{width:26px;height:26px;border-radius:50%;background:#FFFFFF2E;display:grid;place-items:center}.vnx .bars{display:flex;gap:3px;align-items:center}.vnx .bars i{width:2.5px;border-radius:3px;background:#fff;animation:vb 1.1s ease-in-out infinite alternate}.vnx .bars i:nth-child(odd){animation-delay:.3s}.vnx .dur{font:500 12px var(--F);color:#FFFFFFCC}
.vnx.them{background:#FFFFFF24;-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px)}
.trio3{left:0;right:0;display:flex;justify-content:center;gap:18px;font:600 17px var(--F);color:#FFFFFF80;transition:all .6s}
.trio3 span{transition:all .7s var(--ease)}
.trio3.hl span{opacity:.25;transform:scale(.9)}.trio3.hl span.k{opacity:1;color:#fff;transform:scale(1.9) translateY(-14px)}
.fixs{left:28px;width:356px;padding:16px 18px}
.fixs .r{display:flex;align-items:center;gap:10px;font:500 17px/24px var(--F)}.fixs .r+ .r{margin-top:8px}
.fixs s{color:#FF9A9A;text-decoration-thickness:2px}.fixs b{color:var(--mint);font-weight:600}
.sumx{left:28px;width:356px;padding:18px}
.sumx .t3{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:12px}
.sumx .t3 div{padding:12px 6px;border-radius:14px;background:#FFFFFF12;text-align:center}.sumx .t3 b{display:block;font:600 22px/26px var(--F)}.sumx .t3 span{font:500 11px/14px var(--F);color:#E9E6F2B3}
/* exercises: your turn inside the scene */
body.ex.wait:not(.rec):not(.success) #sarah .ph{filter:blur(2.5px) brightness(.75);transition:filter .6s}
#exc{background:#120F22B3!important;-webkit-backdrop-filter:blur(18px);backdrop-filter:blur(18px);box-shadow:inset 0 0 0 1px #FFFFFF26,0 24px 50px -20px #000!important}
#exc .exl{color:#fff}#exc::before{content:"Your turn";position:absolute;right:20px;top:-12px;padding:4px 10px;border-radius:999px;background:var(--mint);color:#062014;font:700 11px/14px var(--F);letter-spacing:.06em;text-transform:uppercase}
/* incoming-call opener */
#start{background:radial-gradient(circle at 50% 38%,#2A2550,#0D0B16 70%)!important;justify-content:center!important;padding:0 40px 0!important}
#start .ring2{position:relative;width:150px;height:150px;margin-bottom:26px}
#start .ring2 img{position:absolute;inset:0;width:150px;height:150px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 4px #8B84FF}
#start .ring2 i{position:absolute;inset:0;border-radius:50%;border:2px solid #8B84FF;animation:callr 2s ease-out infinite}
#start .ring2 i+i{animation-delay:1s}
@keyframes callr{from{transform:scale(1);opacity:.8}to{transform:scale(1.6);opacity:0}}
#start .ans{display:flex;gap:56px;margin-top:40px}
#start .ans span{display:flex;flex-direction:column;align-items:center;gap:8px;font:500 13px var(--F);color:var(--t2)}
#play{width:68px;height:68px;padding:0!important;border-radius:50%!important;background:#34C759!important;display:grid;place-items:center;animation:wig 1.4s ease-in-out infinite}
@keyframes wig{0%,100%{transform:rotate(0)}10%{transform:rotate(-12deg)}20%{transform:rotate(12deg)}30%{transform:rotate(-8deg)}40%{transform:rotate(0)}}
#decl{width:68px;height:68px;border-radius:50%;background:#FF453A;display:grid;place-items:center;opacity:.5}
'''
s=R(s,"</style>",CSS+"</style>")
# scene layer + chapter bar + chapter title card
SC=['room','confidence','surprise','work','life','speaking','chat','cafe','office','meeting','dinner','notebook','team','road','stage','desk','ahead','celebrate']
s=R(s,'<div class="wash" id="washJ">','<div id="scn">'+''.join(f'<img class="si" data-k="{k}" src="assets/scenes/{k}.jpg" alt="">' for k in SC)+'<div class="scrim"></div></div>\n  <div id="chap"><i></i><i></i><i></i></div><div id="ctitle"><span></span><b></b><small></small></div>\n  <div class="wash" id="washJ">')
# opener: Sarah is calling
import re
s=re.sub(r'<div class="over" id="start">.*?</div>\n','''<div class="over" id="start"><div class="ring2"><i></i><i></i><img src="assets/sarah.png" alt=""></div><h2>Sarah is calling…</h2><p>Day 1 · Your first English conversation</p>
    <div class="ans"><span><span id="decl"><svg width="28" height="28" viewBox="0 0 24 24"><path d="M3 15c5-5 13-5 18 0l-2.5 2.5-3-1.5v-2.5a10 10 0 0 0-7 0V16l-3 1.5z" fill="#fff"/></svg></span>Later</span><span><button class="cta" id="play" aria-label="Answer"><svg width="28" height="28" viewBox="0 0 24 24"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z" fill="#fff"/></svg></button>Answer</span></div></div>
''',s,count=1,flags=re.S)
JS=f'''
/* ================= Direction A logic ================= */
LAYS.z={{corner:[20,112,88],up:[20,112,88],exit:[-120,112,88],shift:0}};
const BG=[[0,'room'],[8.75,'confidence'],[13.75,'surprise'],[18.25,'work'],[19.9,'life'],[22.25,'room'],[30.1,'speaking'],[34.25,'chat'],[38.95,'room'],[102.75,'cafe'],[107.45,'office'],[108.1,'meeting'],[108.95,'dinner'],[110.2,'room'],[114.05,'notebook'],[118.7,'team'],[127.7,'road'],[137.6,'stage'],[139.45,'desk'],[140.45,'ahead'],[141.7,'celebrate'],[146.2,'road']];
let bgNow='';function setBG(k){{if(k===bgNow)return;bgNow=k;$$('#scn .si').forEach(e=>e.classList.toggle('on',e.dataset.k===k))}}
HOOK.tick.push(t=>{{let k='room';for(const [a,b] of BG)if(t>=a)k=b;if(B[cur]&&B[cur].app)k='room';setBG(k);$$('#scn .si').forEach(e=>e.classList.toggle('blur',e.dataset.k==='room'))}});
HOOK.caption=[el=>{{if(!el.closest('#bubble'))return;let n=0;const walk=nd=>{{[...nd.childNodes].forEach(c=>{{if(c.nodeType===3){{const parts=c.textContent.split(/(\\s+)/);const f=document.createDocumentFragment();parts.forEach(p=>{{if(!p)return;if(/^\\s+$/.test(p))f.appendChild(document.createTextNode(p));else{{const sp=document.createElement('span');sp.className='ww';sp.style.setProperty('--i',n++);sp.textContent=p;f.appendChild(sp)}}}});c.replaceWith(f)}}else if(c.nodeType===1&&c.tagName!=='SMALL')walk(c)}})}};walk(el)}}];
const CHT=[null,['Chapter 2','Meet your coaches','Three people, one goal: you speaking.'],['Chapter 3','Find your level','Two more sentences to go.']];
HOOK.chapter=[k=>{{if(!CHT[k]||!hasRun)return;const c=$('#ctitle');c.children[0].textContent=CHT[k][0];c.children[1].textContent=CHT[k][1];c.children[2].textContent=CHT[k][2];c.classList.add('on');setTimeout(()=>c.classList.remove('on'),1900)}}];
function buildA(){{
 const S=k=>$(`.sc[data-sc="${{k}}"]`);
 S('conf').innerHTML=`<div class="kick a" data-at="9.3" style="top:226px">What we'll build</div>
   <div class="hero a" data-at="10.25" style="top:252px;--from:translateY(14px) scale(.96)">Confidence</div>
   <div class="hero sm a" data-at="11.3" style="top:310px">&amp; fluency</div>`;
 S('weeks').innerHTML=`<div class="hero sm a" data-at="14.1" style="top:236px">In a few weeks…</div>
   <div class="note glass a" data-at="16.3" style="top:300px"><span class="ap">AK</span><div><b>Ananya</b><span>Wait, is that you speaking? You sound so different 😮</span></div><time>now</time></div>`;
 S('life').innerHTML=`<div class="chipw a" data-at="18.6" style="top:240px"><span class="chipx glass">💼 At work</span></div>
   <div class="chipw a" data-at="20.0" style="top:290px"><span class="chipx glass">🍽️ In your personal life</span></div>`;
 S('tip').innerHTML=`<div class="langw a" data-at="26.8" style="top:560px"><div class="lr" style="justify-content:center"><span>English</span><span class="on">हिन्दी</span><span>தமிழ்</span><span>বাংলা</span></div></div>`;
 S('speak').innerHTML=`<div class="trio3 a" data-at="30.4" data-hl="32.85" style="top:270px"><span>Reading</span><span>Listening</span><span class="k">Speaking</span></div>`;
 S('lots').innerHTML=`<div class="a" data-at="34.6" style="left:28px;top:300px;--from:translateX(-16px)"><div class="vnx them"><span class="pl">{PLAY}</span><span class="bars">{BARS}</span><span class="dur">0:04</span></div></div>
   <div class="a" data-at="35.5" style="right:28px;top:360px;--from:translateX(16px)"><div class="vnx"><span class="pl">{PLAY}</span><span class="bars">{BARS}</span><span class="dur">0:05</span></div></div>
   <div class="a" data-at="36.4" style="left:28px;top:420px;--from:translateX(-16px)"><div class="vnx them"><span class="pl">{PLAY}</span><span class="bars">{BARS}</span><span class="dur">0:03</span></div></div>
   <div class="a" data-at="37.3" style="right:28px;top:480px;--from:translateX(16px)"><div class="vnx"><span class="pl">{PLAY}</span><span class="bars">{BARS}</span><span class="dur">0:06</span></div></div>`;
 S('first').innerHTML=`<div class="a" data-at="62.2" style="right:28px;top:300px"><div class="vnx"><span class="pl">{PLAY}</span><span class="bars">{BARS}</span><span class="dur">0:03</span></div></div>
   <div class="chipw a" data-at="62.9" style="top:370px"><span class="chipx glass">{CK} Your first English phrase</span></div>`;
 S('dict').innerHTML=`<div class="chipw a" data-at="88.4" style="top:300px"><span class="chipx glass">🔖 “confidence” saved to My dictionary</span></div>`;
 S('john').innerHTML=`<div class="kick a" data-at="102.9" style="top:240px">Real-life scenarios</div>
   <div class="chipw a" data-at="104.6" style="top:268px"><span class="chipx glass">☕ At a café</span></div>
   <div class="chipw a" data-at="107.45" style="top:318px"><span class="chipx glass">💼 At work</span></div>
   <div class="chipw a" data-at="108.15" style="top:368px"><span class="chipx glass">🗣️ In meetings</span></div>
   <div class="chipw a" data-at="108.95" style="top:418px"><span class="chipx glass">🥂 With friends</span></div>`;
 S('lisa').innerHTML=`<div class="fixs glass a" data-at="114.2" style="top:300px"><div class="r"><span class="eb2" style="width:66px">You said</span><span>I will <s>becomes</s> …</span></div><div class="r a" data-at="116.7"><span class="eb2" style="width:66px;color:var(--mint)">Better</span><span>I will <b>become</b> fluent.</span></div></div>`;
 S('done').innerHTML=`<img class="medal a" data-at="142.0" src="assets/3d-stim/earned.png" style="left:162px;top:220px;width:88px;height:88px" alt="">
   <div class="sumx glass a" data-at="143.3" style="top:330px"><div class="eb2">Introduction complete</div><div style="font:600 19px/25px var(--F);margin-top:6px">You spoke English on Day 1.</div><div class="t3"><div><b>4</b><span>phrases spoken</span></div><div><b>1</b><span>word saved</span></div><div><b>3/3</b><span>sentences read</span></div></div></div>`;
 S('next').innerHTML=`<div class="sumx glass a" data-at="146.5" style="top:300px"><div class="eb2">Up next</div><div style="font:600 19px/25px var(--F);margin-top:6px">Fun exercises from what you just said</div><div style="font:400 14px/20px var(--F);color:#E9E6F2B3;margin-top:6px">Then your personal learning journey.</div></div>`;
}}
HOOK.enter.push=HOOK.enter.push;
'''
s=R(s,"/* ---------- Build ---------- */",JS+"/* ---------- Build ---------- */")
s=R(s,"buildGoal();applyLayout(LAY,false);","buildGoal();buildA();applyLayout(LAY,false);")
s=s.replace("HOOK.enter.push=HOOK.enter.push;\n","")
open('prototype/dir-a.html','w',encoding='utf-8').write(s);print('A built',len(s))
