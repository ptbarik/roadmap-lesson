# Builds d10/engage.py (iteration 2b): the Firsts badge (in-call drop-in card for small firsts, the Rise entrance
# for finishing the lesson), a Duolingo-style progress bar with combo, a calmer mic with feel-good touches,
# a correct-answer sheet for the quiz, stat tiles that pop in, and the kept reading / pronunciation / recap work.
keep_css,keep_js,quiz_js,tail=eval(open('d10/eg_parts_iter2a.py.txt' if __import__('os').path.exists('d10/eg_parts_iter2a.py.txt') else 'eg_parts_iter2a.py.txt').read())
keep_js=keep_js.replace("const s=P(g),t=P(sg[0]);","const s=P(g),t0=tip(),t={x:t0.x,y:t0.y-6,w:0};").replace("(t.x+t.w*F[0])-s.x","t.x-s.x")
# iteration 4: the bar charges when the gem lands (not before); no glow on the word while you read it; the verdict pill carries the win up to the bar
def _R(s,a,b):
    assert a in s,'MISSING '+a[:80];return s.replace(a,b)
keep_js=_R(keep_js,"bump(true);if(b.ex>=1){const g=$('#exF i.on');if(g){","bump(true);if(b.ex<1)setTimeout(()=>win({}),380);if(b.ex>=1){const g=$('#exF i.on');if(!g)setTimeout(()=>win({}),380);if(g){")
keep_js=_R(keep_js,"fill:'forwards'}).onfinish=()=>f.remove()}}})","fill:'forwards'}).onfinish=()=>{f.remove();win({})}}}})")
keep_js=_R(keep_js,"if(st==='rec'){$('#pWord').classList.add('lit')}","if(st==='rec'){$('#pWord').classList.remove('lit')}")
keep_js=_R(keep_js,"snd(sc>=90?'badge_pop':'gem',.7);bump(true)},800)","snd(sc>=90?'badge_pop':'gem',.7);setTimeout(()=>flyPill(sc),700)},800)")
# recap rows: pictures (the three coaches, someone speaking, someone writing) instead of icons
tail=_R(tail,"""f'<div class="im ic" style="--ib:{bg}"><svg viewBox="0 0 24 24">{p}</svg></div>'""","""{'n1':'<div class="im rc tm"><img src="assets/d1/rc_team.jpg" alt=""></div>','n3':'<div class="im rc"><img src="assets/d1/rc_speak.jpg" alt=""></div>','n2':'<div class="im rc"><img src="assets/d1/rc_write.jpg" alt=""></div>'}[n]""")

CSS_NEW=r'''
/* ================= iteration 2b · engagement ================= */
/* ---- progress bar: one thick bar, a highlight stripe, a springy fill, gold when you're on a combo ---- */
body.lpOn #title,body.lpOn #prog{opacity:0!important}
#lp{position:absolute;left:62px;top:17px;width:288px;height:14px;opacity:0;transition:opacity .5s var(--eio),width .55s var(--ease)}
body.lpOn #lp{opacity:1}
body.slotOn #lp{width:238px}
#lp .tr{position:absolute;inset:0;border-radius:999px;background:#FFFFFF1A;box-shadow:inset 0 1px 2px #0005}
#lp .fi{position:absolute;left:0;top:0;bottom:0;width:calc(max(.05,var(--f,0))*100%);border-radius:999px;background:linear-gradient(90deg,#6C63FF,#A39CFF);
  box-shadow:0 0 10px #8B84FF55;transition:width .85s cubic-bezier(.34,1.32,.64,1),background .5s,box-shadow .5s}
#lp .fi::before{content:"";position:absolute;left:7px;right:7px;top:3px;height:3px;border-radius:2px;background:#FFFFFF5C}
#lp .fi::after{content:"";position:absolute;inset:0;border-radius:inherit;background:linear-gradient(100deg,#FFFFFF00 30%,#FFFFFFB0 50%,#FFFFFF00 70%) no-repeat;background-size:240% 100%;background-position:130% 0;opacity:0}
#lp .fi.grow{animation:lpglow .7s ease-out}#lp .fi.grow::after{animation:lpshine .8s ease-out}
@keyframes lpglow{35%{filter:brightness(1.25);box-shadow:0 0 18px #A8A1FFAA}}
@keyframes lpshine{0%{opacity:1;background-position:130% 0}100%{opacity:1;background-position:-130% 0}}
#lp.combo .fi{background:linear-gradient(90deg,#F0A32F,#FFD27A);box-shadow:0 0 16px #F0A32F88}
#lp .cl{position:absolute;top:-17px;left:calc(max(.05,var(--f,0))*100%);transform:translateX(-80%) translateY(4px) scale(.8);font:800 10px/12px var(--F);letter-spacing:.1em;color:#FFC96E;white-space:nowrap;opacity:0;transition:opacity .3s,transform .45s var(--spring),left .85s cubic-bezier(.34,1.32,.64,1);text-shadow:0 0 10px #F0A32F99}
#lp.combo .cl{opacity:1;transform:translateX(-80%)}
#lp .cl.pop{animation:clpop .5s var(--spring)}@keyframes clpop{40%{transform:translateX(-80%) scale(1.3)}}
#lp .spk{position:absolute;top:50%;width:5px;height:5px;margin:-2.5px;border-radius:50%;pointer-events:none;z-index:3}
/* ---- the badge slot beside the bar ---- */
#bslot{position:absolute;left:312px;top:5px;width:38px;height:38px;opacity:0;transform:scale(.4);transition:opacity .35s var(--eio),transform .5s var(--spring);pointer-events:none}
body.slotOn #bslot{opacity:1;transform:none}
#bslot img{position:absolute;left:0;top:1px;width:38px;height:36px;object-fit:contain;filter:drop-shadow(0 3px 6px #0009)}
#bslot em{position:absolute;right:-6px;bottom:-4px;min-width:17px;height:17px;padding:0 4px;box-sizing:border-box;border-radius:9px;background:#86DB5E;color:#0E2A06;font:800 10px/17px var(--F);font-style:normal;text-align:center;box-shadow:0 0 0 2px #0D0B16}
#bslot.bump{animation:slotbump .55s var(--spring)}
@keyframes slotbump{0%{transform:scale(1)}35%{transform:scale(1.35)}100%{transform:scale(1)}}
.bfly{position:absolute;width:76px;height:72px;z-index:75;pointer-events:none;filter:drop-shadow(0 8px 14px #000A)}
/* ---- Firsts · in-lesson drop-in card (from the in-call achievement) ---- */
#ftoast{position:absolute;left:14px;right:14px;top:50px;z-index:74;display:flex;align-items:center;gap:14px;padding:14px 18px 14px 14px;border-radius:26px;
  background:rgb(30 25 44 / 86%);border:1px solid #FFFFFF1F;-webkit-backdrop-filter:blur(22px) saturate(1.3);backdrop-filter:blur(22px) saturate(1.3);
  box-shadow:0 18px 40px #0008;opacity:0;transform:translateY(-170px);overflow:hidden;cursor:pointer;touch-action:none;pointer-events:none}
#ftoast.live{pointer-events:auto}
#ftoast .sweep{position:absolute;top:-40px;bottom:-40px;width:70px;left:-120px;transform:rotate(18deg);background:linear-gradient(90deg,#FFFFFF00,#FFFFFF29,#FFFFFF00);pointer-events:none}
#ftoast .fs{position:relative;width:76px;height:80px;flex-shrink:0;perspective:420px}
#ftoast .fmini{position:absolute;left:-82px;top:-87px;width:240px;height:254px;transform-origin:120px 127px;transform-style:preserve-3d;opacity:0}
.fmini>svg,.fbw>svg{position:absolute;left:0;top:0;overflow:visible}
#ftoast .fg{position:absolute;left:2px;top:2px;width:72px;height:76px;overflow:visible;opacity:0;pointer-events:none}
#ftoast .ft{display:flex;flex-direction:column;gap:3px;min-width:0}
#ftoast .ft>*{opacity:0;transform:translateY(6px)}
#ftoast .fe{font:700 11px/14px var(--F);letter-spacing:.08em;color:#86DB5E}
#ftoast .fh{font:700 18px/23px var(--F);letter-spacing:-.01em;color:#fff}
#ftoast .fu{font:400 14px/19px var(--F);color:#C3BCD6}
#fconf{position:absolute;left:0;top:0;width:412px;height:917px;z-index:76;pointer-events:none}
/* ---- Firsts · full screen Rise (finishing the lesson) ---- */
#frise{position:absolute;inset:0;z-index:73;background:#0D0B16;opacity:0;pointer-events:none;transition:opacity .45s var(--eio);overflow:hidden}
#frise.on{opacity:1;pointer-events:auto}
#frise .light{position:absolute;left:50%;top:-120px;width:620px;height:620px;transform:translateX(-50%);background:radial-gradient(circle,#FFF6E429 0%,#FFECD20F 30%,#FFECD200 62%);pointer-events:none}
#frise .lamp{position:absolute;left:50%;top:58px;width:64px;height:4px;margin-left:-32px;border-radius:4px;background:#FFF8EC8C;filter:blur(3px)}
#frise .bgshine{position:absolute;left:-54px;top:31px;width:520px;height:520px;pointer-events:none;opacity:0}
#frise .halo{position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle,#F2649F6B 0%,#F2649F29 26%,#86DB5E1A 40%,#86DB5E00 62%)}
#frise .rays{position:absolute;inset:0;border-radius:50%;background:repeating-conic-gradient(from 0deg,#FFEEF626 0deg 5deg,#FFEEF600 9deg 30deg);-webkit-mask-image:radial-gradient(circle,#000 0%,#000 18%,transparent 66%);mask-image:radial-gradient(circle,#000 0%,#000 18%,transparent 66%)}
#frise .rays.thin{background:repeating-conic-gradient(from 12deg,#E1FACD1A 0deg 1.5deg,#E1FACD00 3deg 22deg)}
#frise .stage{position:absolute;left:0;top:140px;width:412px;height:330px;perspective:640px;perspective-origin:50% 40%}
#frise .fbw{position:absolute;left:86px;top:24px;width:240px;height:254px;transform-style:preserve-3d;will-change:transform}
#frise .floor{position:absolute;left:106px;top:262px;width:200px;height:34px;border-radius:50%;background:radial-gradient(closest-side,#000B,#0000);filter:blur(6px)}
#frise canvas{position:absolute;left:0;top:0;width:412px;height:917px;pointer-events:none}
#frise .copy{position:absolute;left:24px;right:24px;top:500px;display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center}
#frise .copy>*,#frise .cta{opacity:0;transform:translateY(14px);transition:opacity 420ms ease-out,transform 520ms cubic-bezier(.2,.8,.2,1)}
#frise.go .copy>*,#frise.go .cta{opacity:1;transform:none}
#frise.go .copy>:nth-child(2){transition-delay:80ms}#frise.go .copy>:nth-child(3){transition-delay:160ms}#frise.go .cta{transition-delay:260ms}
#frise .feb{font:600 13px/16px var(--F);letter-spacing:.08em;color:#86DB5E}
#frise .tt{font:700 34px/40px var(--F);letter-spacing:-.02em;color:#F5F4FA}
#frise .sb{font:400 16px/22px var(--F);color:#A29EB8}
#frise .cta{position:absolute;left:24px;right:24px;bottom:44px;height:56px;border-radius:999px;background:linear-gradient(180deg,#FFFFFF,#EDEBF6);color:#0D0B16;font:600 17px/56px var(--F);text-align:center;cursor:pointer}
#frise.fly .copy,#frise.fly .cta,#frise.fly .bgshine,#frise.fly .floor{opacity:0!important;transition:opacity .3s}
/* ---- the mic: the original rings, plus a soft breathing glow, gentle ripples and a small bloom when you nail it ---- */
#mfx{position:absolute;width:220px;height:220px;margin:-110px 0 0 -110px;pointer-events:none;z-index:8;opacity:0;transition:opacity .35s}
#mfx.on{opacity:1}
#mfx .gw{position:absolute;inset:40px;border-radius:50%;background:radial-gradient(circle,#8B84FF55 0%,#8B84FF00 68%);opacity:0;transition:opacity .5s}
#mfx.idle .gw{opacity:.6;animation:gwb 2.6s ease-in-out infinite}
#mfx.rec .gw{opacity:1;animation:gwb 1.1s ease-in-out infinite}
@keyframes gwb{50%{transform:scale(1.14)}}
#mfx .rp{position:absolute;inset:68px;border-radius:50%;border:1.5px solid #A8A1FF;opacity:0}
#mfx.rec .rp{animation:rpl 1.8s cubic-bezier(.2,.6,.3,1) infinite}#mfx.rec .rp+.rp{animation-delay:.9s}
@keyframes rpl{0%{transform:scale(.85);opacity:.45}100%{transform:scale(1.45);opacity:0}}
#mfx .fl{position:absolute;inset:66px;border-radius:50%;box-shadow:0 0 0 2px #86DCC8,0 0 22px #3FB89F88;opacity:0}
#mfx.burst .fl{animation:fl .8s ease-out both}
@keyframes fl{0%{transform:scale(.85);opacity:.9}100%{transform:scale(1.5);opacity:0}}
#mfx .bp{position:absolute;left:50%;top:50%;width:5px;height:5px;margin:-2.5px;border-radius:50%;opacity:0}
#mfx.burst .bp{animation:bpf .8s cubic-bezier(.2,.8,.3,1) both}
@keyframes bpf{0%{transform:translate(0,0) scale(1);opacity:.95}100%{transform:translate(var(--x),var(--y)) scale(.4);opacity:0}}
#mfx .tp{position:absolute;inset:68px;border-radius:50%;background:#FFFFFF2E;opacity:0}
#mfx.tap .tp{animation:tpp .45s ease-out}
@keyframes tpp{0%{transform:scale(.7);opacity:.7}100%{transform:scale(1.25);opacity:0}}
/* ---- quiz: a correct-answer sheet (after Duolingo), a light sweep across the right word ---- */
#qok{position:absolute;left:0;right:0;bottom:0;z-index:12;padding:26px 24px 34px;border-radius:28px 28px 0 0;background:linear-gradient(180deg,#173A33,#122A27);box-shadow:inset 0 1px 0 #86DCC866,0 -24px 60px #0009;transform:translateY(105%);transition:transform .55s cubic-bezier(.2,.9,.3,1.05)}
body.qok #qok{transform:none}
#qok h4{display:flex;align-items:center;gap:10px;font:600 20px/26px var(--F);color:#86DCC8}
#qok h4 i{width:28px;height:28px;border-radius:50%;background:#3FB89F;display:grid;place-items:center;box-shadow:0 0 14px #3FB89F88}
#qok h4 i svg{width:16px;height:16px}
#qok p{font:400 15px/22px var(--F);color:#CFE9E2;margin-top:8px}
#qok p b{color:#fff;font-weight:600}
#qok button{width:100%;height:52px;margin-top:18px;border-radius:999px;background:linear-gradient(180deg,#7DF2BF,#3FC48C);color:#062014;font:600 16px var(--F)}
body.qok #qBtn{opacity:0;pointer-events:none}
#qS u.bl.right{position:relative;overflow:hidden}
#qS u.bl.right::after{content:"";position:absolute;top:-10px;bottom:-10px;width:26px;left:-40px;transform:rotate(18deg);background:linear-gradient(90deg,#FFFFFF00,#FFFFFFCC,#FFFFFF00);animation:swp .7s .1s ease-out both}
@keyframes swp{100%{left:120%}}
/* ---- stat tiles that pop in one by one, with a count-up (after Duolingo's lesson complete) ---- */
.qst{position:absolute;left:24px;width:364px;top:440px;display:flex;gap:10px}
.qst .st2{flex:1;border-radius:16px;padding:2px;background:var(--c);transform:scale(.4);opacity:0}
.qst .st2.in{animation:stin .55s cubic-bezier(.2,1.5,.4,1) both}
@keyframes stin{0%{transform:scale(.4);opacity:0}100%{transform:none;opacity:1}}
.qst .st2 small{display:block;text-align:center;font:800 10px/18px var(--F);letter-spacing:.1em;color:#140F2A}
.qst .st2 b{display:flex;align-items:center;justify-content:center;gap:6px;height:44px;border-radius:14px;background:#15131F;font:700 18px/1 var(--F);color:var(--c)}
.qst .st2 b svg{width:16px;height:16px}
body .sc[data-sc=qdone] .qrev{top:552px!important}
.sumx .t3 div.pop{animation:stin .55s cubic-bezier(.2,1.5,.4,1) both}
.cspk{position:absolute;width:5px;height:5px;border-radius:50%;pointer-events:none;z-index:61}
/* ---- part progress (1/3, 2/3, 3/3): a three-step path that stamps, draws on and unlocks ---- */
.trio{position:relative;width:364px;height:150px}
.trio .tk{position:absolute;left:62px;right:62px;top:37px;height:6px;border-radius:3px;background:#FFFFFF14;overflow:hidden}
.trio .tk b{position:absolute;left:0;top:0;bottom:0;width:calc(var(--t,0)*100%);border-radius:3px;background:linear-gradient(90deg,#3FB89F,#86DCC8);box-shadow:0 0 10px #3FB89F88;transition:width .7s cubic-bezier(.4,0,.2,1)}
.trio .nd{position:absolute;top:0;width:80px;margin-left:-40px;display:flex;flex-direction:column;align-items:center;gap:10px}
.trio .nd:nth-of-type(2){left:62px}.trio .nd:nth-of-type(3){left:182px}.trio .nd:nth-of-type(4){left:302px}
.trio .cc{position:relative;width:80px;height:80px;border-radius:50%;display:grid;place-items:center;background:#1A1726;box-shadow:inset 0 0 0 1.5px #FFFFFF14;transition:background .35s,box-shadow .35s,transform .5s var(--spring)}
.trio .cc>svg.ic{width:30px;height:30px;transition:opacity .25s,transform .4s var(--spring)}
.trio .cc>svg.ic *{stroke:#615C78}
.trio .cc .ck{position:absolute;width:34px;height:34px;opacity:0;transform:scale(.3) rotate(-25deg);transition:opacity .2s,transform .5s cubic-bezier(.2,1.6,.4,1)}
.trio .cc .lk{position:absolute;right:-2px;bottom:-2px;width:26px;height:26px;border-radius:50%;background:#252134;box-shadow:0 0 0 3px #0D0B16;display:grid;place-items:center;transition:opacity .3s,transform .45s var(--spring)}
.trio .cc .lk svg{width:13px;height:13px}
.trio .cc .rg{position:absolute;inset:-6px;width:92px;height:92px;transform:rotate(-90deg);overflow:visible}
.trio .cc .rg circle{fill:none;stroke:#A8A1FF;stroke-width:3;stroke-linecap:round;stroke-dasharray:1 1;stroke-dashoffset:1;opacity:0}
.trio .lb{font:600 12px/16px var(--F);letter-spacing:.04em;color:#615C78;text-align:center;transition:color .3s}
.trio .lb small{display:block;font:700 10px/14px var(--F);letter-spacing:.1em;text-transform:uppercase;color:#A8A1FF;opacity:0;transition:opacity .3s}
/* states */
.trio .nd.act .cc{background:#6C63FF33;box-shadow:inset 0 0 0 1.5px #8B84FF,0 0 28px #6C63FF55}
.trio .nd.act .cc>svg.ic *,.trio .nd.nxt .cc>svg.ic *{stroke:#F5F4FA}
.trio .nd.act .lb,.trio .nd.nxt .lb{color:#F5F4FA}
.trio .nd.act .rg circle{opacity:1;transition:stroke-dashoffset .9s cubic-bezier(.4,0,.2,1)}
.trio .nd.act.fill .rg circle{stroke-dashoffset:0}
.trio .nd.done .cc{background:radial-gradient(circle at 35% 30%,#9BE8D4,#3FB89F 70%);box-shadow:0 0 0 0 #3FB89F00,0 8px 24px -8px #3FB89F}
.trio .nd.done .cc>svg.ic{opacity:0;transform:scale(.5)}
.trio .nd.done .ck{opacity:1;transform:none}
.trio .nd.done .lk,.trio .nd.act .lk,.trio .nd.nxt .lk{opacity:0;transform:scale(.3)}
.trio .nd.done .lb{color:#86DCC8}
.trio .nd.stamp .cc{animation:tstamp .55s cubic-bezier(.2,1.6,.4,1)}
@keyframes tstamp{0%{transform:scale(1.25)}45%{transform:scale(.9)}100%{transform:scale(1)}}
.trio .nd.stamp .cc::after{content:"";position:absolute;inset:-4px;border-radius:50%;box-shadow:0 0 0 3px #86DCC8;animation:tring .7s ease-out both}
@keyframes tring{0%{transform:scale(.9);opacity:1}100%{transform:scale(1.6);opacity:0}}
.trio .nd.nxt .cc{background:#1A1726;box-shadow:inset 0 0 0 1.5px #8B84FF,0 0 0 0 #8B84FF66;animation:tnext 1.8s ease-in-out infinite}
@keyframes tnext{50%{box-shadow:inset 0 0 0 1.5px #A8A1FF,0 0 0 8px #8B84FF00,0 0 24px #6C63FF55}}
.trio .nd.nxt .lb small{opacity:1}
/* recap icons: white, one shared tile colour */
html body .tyl2 .pt .im.ic{background:#FFFFFF14!important}
html body .tyl2 .pt .im.ic svg *{stroke:#F5F4FA!important}

/* ===== iteration 2e ===== */
/* the drop-in badge card never sits on Sarah: she and the content step down while it shows */
#sarah,#bubble,#caps,#stage,#exc,#mic,#tts2,#cant{transition-property:translate,opacity,transform,top,left,width,height,filter,box-shadow,background!important}
body.ftOn #sarah,body.ftOn #bubble,body.ftOn #caps,body.ftOn #stage,body.ftOn #dname{translate:0 84px;transition:translate .6s cubic-bezier(.34,1.2,.64,1)!important}
body:not(.ftOn) #sarah,body:not(.ftOn) #bubble,body:not(.ftOn) #caps,body:not(.ftOn) #stage{transition:translate .55s cubic-bezier(.4,0,.2,1)}
/* no green block on the card after you speak */
#exS2{display:none!important}

/* ===== iteration 2f · the flag lives in a circle that opens into a pill to take a badge ===== */
html body #flag{display:none!important}
#bslot{display:none!important}
body.lpOn #lp{width:280px}
#fwc{position:absolute;right:16px;top:4px;width:40px;height:40px;border-radius:999px;background:#FFFFFF1F;z-index:6;overflow:hidden;
  transition:width .55s cubic-bezier(.32,.72,0,1),background .4s,box-shadow .5s}
#fwc .ic{position:absolute;top:10px;width:20px;height:20px;display:block;overflow:visible}
#fwc .flg{right:10px}
#fwc .shd{right:42px;opacity:0;transform:scale(.6);transition:opacity .3s .12s,transform .5s cubic-bezier(.34,1.4,.64,1) .12s,filter .6s}
body.fwOpen #fwc{width:74px}
body.fwOpen #fwc .shd{opacity:1;transform:none}
body.fwOpen #lp{width:246px}
#lp{transition:opacity .5s var(--eio),width .55s cubic-bezier(.32,.72,0,1)!important}
#fwc.glow{box-shadow:0 0 0 1px #FFFFFF26,0 0 22px #C9BDFF55}
#fwc.glow .shd{filter:drop-shadow(0 0 6px #FFFFFFCC) drop-shadow(0 0 12px #C9BDFF99)}
#fwc .shd .stf{fill:#F5F4FA;opacity:0;transition:opacity .4s}
#fwc.glow .shd .stf{opacity:1}
.bfly2{position:absolute;width:76px;height:72px;z-index:75;pointer-events:none;will-change:transform,opacity,filter}

/* ===== iteration 2g · the 1/3 · 2/3 · 3/3 ring is a metal coin that rises like the Firsts badge ===== */
.cstage{position:relative;width:208px;height:208px;perspective:640px;perspective-origin:50% 40%}
.cstage .rays2{position:absolute;left:50%;top:50%;width:520px;height:520px;margin:-260px;border-radius:50%;pointer-events:none;opacity:0;
  background:repeating-conic-gradient(from 0deg,#FFF6E422 0deg 5deg,#FFF6E400 9deg 30deg);-webkit-mask-image:radial-gradient(circle,#000 0%,#000 16%,transparent 64%);mask-image:radial-gradient(circle,#000 0%,#000 16%,transparent 64%)}
.cstage .halo2{position:absolute;left:50%;top:50%;width:380px;height:380px;margin:-190px;border-radius:50%;pointer-events:none;opacity:0;background:radial-gradient(circle,color-mix(in oklab,var(--bc,#FFC96E) 40%,transparent) 0%,transparent 62%)}
.cstage .floor2{position:absolute;left:24px;top:214px;width:160px;height:26px;border-radius:50%;background:radial-gradient(closest-side,#000B,#0000);filter:blur(6px);opacity:0}
.coin{position:absolute;inset:0;transform-style:preserve-3d;will-change:transform}
.coin>.cl{position:absolute;inset:0;border-radius:50%;backface-visibility:hidden;-webkit-backface-visibility:hidden}
.coin>.ed{background:conic-gradient(from 210deg,#8C8E98,#5A5C64,#B4B6BE,#4A4C54,#8C8E98)}
.coin>.bk{transform:rotateY(180deg) translateZ(11px);background:radial-gradient(circle at 35% 28%,#FFFFFF 0%,#D9DADF 26%,#A9ABB4 58%,#6A6B74 100%);display:grid;place-items:center}
.coin>.bk::before{content:"";position:absolute;inset:18px;border-radius:50%;box-shadow:inset 0 2px 6px #0006,inset 0 -2px 3px #FFFFFF99}
.coin>.bk svg{width:84px;height:84px;filter:drop-shadow(0 2px 0 #FFFFFFAA) drop-shadow(0 -1px 0 #0005)}
html body .coin>.bring{position:absolute!important;inset:0;width:208px!important;height:208px!important;border-radius:50%;
  background:radial-gradient(circle at 34% 26%,#FFFFFF 0%,#E4E5EA 20%,#B4B6BE 52%,#8C8D97 80%,#6A6B74 100%)!important;box-shadow:inset 0 2px 2px #FFFFFFCC,inset 0 -3px 5px #0007,0 18px 36px -14px #000E}
html body .coin>.bring::before{content:"";position:absolute;inset:26px;border-radius:50%;background:radial-gradient(circle at 40% 28%,#2E2856,#141127 72%);box-shadow:inset 0 4px 10px #000C,inset 0 -1px 0 #FFFFFF33,0 1px 0 #FFFFFF88}
html body .coin>.bring svg{z-index:1}
html body .coin>.bring svg circle:first-child{stroke:#0000004D}
html body .coin>.bring .bnum{z-index:2}
html body .coin>.bring .bnum .f{filter:drop-shadow(0 2px 2px #0008)}
html body .coin>.bring .bnum .n i,html body .coin>.bring .bnum .f small{background:linear-gradient(180deg,#FFFFFF 0%,#E4E5EA 45%,#A9ABB4 100%);-webkit-background-clip:text;background-clip:text;color:transparent!important;-webkit-text-fill-color:transparent}
.coin>.gl{position:absolute;inset:0;border-radius:50%;pointer-events:none;z-index:3;transform:translateZ(.5px);mix-blend-mode:screen;
  background:linear-gradient(115deg,#FFFFFF00 30%,#FFFFFF66 46%,#FFFFFF00 58%) no-repeat;background-size:260% 100%}
.bkc.cpre h2,.bkc.cpre p{opacity:0!important;transform:translateY(14px)}
.bkc h2,.bkc p{transition:opacity 420ms ease-out,transform 520ms cubic-bezier(.2,.8,.2,1)}
.bkc p{transition-delay:80ms}

/* ===== iteration 2h · pronounce: whole word again; a quiet verdict pill under the gauge ===== */
html body #pVer{top:654px!important;height:30px;padding:0 12px 0 9px;gap:6px;font:600 13px/16px var(--F)!important;transform:translateX(-50%) translateY(6px);transition:opacity .45s var(--eio),transform .5s cubic-bezier(.34,1.3,.64,1)}
html body #pVer.on{transform:translateX(-50%)}
html body #pVer svg{width:13px;height:13px}
html body #pVer.ex{background:#3FB89F1A;color:#86DCC8;box-shadow:inset 0 0 0 1px #3FB89F59,0 0 18px #3FB89F1F}
html body #pVer.gd{background:#5B9BF01A;color:#9CCBFF;box-shadow:inset 0 0 0 1px #5B9BF059,0 0 18px #5B9BF01F}
html body #pVer.ok{background:#FFC96E14;color:#FFD9A0;box-shadow:inset 0 0 0 1px #FFC96E4D}
html body #pVer.ex svg path{fill:#86DCC8!important}
html body #pVer.gd svg path{stroke:#9CCBFF!important}
html body #pVer.ok svg path{stroke:#FFD9A0!important}
#pWord.hop{animation:pwhop .5s var(--spring)}@keyframes pwhop{40%{transform:translateY(-6px) scale(1.05)}}
#pWord.lit{filter:drop-shadow(0 0 12px #C9BDFF) brightness(1.25)!important;transition:filter .3s}

/* ===== iteration 3 · motion: every moment keeps a little life (after Duolingo, kept in Stimuler's calm register) ===== */
/* progress bar: a living tip, a gleam that passes every few seconds, notches at each part, +1 on every win, energy on a combo */
#lp .fi{overflow:visible}
#lp .fi .gm{position:absolute;inset:0;border-radius:inherit;overflow:hidden;pointer-events:none}
#lp .fi .gm::after{content:"";position:absolute;top:0;bottom:0;width:40px;left:-50px;background:linear-gradient(100deg,#FFFFFF00,#FFFFFF8C,#FFFFFF00);animation:gleam 4.6s ease-in-out 1.2s infinite}
@keyframes gleam{0%{left:-50px}28%,100%{left:calc(100% + 10px)}}
#lp .fi .tipd{position:absolute;right:2px;top:50%;width:8px;height:8px;margin-top:-4px;border-radius:50%;background:#FFFFFF;box-shadow:0 0 8px #FFFFFF,0 0 16px #C9BDFF;animation:tipb 1.6s ease-in-out infinite}
@keyframes tipb{50%{transform:scale(.6);opacity:.65}}
#lp.combo .fi .tipd{box-shadow:0 0 8px #FFF3D6,0 0 18px #F0A32F}
#lp .fi .nrg{position:absolute;inset:0;border-radius:inherit;opacity:0;background:repeating-linear-gradient(115deg,#FFFFFF00 0 8px,#FFFFFF38 8px 12px,#FFFFFF00 12px 20px);background-size:40px 100%;transition:opacity .4s}
#lp.combo .fi .nrg{opacity:1;animation:nrg .6s linear infinite}
@keyframes nrg{to{background-position:40px 0}}
#lp .nt{position:absolute;top:50%;width:6px;height:6px;margin:-3px;border-radius:50%;background:#FFFFFF33;transition:background .3s,box-shadow .3s;z-index:2}
#lp .nt.on{background:#FFFFFF;box-shadow:0 0 8px #C9BDFF}
#lp .nt.pop{animation:ntpop .6s cubic-bezier(.2,1.6,.4,1)}@keyframes ntpop{40%{transform:scale(2.2)}}
.pl1{position:absolute;z-index:61;pointer-events:none;height:18px;padding:0 6px;border-radius:9px;background:#8B84FF;color:#fff;font:800 11px/18px var(--F);box-shadow:0 0 12px #8B84FF99;white-space:nowrap}
.pl1.gold{background:#F0A32F;color:#2A1B05;box-shadow:0 0 12px #F0A32F99}
/* Sarah: a calm glow while she waits for you, soft listening ripples while you speak */
#sarah .lisn{position:absolute;inset:-6px;border-radius:50%;pointer-events:none;z-index:-1}
#sarah .lisn i{position:absolute;inset:0;border-radius:50%;box-shadow:0 0 0 2px #A8A1FF;opacity:0}
body.wait:not(.rec):not(.success) #sarah .lisn{animation:swait 2.8s ease-in-out infinite}
@keyframes swait{50%{box-shadow:0 0 26px 2px #8B84FF55}}
body.rec #sarah .lisn i{animation:slis 1.6s cubic-bezier(.2,.6,.3,1) infinite}body.rec #sarah .lisn i+i{animation-delay:.8s}
@keyframes slis{0%{transform:scale(.96);opacity:.55}100%{transform:scale(1.22);opacity:0}}
body.rec #sarah .ph{animation:snod 1.3s ease-in-out infinite}@keyframes snod{50%{scale:1.025}}
/* mic: a gentle nudge every few seconds while it waits */
html body.mic.wait:not(.rec):not(.success) #mic{animation:breathe 2s ease-in-out infinite,mbob 4.2s ease-in-out 1s infinite}
@keyframes mbob{0%,78%,100%{translate:0 0}86%{translate:0 -6px}92%{translate:0 1px}}
/* success: a sheen sweeps the card and it lifts a touch */
#exc .shn,.pw .shn{position:absolute;inset:0;border-radius:inherit;overflow:hidden;pointer-events:none;z-index:3}
#exc .shn::after,.pw .shn::after{content:"";position:absolute;top:-20%;bottom:-20%;width:70px;left:-90px;transform:rotate(18deg);background:linear-gradient(90deg,#FFFFFF00,#FFFFFF2E,#FFFFFF00)}
body.success #exc .shn::after,.sc[data-st=ok] .pw .shn::after{animation:shn .8s .05s ease-out both}
@keyframes shn{to{left:110%}}
body.success #exc{animation:lift .55s cubic-bezier(.2,1.4,.4,1)}@keyframes lift{40%{scale:1.025}}
.sc[data-st=ok] .pw{animation:lift .55s cubic-bezier(.2,1.4,.4,1)}
/* a deck: the sentences (and words) still to come sit stacked behind the card */
.deck{position:absolute;pointer-events:none;z-index:0}
.deck i{position:absolute;left:0;right:0;border-radius:24px;background:linear-gradient(180deg,#24233A,#1A1A2C);box-shadow:inset 0 1px 0 #FFFFFF14;transition:all .5s cubic-bezier(.3,.9,.3,1)}
.deck i:nth-child(1){top:10px;bottom:-10px;transform:scaleX(.94);opacity:.75}
.deck i:nth-child(2){top:20px;bottom:-20px;transform:scaleX(.88);opacity:.45}
/* the word sheet, cleaner: word + listen up top, meaning first, a quiet example, one action */
html body #sheet .shw img{display:none}
html body #sheet .shw{gap:12px}
#sheet .shp{width:40px;height:40px;border-radius:50%;background:#FFFFFF14;display:grid;place-items:center;flex-shrink:0;cursor:pointer;transition:transform .2s,background .2s}
#sheet .shp svg{width:18px;height:18px}
#sheet .shp.pl{background:#6C63FF;animation:shpp .9s ease-out}@keyframes shpp{0%{box-shadow:0 0 0 0 #8B84FF99}100%{box-shadow:0 0 0 14px #8B84FF00}}
html body #sheet .shw h4{font:600 32px/38px var(--F)!important}
html body #sheet .shln{margin:18px 0 16px}
html body #sheet .shs .eb2{font-size:11px!important}
html body #sheet .shm{font:500 18px/27px var(--F);color:#F5F4FA}
html body #sheet .she{padding-left:12px;border-left:2px solid #8B84FF66;font:400 15px/23px var(--F);color:#CFCBE3}
html body #sheet .she mark{background:none;color:#FFE3A3;font-weight:600;padding:0;border-bottom:1.5px solid #FFC96E88;border-radius:0}
html body #sheet .shs.sim{flex-direction:row;align-items:center;gap:10px}
html body #sheet .shs.sim .eb2{margin:0}
html body #sheet .shc{display:flex;gap:8px}html body #sheet .shc span{height:30px;padding:0 12px;font-size:14px;line-height:30px!important;display:inline-flex;align-items:center}
html body #sheet .acts .l{display:none}
html body #sheet .acts .s{flex:1}
body[data-b=sheet] #sheet .shh,body[data-b=sheet] #sheet .shs,body[data-b=sheet] #sheet .acts{animation:shup .55s cubic-bezier(.2,.9,.3,1) both}
body[data-b=sheet] #sheet .shs:nth-of-type(1){animation-delay:.08s}body[data-b=sheet] #sheet .shs:nth-of-type(2){animation-delay:.14s}body[data-b=sheet] #sheet .shs:nth-of-type(3){animation-delay:.2s}body[data-b=sheet] #sheet .acts{animation-delay:.26s}
@keyframes shup{0%{transform:translateY(16px);opacity:0}100%{transform:none;opacity:1}}

/* ===== iteration 3b · a dock for the flag and badges; a shimmer instead of the dot; an electric flash on every win ===== */
#lp .fi .tipd{display:none!important}
#lp .fi .gm::after{width:56px;background:linear-gradient(100deg,#FFFFFF00,#FFFFFFA6,#FFFFFF00);animation:gleam 2.8s ease-in-out .6s infinite}
@keyframes gleam{0%{left:-60px}60%,100%{left:calc(100% + 10px)}}
html body #fwc{display:none!important}
html body.lpOn #lp,html body.fwOpen #lp{width:222px!important}
#bdock{position:absolute;right:16px;top:7px;height:34px;display:flex;align-items:center;gap:2px;padding:0 3px;border-radius:999px;background:#FFFFFF14;box-shadow:inset 0 1px 0 #FFFFFF14;z-index:6}
#bdock .db{position:relative;height:28px;min-width:28px;padding:0 5px;border-radius:999px;display:flex;align-items:center;justify-content:center;gap:5px;transition:background .3s,box-shadow .4s}
#bdock .db svg{width:18px;height:18px;flex-shrink:0;overflow:visible}
#bdock .sep{width:1px;height:16px;background:#FFFFFF1F}
#bdock .cnt{font:600 13px/16px var(--F);color:#F5F4FA;font-variant-numeric:tabular-nums;max-width:0;opacity:0;overflow:hidden;transition:max-width .45s cubic-bezier(.32,.72,0,1),opacity .3s}
#bdock.has .cnt{max-width:22px;opacity:1}
#bdock .bd.glow{background:#FFFFFF14;box-shadow:0 0 14px #C9BDFF66}
#bdock .bd.glow svg{filter:drop-shadow(0 0 5px #FFFFFFCC)}
#bdock .bd.pop{animation:dpop .55s cubic-bezier(.2,1.6,.4,1)}@keyframes dpop{40%{transform:scale(1.25)}}
#bdock .cnt.tick{animation:ctick .5s cubic-bezier(.2,1.6,.4,1)}@keyframes ctick{0%{transform:translateY(8px);opacity:0}100%{transform:none;opacity:1}}
/* the electric flash: on a win the fill brightens to a cyan-violet charge, swells, sparks fly off the tip, then it settles back */
#lp .fi .zap{position:absolute;inset:-3px -2px;border-radius:inherit;opacity:0;pointer-events:none;background:linear-gradient(90deg,#7FE7FF,#C9BDFF 60%,#FFFFFF);box-shadow:0 0 14px #7FE7FFCC,0 0 30px #8B84FF99}
#lp.zap .fi .zap{animation:zap .75s cubic-bezier(.2,.8,.3,1)}
@keyframes zap{0%{opacity:0}12%{opacity:1}55%{opacity:.85}100%{opacity:0}}
#lp.zap .fi{animation:zsw .75s cubic-bezier(.2,1.5,.4,1)}@keyframes zsw{18%{transform:scaleY(1.45)}100%{transform:none}}
.zsp{position:absolute;z-index:61;pointer-events:none;width:9px;height:9px}
.zsp::before,.zsp::after{content:"";position:absolute;left:50%;top:50%;background:#FFFFFF;border-radius:2px;box-shadow:0 0 6px #7FE7FF}
.zsp::before{width:2px;height:9px;margin:-4.5px 0 0 -1px}.zsp::after{width:9px;height:2px;margin:-1px 0 0 -4.5px}

/* ===== iteration 4 (2026-11-30) ===== */
/* the learner's name: same white as the sentence, underlined */
html body #exP .nm{text-decoration:underline;text-decoration-color:#A8A1FF;text-decoration-thickness:2px;text-underline-offset:7px;text-decoration-skip-ink:none}
html body #exP .nm:not(.ok):not(.dim){color:inherit!important;-webkit-text-fill-color:currentColor!important;background:none!important;filter:none!important}
html body #exP .nm.ok{text-decoration-color:#3FB89F}
/* thinner card outlines everywhere */
html body.rec #exc{box-shadow:inset 0 0 0 1px #8B84FF,inset 0 1px 0 var(--ds-hair),0 0 40px #6C63FF33!important}
html body.success #exc{box-shadow:inset 0 0 0 1px #3FB89F,inset 0 1px 0 var(--ds-hair)!important}
html body.miss #exc{box-shadow:inset 0 0 0 1px #FFC96E,inset 0 1px 0 var(--ds-hair)!important}
/* "You said" carries the badge you just earned */
html body .said3 .rx{background:none!important;box-shadow:none!important;width:66px!important;height:62px!important;right:-8px!important;bottom:-30px!important}
html body .said3 .rx img{width:66px!important;height:62px!important;object-fit:contain;rotate:-6deg;filter:drop-shadow(0 8px 14px #000B)}
/* progress bar · the charge: the fill takes the win's colour for a beat, swells, and lightning runs along it */
#lp .zz{position:absolute;left:-14px;top:-17px;width:calc(100% + 28px);height:48px;overflow:visible;pointer-events:none;z-index:4}
.zz path,#edge path{fill:none;stroke-linecap:round;stroke-linejoin:round}
.zz path.g,#edge path.g{stroke:var(--bc,#7FE7FF);stroke-width:3.4;opacity:.6;filter:blur(1.6px)}
.zz path.c,#edge path.c{stroke:#FFFFFF;stroke-width:1.15}
#lp .fi .zap{background:linear-gradient(90deg,var(--z1,#7FE7FF),var(--z2,#C9BDFF) 72%,#FFFFFF)!important;box-shadow:0 0 14px var(--z1,#7FE7FF),0 0 30px var(--z2,#8B84FF)!important}
#lp.zchg .fi .zap{animation:zchg 1.15s cubic-bezier(.2,.8,.3,1) both}
@keyframes zchg{0%{opacity:0}10%{opacity:1}72%{opacity:.95}100%{opacity:0}}
#lp.zchg .fi{animation:zsw .75s cubic-bezier(.2,1.5,.4,1)}
#lp.zchg3 .fi .zap{animation:zchg3 1.7s linear both}
@keyframes zchg3{0%{opacity:0}5%{opacity:1}9%{opacity:.45}13%{opacity:1}19%{opacity:.6}24%,78%{opacity:1}100%{opacity:0}}
#lp.zchg3 .fi{animation:zsw3 1s cubic-bezier(.2,1.5,.4,1)}
@keyframes zsw3{14%{transform:scaleY(1.75)}32%{transform:scaleY(1.15)}48%{transform:scaleY(1.5)}100%{transform:none}}
/* a short line near the bar (after Duolingo's "4 IN A ROW") */
#lp .lsay{position:absolute;left:2px;bottom:calc(100% + 5px);font:800 12px/14px var(--F);letter-spacing:.03em;white-space:nowrap;color:var(--sc,#86DCC8);text-shadow:0 0 12px var(--sg,#3FB89F88);opacity:0;pointer-events:none;transform-origin:0 100%}
#lp .lsay.on{animation:sayin 2.6s cubic-bezier(.2,1.3,.4,1) both}
@keyframes sayin{0%{opacity:0;transform:translateY(7px) scale(.85)}12%{opacity:1;transform:none}84%{opacity:1;transform:none}100%{opacity:0;transform:translateY(-3px)}}
/* the screen edge lights up in the bar's colour on a win; two and three in a row bring the thunder */
#edge{position:absolute;inset:0;z-index:58;pointer-events:none;border-radius:inherit;overflow:hidden}
#edge .eg{position:absolute;inset:0;border-radius:inherit;opacity:0;box-shadow:inset 0 0 0 2px var(--ec),inset 0 0 26px 3px var(--ec),inset 0 0 90px var(--ec2)}
#edge .fl{position:absolute;inset:0;background:radial-gradient(ellipse 80% 60% at 50% 50%,#FFFFFF00 40%,var(--ec2) 100%);opacity:0}
#edge svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
#edge path.g{stroke-width:5;opacity:.75;filter:blur(2.4px)}#edge path.c{stroke-width:1.6}
/* tap the word: a highlighter stroke instead of a box */
html body .cap em.tapw,html body .wsub .wk{background:none!important;box-shadow:none!important;border:0!important;border-radius:0!important;padding:0 3px!important;margin:0 -1px!important;isolation:isolate}
html body .cap em.tapw::before,html body .wsub .wk::before{content:"";position:absolute;left:-3px;right:-3px;top:14%;bottom:2%;z-index:-1;border-radius:3px 9px 5px 11px/7px 5px 9px 5px;
  background:linear-gradient(100deg,#FFE07A00 0%,#FFE07AE6 3%,#FFD95EF2 50%,#FFCF4AE6 97%,#FFE07A00 100%);transform:skewX(-9deg) scaleX(0);transform-origin:0 50%;transition:transform .7s cubic-bezier(.6,.05,.3,1) .1s}
html body.lit .cap em.tapw::before,html body[data-b=sheet] .cap em.tapw::before,html body.lit .wsub .wk::before,html body[data-b=sheet] .wsub .wk::before{transform:skewX(-9deg) scaleX(1)}
html body.lit.wait .cap em.tapw::before,html body.lit.wait .wsub .wk::before{animation:hlg 2.6s ease-in-out 1s infinite}
@keyframes hlg{50%{filter:brightness(1.25) saturate(1.1)}}
html body .cap em.tapw::after,html body .wsub .wk::after{display:none!important}
html body.lit .cap em.tapw,html body[data-b=sheet] .cap em.tapw,html body.lit .wsub .wk,html body[data-b=sheet] .wsub .wk{color:#241A00!important;-webkit-text-fill-color:#241A00!important;text-shadow:none!important;transition:color .3s .45s}
html body.lit .cap em.tapw *{color:#241A00!important;-webkit-text-fill-color:#241A00!important}
/* the word sheet is a notepad: rings along the top edge; a calmer Save cue (a soft ring and a passing sheen) */
html body #sheet .hd{opacity:0}
html body #sheet{overflow:visible!important}
#sheet .rings{position:absolute;left:32px;right:32px;top:-16px;height:36px;display:flex;justify-content:space-between;pointer-events:none;z-index:2}
#sheet .rings i{position:relative;width:16px;height:36px;display:block}
#sheet .rings svg{width:16px;height:36px;overflow:visible;filter:drop-shadow(0 2px 1.5px #0009)}
body[data-b=sheet] #sheet .rings i{animation:rgin .55s cubic-bezier(.2,1.5,.4,1) both;animation-delay:calc(.35s + var(--i)*30ms)}
@keyframes rgin{0%{transform:translateY(-8px) scaleY(.6);opacity:0}100%{transform:none;opacity:1}}
html body[data-b=sheet] #save:not(.saved){position:relative;overflow:visible;animation:none!important;box-shadow:0 0 0 1px #C9BDFF99,0 10px 26px -10px #8B84FFAA!important}
html body[data-b=sheet] #save:not(.saved)::after{content:"";position:absolute;inset:0;border-radius:999px;border:0;box-shadow:0 0 0 1.5px #B8B2FF;opacity:0;animation:svring 2.4s cubic-bezier(.2,.7,.3,1) .6s infinite!important;pointer-events:none}
@keyframes svring{0%{opacity:.75;transform:scale(1)}70%,100%{opacity:0;transform:scale(1.06,1.32)}}
html body[data-b=sheet] #save:not(.saved)::before{content:"";position:absolute;inset:0;border-radius:999px;pointer-events:none;
  background:linear-gradient(105deg,#FFFFFF00 35%,#FFFFFFCC 50%,#FFFFFF00 65%) no-repeat;background-size:60% 100%;background-position:-120% 0;animation:svsheen 2.4s ease-in-out .6s infinite}
@keyframes svsheen{0%{background-position:-120% 0}45%,100%{background-position:220% 0}}
html body #save>*{position:relative}
/* Step inside: the caption sits straight on the picture, no box */
html body.reel #bubble#bubble{background:none!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
html body.reel .bt{text-shadow:0 1px 14px #0D0B16F0,0 0 3px #0D0B16AA!important}
/* "Listen & try again" sits clear of the mic */
html body #hint{top:660px!important}
body.hint #mfx{opacity:0!important}
/* pronounce: the word stays plain while you say it; the result line moves up to the bar */
html body .sc[data-sc=pron][data-st=rec] #pWord,html body .sc[data-sc=pron][data-st=ana] #pWord{filter:none!important}
html body .sc[data-sc=pron][data-st=ok] #pSt{opacity:0}
html body .sc[data-sc=pron] #gArc{stroke:url(#rbw)!important}
.pfly{position:absolute!important;z-index:62;margin:0!important;pointer-events:none;transform-origin:50% 50%}
/* practice words open into their card */
.mghost{position:absolute;z-index:62;pointer-events:none;display:flex;justify-content:center;align-items:flex-start;overflow:hidden;box-sizing:border-box}
.mghost span{display:block;position:relative;font-weight:600;letter-spacing:-.02em;white-space:nowrap;line-height:1.18}
.mghost span i{font-style:normal;display:block}
.mghost span .w0{color:#F5F4FA}
.mghost span .w1{position:absolute;left:0;top:0;background:linear-gradient(90deg,#6C63FF,#A8A1FF);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 5px #A8A1FF4D);opacity:0}
html body .sc[data-sc=pron] .pw.mph,html body .sc[data-sc=pron] .pw.mph~*{opacity:0!important;transition:none!important}
html body .sc[data-sc=pron] .pw.mph2,html body .sc[data-sc=pron] .pw.mph2~*{transition:opacity .45s cubic-bezier(.4,0,.2,1)!important}
html body .sc[data-sc=pron] .pw.mph2~*{transition-delay:.18s!important}
/* loading: the next part charges up like the bar */
html body .sc[data-sc=load] .ld{display:none!important}
.ld2{position:absolute;left:0;right:0;top:392px;display:flex;flex-direction:column;align-items:center}
.ld2 .k{font:600 12px/16px var(--F);letter-spacing:.16em;text-transform:uppercase;color:#A8A1FF}
.ld2 .h{font:600 24px/30px var(--F);letter-spacing:-.01em;color:#F5F4FA;margin-top:6px}
.ld2 .tr{position:relative;width:184px;height:8px;border-radius:999px;background:#FFFFFF14;box-shadow:inset 0 1px 2px #0005;margin-top:24px}
.ld2 .tr b{position:absolute;left:0;top:0;bottom:0;width:6%;border-radius:inherit;background:linear-gradient(90deg,#6C63FF,#A39CFF);box-shadow:0 0 12px #8B84FF88;overflow:visible}
.ld2 .tr b::before{content:"";position:absolute;left:5px;right:5px;top:2px;height:2px;border-radius:2px;background:#FFFFFF5C}
.ld2 .tr b i{position:absolute;right:-4px;top:50%;width:9px;height:9px;margin-top:-4.5px;border-radius:50%;background:#FFFFFF;box-shadow:0 0 8px #FFFFFF,0 0 18px #A39CFF}
.ld2.go .tr b{animation:ldf 1.4s cubic-bezier(.45,.05,.25,1) forwards}
@keyframes ldf{0%{width:6%}100%{width:100%}}
.ld2 .s{font:400 14px/20px var(--F);color:#A29EB8;margin-top:16px}
.ld2 .k,.ld2 .h,.ld2 .s{opacity:0;transform:translateY(8px)}
.ld2.go .k,.ld2.go .h,.ld2.go .s{animation:shup .5s cubic-bezier(.2,.9,.3,1) both}.ld2.go .h{animation-delay:.06s}.ld2.go .s{animation-delay:.14s}
/* the part number is polished chrome lettering, not a badge */
.chs{position:relative;width:340px;height:226px;margin:0 auto;perspective:760px;perspective-origin:50% 42%}
.chs .halo2{position:absolute;left:50%;top:44%;width:420px;height:420px;margin:-210px;border-radius:50%;pointer-events:none;opacity:0;background:radial-gradient(circle,color-mix(in oklab,var(--bc,#FFC96E) 30%,transparent) 0%,transparent 60%)}
.chs .rays2{position:absolute;left:50%;top:44%;width:560px;height:560px;margin:-280px;border-radius:50%;pointer-events:none;opacity:0;
  background:repeating-conic-gradient(from 0deg,#FFF6E412 0deg 4deg,#FFF6E400 7deg 30deg);-webkit-mask-image:radial-gradient(circle,#000 0%,#000 10%,transparent 52%);mask-image:radial-gradient(circle,#000 0%,#000 10%,transparent 52%)}
.chw{position:absolute;left:0;top:0;width:340px;height:196px;transform-style:preserve-3d;will-change:transform,opacity}
.chr{display:block;width:340px;height:196px;overflow:visible;filter:drop-shadow(0 18px 22px #000D)}
.chr text{font-family:var(--F);font-weight:800;font-size:156px;letter-spacing:-.035em;text-anchor:middle}
.chr .b{font-size:86px;font-weight:700;letter-spacing:-.02em}
.chr .rim{fill:none;stroke:#FFFFFF70;stroke-width:.9}
.chs .chd{position:absolute;left:0;right:0;top:196px;text-align:center;font:700 13px/16px var(--F);letter-spacing:.34em;padding-left:.34em;text-transform:uppercase;
  background:linear-gradient(180deg,#FFFFFF,#A9ABB4);-webkit-background-clip:text;background-clip:text;color:transparent;opacity:0}
/* 3 in a row: a clean cut-out, a little smaller, no purple halo behind */
html body .sc[data-sc=streak3] .cheer{left:111px!important;top:132px!important;width:190px!important;height:400px!important}
html body .sc[data-sc=streak3] .cheer img{filter:drop-shadow(0 22px 30px #000B)!important}
html body .sc[data-sc=streak3] .cglow{display:none!important}
/* quiz complete: room between the score and the tiles; the bar's own colours */
.qst{top:478px}
body .sc[data-sc=qdone] .qrev{top:584px!important}
html body #qdArc{stroke:url(#qdG)!important}
/* recap rows: pictures, not icons */
html body .tyl2 .pt .im.rc{width:56px!important;height:56px!important;border-radius:16px;overflow:hidden;flex-shrink:0;background:#24213A;box-shadow:inset 0 0 0 1px #FFFFFF14;position:relative}
html body .tyl2 .pt .im.rc img{width:100%;height:100%;object-fit:cover;display:block}
html body .tyl2 .pt .im.rc.tm img{object-fit:contain;padding:2px;box-sizing:border-box}

/* the verdict chip in flight (styled like #pVer, then a glowing spark) */
.pfly2{position:absolute;z-index:62;pointer-events:none;box-sizing:border-box;display:flex;align-items:center;justify-content:center;border-radius:999px;overflow:hidden;
  background:color-mix(in oklab,var(--pc) 14%,#15131F);box-shadow:inset 0 0 0 1px color-mix(in oklab,var(--pc) 45%,transparent),0 0 18px color-mix(in oklab,var(--pc) 45%,transparent);color:var(--pc);font:600 13px/16px var(--F);white-space:nowrap;will-change:transform}
.pfly2 .tx{display:flex;align-items:center;gap:6px}
.pfly2 .tx svg{width:13px;height:13px}
.pfly2 .tx svg path{fill:var(--pc)!important;stroke:var(--pc)!important}
.pfly2.ex .tx svg path{stroke:none!important}
.pfly2.gd .tx svg path,.pfly2.ok .tx svg path{fill:none!important}
.pfly2 .orb{position:absolute;inset:0;border-radius:inherit;background:radial-gradient(circle,#FFFFFF 0%,var(--pc) 45%,transparent 75%);opacity:0;transition:opacity .2s .1s}
.pfly2[style*="scale"] .orb{opacity:1}

/* ===== iteration 7c · Today you learnt: bigger recap cards ===== */
html body .sc .tyl2{left:16px!important;width:380px!important}
html body .sc .tyl2 .pt{gap:14px!important;padding:16px 14px 16px 16px!important;margin-bottom:12px!important;border-radius:24px!important}
html body .sc .tyl2 .pt .im.rc{width:80px!important;height:80px!important;border-radius:20px!important}
html body .sc .tyl2 .pt .tx small{font-size:12px!important;line-height:16px!important}
html body .sc .tyl2 .pt .tx b{font-size:17px!important;line-height:23px!important;margin:3px 0 2px;white-space:nowrap}
html body .sc .tyl2 .pt .tx span{font-size:14px!important;line-height:19px!important}

/* ===== iteration 7 (2026-11-30) ===== */
/* the bar's labels ("5 IN A ROW", "Hurray…") sit flush with the bar's left edge */
html body #lp .cl{left:0!important;transform:translateY(4px) scale(.9)!important;transform-origin:0 100%;top:-19px!important}
html body #lp.combo .cl{transform:none!important}
html body #lp .cl.pop{animation:clpop7 .5s var(--spring)!important}@keyframes clpop7{40%{transform:scale(1.18)}}
html body #lp .lsay{left:0!important}
/* Today you learnt: three Profile-style stat tiles, the number big on top, the words underneath */
html body .tyl2 .ln2{align-items:stretch!important;gap:8px!important;padding:0!important;border-radius:0!important;background:none!important;box-shadow:none!important}
html body .tyl2 .ln2>span{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px;padding:16px 12px 16px 14px!important;white-space:nowrap;word-spacing:0!important;border-radius:20px;
  background:radial-gradient(ellipse 80% 45% at 50% 0%,#DDDDDD0D,#DDDDDD0D),#1A172699!important;box-shadow:inset 0 1px 0 #FFFFFF14!important;font:400 13px/16px var(--F)!important;color:#A29EB8!important}
html body .tyl2 .ln2 b{display:block;margin:0!important;font:500 32px/36px var(--F)!important;letter-spacing:-.02em;color:#F5F4FA!important}
html body .tyl2 .ln2 i{display:none!important}

/* ===== iteration 6 (2026-11-30) ===== */
/* "confidence" on the flip card is white */
html body .tflip .fa b{color:#FFFFFF!important}
/* the highlighter: one flat marker stroke under the word; the word keeps its own colour */
html body.lit .cap em.tapw,html body[data-b=sheet] .cap em.tapw,html body.lit .wsub .wk,html body[data-b=sheet] .wsub .wk{color:inherit!important;-webkit-text-fill-color:currentColor!important;text-shadow:none!important}
html body.lit .cap em.tapw *{color:inherit!important;-webkit-text-fill-color:currentColor!important}
html body .cap em.tapw::before,html body .wsub .wk::before{left:-3px!important;right:-3px!important;top:52%!important;bottom:4%!important;border-radius:3px!important;transform:none!important;
  background:#E9B93C!important;opacity:.9;animation:none!important;filter:none!important;
  clip-path:inset(0 100% 0 0);transition:clip-path .6s cubic-bezier(.6,.05,.25,1) .1s!important}
html body.lit .cap em.tapw::before,html body[data-b=sheet] .cap em.tapw::before,html body.lit .wsub .wk::before,html body[data-b=sheet] .wsub .wk::before{clip-path:inset(0 0 0 0)}
/* saved to dictionary: the same mint as every other green button */
html body #save.saved{background:linear-gradient(180deg,#7DF2BF,#3FC48C)!important;color:#062014!important;box-shadow:0 10px 26px -12px #3FC48C99!important}
html body #save.saved svg path{stroke:#062014!important}
/* card glow: a wide, eased falloff instead of a hard-edged ellipse; the success sheen is broad and soft */
html{--ds-glow:radial-gradient(ellipse 120% 85% at 50% -12%,color-mix(in oklab,var(--g,var(--ds-indigo)) 100%,transparent) 0%,color-mix(in oklab,var(--g,var(--ds-indigo)) 72%,transparent) 18%,color-mix(in oklab,var(--g,var(--ds-indigo)) 42%,transparent) 36%,color-mix(in oklab,var(--g,var(--ds-indigo)) 18%,transparent) 56%,color-mix(in oklab,var(--g,var(--ds-indigo)) 5%,transparent) 76%,transparent 100%)!important}
body{--ds-glow:radial-gradient(ellipse 120% 85% at 50% -12%,color-mix(in oklab,var(--g,var(--ds-indigo)) 100%,transparent) 0%,color-mix(in oklab,var(--g,var(--ds-indigo)) 72%,transparent) 18%,color-mix(in oklab,var(--g,var(--ds-indigo)) 42%,transparent) 36%,color-mix(in oklab,var(--g,var(--ds-indigo)) 18%,transparent) 56%,color-mix(in oklab,var(--g,var(--ds-indigo)) 5%,transparent) 76%,transparent 100%)!important}
#exc .shn::after,.pw .shn::after{width:220px!important;left:-260px!important;transform:rotate(14deg)!important;background:linear-gradient(90deg,#FFFFFF00 0%,#FFFFFF05 20%,#FFFFFF0F 40%,#FFFFFF14 50%,#FFFFFF0F 60%,#FFFFFF05 80%,#FFFFFF00 100%)!important}
body.success #exc .shn::after,.sc[data-st=ok] .pw .shn::after{animation:shn6 1.3s cubic-bezier(.45,.05,.3,1) both!important}
@keyframes shn6{to{left:120%}}
#ftoast .sweep{width:160px!important;background:linear-gradient(90deg,#FFFFFF00,#FFFFFF0D 30%,#FFFFFF1A 50%,#FFFFFF0D 70%,#FFFFFF00)!important}
/* rainbow bar while the score ring is rainbow */
#lp .fi .rbw{position:absolute;inset:0;border-radius:inherit;opacity:0;transition:opacity .45s;background:linear-gradient(90deg,#FF5F6D,#FF9A57 30%,#FFD25E 55%,#B3E25F 78%,#3FD68C);box-shadow:0 0 14px #FFD25E55}
#lp.rbw .fi .rbw{opacity:1}
@keyframes rbmv{to{background-position:-200% 0}}
/* the current that runs along the bar */
#lp .fi .curw{position:absolute;inset:0;border-radius:inherit;overflow:hidden;pointer-events:none;z-index:2}
#lp .fi .cur{position:absolute;left:0;top:50%;width:30px;height:12px;margin-top:-6px;border-radius:50%;pointer-events:none;opacity:0;z-index:2;
  background:radial-gradient(ellipse at 80% 50%,#FFFFFF 0%,#E6FBFFCC 22%,#A9F0FF55 50%,#A9F0FF00 75%);filter:blur(.3px)}
/* quiz complete: Profile-style stat tiles */
html body .qst{gap:8px!important}
html body .qst .st2.st3{display:flex!important;justify-content:space-between;align-items:flex-start;gap:4px;padding:14px 12px 14px 14px!important;border-radius:20px!important;
  background:radial-gradient(ellipse 80% 45% at 50% 0%,#DDDDDD0D,#DDDDDD0D),#1A172699!important;box-shadow:inset 0 1px 0 #FFFFFF14!important}
html body .qst .st2.st3 .sv{display:flex;flex-direction:column;gap:4px;min-width:0}
html body .qst .st2.st3 b{display:block!important;height:auto!important;margin:0!important;padding:0!important;background:none!important;font:500 22px/26px var(--F)!important;letter-spacing:-.02em;color:#F5F4FA!important;white-space:nowrap}
html body .qst .st2.st3 small{display:block;text-align:left!important;font:400 13px/16px var(--F)!important;letter-spacing:0!important;color:#A29EB8!important;white-space:nowrap}
html body .qst .st2.st3 .sic{width:30px;height:30px;border-radius:999px;flex-shrink:0;display:grid;place-items:center;background:linear-gradient(180deg,var(--b1),var(--b2))}
html body .qst .st2.st3 .sic svg{width:17px;height:17px}
body .sc[data-sc=qdone] .qrev{top:584px!important}

/* ===== iteration 5 (2026-11-30) ===== */
/* subtitles a little bigger, the English line most of all */
html body .bt small,html body .cap small{font-size:16.5px!important;line-height:22px!important;color:#BDB8D2!important;margin-top:6px}
html body[data-s=corner] .bt small{font-size:16px!important;line-height:22px!important}
html body .bt.hi{font-size:19px!important;line-height:28px!important}
html body[data-s=corner] .bt.hi{font-size:18px!important;line-height:27px!important}
html body.reel .bt{font-size:20px!important;line-height:27px!important}
html body.reel .bt.hi{font-size:20px!important;line-height:29px!important}
html body.reel .bt small{font-size:17px!important;line-height:23px!important;color:#C9C5DC!important}
/* the Rise's Done button: label centred */
#frise .cta{display:flex!important;align-items:center;justify-content:center;padding:0!important;line-height:1!important}
/* quiz complete: the three stats wear the same card as "Review your mistakes" */
html body .qst{gap:10px}
html body .qst .st2{padding:14px 14px 15px!important;border-radius:20px;background:var(--ds-glow,none),var(--ds-surface,#1A1726)!important;box-shadow:inset 0 1px 0 var(--ds-hair,#FFFFFF14),0 12px 28px -20px #0009!important}
html body .qst .st2 small{text-align:left!important;font:600 10.5px/14px var(--F)!important;letter-spacing:.08em!important;white-space:nowrap;color:var(--c)!important}
html body .qst .st2 b{justify-content:flex-start!important;height:auto!important;margin-top:8px;background:none!important;border-radius:0!important;font:600 22px/26px var(--F)!important;color:#F5F4FA!important;gap:7px!important}
html body .qst .st2 b svg{width:17px!important;height:17px!important;color:var(--c)}
body .sc[data-sc=qdone] .qrev{top:590px!important}
/* recap: bigger pictures */
html body .tyl2 .pt .im.rc{width:68px!important;height:68px!important;border-radius:18px}
html body .tyl2 .pt .im.rc.tm img{object-fit:cover;padding:0}

/* ===== iteration 8 · Today you learnt, finished: the day's three parts as one path, the firsts you earned, numbers that count up ===== */
html body .sc .tyl2 .hd2{position:relative}
.tyl2 .bgs{position:absolute;right:2px;bottom:8px;display:flex;align-items:flex-end;flex-direction:column;gap:6px}
.tyl2 .bgs .row{display:flex;padding-left:14px}
.tyl2 .bgs img{width:50px;height:50px;object-fit:contain;margin-left:-10px;filter:drop-shadow(0 6px 10px #000A);opacity:0;transform:translateY(10px) scale(.5) rotate(var(--r,0deg))}
.tyl2 .bgs small{font:500 12px/14px var(--F)!important;letter-spacing:0!important;text-transform:none!important;color:#A29EB8!important;opacity:0}
.sc.on .tyl2 .bgs img{animation:bgin .6s cubic-bezier(.2,1.5,.4,1) both;animation-delay:calc(.25s + var(--i)*.14s)}
.sc.on .tyl2 .bgs small{animation:shup .5s ease-out .8s both}
@keyframes bgin{to{opacity:1;transform:rotate(var(--r,0deg))}}
/* stat tiles: each warmed by its part's colour */
html body .sc .tyl2 .ln2>span:nth-of-type(1){background:radial-gradient(ellipse 90% 70% at 20% 0%,#8B84FF26,#8B84FF00 70%),#1A172699!important}
html body .sc .tyl2 .ln2>span:nth-of-type(2){background:radial-gradient(ellipse 90% 70% at 20% 0%,#6FB4FF22,#6FB4FF00 70%),#1A172699!important}
html body .sc .tyl2 .ln2>span:nth-of-type(3){background:radial-gradient(ellipse 90% 70% at 20% 0%,#5BE3C51F,#5BE3C500 70%),#1A172699!important}
html body .sc .tyl2 .ln2 b{font-variant-numeric:tabular-nums}
/* part cards: coloured part label, a tinted glow behind the picture, the parts joined like a path */
html body .sc .tyl2 .pt{position:relative;overflow:visible!important}
html body .sc .tyl2 .pt.p1{--pc:#A8A1FF;--pc2:#8EC5FF}
html body .sc .tyl2 .pt.p2{--pc:#8EC5FF;--pc2:#86DCC8}
html body .sc .tyl2 .pt.p3{--pc:#86DCC8;--pc2:#86DCC8}
html body .sc .tyl2 .pt{background:radial-gradient(ellipse 55% 90% at 12% 50%,color-mix(in oklab,var(--pc) 13%,transparent),transparent 70%),#1A1726B3!important}
html body .sc .tyl2 .pt .tx small{color:var(--pc)!important;letter-spacing:.1em!important}
html body .sc .tyl2 .pt .im.rc{box-shadow:0 0 0 1px color-mix(in oklab,var(--pc) 45%,transparent),0 10px 22px -10px #000C!important}
html body .sc .tyl2 .pt.p1::after,html body .sc .tyl2 .pt.p2::after{content:"";position:absolute;left:55px;bottom:-13px;width:2px;height:14px;border-radius:2px;background:linear-gradient(var(--pc),var(--pc2));opacity:.55}
/* ticks pop in, one card after the other */
html body .sc .tyl2 .pt .ok{background:#3FC48C26!important;box-shadow:inset 0 0 0 1px #5BE3A64D}
.sc.on .tyl2 .pt .ok{animation:okpop .55s cubic-bezier(.2,1.6,.4,1) both;animation-delay:calc(var(--d,0s) + .45s)}
@keyframes okpop{0%{transform:scale(0);opacity:0}100%{transform:none;opacity:1}}

/* ===== iteration 9 (2026-12-03) ===== */
/* 1 · the per-part bar has no part notches */
#lp .nt{display:none!important}
/* 2 · the name is a dotted fill-in you can change */
html body #exP .nm{text-decoration:none!important;border-bottom:2px dotted #A8A1FF;padding-bottom:1px;cursor:pointer}
html body #exP .nm.ok{border-bottom-color:#3FB89F}
#exP .nmEd{display:inline-grid;place-items:center;width:28px;height:28px;margin-left:8px;vertical-align:3px;border:0;border-radius:999px;background:#8B84FF24;box-shadow:inset 0 0 0 1px #A8A1FF40;cursor:pointer;padding:0;transition:transform .2s}
#exP .nmEd:active{transform:scale(.92)}
#exP .nmEd svg{width:14px;height:14px}
#nmScrim{position:absolute;inset:0;z-index:80;background:#06050CB3;opacity:0;pointer-events:none;transition:opacity .35s}
#nmSh{position:absolute;left:0;right:0;bottom:0;z-index:81;padding:12px 24px 30px;border-radius:28px 28px 0 0;background:linear-gradient(180deg,#1E1B2C,#15131F);box-shadow:inset 0 1px 0 #FFFFFF14,0 -24px 60px #000A;transform:translateY(105%);transition:transform .5s cubic-bezier(.2,.9,.3,1)}
body.nmOpen #nmScrim{opacity:1;pointer-events:auto}body.nmOpen #nmSh{transform:none}
#nmSh .gr{width:40px;height:4px;border-radius:2px;background:#FFFFFF2E;margin:0 auto 20px}
#nmSh h4{font:600 22px/28px var(--F);letter-spacing:-.01em;color:#F5F4FA}
#nmSh p{font:400 14px/20px var(--F);color:#A29EB8;margin-top:6px}
#nmSh .fld{position:relative;margin-top:20px}
#nmSh input{width:100%;height:58px;box-sizing:border-box;padding:0 48px 0 18px;border-radius:16px;border:0;outline:0;background:#FFFFFF0D;box-shadow:inset 0 0 0 1px #FFFFFF1F;font:500 20px var(--F);color:#F5F4FA;transition:box-shadow .2s}
#nmSh input:focus{box-shadow:inset 0 0 0 1.5px #A8A1FF,0 0 0 4px #8B84FF22}
#nmSh .clr{position:absolute;right:12px;top:15px;width:28px;height:28px;border-radius:50%;border:0;background:#FFFFFF14;color:#C9C5DC;font:500 16px/28px var(--F);cursor:pointer;padding:0}
#nmSh .err{font:500 13px/18px var(--F);color:#FF9A9A;margin-top:8px;min-height:18px}
#nmSh .heard{display:none;margin-top:14px;padding:12px 14px;border-radius:14px;background:#FFC96E14;box-shadow:inset 0 0 0 1px #FFC96E33;font:400 14px/20px var(--F);color:#FFE3B0}
#nmSh.fromHeard .heard{display:block}
#nmSh .save{width:100%;height:54px;margin-top:10px;border:0;border-radius:999px;background:linear-gradient(180deg,#FFFFFF,#EDEBF6);color:#0D0B16;font:600 17px var(--F);cursor:pointer}
#nmSh .cnl{width:100%;height:44px;margin-top:6px;border:0;background:none;color:#A29EB8;font:500 15px var(--F);cursor:pointer}
.ntoast{position:absolute;left:50%;top:92px;z-index:85;transform:translate(-50%,-8px);opacity:0;padding:9px 14px 9px 10px;border-radius:999px;background:#1E2236;box-shadow:inset 0 0 0 1px #5BE3A64D,0 12px 28px -10px #000C;display:flex;align-items:center;gap:8px;font:500 14px var(--F);color:#F5F4FA;white-space:nowrap;transition:opacity .3s,transform .45s var(--spring);pointer-events:none}
.ntoast.on{opacity:1;transform:translate(-50%,0)}
.ntoast i{width:22px;height:22px;border-radius:50%;background:#3FC48C33;display:grid;place-items:center}
.ntoast svg{width:13px;height:13px}
/* 3 · notebook binding: small punched holes and fine wire coils that loop over the edge */
html body #sheet .rings{left:30px!important;right:30px!important;top:-12px!important;height:30px!important}
html body #sheet .rings i{width:12px!important;height:30px!important}
html body #sheet .rings svg{width:12px!important;height:30px!important;filter:none!important}
/* 4 · the word card: no meaning block; the example leads in English (हि switches it) */
html body #sheet{min-height:455px;display:flex;flex-direction:column;box-sizing:border-box}
html body #sheet .shs.mean{display:none!important}
html body #sheet .shln{margin:22px 0 22px!important}
html body #sheet .shs .eb2{font:600 11px/14px var(--F)!important;letter-spacing:.12em!important;color:#A8A1FF!important}
html body #sheet .shs.exs .she{margin-top:4px;padding:14px 16px!important;border-left:0!important;border-radius:16px;background:#FFFFFF08;box-shadow:inset 0 0 0 1px #FFFFFF0F;font:500 18px/27px var(--F)!important;color:#F5F4FA!important}
html body #sheet .shs.exs .she mark{color:#FFE3A3!important;border-bottom:2px solid #FFC96E88!important}
html body #sheet .shs.exs .she .hi{font-size:17px;line-height:28px}
html body #sheet .shs+.shs{margin-top:24px!important}
html body #sheet .shs.sim{flex-direction:column!important;align-items:flex-start!important;gap:10px!important}
html body #sheet .shc span{height:34px!important;padding:0 14px!important;font-size:15px!important;line-height:34px!important;border-radius:999px}
html body #sheet .acts{margin-top:auto!important;padding-top:24px}
html body #sheet .shl span{cursor:pointer;transition:background .25s,color .25s}
#sheet .exs .she{transition:opacity .2s}
#sheet .exs.swap .she{opacity:0}
/* 5 · Step inside, Lisa: the photo sits higher; the correction card is the flow's "You said" card, centred in the picture */
html body.reel #scn .si[data-k=notebook]{translate:0 -120px!important}
html body.reel .sc[data-sc=lisa] .fixs{translate:0 26px!important;left:24px!important;width:364px!important;padding:18px 20px 20px!important;border-radius:24px!important;
  background:radial-gradient(ellipse 100% 90% at 100% 0%,#3FB89F2E 0%,#3FB89F00 70%),linear-gradient(180deg,#1E1B2CF0,#15131FF5)!important;-webkit-backdrop-filter:blur(18px)!important;backdrop-filter:blur(18px)!important;
  box-shadow:inset 0 1px 0 #FFFFFF14,0 28px 56px -24px #000E!important}
html body.reel .sc[data-sc=lisa] .fixs .r{flex-direction:column!important;align-items:flex-start!important;gap:6px!important}
html body.reel .sc[data-sc=lisa] .fixs .r+.r{margin-top:14px!important;padding-top:14px;border-top:1px solid #FFFFFF12}
html body.reel .sc[data-sc=lisa] .fixs .eb2{width:auto!important;font:600 11px/14px var(--F)!important;letter-spacing:.12em!important;text-transform:uppercase;text-shadow:none!important}
html body.reel .sc[data-sc=lisa] .fixs .r>span:not(.eb2){font:500 18px/25px var(--F)!important;color:#E9E6F2}
html body.reel .sc[data-sc=lisa] .fixs .r+.r>span:not(.eb2){font:600 20px/27px var(--F)!important;color:#FFFFFF}
/* 6 · reading cards: just the sentence (no "Read out the sentence", no "Sentence 1 of 3") */
html body.exr #exI,html body.exr #exL{display:none!important}
html body.exr #exF span{display:none!important}
html body.exr #exc .exh{justify-content:flex-end}
/* 6 · speaking edge cases: a feedback sheet over the mic */
#fbk{position:absolute;left:0;right:0;bottom:0;z-index:40;padding:22px 24px 30px;border-radius:28px 28px 0 0;background:linear-gradient(180deg,#1E1B2C,#15131F);
  box-shadow:inset 0 1px 0 color-mix(in oklab,var(--fc) 45%,transparent),0 -24px 60px #000B;transform:translateY(105%);transition:transform .5s cubic-bezier(.2,.9,.3,1)}
body.fbkOn #fbk{transform:none}
body.fbkOn #mic,body.fbkOn #tts2,body.fbkOn #cant,body.fbkOn #hint,body.fbkOn #mfx,body.fbkOn #pMic,body.fbkOn #pSt{opacity:0!important;pointer-events:none!important}
#fbk .hd{display:flex;align-items:center;gap:12px}
#fbk .ic{width:40px;height:40px;border-radius:50%;flex-shrink:0;display:grid;place-items:center;background:color-mix(in oklab,var(--fc) 18%,transparent);box-shadow:inset 0 0 0 1px color-mix(in oklab,var(--fc) 40%,transparent)}
#fbk .ic svg{width:20px;height:20px}
#fbk h4{font:600 19px/24px var(--F);letter-spacing:-.01em;color:#F5F4FA}
#fbk p{font:400 15px/22px var(--F);color:#B9B5CC;margin-top:10px}
#fbk .ex{margin-top:14px}
#fbk .q{padding:12px 14px;border-radius:14px;background:#FFFFFF08;box-shadow:inset 0 0 0 1px #FFFFFF0F}
#fbk .q+.q{margin-top:8px}
#fbk .q small{display:block;font:600 10.5px/14px var(--F);letter-spacing:.12em;text-transform:uppercase;color:#8F8AA8;margin-bottom:4px}
#fbk .q b{font:500 16px/22px var(--F);color:#F5F4FA}
#fbk .q.hd2 b{color:#C9C5DC;font-style:italic}
#fbk .mtr{display:flex;align-items:flex-end;gap:4px;height:34px;padding:10px 14px;border-radius:14px;background:#FFFFFF08;position:relative}
#fbk .mtr i{flex:1;border-radius:2px;background:#FFFFFF1A;height:var(--h)}
#fbk .mtr i.on{background:var(--fc);animation:mtr 1s ease-in-out infinite alternate}
@keyframes mtr{to{transform:scaleY(.6)}}
#fbk .mtr em{position:absolute;left:58%;top:4px;bottom:4px;width:0;border-left:1.5px dashed #FFFFFF59}
#fbk .mtr span{position:absolute;left:calc(58% + 6px);top:6px;font:500 11px var(--F);color:#C9C5DC;font-style:normal}
#fbk ol{margin:12px 0 0;padding:0;list-style:none;display:flex;flex-direction:column;gap:8px}
#fbk ol li{display:flex;gap:10px;align-items:flex-start;font:400 14px/20px var(--F);color:#C9C5DC}
#fbk ol li b{width:20px;height:20px;border-radius:50%;flex-shrink:0;background:#FFFFFF14;font:600 11px/20px var(--F);text-align:center;color:#F5F4FA}
#fbk .note{font:400 13px/18px var(--F);color:#8F8AA8;margin-top:12px}
#fbk .acts{display:flex;gap:10px;margin-top:20px}
#fbk .acts button{flex:1;height:52px;border:0;border-radius:999px;font:600 16px var(--F);cursor:pointer;display:flex;align-items:center;justify-content:center;gap:8px}
#fbk .acts .pri{background:linear-gradient(180deg,#FFFFFF,#EDEBF6);color:#0D0B16}
#fbk .acts .sec{background:#FFFFFF12;color:#F5F4FA;box-shadow:inset 0 0 0 1px #FFFFFF1A}
#fbk .acts svg{width:17px;height:17px}
/* the panel switch for testing those cases */
#edgW{margin-top:1.4vh}#edgW .gl{font:500 min(1.3vh,11px) var(--F);letter-spacing:.08em;text-transform:uppercase;color:#777;margin-bottom:.8vh}
#edgW .tip{font:400 min(1.25vh,11px)/1.4 var(--F);color:#777;margin-top:.6vh}
/* 8 · grammar quiz: the picture runs full bleed across the top half */
html body .sc[data-sc=quiz] .qimg{left:0!important;top:0!important;width:412px!important;height:486px!important;border-radius:0!important;box-shadow:none!important;overflow:hidden;
  -webkit-mask-image:linear-gradient(180deg,#000 0%,#000 58%,transparent 100%);mask-image:linear-gradient(180deg,#000 0%,#000 58%,transparent 100%)}
html body .sc[data-sc=quiz] .qimg img{object-fit:cover;object-position:50% 40%}
html body .sc[data-sc=quiz] .qimg::after{display:none!important}
html body .sc[data-sc=quiz] .qimg::before{content:"";position:absolute;left:0;right:0;top:0;height:150px;z-index:1;background:linear-gradient(180deg,#0D0B16D9 0%,#0D0B1666 55%,#0D0B1600 100%)}
html body .sc[data-sc=quiz] .qlab{top:424px!important;z-index:2}
html body .sc[data-sc=quiz] .qlab span{background:#15131FCC!important;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);box-shadow:inset 0 0 0 1px #FFFFFF1A}
html body .sc[data-sc=quiz] .qs{top:466px!important;z-index:2;font-size:23px!important;line-height:32px!important}
html body .sc[data-sc=quiz] .qopts{top:548px!important;z-index:2}
.sc[data-sc=quiz].swap .qimg{animation:qimgin .7s cubic-bezier(.2,.8,.2,1) both!important}
@keyframes qimgin{0%{opacity:0;transform:scale(1.06)}100%{opacity:1;transform:none}}

/* ===== iteration 10 (2026-12-03) ===== */
/* exercise card header: no mic/book icon; the label sits on the card's text edge */
html body #exI{display:none!important}
html body #exc .exh{gap:0!important}
html body #exL{margin-left:0!important;padding-left:0!important}
/* a smaller edit-name button */
html body #exP .nmEd{width:22px!important;height:22px!important;margin-left:6px!important;vertical-align:4px!important}
html body #exP .nmEd svg{width:11px!important;height:11px!important}
/* "You said": no badge */
html body .said3 .rx{display:none!important}
/* word card: the example is plain text on the page; the sheet's height is shared out evenly */
html body #sheet .shln{margin:24px 0 28px!important}
html body #sheet .shs.exs .she{margin-top:10px!important;padding:0!important;background:none!important;box-shadow:none!important;border-radius:0!important;font:500 21px/32px var(--F)!important;letter-spacing:-.005em;color:#F5F4FA!important}
html body #sheet .shs.exs .she .hi{font-size:19px;line-height:31px}
html body #sheet .shs+.shs{margin-top:32px!important}
html body #sheet .shs.sim{gap:12px!important}
html body #sheet .acts{padding-top:30px!important}
/* 3 in a row: the jumping Sarah */
html body .sc[data-sc=streak3] .cheer{left:86px!important;top:118px!important;width:240px!important;height:420px!important}
/* quiz: the whole picture, sharp, across the width, with its own colours blurred behind as the full-bleed backdrop */
/* 2026-12-04: the quiz art is now 4:5 (1600×2000), so it fills the top half edge to edge with no backdrop */
html body .sc[data-sc=quiz] .qimg .qbg{display:none!important}
html body .sc[data-sc=quiz] .qimg #qImg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 38%}
/* speaking edge cases, sharper: a different sentence glows red; speaking too softly shows a live low-level state */
html body.wrongS #exc{box-shadow:inset 0 0 0 1.5px #FF6B6B,0 0 44px #FF6B6B40!important;animation:shk .45s}
html body.wrongS #exP .w{color:#FFB3B3!important}
html body.wrongS .sc[data-sc=pron] .pw{box-shadow:inset 0 0 0 1.5px #FF6B6B,0 0 44px #FF6B6B40!important;animation:shk .45s}
html body.lowvol #mic .eq i,html body.lowvol #pMic .eq i{transform:scaleY(.18)!important;opacity:.45!important;animation-duration:2.4s!important}
html body.lowvol #mic,html body.lowvol #pMic{filter:saturate(.5) brightness(.85)}
html body.lowvol #mfx .rp{animation:none!important;opacity:0!important}
#lowv{position:absolute;left:0;right:0;top:700px;z-index:12;text-align:center;font:500 14px/18px var(--F);color:#8EC5FF;opacity:0;transform:translateY(6px);transition:opacity .35s,transform .45s cubic-bezier(.2,1.3,.4,1);pointer-events:none}
html body.lowvol #lowv{opacity:1;transform:none}
html body.lowvol .sc[data-sc=pron] #pSt{opacity:0}

/* ===== iteration 15b (2026-12-04) · Today you learnt: same template, richer to read ===== */
/* the block sits 50px higher: equal space above the title and between the last card and the CTA */
html body .sc[data-sc=learnt] .tyl2{top:78px!important;bottom:auto!important}
/* result tiles: a tinted icon above each number */
html body .tyl2 .ln2>span .lic{font-style:normal;flex:none;width:26px;height:26px;border-radius:999px;display:grid;place-items:center;margin-bottom:8px;background:var(--ib)}
html body .tyl2 .ln2>span .lic svg{width:14px;height:14px}
/* part 1: the three coaches as a small row of faces */
.tyl2 .fc3{display:flex;align-items:center;margin-top:7px}
.tyl2 .fc3 img{width:22px;height:22px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 2px #1A1726}
.tyl2 .fc3 img+img{margin-left:-6px}
.tyl2 .fc3 em{font:500 12px/16px var(--F);font-style:normal;color:#A29EB8;margin-left:8px}
/* part 2: the three words as chips, each dot coloured by its score */
.tyl2 .wch{display:flex;gap:6px;flex-wrap:nowrap}
.tyl2 .wch span{display:inline-flex;align-items:center;gap:5px;height:26px;padding:0 9px;border-radius:999px;background:#FFFFFF0F;box-shadow:inset 0 0 0 1px #FFFFFF14;font:600 13px var(--F);color:#F5F4FA!important;white-space:nowrap}
.tyl2 .wch span i{width:6px;height:6px;border-radius:50%;background:var(--c);box-shadow:0 0 6px var(--c)}
html body .sc .tyl2 .pt .tx b.wch{font-size:13px!important;line-height:26px!important;margin:4px 0 4px!important}
html body .sc .tyl2 .pt .tx span .hl94{color:#5BE3A6!important;font-weight:600}
/* part 3: the rule as a formula */
.tyl2 .fml{display:inline-flex;align-items:center;gap:6px;font:600 16px/22px var(--F)}
.tyl2 .fml i{font-style:normal;padding:1px 8px;border-radius:8px;background:#3FB89F1F;color:#86DCC8}
.tyl2 .fml em{font-style:normal;color:#A29EB8;font-weight:500}
.tyl2 .sc45{display:inline-block;margin-left:6px;padding:0 7px;height:20px;line-height:20px;border-radius:999px;background:#FFFFFF0F;color:#E2DFEE;font:600 11px/20px var(--F)}

/* ===== iteration 14 (2026-12-04) ===== */
/* Today you learnt: no "Day 1 · complete" chip, no lines between the cards */
html body .sc .tyl2 .kk{display:none!important}
html body .sc .tyl2 .hd2{height:100px!important}
html body .sc .tyl2 .pt.p1::after,html body .sc .tyl2 .pt.p2::after{display:none!important}
/* the ⋮ menu grows out of its own button and folds back into it */
html body #bdock.mn{height:36px!important;display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:flex-start!important;overflow:visible!important;
  transition:height .5s cubic-bezier(.32,.72,0,1),background .35s,box-shadow .35s!important}
html body #bdock.mn.open{height:166px!important;background:linear-gradient(180deg,#332E52,#221E3A)!important;box-shadow:inset 0 1px 0 #FFFFFF1F,0 18px 36px -14px #000C!important}
#bdock.mn .kbb{flex-shrink:0;transition:transform .45s cubic-bezier(.32,.72,0,1)}
#bdock.mn.open .kbb{transform:rotate(90deg)}
html body #bdock.mn .menu{position:static!important;opacity:1!important;transform:none!important;pointer-events:none;background:none!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important;padding:2px 0 0!important;gap:6px!important}
html body #bdock.mn.open .menu{pointer-events:auto}
html body #bdock.mn .menu .db{opacity:0;transform:translateY(-10px) scale(.7);transition:opacity .22s ease-out,transform .4s cubic-bezier(.2,1.3,.4,1)!important;background:#FFFFFF0F!important}
html body #bdock.mn.open .menu .db{opacity:1;transform:none}
html body #bdock.mn.open .menu .db:nth-child(1){transition-delay:.08s!important}html body #bdock.mn.open .menu .db:nth-child(2){transition-delay:.14s!important}html body #bdock.mn.open .menu .db:nth-child(3){transition-delay:.2s!important}
/* "confidence": a brand-violet marker so it stands out */
html body #caps .cap em.tapw::before,html body #screen .wsub .wk::before,html body #bubble .bt em.tapw::before{background:#6C63FFE6!important;box-shadow:0 0 18px #6C63FF77!important}
html body.lit .cap em.tapw,html body[data-b=sheet] .cap em.tapw,html body.lit .wsub .wk,html body[data-b=sheet] .wsub .wk{color:#FFFFFF!important;-webkit-text-fill-color:#FFFFFF!important}
/* saved: the design system's progress mint (--color-progress #3FB89F) */
html body #save.saved{background:#3FB89F!important;color:#07231D!important;box-shadow:0 10px 26px -12px #3FB89FAA!important}
html body #save.saved svg path{stroke:#07231D!important}
/* quiz complete: tiles and the review card share one card style */
html body .qst .st2.st3,html body .sc[data-sc=qdone] .qrev{background:#1A1726B3!important;box-shadow:inset 0 1px 0 #FFFFFF14,0 12px 28px -20px #0009!important;border-radius:20px!important;border:0!important}
/* the score as five steps, one per question */
html body .sc[data-sc=qdone] .bring>svg circle{display:none}
.qseg{position:absolute;inset:0;width:100%;height:100%;overflow:visible;z-index:1}
.qseg path{fill:none;stroke-width:12;stroke-linecap:round;stroke-dasharray:1 1;stroke-dashoffset:1;transition:stroke-dashoffset .38s cubic-bezier(.3,.8,.2,1)}
.qseg path.tk{stroke:#FFFFFF14;stroke-dashoffset:0}
.qseg path.ok{stroke:url(#qsegG);filter:drop-shadow(0 0 6px #3FB89F88)}
.qseg path.no{stroke:#F0907F}
.qseg path.on{stroke-dashoffset:0}
.qseg .dt{fill:#0D0B16;stroke-width:2;opacity:0;transition:opacity .25s}
.qseg .dt.on{opacity:1}
html body .sc[data-sc=qdone] .bnum .dl.perfect{color:#86DCC8!important;font-weight:600}


/* ===== iteration 12 (2026-12-04) · Today you learnt: a calm, ordered reveal of the day's results ===== */
html body .sc .tyl2 .hd2{height:124px!important}
.tyl2 .sub2{font:400 15px/21px var(--F);color:#A29EB8;margin:0 0 4px}
html body .sc .tyl2 .pt .im.rc{box-shadow:none!important;background:none!important}
html body .sc .tyl2 .pt.p1::after,html body .sc .tyl2 .pt.p2::after{transform-origin:50% 0}
@keyframes ltUp{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@keyframes ltPop{0%{opacity:0;transform:translateY(12px) scale(.9)}100%{opacity:1;transform:none}}
@keyframes ltIn{from{opacity:0;transform:translateX(30px)}to{opacity:1;transform:none}}
@keyframes ltImg{from{opacity:0;transform:scale(.82)}to{opacity:1;transform:none}}
@keyframes ltLine{from{transform:scaleY(0)}to{transform:scaleY(1)}}
@keyframes ltSheen{0%{background-position:-140% 0}60%,100%{background-position:240% 0}}

/* 3 in a row: the sunburst scene, zoomed so Sarah fills the width, running down behind the title and melting into the page */
html body .sc[data-sc=streak3] .cheer{left:0!important;top:0!important;width:412px!important;height:640px!important;border-radius:0!important;overflow:hidden!important;animation:s3in 1.1s cubic-bezier(.2,.8,.2,1) both!important;
  -webkit-mask-image:linear-gradient(180deg,#000 0%,#000 72%,#0008 86%,transparent 100%);mask-image:linear-gradient(180deg,#000 0%,#000 72%,#0008 86%,transparent 100%)}
html body .sc[data-sc=streak3] .cheer img{position:absolute!important;left:-99px!important;top:-54px!important;width:610px!important;height:763px!important;max-width:none!important;object-fit:cover!important;filter:none!important}
@keyframes s3in{0%{opacity:0;transform:scale(1.06)}100%{opacity:1;transform:none}}
html body .sc[data-sc=streak3] .cheer::after{content:"";position:absolute;left:0;right:0;bottom:0;height:200px;background:linear-gradient(180deg,#0D0B1600,#0D0B16B3 70%,#0D0B16)}
html body .sc[data-sc=streak3] .ttl3{top:568px!important;text-shadow:0 2px 18px #0D0B16}html body .sc[data-sc=streak3] .sub3{top:612px!important}

html body .sc .tyl2:not(.go) .kk,html body .sc .tyl2:not(.go) h2,html body .sc .tyl2:not(.go) .sub2,html body .sc .tyl2:not(.go) .ln2>span,html body .sc .tyl2:not(.go) .pt,html body .sc[data-sc=learnt]:not(.go) #ltGo{opacity:0}
html body .sc .tyl2.go .kk{animation:ltUp .5s cubic-bezier(.2,.9,.3,1) both}
html body .sc .tyl2.go h2{animation:ltUp .6s cubic-bezier(.2,.9,.3,1) .1s both}
html body .sc .tyl2.go .sub2{animation:ltUp .6s cubic-bezier(.2,.9,.3,1) .22s both}
html body .sc .tyl2.go .ln2>span{animation:ltPop .6s cubic-bezier(.2,1.4,.4,1) both}
html body .sc .tyl2.go .ln2>span:nth-of-type(1){animation-delay:.5s}html body .sc .tyl2.go .ln2>span:nth-of-type(2){animation-delay:.64s}html body .sc .tyl2.go .ln2>span:nth-of-type(3){animation-delay:.78s}
html body .sc .tyl2.go .pt{animation:ltIn .65s cubic-bezier(.2,.9,.3,1) both!important;transition:none!important}
html body .sc .tyl2.go .pt .im{animation:ltImg .6s cubic-bezier(.2,1.3,.4,1) both}
html body .sc .tyl2.go .pt.p1,html body .sc .tyl2.go .pt.p1 .im{animation-delay:1.15s!important}
html body .sc .tyl2.go .pt.p2,html body .sc .tyl2.go .pt.p2 .im{animation-delay:1.45s!important}
html body .sc .tyl2.go .pt.p3,html body .sc .tyl2.go .pt.p3 .im{animation-delay:1.75s!important}
html body .sc .tyl2.go .pt.p1::after{animation:ltLine .35s ease-out 1.5s both}
html body .sc .tyl2.go .pt.p2::after{animation:ltLine .35s ease-out 1.8s both}
html body .sc[data-sc=learnt].go #ltGo{animation:ltUp .6s cubic-bezier(.2,.9,.3,1) 2.2s both}
html body .sc[data-sc=learnt] #ltGo{position:absolute;overflow:hidden}
html body .sc[data-sc=learnt] #ltGo::after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;background:linear-gradient(105deg,#FFFFFF00 35%,#FFFFFF8C 50%,#FFFFFF00 65%) no-repeat;background-size:55% 100%;background-position:-140% 0}
html body .sc[data-sc=learnt].go #ltGo::after{animation:ltSheen 3.2s ease-in-out 2.9s infinite}


/* ===== iteration 11 (2026-12-03) ===== */
/* 1 · the top-right pill becomes a ⋮ menu: flag, badges, bookmarks drop down from it; the bar runs up to it */
html body #bdock.mn{width:36px!important;height:36px!important;padding:0!important;gap:0!important;border-radius:999px!important;background:#FFFFFF14!important;box-shadow:inset 0 1px 0 #FFFFFF14!important;top:6px!important;overflow:visible!important}
#bdock.mn .kbb{width:36px;height:36px;border:0;padding:0;background:none;border-radius:999px;display:grid;place-items:center;cursor:pointer;position:relative}
#bdock.mn .kbb svg{width:18px;height:18px}
#bdock.mn.has .dots::after{content:"";position:absolute;top:5px;right:5px;width:7px;height:7px;border-radius:50%;background:#A8A1FF;box-shadow:0 0 0 2px #0D0B16}
#bdock.mn .menu{position:absolute;right:0;top:44px;display:flex;flex-direction:column;gap:6px;padding:6px;border-radius:24px;background:linear-gradient(180deg,#24213AF2,#1A1729F2);
  -webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);box-shadow:inset 0 1px 0 #FFFFFF1A,0 18px 36px -12px #000C;transform-origin:50% 0;transform:translateY(-6px) scale(.85);opacity:0;pointer-events:none;
  transition:opacity .22s ease-out,transform .35s cubic-bezier(.2,1.3,.4,1)}
#bdock.mn.open .menu{opacity:1;transform:none;pointer-events:auto}
html body #bdock.mn .menu .db{width:36px!important;height:36px!important;min-width:36px!important;padding:0!important;border-radius:999px!important;background:#FFFFFF0D!important;display:grid!important;place-items:center;position:relative}
html body #bdock.mn .menu .db svg{width:18px!important;height:18px!important}
html body #bdock.mn .cnt{position:absolute!important;top:-3px;right:-4px;min-width:16px;height:16px;padding:0 4px;box-sizing:border-box;border-radius:8px;background:#8B84FF;color:#fff!important;font:700 10px/16px var(--F)!important;text-align:center;max-width:none!important;opacity:0!important;box-shadow:0 0 0 2px #1E1B2C}
html body #bdock.mn.has .cnt{opacity:1!important}
/* 2 · "confidence": a soft amber wash behind the whole word so the white text stays crisp; a cleaner tap pointer */
html body .cap em.tapw::before,html body .wsub .wk::before{top:6%!important;bottom:2%!important;left:-5px!important;right:-5px!important;border-radius:8px!important;background:#F2B43C4D!important;opacity:1!important;box-shadow:inset 0 -2px 0 #FFC94FCC}
html body.lit .cap em.tapw,html body[data-b=sheet] .cap em.tapw,html body.lit .wsub .wk,html body[data-b=sheet] .wsub .wk{color:#FFFFFF!important;-webkit-text-fill-color:#FFFFFF!important;font-weight:600}
html body .hand{width:46px!important;height:46px!important;filter:drop-shadow(0 4px 8px #000A)!important}
.hand .hrp{transform-box:fill-box;transform-origin:center;animation:hrp 1.1s ease-out infinite}
.hand .hrp2{animation-delay:.35s}
@keyframes hrp{0%{transform:scale(.4);opacity:.9}100%{transform:scale(2.2);opacity:0}}
/* 3 · word card: one rhythm — every label sits 10px above its content, sections 24px apart */
html body #sheet .shln{margin:16px 0 22px!important}
html body #sheet .shs{gap:10px!important}
html body #sheet .shs.exs .she{margin-top:0!important}
html body #sheet .shs+.shs{margin-top:26px!important}
html body #sheet .shs.sim{gap:10px!important}
html body #sheet .shw small{margin-top:4px!important}
/* 4 · Lisa's photo and card hold their place while the photo fades out (not tied to body.reel) */
html body #scn .si[data-k=notebook]{translate:0 -120px!important}
html body .sc[data-sc=lisa] .fixs{translate:0 26px!important;left:24px!important;width:364px!important;padding:18px 20px 20px!important;border-radius:24px!important;
  background:radial-gradient(ellipse 100% 90% at 100% 0%,#3FB89F2E 0%,#3FB89F00 70%),linear-gradient(180deg,#1E1B2CF0,#15131FF5)!important;-webkit-backdrop-filter:blur(18px)!important;backdrop-filter:blur(18px)!important;box-shadow:inset 0 1px 0 #FFFFFF14,0 28px 56px -24px #000E!important}
html body .sc[data-sc=lisa] .fixs .r{flex-direction:column!important;align-items:flex-start!important;gap:6px!important}
html body .sc[data-sc=lisa] .fixs .r+.r{margin-top:14px!important;padding-top:14px;border-top:1px solid #FFFFFF12}
html body .sc[data-sc=lisa] .fixs .eb2{width:auto!important;font:600 11px/14px var(--F)!important;letter-spacing:.12em!important;text-transform:uppercase;text-shadow:none!important}
html body .sc[data-sc=lisa] .fixs .r>span:not(.eb2){font:500 18px/25px var(--F)!important;color:#E9E6F2}
html body .sc[data-sc=lisa] .fixs .r+.r>span:not(.eb2){font:600 20px/27px var(--F)!important;color:#FFFFFF}
/* 5 · exercise card: listen + bookmark on the left, the YOUR TURN tab on the right */
html body #exc .exh{justify-content:flex-start!important}
html body #exc .exb{order:-1;margin-left:0!important;margin-right:auto}
html body.exr #exc .exb{margin-right:0}
html body:not(.exr) #exc .exb{margin-right:14px}
html body #exc::before{left:auto!important;right:20px!important}
/* 7 · quiz stats: icon first, then the number in bold, then the label; taller tiles */
html body .qst{top:470px!important;gap:10px!important}
html body .qst .st2.st3{flex-direction:column!important;align-items:flex-start!important;justify-content:flex-start!important;gap:14px!important;min-height:128px;padding:16px 14px 18px!important}
html body .qst .st2.st3 .sic{order:-1;width:34px!important;height:34px!important}
html body .qst .st2.st3 .sic svg{width:18px!important;height:18px!important}
html body .qst .st2.st2.st3 b{font:700 26px/30px var(--F)!important;letter-spacing:-.02em}
html body .qst .st2.st2.st3 .sv{gap:4px}
body .sc[data-sc=qdone] .qrev{top:618px!important}
/* 8 · Today you learnt: no badges, no ticks */
html body .tyl2 .bgs,html body .tyl2 .pt .ok{display:none!important}
html body .sc .tyl2 .pt{padding-right:18px!important}
/* the flight trail (replaces the bolt) */
#trl{position:absolute;inset:0;width:412px;height:917px;z-index:61;pointer-events:none;overflow:visible}
#trl path{fill:none;stroke-linecap:round;stroke-linejoin:round}
.tipring{position:absolute;z-index:61;width:16px;height:16px;margin:-8px;border-radius:50%;pointer-events:none;box-shadow:0 0 0 2px var(--rc),0 0 14px var(--rc)}

'''

LP='''<div id="lp"><i class="tr"></i><i class="fi"></i><span class="cl"></span></div><div id="bslot"></div><div id="bdock"><span class="db bd"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.2" fill="none" stroke="#F5F4FA" stroke-width="1.7"/><path d="m12 7.3 1.4 2.85 3.15.46-2.28 2.22.54 3.13L12 14.48l-2.81 1.48.54-3.13-2.28-2.22 3.15-.46Z" fill="none" stroke="#F5F4FA" stroke-width="1.6" stroke-linejoin="round"/></svg><span class="cnt">0</span></span><i class="sep"></i><span class="db fg"><svg viewBox="0 0 24 24"><path d="M5.5 21V4.6c2-1.4 4.5-1.4 7 0s5 1.4 7 0v9c-2 1.4-4.5 1.4-7 0s-5-1.4-7 0" fill="none" stroke="#F5F4FA" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></span></div><div id="fwc"><svg class="ic shd" viewBox="0 0 24 24"><path d="M12 2.9 19.3 5.6v5.5c0 4.5-3 8.2-7.3 9.9-4.3-1.7-7.3-5.4-7.3-9.9V5.6Z" fill="none" stroke="#F5F4FA" stroke-width="1.7" stroke-linejoin="round"/><path class="stf" d="m12 8 1.25 2.55 2.8.4-2.03 1.98.48 2.8L12 14.4l-2.5 1.33.48-2.8-2.03-1.98 2.8-.4Z"/><path d="m12 8 1.25 2.55 2.8.4-2.03 1.98.48 2.8L12 14.4l-2.5 1.33.48-2.8-2.03-1.98 2.8-.4Z" fill="none" stroke="#F5F4FA" stroke-width="1.4" stroke-linejoin="round"/></svg><svg class="ic flg" viewBox="0 0 24 24"><path d="M5.5 21V4.6c2-1.4 4.5-1.4 7 0s5 1.4 7 0v9c-2 1.4-4.5 1.4-7 0s-5-1.4-7 0" fill="none" stroke="#F5F4FA" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'''

JS_NEW=r'''
/* ===== iteration 2b · engagement ===== */
const EG=(()=>{
  const scr=$('#screen'),A={};
  const snd=(k,vol=.8)=>{let a=A[k];if(!a){a=A[k]=new Audio(`assets/sfx/${k}.m4a`);a.preload='auto'}a.volume=vol;try{a.currentTime=0;a.play().catch(()=>{})}catch(e){}};
  ['whoosh','prog_tick','score_tick','gem','tile_tap','stamp','unlock','arrow_hit'].forEach(k=>{A[k]=new Audio(`assets/sfx/${k}.m4a`);A[k].preload='auto'});
  const P=e=>{const S=scr.getBoundingClientRect(),r=e.getBoundingClientRect(),k=S.width/412;return{x:(r.left-S.left)/k,y:(r.top-S.top)/k,w:r.width/k,h:r.height/k}};
  const say=t=>{try{if(!('speechSynthesis' in window))return;speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang='en-US';u.rate=.92;const vs=speechSynthesis.getVoices().filter(v=>/en[-_]US/i.test(v.lang));if(vs.length)u.voice=vs.find(v=>/Samantha|Google US|Jenny|Aria/i.test(v.name))||vs[0];speechSynthesis.speak(u)}catch(e){}};
  const clamp01=v=>Math.max(0,Math.min(1,v)),lerp=(a,b,x)=>a+(b-a)*x,eOC=x=>1-Math.pow(1-x,3),eIC=x=>x*x*x,eIOC=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
  const eOB=(x,c1=1.55)=>{const c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
  const sparkAt=(x,y,n,cols,dist=[24,40],sz=5)=>{for(let i=0;i<n;i++){const p=document.createElement('i');p.className='cspk';p.style.background=cols[i%cols.length];p.style.width=p.style.height=sz+'px';p.style.left=(x-sz/2)+'px';p.style.top=(y-sz/2)+'px';scr.appendChild(p);
      const a=i/n*Math.PI*2+Math.random()*.4,d=dist[0]+Math.random()*(dist[1]-dist[0]);p.animate([{transform:'translate(0,0) scale(1)',opacity:1},{transform:`translate(${Math.cos(a)*d}px,${Math.sin(a)*d}px) scale(.3)`,opacity:0}],{duration:650+Math.random()*200,easing:'cubic-bezier(.2,.8,.3,1)'}).onfinish=()=>p.remove()}};

  /* ---------- sound (Web Audio, the same voicing as the Firsts studies) ---------- */
  let ac=null,master=null,noise=null;
  function audio(){if(!ac){const AC=window.AudioContext||window.webkitAudioContext;if(!AC)return null;ac=new AC();const comp=ac.createDynamicsCompressor();comp.threshold.value=-16;comp.ratio.value=3;
      master=ac.createGain();master.gain.value=.8;master.connect(comp);comp.connect(ac.destination);noise=ac.createBuffer(1,ac.sampleRate,ac.sampleRate);const c=noise.getChannelData(0);for(let i=0;i<c.length;i++)c[i]=Math.random()*2-1}
    if(ac.state!=='running')ac.resume();return ac}
  addEventListener('pointerdown',()=>audio(),{capture:true});
  const env=(g,t,pk,a,d)=>{g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(pk,t+a);g.gain.exponentialRampToValueAtTime(.0001,t+a+d)};
  function bell(t,f,amp,dur){const c=ac.createOscillator(),m=ac.createOscillator(),mg=ac.createGain(),g=ac.createGain();c.frequency.value=f;m.frequency.value=f*3.5;mg.gain.setValueAtTime(f*1.1,t);mg.gain.exponentialRampToValueAtTime(f*.05,t+dur*.6);
    m.connect(mg).connect(c.frequency);env(g,t,amp,.004,dur);c.connect(g).connect(master);c.start(t);m.start(t);c.stop(t+dur+.1);m.stop(t+dur+.1)}
  function ping(t,f,amp){const o=ac.createOscillator(),g=ac.createGain();o.type='sine';o.frequency.value=f;env(g,t,amp,.003,.14);o.connect(g).connect(master);o.start(t);o.stop(t+.2)}
  function riser(t,dur){const s=ac.createBufferSource();s.buffer=noise;s.loop=true;const bp=ac.createBiquadFilter();bp.type='bandpass';bp.Q.value=2.2;bp.frequency.setValueAtTime(500,t);bp.frequency.exponentialRampToValueAtTime(4800,t+dur);
    const g=ac.createGain();g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(.12,t+dur);g.gain.exponentialRampToValueAtTime(.0001,t+dur+.05);s.connect(bp).connect(g).connect(master);s.start(t);s.stop(t+dur+.1)}
  function whoosh(t){const s=ac.createBufferSource();s.buffer=noise;const bp=ac.createBiquadFilter();bp.type='bandpass';bp.Q.value=1.4;bp.frequency.setValueAtTime(320,t);bp.frequency.exponentialRampToValueAtTime(2800,t+.58);
    const g=ac.createGain();g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(.16,t+.32);g.gain.exponentialRampToValueAtTime(.0001,t+.64);s.connect(bp).connect(g).connect(master);s.start(t);s.stop(t+.7);
    const o=ac.createOscillator(),og=ac.createGain();o.type='sine';o.frequency.setValueAtTime(260,t);o.frequency.exponentialRampToValueAtTime(700,t+.56);env(og,t,.05,.3,.3);o.connect(og).connect(master);o.start(t);o.stop(t+.7)}
  function pop(t,amp=.32){const s=ac.createBufferSource();s.buffer=noise;const lp=ac.createBiquadFilter();lp.type='lowpass';lp.frequency.value=2200;const g=ac.createGain();env(g,t,amp,.004,.09);s.connect(lp).connect(g).connect(master);s.start(t);s.stop(t+.15);
    const o=ac.createOscillator(),og=ac.createGain();o.frequency.setValueAtTime(190,t);o.frequency.exponentialRampToValueAtTime(70,t+.12);env(og,t,amp*.7,.004,.12);o.connect(og).connect(master);o.start(t);o.stop(t+.2)}
  function chime(t){bell(t,659.25,.2,2.2);bell(t,987.77,.15,2);bell(t+.07,1318.51,.1,1.6);
    for(let i=0;i<9;i++){const o=ac.createOscillator(),g=ac.createGain(),tt=t+.04+i*.038;o.type='sine';o.frequency.value=2400+Math.random()*2800;env(g,tt,.035,.003,.22);o.connect(g).connect(master);o.start(tt);o.stop(tt+.3)}}
  const sndToast=(reveal)=>{if(!audio())return;const t0=ac.currentTime+.03;for(let i=0;i<5;i++)ping(t0+.18+.38*(1-Math.pow(1-i/5,2)),2600+i*380,.02);bell(t0+reveal/1000,1318.51,.11,1.4);bell(t0+reveal/1000+.09,1975.53,.08,1.2)};
  const sndLand=()=>{if(!audio())return;const t=ac.currentTime+.02;pop(t,.18);ping(t+.05,2093,.04)};

  /* ---------- progress bar ---------- */
  const ids=B.map(b=>b.id),i0=ids.indexOf('hello'),i1=ids.indexOf('next');
  const P1=ids.slice(i0,i1+1),P2=['practice','w1','w2','w3'],P3=['challenge','quiz','why','streak3','qdone'];
  const lp=$('#lp'),fi=lp.querySelector('.fi'),cl=lp.querySelector('.cl');let F=0;
  function tip(){const r=P(fi);return{x:r.x+r.w-4,y:r.y+r.h/2}}
  function setLP(f,loud){f=clamp01(f);const grew=f>F+.001;F=f;lp.style.setProperty('--f',f);
    if(grew){fi.classList.remove('grow');void fi.offsetWidth;fi.classList.add('grow');if(loud){snd('prog_tick',.45);setTimeout(()=>{const t=tip();sparkAt(t.x,t.y,6,lp.classList.contains('combo')?['#FFD27A','#FFF3D6']:['#C9BDFF','#FFFFFF'],[10,20],4)},420)}}}
  const qi=()=>typeof QS!=='undefined'?QS.i:0;
  /* 2026-12-03: one short bar per part (Introduction, Pronunciation, Grammar), so each target feels close */
  const partOf=id=>P1.includes(id)?1:P2.includes(id)?2:P3.includes(id)?3:0;let LPP=0;
  function fracOf(id,done){if(P1.includes(id))return(P1.indexOf(id)+(done?1:0))/P1.length;if(P2.includes(id))return(P2.indexOf(id)+(done?1:0))/P2.length;
    if(P3.includes(id))return id==='qdone'?1:id==='challenge'?0:(qi()+(done?1:0))/QZ.length;return null}
  HOOK.enter.push(b=>{const f=fracOf(b.id,false);body.classList.toggle('lpOn',f!==null);const pp=partOf(b.id);
    if(pp&&pp!==LPP){LPP=pp;F=f;fi.style.transition='none';lp.style.setProperty('--f',f);void fi.offsetWidth;fi.style.transition='';lp.dataset.part=pp}
    else if(f!==null&&f>F)setLP(f,false);if(f===null||!P3.includes(b.id))setCombo(0)});
  HOOK.jump.push(b=>{if(b){const f=fracOf(b.id,false),pp=partOf(b.id);if(f!==null&&(f<F||pp!==LPP)){F=f;LPP=pp;lp.style.setProperty('--f',f)}}});
  const bump=(loud=true)=>{const b=B[cur];if(!b)return;const f=fracOf(b.id,true);if(f!==null)setLP(f,loud)};
  function setCombo(n){lp.classList.toggle('combo',n>=2);if(n>=2){cl.textContent=n+' IN A ROW';cl.classList.remove('pop');void cl.offsetWidth;cl.classList.add('pop')}}

  /* ---------- Firsts badge: shared art and light ---------- */
  const FB=window.FIRSTS||{};const got=[],slot=$('#bslot');
  scr.insertAdjacentHTML('beforeend',`<div id="frise"><div class="light"></div><div class="lamp"></div><div class="bgshine"><div class="halo"></div><div class="rays"></div><div class="rays thin"></div></div>
    <div class="stage"><div class="floor"></div><div class="fbw">${FB.badge||''}</div></div><canvas width="824" height="1834"></canvas>
    <div class="copy"><div class="feb">A FIRST</div><div class="tt"></div><div class="sb"></div></div><div class="cta">Done</div></div>
    <div id="ftoast"><div class="sweep"></div><div class="fs">${(FB.ghost||'').replace('<svg ','<svg class="fg" ')}<div class="fmini">${FB.badge||''}</div>${(FB.flash||'').replace('<svg ','<svg class="fg ffl" ')}</div>
    <div class="ft"><div class="fe">A FIRST</div><div class="fh"></div><div class="fu"></div></div></div><canvas id="fconf" width="824" height="1834"></canvas>`);
  const G=['g0','g1','g2'].map(i=>document.getElementById(i)),S=['s0','s1','s2','s3','s4','s5','s6'].map(i=>document.getElementById(i)),ch=document.getElementById('chfb');
  $$('[id="dropsh"]').forEach(e=>e.style.display='none');
  const LP_={};['sh','dk','hi'].forEach(k=>LP_[k]=[...document.querySelectorAll(`[id="L-${k}"] path`)].map(p=>[p,parseFloat(p.dataset.w)||0]));
  function lightBadge(deg){if(!ch||!G[0])return;const th=deg*Math.PI/180,a=Math.sin(th)*1.5,lx=Math.sin(a),ly=Math.cos(a),k=Math.sin(th),R=125;
    ch.setAttribute('x1',100-lx*R);ch.setAttribute('y1',105-ly*R);ch.setAttribute('x2',100+lx*R);ch.setAttribute('y2',105+ly*R);
    for(const[p,w]of LP_.hi)p.setAttribute('transform',`translate(${(-lx*w*.32).toFixed(2)} ${(-ly*w*.32).toFixed(2)})`);
    for(const[p,w]of LP_.dk)p.setAttribute('transform',`translate(${(lx*w*.16).toFixed(2)} ${(ly*w*.16).toFixed(2)})`);
    for(const[p,w]of LP_.sh)p.setAttribute('transform',`translate(${(lx*w*.5).toFixed(2)} ${(ly*w*.5).toFixed(2)})`);
    const p=.5+.42*k,q=.5+.55*k;G[0].setAttribute('offset',p-.045);G[1].setAttribute('offset',p);G[2].setAttribute('offset',p+.045);
    if(S[6]){S[0].setAttribute('offset',q-.035);S[1].setAttribute('offset',q-.025);S[2].setAttribute('offset',q+.025);S[3].setAttribute('offset',q+.035);S[4].setAttribute('offset',q+.075);S[5].setAttribute('offset',q+.085);S[6].setAttribute('offset',q+.095)}}
  /* confetti in the badge's own colours */
  const PAL=[['#F2649F',24],['#C02368',14],['#86DB5E',18],['#CFF7A6',12],['foil',22],['#FFFFFF',10]];
  const pickC=r=>{let s=r*100;for(const[c,w]of PAL){if((s-=w)<=0)return c}return'#F2649F'};
  function Confetti(cv){const cx=cv.getContext('2d');let bits=[],age=-1,last=null;
    function burst(ox,oy,up){bits=[];for(let i=0;i<(up?170:110);i++){const a=up?(-90+(Math.random()-.5)*230)*Math.PI/180:Math.random()*Math.PI*2,sp=up?360+Math.random()*520:240+Math.random()*560,ring=up?70+Math.random()*40:24;
        const kind=Math.random()<.62?'rect':(Math.random()<.6?'ribbon':'dot');
        bits.push({x:ox+Math.cos(a)*ring,y:oy+Math.sin(a)*ring*.9,vx:Math.cos(a)*sp*(up?1:1.15),vy:Math.sin(a)*sp*(up?1:.8)-140*Math.random(),rot:Math.random()*6.28,vr:(Math.random()-.5)*14,flip:Math.random()*6.28,vf:6+Math.random()*12,c:pickC(Math.random()),kind,
          w:kind==='ribbon'?3.5:kind==='dot'?6:7+Math.random()*4,h:kind==='ribbon'?13+Math.random()*8:kind==='dot'?6:4+Math.random()*2,sway:Math.random()*6.28})}age=0;last=null;requestAnimationFrame(tk)}
    function tk(now){if(age<0)return;const dt=last==null?0:Math.min(.05,(now-last)/1000);last=now;
      for(const b of bits){b.vy+=950*dt;b.vx*=Math.exp(-2.3*dt);b.vy*=Math.exp(-1.1*dt);if(b.vy>205)b.vy=205+(b.vy-205)*.5;b.x+=(b.vx+Math.sin(b.sway+age*4)*40)*dt;b.y+=b.vy*dt;b.rot+=b.vr*dt;b.flip+=b.vf*dt}
      age+=dt;cx.setTransform(2,0,0,2,0,0);cx.clearRect(0,0,412,917);const fade=Math.max(0,1-Math.max(0,age-1.7)/.6);
      for(const b of bits){if(b.y>960)continue;const fl=Math.cos(b.flip);let f=b.c;if(f==='foil'){const g=Math.round(150+105*Math.abs(fl));f=`rgb(${g},${g},${Math.min(255,g+8)})`}
        cx.globalAlpha=fade;cx.save();cx.translate(b.x,b.y);cx.rotate(b.rot);cx.scale(1,Math.max(.12,Math.abs(fl)));cx.fillStyle=f;
        if(b.kind==='dot'){cx.beginPath();cx.arc(0,0,b.w/2,0,6.283);cx.fill()}else cx.fillRect(-b.w/2,-b.h/2,b.w,b.h);cx.restore()}
      cx.globalAlpha=1;if(fade===0){age=-1;cx.clearRect(0,0,412,917);return}requestAnimationFrame(tk)}
    return{burst}}
  const conf1=Confetti($('#fconf')),conf2=Confetti($('#frise canvas'));
  /* collect into the slot beside the progress bar */
  const SHIELD='<svg viewBox="0 0 24 24"><path class="sh" d="M12 2.8 19.5 5.6v5.6c0 4.6-3.1 8.4-7.5 10-4.4-1.6-7.5-5.4-7.5-10V5.6Z" fill="none" stroke="#F5F4FA" stroke-width="1.6" stroke-linejoin="round"/><path class="st" d="m12 7.6 1.3 2.7 2.9.4-2.1 2 .5 2.9L12 14.2l-2.6 1.4.5-2.9-2.1-2 2.9-.4Z" fill="none" stroke="#F5F4FA" stroke-width="1.3" stroke-linejoin="round"/></svg>';
  function collect(from){slot.classList.remove('got');slot.innerHTML=SHIELD;body.classList.add('slotOn');body.classList.remove('ftOn');const s=P(slot),im=document.createElement('img');im.className='bfly';im.src='assets/d1/firsts_badge.png';
    Object.assign(im.style,{left:(from.x-38)+'px',top:(from.y-36)+'px',width:'76px',height:'72px'});scr.appendChild(im);
    const dx=s.x+19-from.x,dy=s.y+18-from.y,sc=38/76;
    im.animate([{transform:'translate(0,0) scale(1)'},{transform:`translate(${dx*.4}px,${dy*.4-30}px) scale(${(1+sc)/2}) rotate(-8deg)`,offset:.45},{transform:`translate(${dx}px,${dy}px) scale(${sc})`}],{duration:720,easing:'cubic-bezier(.5,0,.3,1)',fill:'forwards'})
      .onfinish=()=>{im.remove();slot.classList.remove('got');void slot.offsetWidth;slot.classList.add('got');sndLand();
        sparkAt(s.x+19,s.y+18,8,['#F2649F','#86DB5E','#FFFFFF'],[14,26],4);setTimeout(()=>body.classList.remove('slotOn'),1700)}}

  /* ---------- small firsts: the in-call style card drops in at the top ---------- */
  const FT={phrase:['First phrase','You said your first sentence in English.'],word:['First word saved','“confidence” is now in your dictionary.']};
  const toast=$('#ftoast'),mini=toast.querySelector('.fmini'),ghost=toast.querySelector('.fg'),flash=toast.querySelector('.ffl'),gOut=toast.querySelector('.gOut'),sweep=toast.querySelector('.sweep'),texts=[...toast.querySelectorAll('.ft>*')];
  const T={drop:520,draw0:160,draw1:560,reveal:600,spin:760,hold:3300,out:380};let tStart=null,tLive=false,dismissAt=null,launched=false,collected=false;
  function renderToast(t){const leaveT=dismissAt!=null?t-dismissAt:t-T.hold;let y,op;
    if(leaveT>0){const u=clamp01(leaveT/T.out);y=-170*eIC(u);op=1-u;if(!collected){collected=true;const r=P(toast.querySelector('.fs'));mini.style.opacity=0;collect({x:r.x+38,y:r.y+40})}}
    else{const u=clamp01(t/T.drop);y=-170+170*eOB(u,1.3);op=clamp01(t/180)}
    toast.style.transform=`translateY(${y.toFixed(1)}px)`;toast.style.opacity=op.toFixed(2);
    const d=clamp01((t-T.draw0)/(T.draw1-T.draw0));if(gOut)gOut.setAttribute('stroke-dashoffset',(1-eIOC(d)).toFixed(4));
    ghost.style.opacity=(t<T.reveal?clamp01((t-T.draw0)/80):Math.max(0,1-(t-T.reveal)/140)).toFixed(2);
    const e=clamp01((t-T.reveal)/520),sc=t<T.reveal?0:.6+.4*eOB(e),deg=t<T.reveal?0:360*(1-eOC(clamp01((t-T.reveal)/T.spin)));
    if(!collected){mini.style.opacity=t<T.reveal?0:1;mini.style.transform=`scale3d(${(sc*.3).toFixed(4)},${(sc*.3).toFixed(4)},${(sc*.3).toFixed(4)}) rotateY(${deg.toFixed(1)}deg)`;lightBadge(deg)}
    flash.style.opacity=(t<T.reveal?0:Math.max(0,1-eOC(clamp01((t-T.reveal)/260)))).toFixed(2);flash.style.transform=`scale(${Math.max(.6,sc).toFixed(3)})`;
    texts.forEach((el,i)=>{const u=eOC(clamp01((t-300-i*80)/320));el.style.opacity=u.toFixed(2);el.style.transform=`translateY(${(6*(1-u)).toFixed(1)}px)`});
    const s=clamp01((t-700)/650);sweep.style.left=(-120+560*eIOC(s)).toFixed(0)+'px';sweep.style.opacity=s>0&&s<1?1:0;
    if(t>=T.reveal&&!launched){launched=true;const r=P(toast.querySelector('.fs'));conf1.burst(r.x+38,r.y+40,false)}
    return leaveT>=T.out}
  function toastTick(now){if(!tLive)return;if(tStart==null)tStart=now;if(renderToast(now-tStart)){tLive=false;toast.classList.remove('live');return}requestAnimationFrame(toastTick)}
  toast.addEventListener('pointerup',()=>{if(tLive&&dismissAt==null&&tStart!=null)dismissAt=performance.now()-tStart});
  function dropIn(k){body.classList.add('ftOn');toast.querySelector('.fh').textContent=FT[k][0];toast.querySelector('.fu').textContent=FT[k][1];tStart=null;dismissAt=null;launched=false;collected=false;tLive=true;toast.classList.add('live');sndToast(T.reveal);requestAnimationFrame(toastTick)}

  /* ---------- finishing the lesson: the Rise entrance, full screen ---------- */
  const rise=$('#frise'),fbw=rise.querySelector('.fbw'),floor=rise.querySelector('.floor'),shine=rise.querySelector('.bgshine'),halo=rise.querySelector('.halo'),rays=rise.querySelectorAll('.rays');
  const AT={peek:260,crouch:440,apex:900,land:1200,copy:1020,end:1500};let rStart=null,rLive=false,swing=0,rayA=0,rLast=null,rPhase=0,landed=false,wasPlaying=false;
  function rShine(e){const s=clamp01((e-.35)/.65);shine.style.opacity=(s*(.9+.1*Math.sin(rayA*.05))).toFixed(3);shine.style.transform=`scale(${(.6+.4*eOC(s)).toFixed(3)})`;
    rays[0].style.transform=`rotate(${rayA.toFixed(2)}deg)`;rays[1].style.transform=`rotate(${(-rayA*.6).toFixed(2)}deg)`;halo.style.transform=`scale(${(1+.04*Math.sin(rayA*.09)).toFixed(3)})`}
  function renderRise(t){let y,s,sx=1,sy=1,rot,glow=0;
    if(t<AT.peek){const u=clamp01(t/AT.peek);y=300;s=.3*eOC(u);rot=80*u}
    else if(t<AT.crouch){const u=clamp01((t-AT.peek)/(AT.crouch-AT.peek)),q=Math.sin(u*Math.PI/2);y=lerp(300,324,q);s=.3;rot=lerp(80,115,u);sx=1+.12*q;sy=1-.16*q;glow=.22*u}
    else if(t<AT.apex){const u=clamp01((t-AT.crouch)/(AT.apex-AT.crouch)),q=eOC(u),st=Math.sin(u*Math.PI);y=lerp(324,-28,q);s=lerp(.3,1.05,q);rot=lerp(115,360,eOC(u));sx=1-.08*st;sy=1+.12*st;glow=.22+.2*u}
    else{const u=clamp01((t-AT.apex)/(AT.land-AT.apex));y=-28*(1-eOB(u));s=lerp(1.05,1,eOC(u));rot=360+10*Math.sin(u*Math.PI)*(1-u);const sq=Math.sin(clamp01((u-.25)/.45)*Math.PI)*(u<.7?1:0);sx=1+.05*sq;sy=1-.06*sq}
    s=Math.max(.001,s);fbw.style.transform=`translateY(${y.toFixed(1)}px) scale(${(s*sx).toFixed(3)},${(s*sy).toFixed(3)}) rotateY(${rot.toFixed(2)}deg)`;lightBadge(rot);
    rShine(t<AT.apex?.35+.65*glow:.35+.65*eOC(clamp01((t-AT.apex)/600)));
    if(t>=AT.apex&&!landed){landed=true;conf2.burst(206,291,true)}
    if(t>=AT.copy)rise.classList.add('go');
    floor.style.opacity=(clamp01(s*2)*.6).toFixed(2);floor.style.transform=`scaleX(${(lerp(.2,1,clamp01(s))*(.55+.45*Math.abs(Math.cos(rot*Math.PI/180)))).toFixed(3)})`}
  function riseTick(now){if(!rLive)return;if(rStart==null)rStart=now;const t=now-rStart,dt=rLast==null?0:now-rLast;rLast=now;rayA+=dt*.012;
    if(t<AT.end)renderRise(t);else{swing=Math.min(1,swing+dt/900);rPhase+=dt/4200;const deg=Math.sin(rPhase*2*Math.PI)*34*swing;fbw.style.transform=`rotateY(${deg.toFixed(2)}deg)`;lightBadge(deg);rShine(1)}
    requestAnimationFrame(riseTick)}
  function riseIn(){const d=new Date(),dn=d.toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long'});
    rise.querySelector('.tt').textContent='First lesson';rise.querySelector('.sb').innerHTML='You finished your first Stimuler lesson.<br>'+dn.replace(',','');
    wasPlaying=!v.paused;v.pause();rise.classList.remove('go','fly');rise.classList.add('on');rStart=null;rLast=null;rLive=true;landed=false;swing=0;rPhase=0;
    if(audio()){const t0=ac.currentTime+.03,ms=x=>t0+x/1000;riser(ms(AT.peek),(AT.crouch-AT.peek)/1000);whoosh(ms(AT.crouch-40));pop(ms(AT.apex));chime(ms(AT.apex)+.01)}
    requestAnimationFrame(riseTick)}
  rise.querySelector('.cta').onclick=()=>{if(!rLive)return;rise.classList.add('fly');const r=P(fbw);rLive=false;fbw.style.opacity=0;collect({x:r.x+r.w/2,y:r.y+r.h/2});
    setTimeout(()=>{rise.classList.remove('on','go','fly');fbw.style.opacity='';if(wasPlaying&&B[cur].id==='done')v.play().catch(()=>{})},420)};

  function award(k){if(got.includes(k))return 0;got.push(k);if(k==='lesson')riseIn();else dropIn(k);return 0}
  HOOK.jump.push(b=>{if(b&&B.indexOf(b)<=ids.indexOf('turn')){got.length=0;slot.innerHTML=''}if(rLive){rLive=false;rise.classList.remove('on','go','fly')}});
  HOOK.enter.push(b=>{if(b.id==='first')setTimeout(()=>{if(B[cur].id==='first')award('phrase')},900)});
  /* the lesson badge waits for Sarah to finish her line on the done screen */
  HOOK.tick.push(t=>{const b=B[cur];if(!b||(b.id!=='done'&&b.id!=='next')||got.includes('lesson'))return;if(t>=146.35&&t<147.6)award('lesson')});

  /* ---------- the mic: subtle and warm ---------- */
  scr.insertAdjacentHTML('beforeend','<div id="mfx"><i class="gw"></i><i class="tp"></i><i class="rp"></i><i class="rp"></i><i class="fl"></i></div>');
  const mfx=$('#mfx');
  for(let i=0;i<10;i++){const p=document.createElement('i');p.className='bp';const a=i/10*Math.PI*2,d=62+Math.random()*16;p.style.setProperty('--x',Math.cos(a)*d+'px');p.style.setProperty('--y',Math.sin(a)*d+'px');p.style.background=['#86DCC8','#FFE3A3','#E6E1FF'][i%3];mfx.appendChild(p)}
  const mburst=()=>{mfx.classList.remove('burst');void mfx.offsetWidth;mfx.classList.add('burst');setTimeout(()=>mfx.classList.remove('burst'),950)};
  const mtap=()=>{mfx.classList.remove('tap');void mfx.offsetWidth;mfx.classList.add('tap')};
  let lastSt='';
  HOOK.tick.push(()=>{const b=B[cur];if(!b)return;let m=null,st='';
    if(b.ex!==undefined&&body.classList.contains('mic')){m=$('#mic');st=body.classList.contains('rec')?'rec':body.classList.contains('success')?'ok':waiting?'idle':''}
    else if(b.wi!==undefined){m=$('#pMic');st={idle:'idle',rec:'rec'}[pst]||''}
    if(!m||!st){if(!mfx.classList.contains('burst'))mfx.classList.remove('on','idle','rec');lastSt='';return}
    const r=P(m);mfx.style.left=(r.x+r.w/2)+'px';mfx.style.top=(r.y+r.h/2)+'px';mfx.classList.add('on');
    mfx.classList.toggle('idle',st==='idle');mfx.classList.toggle('rec',st==='rec');
    if(st!==lastSt){if(st==='rec')mtap();if(st==='ok'&&lastSt==='rec'){mburst();snd('gem',.55)}lastSt=st}});
'''

QUIZ_NEW=r'''
  /* ---------- grammar quiz: tiles into the blank (no voice-over, the chosen answer sounds) ---------- */
  $('.sc[data-sc="quiz"]').insertAdjacentHTML('beforeend','');
  scr.insertAdjacentHTML('beforeend','<div id="qok"><h4><i><svg viewBox="0 0 24 24"><path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#062014" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></i><span></span></h4><p></p><button>Continue</button></div>');
  const qok=$('#qok');let okOpen=false,okWait=null,qStart=0;
  const PRAISE=['Nicely done!','Excellent!','Great!','Spot on!','Amazing!'];
  let swallow=0;const _nextQ=nextQ;nextQ=function(){if(swallow>0){swallow--;return}body.classList.remove('qok');okOpen=false;_nextQ()};
  const goNext=()=>{if(!okOpen)return;clearTimeout(okWait);okWait=null;okOpen=false;body.classList.remove('qok');setTimeout(()=>_nextQ(),180)};
  qok.querySelector('button').onclick=goNext;
  HOOK.enter.push(b=>{if(b.id!=='quiz'){body.classList.remove('qok');okOpen=false;swallow=0;clearTimeout(okWait);okWait=null}if(b.id==='quiz'&&!qStart)qStart=performance.now()});
  const _renderQ=renderQ;renderQ=function(){_renderQ();const q=$('.sc[data-sc="quiz"]');q.classList.remove('swap');void q.offsetWidth;q.classList.add('swap');
    $('#qO').classList.add('tiles');const u=$('#qS u');if(u){u.className='bl empty';u.textContent=' ';u.onclick=()=>{if(QS.lock||QS.sel===null)return;QS.sel=null;$$('#qO .qo').forEach(x=>x.classList.remove('sel','placed'));u.className='bl empty';u.textContent=' ';$('#qBtn').disabled=true}}
    $$('#qO .qo').forEach(e=>e.addEventListener('click',()=>{if(QS.lock)return;const u=$('#qS u');if(!u)return;
      $$('#qO .qo').forEach(x=>x.classList.toggle('placed',x===e));
      const s=P(e),f=document.createElement('div');f.className='tfly';f.textContent=e.textContent;Object.assign(f.style,{left:s.x+'px',top:s.y+'px',width:s.w+'px',height:s.h+'px'});scr.appendChild(f);
      u.className='bl fill';u.style.visibility='hidden';u.textContent=e.textContent;const t=P(u);
      f.animate([{transform:'none'},{transform:`translate(${t.x-s.x+(t.w-s.w)/2}px,${t.y-s.y+(t.h-s.h)/2}px) scale(${Math.min(1,t.h/s.h)})`}],{duration:320,easing:'cubic-bezier(.3,.9,.3,1.1)'}).onfinish=()=>{f.remove();u.style.visibility=''}}))};
  $('#qBtn').addEventListener('click',()=>{setTimeout(()=>{const u=$('#qS u');if(!u||!QS.lock)return;const ok=!!$('#qO .qo.right');
    u.className='bl '+(ok?'right':'wrong');
    if(ok){const q=QZ[QS.i];bump(true);const t=P(u);sparkAt(t.x+t.w/2,t.y+t.h/2,12,['#5BE3A6','#FFC96E','#C9BDFF'],[40,70],6);setCombo(QS.streak);win({level:Math.max(1,QS.streak)});
      qok.querySelector('h4 span').textContent=PRAISE[QS.i%PRAISE.length];qok.querySelector('p').innerHTML=q.s.replace(/<u>.*?<\/u>/,`<b>${q.o[q.a]}</b>`);
      okOpen=true;swallow=1;body.classList.add('qok');okWait=setTimeout(goNext,3200)}
    else{setCombo(0);WS=0;const q=QZ[QS.i];const r=$$('#qO .qo')[q.a];if(r)setTimeout(()=>r.classList.add('hint'),300)}},40)});

  /* ---------- stat tiles that pop in with a count-up ---------- */
  const IC={acc:'<path d="M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18Zm0-5a4 4 0 1 0 0-8 4 4 0 0 0 0 8Z" fill="none" stroke="currentColor" stroke-width="2.2"/>',
    str:'<path d="M12 3c1 3.5 5 5.5 5 10a5 5 0 0 1-10 0c0-2 1-3.5 2-4.5.2 1.5 1 2.5 2 2.5-1-3 .5-6 1-8z" fill="currentColor"/>',
    tim:'<path d="M12 21a8 8 0 1 0 0-16 8 8 0 0 0 0 16ZM12 9v4l2.5 1.5M9.5 2.5h5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>'};
  $('.sc[data-sc="qdone"]').insertAdjacentHTML('beforeend','<div class="qst"></div>');
  function countUp(el,to,fmt,dur=700){const t0=performance.now();let lt=0;(function f(n){const u=clamp01((n-t0)/dur),v=Math.round(to*eOC(u));el.textContent=fmt(v);if(n-lt>70&&u<1){lt=n;snd('score_tick',.3)}if(u<1)requestAnimationFrame(f)})(t0)}
  function popTiles(tiles){tiles.forEach(([el,to,fmt],i)=>setTimeout(()=>{el.classList.add('in','pop');const r=P(el);sparkAt(r.x+r.w/2,r.y+r.h/2,8,['#FFD27A','#FFFFFF','#86DCC8'],[30,50],5);snd('prog_tick',.4);const b=el.querySelector('b span')||el.querySelector('b');if(to!=null)countUp(b,to,fmt)},350+i*420))}
  HOOK.enter.push(b=>{if(b.id!=='qdone')return;const n=QZ.length-QS.wrong.length,acc=Math.round(n/QZ.length*100),secs=Math.max(48,Math.round((performance.now()-(qStart||performance.now()))/1000)),best=Math.max(QS.best||0,3);qStart=0;
    const w=$('.sc[data-sc="qdone"] .qst');const IF={acc:'<path fill-rule="evenodd" d="M12 2.5a9.5 9.5 0 1 1 0 19 9.5 9.5 0 0 1 0-19Zm0 3.6a5.9 5.9 0 1 0 0 11.8 5.9 5.9 0 0 0 0-11.8Zm0 3.4a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5Z"/>',
      str:'<path d="M12 21.5c-4.1 0-7-2.8-7-6.6 0-3.1 1.9-5.2 3.6-7.1.4 1.5 1.2 2.6 2.4 3.1-.3-3.2 1-6.4 3.5-8.4.3 2.6 1.4 4.2 2.8 5.8 1.3 1.5 2.7 3.2 2.7 6.4 0 3.9-3.2 6.8-8 6.8Z"/>',
      tim:'<path fill-rule="evenodd" d="M9.5 1.8h5v2.1h-5V1.8ZM12 5.2a8.4 8.4 0 1 1 0 16.8 8.4 8.4 0 0 1 0-16.8Zm-1.05 3.6v5.4l4.1 2.45 1.05-1.75-3.05-1.8V8.8h-2.1Z"/>'};
    w.innerHTML=[['Accuracy','#A39CFF','#8B84FF2E','#6C63FF1A','acc'],['Best streak','#F09A55','#F09A5529','#B0602A1F','str'],['Time','#86C9FF','#5B9BF02E','#3B6FB01F','tim']].map(([l,c,b1,b2,ic])=>`<div class="st2 st3" style="--c:${c};--b1:${b1};--b2:${b2}"><div class="sv"><b><span>0</span></b><small>${l}</small></div><i class="sic"><svg viewBox="0 0 24 24" fill="${c}">${IF[ic]}</svg></i></div>`).join('');
    const T2=[...w.querySelectorAll('.st2')];setTimeout(()=>popTiles([[T2[0],acc,v=>v+'%'],[T2[1],best,v=>v],[T2[2],secs,v=>Math.floor(v/60)+':'+String(v%60).padStart(2,'0')]]),300)});
  /* the lesson-complete summary in Step inside: its three numbers pop in turn */
  const sx=$('.sc[data-sc="done"] .sumx');if(sx){new MutationObserver(()=>{if(!sx.classList.contains('in'))return;const ds=[...sx.querySelectorAll('.t3 div')];
    ds.forEach((d,i)=>{d.style.opacity=0;setTimeout(()=>{d.style.opacity='';d.classList.remove('pop');void d.offsetWidth;d.classList.add('pop');snd('prog_tick',.35);const r=P(d);sparkAt(r.x+r.w/2,r.y+r.h/2,6,['#FFD27A','#FFFFFF','#86DCC8'],[22,36],4)},250+i*380)})}).observe(sx,{attributes:true,attributeFilter:['class']})}
'''

out='''# 1st lesson · iteration 2b (2026-11-27), both flows. Generated by d10/engage_new.py — edit that, not this.
def R(s,a,b,cnt=1):
    assert a in s,'MISSING '+a[:90];return s.replace(a,b,cnt)

CSS=r\'\'\''''+CSS_NEW+'\n'+keep_css.replace('#qCombo','#qComboX')+'''
\'\'\'

LP=\'\'\''''+LP+'''\'\'\'

JS=r\'\'\''''+JS_NEW+'\n'+keep_js+QUIZ_NEW+'''

  /* ---------- part progress path on the 1/3 · 2/3 · 3/3 screens ---------- */
  const TI=['<path d="M12 3.5a3 3 0 0 1 3 3v5a3 3 0 0 1-6 0v-5a3 3 0 0 1 3-3ZM6.5 11a5.5 5.5 0 0 0 11 0M12 16.5V20" fill="none" stroke-width="1.7" stroke-linecap="round"/>',
    '<path d="M4 10v4M8 7v10M12 4v16M16 8v8M20 11v2" fill="none" stroke-width="1.7" stroke-linecap="round"/>',
    '<path d="M5 5.5A1.5 1.5 0 0 1 6.5 4H19v14H6.5A1.5 1.5 0 0 0 5 19.5v-14ZM5 19.5A1.5 1.5 0 0 0 6.5 21H19M9 8.5h6M9 11.5h4" fill="none" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'];
  const TN=['Introduction','Pronunciation','Grammar'];
  const bkc=$('.sc[data-sc="bookend"] .bkc');
  if(false&&bkc){bkc.querySelector('.bring').insertAdjacentHTML('afterend','<div class="trio"><div class="tk"><b></b></div>'+TN.map((n,i)=>`<div class="nd"><div class="cc"><svg class="rg" viewBox="0 0 92 92"><circle cx="46" cy="46" r="43" pathLength="1"/></svg><svg class="ic" viewBox="0 0 24 24">${TI[i]}</svg>
      <svg class="ck" viewBox="0 0 24 24"><path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#062014" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="lk"><svg viewBox="0 0 24 24"><rect x="5" y="10.5" width="14" height="10" rx="2.5" fill="none" stroke="#A29EB8" stroke-width="2"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5" fill="none" stroke="#A29EB8" stroke-width="2"/></svg></span></div>
      <div class="lb"><small>Up next</small>${n}</div></div>`).join('')+'</div>')}
  const trio=bkc&&bkc.querySelector('.trio'),nds=trio?[...trio.querySelectorAll('.nd')]:[],tkb=trio&&trio.querySelector('.tk b');let tT=[];
  function runTrio(id){if(!trio||typeof BK==='undefined'||!BK[id])return;tT.forEach(clearTimeout);tT=[];const [a,b]=BK[id].n;
    nds.forEach((n,i)=>{n.className='nd'+(i<a?' done':'')});tkb.style.transition='none';tkb.style.setProperty('--t',Math.max(0,a-1)/2);void tkb.offsetWidth;tkb.style.transition='';
    const at=(ms,f)=>tT.push(setTimeout(f,ms));
    if(b>a){const n=nds[a];at(350,()=>{n.classList.add('act')});at(500,()=>n.classList.add('fill'));
      at(1450,()=>{n.classList.remove('act','fill');n.classList.add('done','stamp');snd('stamp',.75);const r=P(n.querySelector('.cc'));sparkAt(r.x+40,r.y+40,12,['#86DCC8','#FFE3A3','#FFFFFF'],[46,70],5)});
      if(b<3)at(1900,()=>{tkb.style.setProperty('--t',b/2)});
      if(b<3)at(2550,()=>{nds[b].classList.add('nxt');snd('unlock',.5)})}
    else if(b<3){at(500,()=>{tkb.style.setProperty('--t',b/2)});at(1100,()=>{nds[b].classList.add('nxt');snd('unlock',.55);const r=P(nds[b].querySelector('.cc'));sparkAt(r.x+40,r.y+40,10,['#C9BDFF','#FFFFFF'],[40,60],5)})}}
  HOOK.enter.push(b=>{if(typeof BK!=='undefined'&&BK[b.id])setTimeout(()=>runTrio(b.id),30)});
  /* final challenge: the arrow lands with a sound */
  HOOK.enter.push(b=>{if(b.id==='challenge')setTimeout(()=>{if(B[cur].id==='challenge')snd('arrow_hit',.8)},330)});


  /* ---------- 2f · the badge is deposited into the flag circle ---------- */
  const fwc=$('#fwc');let fwcT=null;
  collect=function(from){body.classList.remove('ftOn');clearTimeout(fwcT);fwc.classList.remove('glow');body.classList.add('fwOpen');
    setTimeout(()=>{const t=P(fwc.querySelector('.shd')),tx=t.x+t.w/2,ty=t.y+t.h/2,im=document.createElement('img');im.className='bfly2';im.src='assets/d1/firsts_badge.png';
      Object.assign(im.style,{left:(from.x-38)+'px',top:(from.y-36)+'px'});scr.appendChild(im);
      const dx=tx-from.x,dy=ty-from.y,end=20/76,N=24,kf=[];
      for(let i=0;i<=N;i++){const u=i/N,e=u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2,arc=Math.sin(Math.PI*e)*-46;
        kf.push({transform:`translate(${(dx*e).toFixed(1)}px,${(dy*e+arc).toFixed(1)}px) scale(${(1+(end-1)*e).toFixed(3)}) rotate(${(-10*Math.sin(Math.PI*e)).toFixed(1)}deg)`,opacity:u<.82?1:1-(u-.82)/.18,offset:u})}
      im.animate(kf,{duration:900,easing:'linear',fill:'forwards'}).onfinish=()=>{im.remove();fwc.classList.add('glow');sndLand();sparkAt(tx,ty,8,['#FFFFFF','#E6E1FF'],[12,22],3);
        fwcT=setTimeout(()=>{fwc.classList.remove('glow');setTimeout(()=>body.classList.remove('fwOpen'),260)},1500)}},380)};
  HOOK.jump.push(()=>{if(B[cur]&&B.indexOf(B[cur])<=ids.indexOf('turn')){clearTimeout(fwcT);fwc.classList.remove('glow');body.classList.remove('fwOpen')}});
  /* the learner's own name (from onboarding) sits in the sentence from the start */
  HOOK.enter.push(b=>{if(b.ex!==0)return;const nm=$('#exP .nm');if(nm)nm.textContent=NAME;const es=$('#exS');if(es)es.textContent=es.textContent.replace('<your name>',NAME)});

  /* ---------- 2g · the part coin rises (A · Rise timeline from the Firsts study) ---------- */
  (function(){const bk=null;if(!bk)return;const br=bk.querySelector('.bring');
    const st=document.createElement('div');st.className='cstage';br.replaceWith(st);
    let edges='';for(let i=1;i<=10;i++)edges+=`<i class="cl ed" style="transform:translateZ(${-i}px)"></i>`;
    st.innerHTML='<div class="halo2"></div><div class="rays2"></div><div class="floor2"></div><div class="coin">'+edges+'<div class="cl bk"><svg viewBox="0 0 24 24"><path d="m12 3.2 2.6 5.5 6 .8-4.4 4.2 1.1 6L12 16.8l-5.3 2.9 1.1-6-4.4-4.2 6-.8Z" fill="#C9CBD3" stroke="#8C8E98" stroke-width=".6" stroke-linejoin="round"/></svg></div><div class="gl"></div></div>';
    const coin=st.querySelector('.coin');coin.insertBefore(br,coin.querySelector('.gl'));
    const gl=coin.querySelector('.gl'),rays=st.querySelector('.rays2'),halo=st.querySelector('.halo2'),floor=st.querySelector('.floor2');
    const AT={peek:260,crouch:440,apex:900,land:1200,copy:1020,end:1500};let t0=null,live=false,ra=0,lastN=null,phase=0,landed=false;
    function frame(now){if(!live)return;if(t0==null)t0=now;const t=now-t0,dt=lastN==null?0:now-lastN;lastN=now;ra+=dt*.012;let y,s,sx=1,sy=1,rot,glow=0;
      if(t<AT.peek){const u=clamp01(t/AT.peek);y=300;s=.3*eOC(u);rot=80*u}
      else if(t<AT.crouch){const u=clamp01((t-AT.peek)/(AT.crouch-AT.peek)),q=Math.sin(u*Math.PI/2);y=lerp(300,324,q);s=.3;rot=lerp(80,115,u);sx=1+.12*q;sy=1-.16*q;glow=.22*u}
      else if(t<AT.apex){const u=clamp01((t-AT.crouch)/(AT.apex-AT.crouch)),q=eOC(u),stt=Math.sin(u*Math.PI);y=lerp(324,-28,q);s=lerp(.3,1.05,q);rot=lerp(115,360,eOC(u));sx=1-.08*stt;sy=1+.12*stt;glow=.22+.2*u}
      else if(t<AT.end){const u=clamp01((t-AT.apex)/(AT.land-AT.apex));y=-28*(1-eOB(u));s=lerp(1.05,1,eOC(u));rot=360+10*Math.sin(u*Math.PI)*(1-u);const sq=Math.sin(clamp01((u-.25)/.45)*Math.PI)*(u<.7?1:0);sx=1+.05*sq;sy=1-.06*sq}
      else{phase+=dt/4200;y=0;s=1;rot=360+Math.sin(phase*2*Math.PI)*16*Math.min(1,(t-AT.end)/900)}
      coin.style.transform=`translateY(${y.toFixed(1)}px) scale(${(s*sx).toFixed(3)},${(s*sy).toFixed(3)}) rotateY(${rot.toFixed(2)}deg)`;
      const k=Math.sin(rot*Math.PI/180);gl.style.backgroundPosition=`${(50-k*90).toFixed(1)}% 0`;
      const sh=t<AT.apex?.35*glow:clamp01((t-AT.apex)/600);rays.style.opacity=(sh*.9).toFixed(2);rays.style.transform=`rotate(${ra.toFixed(1)}deg) scale(${(.6+.4*eOC(sh)).toFixed(3)})`;halo.style.opacity=(sh*.8).toFixed(2);
      floor.style.opacity=(clamp01(s*2)*.5).toFixed(2);floor.style.transform=`scaleX(${(lerp(.2,1,clamp01(s))*(.55+.45*Math.abs(Math.cos(rot*Math.PI/180)))).toFixed(3)})`;
      if(t>=AT.apex&&!landed){landed=true;const r=P(st);sparkAt(r.x+104,r.y+104,16,['#FFFFFF','#E4E5EA',getComputedStyle(st).getPropertyValue('--bc').trim()||'#FFC96E'],[90,140],5)}
      if(t>=AT.copy)bk.classList.remove('cpre');
      if(B[cur]&&typeof BK!=='undefined'&&BK[B[cur].id])requestAnimationFrame(frame);else live=false}
    HOOK.enter.push(b=>{if(typeof BK==='undefined'||!BK[b.id])return;bk.classList.add('cpre');t0=null;lastN=null;phase=0;landed=false;coin.style.transform='translateY(300px) scale(.001)';
      if(!live){live=true;requestAnimationFrame(frame)}
      if(audio()){const a0=ac.currentTime+.03,ms=x=>a0+x/1000;riser(ms(AT.peek),(AT.crouch-AT.peek)/1000);whoosh(ms(AT.crouch-40));pop(ms(AT.apex))}})})();

  /* ---------- 3 · motion ---------- */
  fi.insertAdjacentHTML('beforeend','<i class="nrg"></i><i class="gm"></i><i class="tipd"></i>');
  const nts=[1/3,2/3].map(f=>{const n=document.createElement('i');n.className='nt';n.style.left=(f*100)+'%';lp.appendChild(n);return[n,f]});
  function plus(){const t=tip(),c=document.createElement('div');c.className='pl1'+(lp.classList.contains('combo')?' gold':'');c.textContent='+1';c.style.left=(t.x-8)+'px';c.style.top=(t.y+8)+'px';scr.appendChild(c);
    c.animate([{transform:'translateY(0) scale(.5)',opacity:0},{transform:'translateY(10px) scale(1.1)',opacity:1,offset:.25},{transform:'translateY(16px) scale(1)',opacity:1,offset:.7},{transform:'translateY(22px) scale(.9)',opacity:0}],{duration:1000,easing:'cubic-bezier(.2,.8,.3,1)'}).onfinish=()=>c.remove()}
  const _setLP=setLP;setLP=function(f,loud){const before=F;_setLP(f,loud);nts.forEach(([n,nf])=>{const on=F>=nf-.001;if(on&&!n.classList.contains('on')&&before<nf-.001&&loud){n.classList.add('pop');setTimeout(()=>n.classList.remove('pop'),650)}n.classList.toggle('on',on)});if(loud&&F>before+.001)setTimeout(plus,380)};
  HOOK.jump.push(()=>nts.forEach(([n,nf])=>n.classList.toggle('on',F>=nf-.001)));
  /* Sarah's listening rings */
  const sar=$('#sarah');if(sar)sar.insertAdjacentHTML('afterbegin','<span class="lisn"><i></i><i></i></span>');
  /* sheen layers */
  $('#exc').insertAdjacentHTML('beforeend','<span class="shn"></span>');
  const pw=$('.sc[data-sc="pron"] .pw');if(pw)pw.insertAdjacentHTML('beforeend','<span class="shn"></span>');
  /* decks behind the reading card and the pronounce card */
  /* the word sheet: listen sits next to the word; similar words sit on one line */
  const shw=$('#sheet .shw');if(shw){shw.insertAdjacentHTML('beforeend','<span class="shp" role="button" aria-label="Listen"><svg viewBox="0 0 24 24"><path d="M4 9v6h4l5 4V5L8 9zM16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="#F5F4FA" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span>');
    const sp=shw.querySelector('.shp');sp.onclick=e=>{e.stopPropagation();say('confidence');sp.classList.remove('pl');void sp.offsetWidth;sp.classList.add('pl');setTimeout(()=>sp.classList.remove('pl'),900)}}
  const sims=$$('#sheet .shs');if(sims[2])sims[2].classList.add('sim');

  /* ---------- 3b · dock + electric win flash ---------- */
  const dock=$('#bdock'),dBd=dock.querySelector('.bd'),dCnt=dock.querySelector('.cnt');let dT=null;
  fi.insertAdjacentHTML('afterbegin','<i class="zap"></i>');
  function zapBar(){lp.classList.remove('zap');void lp.offsetWidth;lp.classList.add('zap');setTimeout(()=>lp.classList.remove('zap'),800);
    setTimeout(()=>{const t=tip();for(let i=0;i<7;i++){const p=document.createElement('i');p.className='zsp';p.style.left=(t.x-4)+'px';p.style.top=(t.y-4)+'px';scr.appendChild(p);
      const a=(-100+Math.random()*200)*Math.PI/180,d=14+Math.random()*20,sc=.5+Math.random()*.7;p.animate([{transform:`translate(0,0) scale(${sc}) rotate(0)`,opacity:1},{transform:`translate(${Math.cos(a)*d}px,${Math.sin(a)*d-6}px) scale(0) rotate(90deg)`,opacity:0}],{duration:600+Math.random()*250,easing:'cubic-bezier(.2,.8,.3,1)'}).onfinish=()=>p.remove()}},120)}
  
  function dockSet(n,anim){dCnt.textContent=n;dock.classList.toggle('has',n>0);if(anim){dCnt.classList.remove('tick');void dCnt.offsetWidth;dCnt.classList.add('tick')}}
  collect=function(from){body.classList.remove('ftOn');clearTimeout(dT);
    const t=P(dBd.querySelector('svg')),tx=t.x+t.w/2,ty=t.y+t.h/2,im=document.createElement('img');im.className='bfly2';im.src=(window.BIMG&&BIMG[curK])||'assets/d1/firsts_badge.png';
    Object.assign(im.style,{left:(from.x-38)+'px',top:(from.y-36)+'px'});scr.appendChild(im);
    const dx=tx-from.x,dy=ty-from.y,end=18/76,N=24,kf=[];
    for(let i=0;i<=N;i++){const u=i/N,e=u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2,arc=Math.sin(Math.PI*e)*-46;
      kf.push({transform:`translate(${(dx*e).toFixed(1)}px,${(dy*e+arc).toFixed(1)}px) scale(${(1+(end-1)*e).toFixed(3)}) rotate(${(-10*Math.sin(Math.PI*e)).toFixed(1)}deg)`,opacity:u<.82?1:1-(u-.82)/.18,offset:u})}
    im.animate(kf,{duration:900,easing:'linear',fill:'forwards'}).onfinish=()=>{im.remove();dBd.classList.remove('pop');void dBd.offsetWidth;dBd.classList.add('pop','glow');dockSet(got.length,true);sndLand();sparkAt(tx,ty,8,['#FFFFFF','#E6E1FF'],[12,22],3);
      dT=setTimeout(()=>dBd.classList.remove('glow'),1600)}};
  HOOK.jump.push(()=>{if(B[cur]&&B.indexOf(B[cur])<=ids.indexOf('turn')){dockSet(0,false);dBd.classList.remove('glow')}});

  /* ================= iteration 4 (2026-11-30) ================= */
  const SVGN='http://www.w3.org/2000/svg';
  const alpha=(c,a)=>c+Math.round(a*255).toString(16).padStart(2,'0');
  function boltD(x0,y0,x1,y1,amp,seg){const dx=x1-x0,dy=y1-y0,L=Math.hypot(dx,dy)||1,nx=-dy/L,ny=dx/L;let d=`M${x0.toFixed(1)} ${y0.toFixed(1)}`;
    for(let i=1;i<seg;i++){const u=i/seg,o=(Math.random()*2-1)*amp*(1-Math.abs(u-.5)*.7);d+=` L${(x0+dx*u+nx*o).toFixed(1)} ${(y0+dy*u+ny*o).toFixed(1)}`}return d+` L${x1.toFixed(1)} ${y1.toFixed(1)}`}
  function bolts(svg,list,col,dur,delay=0,peak=1){svg.style.setProperty('--bc',col);
    list.forEach(([x0,y0,x1,y1,amp,seg],k)=>{const d=boltD(x0,y0,x1,y1,amp,seg),g=document.createElementNS(SVGN,'g');
      g.innerHTML=`<path class="g" d="${d}"/><path class="c" d="${d}"/>`;g.style.opacity=0;svg.appendChild(g);
      const dl=delay+k*(dur*.18)+Math.random()*40;
      g.animate([{opacity:0},{opacity:peak,offset:.08},{opacity:peak*.25,offset:.22},{opacity:peak,offset:.34},{opacity:peak*.5,offset:.6},{opacity:0}],{duration:dur,delay:dl,easing:'linear',fill:'both'}).onfinish=()=>g.remove()})}
  /* the bar's lightning layer */
  const zz=document.createElementNS(SVGN,'svg');zz.setAttribute('class','zz');lp.appendChild(zz);
  const zW=()=>{const w=lp.offsetWidth+28;zz.setAttribute('viewBox',`0 0 ${w} 48`);return w};
  const fillW=()=>Math.max(8,fi.offsetWidth);
  /* crackle sound: a dry spark, louder with the level */
  function crackle(level){if(!audio())return;const t=ac.currentTime+.01,n=2+level*2;
    for(let i=0;i<n;i++){const s=ac.createBufferSource();s.buffer=noise;const hp=ac.createBiquadFilter();hp.type='highpass';hp.frequency.value=2600+Math.random()*2400;const g=ac.createGain(),tt=t+i*(.035+Math.random()*.03);
      env(g,tt,.05+.025*level,.002,.03+Math.random()*.03);s.connect(hp).connect(g).connect(master);s.start(tt,Math.random()*.5);s.stop(tt+.09)}
    ping(t+.02,1760+level*220,.035);if(level>=3){bell(t+.05,1318.51,.06,1.1);pop(t,.14)}}
  /* screen edge glow, and thunder along the edges on a run */
  scr.insertAdjacentHTML('beforeend','<div id="edge"><i class="fl"></i><i class="eg"></i><svg viewBox="0 0 412 917" preserveAspectRatio="none"></svg></div>');
  const edge=$('#edge'),eg=edge.querySelector('.eg'),efl=edge.querySelector('.fl'),esv=edge.querySelector('svg');
  function edgeGlow(level,col){edge.style.setProperty('--ec',alpha(col,.85));edge.style.setProperty('--ec2',alpha(col,.3));
    const pk=[0,.55,.8,1][Math.min(3,level)];
    eg.animate(level>=3?[{opacity:0},{opacity:pk,offset:.06},{opacity:.35,offset:.12},{opacity:pk,offset:.18},{opacity:pk*.8,offset:.5},{opacity:0}]:[{opacity:0},{opacity:pk,offset:.12},{opacity:pk*.7,offset:.45},{opacity:0}],{duration:level>=3?1700:1300,easing:'ease-out'});
    if(level>=2){efl.animate([{opacity:0},{opacity:level>=3?.9:.5,offset:.1},{opacity:0}],{duration:900,easing:'ease-out'});
      const L=[];const side=(x,dir)=>{const y0=90+Math.random()*260,y1=y0+220+Math.random()*240;L.push([x,y0,x+dir*(2+Math.random()*4),y1,level>=3?10:7,16])};
      side(4,1);side(408,-1);if(level>=3){side(4,1);side(408,-1);const x0=60+Math.random()*120;L.push([x0,5,x0+170,4,7,14]);const x1=40+Math.random()*160;L.push([x1,912,x1+190,913,7,14])}
      if(level>=3)bolts(esv,L.slice(0,4).map(a=>[a[0],a[1],a[2],a[3],4,12]),col,620,80,.45)}}
  /* the win: bar takes the colour, lightning along the fill, sparks off the tip, the edges glow */
  let WS=0,chT=null;
  const WCOL=['#7FE7FF','#5BE3C8','#7FE7FF','#FFC96E'];
  function win(o={}){let level;if(o.level!==undefined){WS=o.level}else WS++;level=Math.max(1,Math.min(3,WS));
    const col=o.col||WCOL[level],c2=level>=3?'#FFF3D6':o.col?'#FFFFFF':'#C9BDFF';
    lp.style.setProperty('--z1',col);lp.style.setProperty('--z2',c2);clearTimeout(chT);lp.classList.remove('zchg','zchg3');void lp.offsetWidth;lp.classList.add('zchg');if(level>=3)lp.classList.add('zchg3');
    chT=setTimeout(()=>lp.classList.remove('zchg','zchg3'),level>=3?1750:1200);
    const w=zW(),fw=fillW(),L=[[14,24,14+fw,24,2+level,Math.max(6,Math.round(fw/14))]];
    if(level>=2){L.push([14+fw*.2,24,14+fw,22-6*level,3+level,8]);L.push([14+fw*.4,24,14+fw+10,28+6*level,3+level,7])}
    if(level>=3){L.push([14+fw-4,24,14+fw+22,4,4,6]);L.push([14+fw-4,24,14+fw+20,44,4,6]);L.push([14,22,14+fw,26,5,Math.round(fw/10)])}
    bolts(zz,L.map(a=>[a[0],a[1],a[2],a[3],Math.min(a[4],2.5),a[5]]),col,level>=3?520:420,0,.75);
    const t=tip(),n=[0,6,10,16][level];
    for(let i=0;i<n;i++){const p=document.createElement('i');p.className='zsp';p.style.left=(t.x-4)+'px';p.style.top=(t.y-4)+'px';p.style.setProperty('--x',0);scr.appendChild(p);
      p.firstChild;p.style.filter=`drop-shadow(0 0 3px ${col})`;const a=(-110+Math.random()*220)*Math.PI/180,d=12+Math.random()*(12+level*8),sc=.5+Math.random()*.7;
      p.animate([{transform:`translate(0,0) scale(${sc}) rotate(0)`,opacity:1},{transform:`translate(${Math.cos(a)*d}px,${Math.sin(a)*d-6}px) scale(0) rotate(90deg)`,opacity:0}],{duration:600+Math.random()*300,delay:Math.random()*120,easing:'cubic-bezier(.2,.8,.3,1)',fill:'both'}).onfinish=()=>p.remove()}
    crackle(level);edgeGlow(level,col);
    if(o.say)say2(o.say,o.sayCol);else if(level>=2&&o.level===undefined)say2(level+' IN A ROW','#FFC96E')}
  new MutationObserver(()=>{if(body.classList.contains('miss'))WS=0}).observe(body,{attributes:true,attributeFilter:['class']});
  HOOK.jump.push(b=>{if(b&&B.indexOf(b)<=ids.indexOf('turn'))WS=0});
  HOOK.enter.push(b=>{if(typeof BK!=='undefined'&&BK[b.id])WS=0});
  /* in between: a faint crackle now and then along the fill */
  let nextCr=performance.now()+3000;
  setInterval(()=>{const n=performance.now();if(n<nextCr)return;nextCr=n+2600+Math.random()*2600;
    if(!body.classList.contains('lpOn')||lp.classList.contains('zchg')||document.hidden)return;const fw=fillW();if(fw<20)return;zW();
    const a=14+Math.random()*fw*.35,b=Math.min(14+fw-6,a+fw*(.35+Math.random()*.4));bolts(zz,[[a,24+(Math.random()*2-1),b,24+(Math.random()*2-1),1.6,Math.max(4,Math.round((b-a)/12))]],lp.classList.contains('combo')?'#FFC96E':'#C9BDFF',260,0,.55);
    if(Math.random()<.6){const t=tip();sparkAt(t.x-3,t.y,2,['#FFFFFF','#C9BDFF'],[3,6],2.5)}},400);
  /* a short line beside the bar */
  lp.insertAdjacentHTML('beforeend','<span class="lsay"></span>');const sayEl=lp.querySelector('.lsay');
  function say2(txt,col){sayEl.textContent=txt;sayEl.style.setProperty('--sc',col||'#86DCC8');sayEl.style.setProperty('--sg',alpha(col||'#3FB89F',.55));sayEl.classList.remove('on');void sayEl.offsetWidth;sayEl.classList.add('on')}
  HOOK.enter.push(()=>sayEl.classList.remove('on'));

  /* pronounce: a rainbow gauge; the verdict pill flies up into the bar, which flashes the score's colour */
  const RB=[[0,'#FF5F6D'],[.3,'#FF9A57'],[.55,'#FFD25E'],[.78,'#B3E25F'],[1,'#3FD68C']];
  const gsv=$('.sc[data-sc="pron"] .gauge svg');if(gsv)gsv.insertAdjacentHTML('afterbegin','<defs><linearGradient id="rbw" gradientUnits="userSpaceOnUse" x1="20" y1="0" x2="240" y2="0">'+RB.map(([o,c])=>`<stop offset="${o}" stop-color="${c}"/>`).join('')+'</linearGradient></defs>');
  const hx=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));
  function rbAt(u){u=clamp01(u);let i=0;while(i<RB.length-2&&u>RB[i+1][0])i++;const [o0,c0]=RB[i],[o1,c1]=RB[i+1],k=(u-o0)/(o1-o0||1),a=hx(c0),b=hx(c1);return'#'+a.map((v,j)=>Math.round(lerp(v,b[j],k)).toString(16).padStart(2,'0')).join('')}
  /* the verdict chip charges up, condenses into a spark and rides a lightning bolt into the bar */
  function flyPill(sc){const v=$('#pVer');if(!v||!v.classList.contains('on')||B[cur].wi===undefined)return;
    const kind=v.classList.contains('ex')?'ex':v.classList.contains('gd')?'gd':'ok',CC={ex:'#86DCC8',gd:'#9CCBFF',ok:'#FFD9A0'}[kind];
    const r=P(v),c=document.createElement('div');c.className='pfly2 '+kind;c.innerHTML=`<span class="tx">${v.innerHTML}</span><i class="orb"></i>`;c.style.setProperty('--pc',CC);
    Object.assign(c.style,{left:r.x+'px',top:r.y+'px',width:r.w+'px',height:r.h+'px'});scr.appendChild(c);v.style.transition='none';v.style.opacity=0;
    const x0=r.x+r.w/2,y0=r.y+r.h/2,t=tip(),dx=t.x-x0,dy=t.y-y0;
    /* 1 · charge: the chip brightens, a few sparks crackle off it */
    c.animate([{transform:'scale(1)',filter:'brightness(1)'},{transform:'scale(1.12)',filter:'brightness(1.5)',offset:.6},{transform:'scale(1)',filter:'brightness(1.7)'}],{duration:260,easing:'ease-out'});setTimeout(()=>c.style.filter='brightness(1.7)',250);
    sparkAt(x0,y0,8,['#FFFFFF',CC],[16,30],3);hum();
    setTimeout(()=>{
      /* 2 · a bolt shows the way, then the spark flies along it, leaving a trail */
      snd('whoosh',.22);const trl=document.createElementNS(SVGN,'svg');trl.id='trl';trl.setAttribute('viewBox','0 0 412 917');
      trl.innerHTML=`<path class="tg" stroke="${CC}" stroke-width="7" opacity=".35" style="filter:blur(4px)"/><path class="tc" stroke="#FFFFFF" stroke-width="2.2" opacity=".9"/>`;scr.appendChild(trl);const tg=trl.querySelector('.tg'),tc=trl.querySelector('.tc'),pts=[];
      c.querySelector('.tx').animate([{opacity:1},{opacity:0}],{duration:160,fill:'forwards'});
      c.animate([{width:r.w+'px',left:r.x+'px',borderRadius:'999px'},{width:r.h+'px',left:(x0-r.h/2)+'px',borderRadius:'999px'}],{duration:180,easing:'cubic-bezier(.5,0,.2,1)',fill:'forwards'});
      const T0=performance.now()+120,D=520;let lastS=0;
      (function fly(n){const u=clamp01((n-T0)/D);if(n<T0){requestAnimationFrame(fly);return}
        const e=u*u*(3-2*u),arc=Math.sin(Math.PI*e)*-40,x=x0+dx*e,y=y0+dy*e+arc,k=1-.6*e;
        c.style.transform=`translate(${(x-x0).toFixed(1)}px,${(y-y0).toFixed(1)}px) scale(${k.toFixed(3)})`;
        pts.push([x,y]);if(pts.length>6)pts.shift();const d='M'+pts.map(q=>q[0].toFixed(1)+' '+q[1].toFixed(1)).join(' L');tg.setAttribute('d',d);tc.setAttribute('d',d);
        if(n-lastS>60){lastS=n;const p=document.createElement('i');p.className='cspk';p.style.background=Math.random()<.5?'#FFFFFF':CC;p.style.width=p.style.height='4px';p.style.left=(x-2)+'px';p.style.top=(y-2)+'px';p.style.boxShadow=`0 0 6px ${CC}`;scr.appendChild(p);
          p.animate([{transform:'scale(1)',opacity:.9},{transform:`translate(${(Math.random()*12-6).toFixed(1)}px,${(6+Math.random()*10).toFixed(1)}px) scale(.2)`,opacity:0}],{duration:420,easing:'ease-out'}).onfinish=()=>p.remove()}
        if(u<1){requestAnimationFrame(fly);return}
        /* 3 · it strikes the bar */
        c.animate([{opacity:1,transform:c.style.transform+' scale(1)'},{opacity:0,transform:c.style.transform+' scale(2.2)'}],{duration:220,fill:'forwards'}).onfinish=()=>c.remove();
        trl.animate([{opacity:1},{opacity:0}],{duration:320,easing:'ease-out',fill:'forwards'}).onfinish=()=>trl.remove();
        const rg=document.createElement('i');rg.className='tipring';rg.style.setProperty('--rc',CC);rg.style.left=t.x+'px';rg.style.top=t.y+'px';scr.appendChild(rg);
        rg.animate([{transform:'scale(.4)',opacity:1},{transform:'scale(3.2)',opacity:0}],{duration:560,easing:'cubic-bezier(.2,.8,.3,1)'}).onfinish=()=>rg.remove();
        bump(true);win({col:rbAt(sc/100),say:sc>=90?'Hurray! You got this right':sc>=70?'Nice! You got this right':'Almost there, keep going',sayCol:sc>=70?'#86DCC8':'#FFD9A0'})})(performance.now())},260)}
  HOOK.enter.push(b=>{const v=$('#pVer');if(v){v.style.transition='';v.style.opacity=''}});

  /* practice: the next word opens up into its card */
  let prevB=null;
  HOOK.enter.push(b=>{const pv=prevB;prevB=b;if(b.wi===undefined||!pv||(pv.id!=='practice'&&pv.wi===undefined))return;
    const chip=$$('#psent b')[b.wi],card=$('.sc[data-sc="pron"] .pw');if(!chip||!card)return;
    card.classList.remove('mph2');card.classList.add('mph');
    requestAnimationFrame(()=>{const s=P(chip),t=P(card),w=P($('#pWord')),g=document.createElement('div');g.className='mghost';
      g.innerHTML=`<span><i class="w0">${PW[b.wi][0]}</i><i class="w1">${PW[b.wi][0]}</i></span>`;scr.appendChild(g);const sp=g.firstChild;
      Object.assign(g.style,{left:s.x+'px',top:s.y+'px',width:s.w+'px',height:s.h+'px'});
      const ease='cubic-bezier(.5,0,.15,1)',dur=760;
      g.animate([{left:s.x+'px',top:s.y+'px',width:s.w+'px',height:s.h+'px',borderRadius:'10px',background:'#24213A',boxShadow:'inset 0 0 0 1px #FFFFFF2E'},
        {left:t.x+'px',top:t.y+'px',width:t.w+'px',height:t.h+'px',borderRadius:'24px',background:'#1B1928',boxShadow:'inset 0 0 0 1px #FFFFFF14'}],{duration:dur,easing:ease,fill:'forwards'});
      sp.animate([{fontSize:'18px',marginTop:((s.h-21)/2)+'px'},{fontSize:'46px',marginTop:(w.y-t.y)+'px'}],{duration:dur,easing:ease,fill:'forwards'});
      sp.querySelector('.w1').animate([{opacity:0},{opacity:0,offset:.25},{opacity:1}],{duration:dur,easing:'linear',fill:'forwards'});
      snd('whoosh',.25);
      setTimeout(()=>{card.classList.remove('mph');card.classList.add('mph2')},dur*.55);
      setTimeout(()=>{g.animate([{opacity:1},{opacity:0}],{duration:320,easing:'ease-out',fill:'forwards'}).onfinish=()=>g.remove();setTimeout(()=>card.classList.remove('mph2'),800)},dur-60)})});

  /* loading the next part */
  const ldSc=$('.sc[data-sc="load"]');if(ldSc)ldSc.insertAdjacentHTML('beforeend','<div class="ld2"><div class="k"></div><div class="h"></div><div class="tr"><b><i></i></b></div><div class="s"></div></div>');
  const LDT={load2:['Part 2','Pronunciation','Getting your practice words ready'],load3:['Part 3','Grammar','Getting your quiz ready']};
  HOOK.enter.push(b=>{if(!LDT[b.id])return;const l=$('.ld2');const [k,h,s]=LDT[b.id];l.querySelector('.k').textContent=k;l.querySelector('.h').textContent=h;l.querySelector('.s').textContent=s;
    l.classList.remove('go');void l.offsetWidth;l.classList.add('go');setTimeout(()=>{const r=P(l.querySelector('.tr'));if(B[cur].id===b.id)sparkAt(r.x+r.w,r.y+r.h/2,8,['#FFFFFF','#C9BDFF'],[12,22],4)},1400)});

  /* the part number in chrome (1/3 · 2/3 · 3/3): rises once per part; the "onto the next" beat keeps it in place */
  (function(){const bk=$('.sc[data-sc="bookend"] .bkc');if(!bk)return;const br=bk.querySelector('.bring');if(!br)return;
    const st=document.createElement('div');st.className='chs';br.before(st);br.style.display='none';
    const TX='<tspan class="a">1</tspan><tspan class="b" dx="6">/3</tspan>';
    const DEFS=`<defs><linearGradient id="chF" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".2" stop-color="#E6E7EE"/><stop offset=".42" stop-color="#A6A9B6"/><stop offset=".5" stop-color="#565967"/><stop offset=".535" stop-color="#2E3039"/><stop offset=".6" stop-color="#7A7D8A"/><stop offset=".78" stop-color="#DCDEE6"/><stop offset=".9" stop-color="#F7F8FB"/><stop offset="1" stop-color="#A7AAB6"/></linearGradient>
      <linearGradient id="chE" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7C7F8C"/><stop offset=".55" stop-color="#3A3C46"/><stop offset="1" stop-color="#17181E"/></linearGradient>
      <linearGradient id="chS" gradientUnits="userSpaceOnUse" x1="-260" y1="0" x2="-140" y2="-40"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset=".5" stop-color="#FFFFFF" stop-opacity=".95"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>
      <filter id="chB" x="-10%" y="-15%" width="120%" height="135%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="2.2" result="bl"/>
        <feSpecularLighting in="bl" surfaceScale="4.5" specularConstant="1.1" specularExponent="24" lighting-color="#FFFFFF" result="sp"><fePointLight id="chL" x="60" y="-60" z="150"/></feSpecularLighting>
        <feComposite in="sp" in2="SourceAlpha" operator="in" result="spi"/><feComposite in="SourceGraphic" in2="spi" operator="arithmetic" k1="0" k2="1" k3=".8" k4="0" result="lit"/>
        <feOffset in="SourceAlpha" dy="2" result="o2"/><feComposite in="SourceAlpha" in2="o2" operator="out" result="rim"/><feFlood flood-color="#FFFFFF" flood-opacity=".85"/><feComposite in2="rim" operator="in" result="rimc"/>
        <feMerge><feMergeNode in="lit"/><feMergeNode in="rimc"/></feMerge></filter></defs>`;
    let ext='';for(let d=7;d>=1;d--)ext+=`<text x="170" y="${150+d}" fill="url(#chE)">${TX}</text>`;
    st.innerHTML=`<div class="halo2"></div><div class="rays2"></div><div class="chw"><svg class="chr" viewBox="0 0 340 196">${DEFS}<g class="ext">${ext}</g><g filter="url(#chB)"><text x="170" y="150" fill="url(#chF)">${TX}</text></g><text class="shx" x="170" y="150" fill="url(#chS)">${TX}</text><text class="rim" x="170" y="150">${TX}</text></svg></div><div class="chd">Day 1</div>`;
    const chw=st.querySelector('.chw'),chd=st.querySelector('.chd'),rays=st.querySelector('.rays2'),halo=st.querySelector('.halo2'),chS=st.querySelector('#chS'),chL=st.querySelector('#chL');
    const setN=(a,b)=>st.querySelectorAll('tspan.a').forEach(e=>e.textContent=a);
    const AT={peek:220,crouch:420,apex:880,land:1180,copy:1000,end:1450};let t0=null,live=false,ra=0,lastN=null,ph=0,landed=false,sheenAt=0,still=false;
    function sheen(x){chS.setAttribute('x1',x-60);chS.setAttribute('x2',x+60);chS.setAttribute('y2',-40)}
    function frame(now){if(!live)return;if(t0==null)t0=now;const t=now-t0,dt=lastN==null?0:now-lastN;lastN=now;ra+=dt*.01;let y,s,rx,ry=0,op=1,glow;
      if(still){y=0;s=1;rx=0;glow=1}
      else if(t<AT.peek){const u=clamp01(t/AT.peek);y=110;s=.55;rx=68;op=eOC(u);glow=0}
      else if(t<AT.crouch){const u=clamp01((t-AT.peek)/(AT.crouch-AT.peek));y=lerp(110,124,Math.sin(u*Math.PI/2));s=.55;rx=lerp(68,72,u);glow=.2*u}
      else if(t<AT.apex){const u=eOC(clamp01((t-AT.crouch)/(AT.apex-AT.crouch)));y=lerp(124,-16,u);s=lerp(.55,1.06,u);rx=lerp(72,-10,u);glow=.2+.3*u}
      else if(t<AT.end){const u=clamp01((t-AT.apex)/(AT.land-AT.apex));y=-16*(1-eOB(u));s=lerp(1.06,1,eOC(u));rx=-10*(1-eOB(u));glow=.5+.5*eOC(u)}
      else{y=0;s=1;rx=0;glow=1}
      if(t>=AT.end||still){ph+=dt/5200;ry=Math.sin(ph*2*Math.PI)*7;rx=Math.sin(ph*4*Math.PI)*2}
      chw.style.opacity=op;chw.style.transform=`translateY(${y.toFixed(1)}px) scale(${s.toFixed(3)}) rotateX(${rx.toFixed(2)}deg) rotateY(${ry.toFixed(2)}deg)`;
      /* the light rakes across as it rises, then drifts with the sway; a sheen passes every few seconds */
      const lx=t<AT.end&&!still?lerp(-80,420,eIOC(clamp01((t-AT.peek)/(AT.land-AT.peek)))):170+ry*22;chL.setAttribute('x',lx.toFixed(0));
      if(!still&&t<AT.end+200)sheen(lerp(-200,560,eIOC(clamp01((t-AT.crouch)/(AT.end-AT.crouch)))));
      else{if(!sheenAt)sheenAt=now+1800;const k=(now-sheenAt)/1100;if(k>=0&&k<=1)sheen(lerp(-200,560,eIOC(k)));else if(k>1){sheenAt=now+3200;sheen(-400)}}
      rays.style.opacity=(glow*.55).toFixed(2);rays.style.transform=`rotate(${ra.toFixed(1)}deg) scale(${(.6+.4*glow).toFixed(3)})`;halo.style.opacity=(glow*.5).toFixed(2);chd.style.opacity=clamp01(still?1:(t-AT.copy)/300).toFixed(2);
      if(!still&&t>=AT.apex&&!landed){landed=true;const r=P(chw);sparkAt(r.x+r.w/2,r.y+r.h*.55,18,['#FFFFFF','#E4E5EA',getComputedStyle(st).getPropertyValue('--bc').trim()||'#FFC96E'],[90,150],5)}
      if(t>=AT.copy||still)bk.classList.remove('cpre');
      if(B[cur]&&typeof BK!=='undefined'&&BK[B[cur].id])requestAnimationFrame(frame);else live=false}
    let lastBK=null;
    HOOK.enter.push(b=>{if(typeof BK==='undefined'||!BK[b.id]){lastBK=null;return}const k=BK[b.id],keep=lastBK&&lastBK.n[1]===k.n[1];lastBK=k;setN(k.n[1]);
      t0=null;lastN=null;landed=false;sheenAt=0;
      if(keep){still=true;bk.classList.add('cpre');setTimeout(()=>bk.classList.remove('cpre'),90)}
      else{still=false;ph=0;bk.classList.add('cpre');chw.style.opacity=0;
        if(audio()){const a0=ac.currentTime+.03,ms=x=>a0+x/1000;riser(ms(AT.peek),(AT.crouch-AT.peek)/1000);whoosh(ms(AT.crouch-40));pop(ms(AT.apex));bell(ms(AT.apex)+.02,1975.53,.05,1.2)}}
      if(!live){live=true;requestAnimationFrame(frame)}})})();

  /* the team: the front circle cuts a clean gap out of the two behind it */
  const tJ=$('#nJ'),tL=$('#nL'),tS=$('#sarah');let cutOn=false;
  (function cut(){const b=B[cur],on=!!(b&&b.id==='together'&&hasRun);
    if(on){const s=P(tS),R=s.w*(139/280)+7,cx=s.x+s.w/2,cy=s.y+s.h/2;[tJ,tL].forEach(e=>{if(!e)return;const r=P(e),k=r.w/280||1,m=`radial-gradient(circle at ${((cx-r.x)/k).toFixed(1)}px ${((cy-r.y)/k).toFixed(1)}px,#0000 ${(R/k).toFixed(1)}px,#000 ${(R/k+1.5).toFixed(1)}px)`;e.style.webkitMaskImage=e.style.maskImage=m});cutOn=true}
    else if(cutOn){[tJ,tL].forEach(e=>{if(e)e.style.webkitMaskImage=e.style.maskImage=''});cutOn=false}
    requestAnimationFrame(cut)})();

  /* "You said" shows the Firsts badge you were just given */
  const rxFix=()=>$$('.said3 .rx img').forEach(i=>{if(!/badge_first_phrase/.test(i.src))i.src='assets/d1/badge_first_phrase.png'});rxFix();HOOK.enter.push(b=>{if(b.id==='first')rxFix()});

  /* the word sheet: notepad rings along its top edge */
  const sh=$('#sheet');if(sh){const RING='<svg viewBox="0 0 16 36"><defs><linearGradient id="rgM" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8F8AAE"/><stop offset=".45" stop-color="#F4F2FB"/><stop offset="1" stop-color="#6F6A8E"/></linearGradient></defs><ellipse cx="11.6" cy="25.4" rx="3.5" ry="3.2" fill="#08070F"/><ellipse cx="11.6" cy="26.4" rx="3.3" ry="2" fill="#FFFFFF12"/><path d="M3.9 17.2C3.6 8.6 5.2 2.6 8.6 2.5s4.4 5 3 22.6" fill="none" stroke="url(#rgM)" stroke-width="2.6" stroke-linecap="round"/></svg>';
    sh.insertAdjacentHTML('afterbegin','<div class="rings">'+Array.from({length:11},(_,i)=>`<i style="--i:${i}">${RING.replace('id="rgM"',i?'id="rgM'+i+'"':'id="rgM"').replace('url(#rgM)','url(#rgM'+(i||'')+')')}</i>`).join('')+'</div>')}

  /* quiz complete: the ring in the bar's colours */
  const qsv=$('#qdArc');if(qsv)qsv.closest('svg').insertAdjacentHTML('afterbegin','<defs><linearGradient id="qdG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6C63FF"/><stop offset=".55" stop-color="#A39CFF"/><stop offset="1" stop-color="#7FE7FF"/></linearGradient></defs>');

  /* ================= iteration 5 (2026-11-30) ================= */
  /* the two small firsts have their own badges (Paper · Motivated jungle): first phrase, first word saved */
  var curK=null;window.BIMG={phrase:'assets/d1/badge_first_phrase.png',word:'assets/d1/badge_first_word.png',lesson:'assets/d1/firsts_badge.png'};
  ['phrase','word'].forEach(k=>{const i=new Image();i.src=BIMG[k]});
  const _award5=award;award=function(k){curK=k;return _award5(k)};
  const _drop5=dropIn;dropIn=function(k){if(BIMG[k]&&k!=='lesson'){mini.innerHTML=`<img src="${BIMG[k]}" alt="" style="position:absolute;left:8px;top:8px;width:224px;height:238px;object-fit:contain;filter:drop-shadow(0 10px 18px #000A)">`;
      if(ghost)ghost.style.display='none';if(flash)flash.style.display='none'}_drop5(k)};
  /* the bookend confetti: fewer pieces, a second shorter, all in quickly */
  let cfDone=false;HOOK.enter.push(b=>{if(cfDone||typeof BK==='undefined'||!BK[b.id])return;cfDone=true;
    $$('#cfw .cf').forEach((c,i)=>{if(i%3===2){c.remove();return}const d=parseFloat(c.style.animationDuration)||4,dl=parseFloat(c.style.animationDelay)||0;c.style.animationDuration=Math.max(1.6,d-1).toFixed(2)+'s';c.style.animationDelay=(dl*.3).toFixed(2)+'s'})});

  /* ================= iteration 6 (2026-11-30) ================= */
  /* each part screen shows once: skip the "Onto the next one" / "One last lesson" beats */
  const SKIP={onto:'load2',onto3:'load3'};
  if(typeof setBK==='function'){const _sb=setBK;setBK=function(id){if(SKIP[id])return;return _sb(id)}}
  HOOK.enter.push(b=>{if(SKIP[b.id])setTimeout(()=>{if(B[cur]&&B[cur].id===b.id)jump(BI(SKIP[b.id]))},0)});
  /* the bar turns rainbow while the score ring fills, and goes back once the score has landed */
  fi.insertAdjacentHTML('beforeend','<i class="rbw"></i>');let rbT=null;
  const _setP6=setP;setP=function(st,pct){_setP6(st,pct);if(st==='ok'){clearTimeout(rbT);lp.classList.add('rbw');rbT=setTimeout(()=>lp.classList.remove('rbw'),6000)}else if(st==='idle')lp.classList.remove('rbw')};
  const _win6=win;win=function(o={}){_win6(o);if(lp.classList.contains('rbw')){clearTimeout(rbT);rbT=setTimeout(()=>lp.classList.remove('rbw'),1500)}};
  HOOK.enter.push(b=>{if(b.wi===undefined){clearTimeout(rbT);lp.classList.remove('rbw')}});
  /* in between: a current runs along the bar now and then, with a crackle at the tip */
  fi.insertAdjacentHTML('beforeend','<i class="curw"><i class="cur"></i></i>');const curEl=fi.querySelector('.cur');let nextCur=performance.now()+1800;
  setInterval(()=>{const n=performance.now();if(n<nextCur)return;nextCur=n+2200+Math.random()*1800;
    if(!body.classList.contains('lpOn')||lp.classList.contains('zchg')||document.hidden)return;const fw=fillW();if(fw<24)return;zW();
    curEl.animate([{transform:'translateX(-30px)',opacity:0},{opacity:1,offset:.15},{opacity:.9,offset:.8},{transform:`translateX(${Math.max(0,fw-30)}px)`,opacity:0}],{duration:520+fw*1.4,easing:'cubic-bezier(.5,0,.5,1)'});
    setTimeout(()=>{if(!body.classList.contains('lpOn'))return;const col=lp.classList.contains('combo')?'#FFC96E':'#A9F0FF';
      bolts(zz,[[14+fw*.5,24,14+fw-6,24,1.6,Math.max(4,Math.round(fw*.4/10))]],col,300,0,.75);
      const t=tip();sparkAt(t.x-3,t.y,3,['#FFFFFF',col],[3,6],2.5);if(Math.random()<.5)hum()},360+fw*1.1)},300);
  function hum(){if(!ac||ac.state!=='running')return;const t=ac.currentTime+.01,o=ac.createOscillator(),g=ac.createGain(),bp=ac.createBiquadFilter();o.type='sawtooth';o.frequency.setValueAtTime(110,t);
    const lfo=ac.createOscillator(),lg=ac.createGain();lfo.frequency.value=43;lg.gain.value=40;lfo.connect(lg).connect(o.frequency);bp.type='bandpass';bp.Q.value=6;bp.frequency.setValueAtTime(2400,t);bp.frequency.exponentialRampToValueAtTime(5200,t+.12);
    env(g,t,.018,.004,.11);o.connect(bp).connect(g).connect(master);o.start(t);lfo.start(t);o.stop(t+.16);lfo.stop(t+.16)}
  /* the win sound, re-voiced: a short electric buzz that sweeps up, then a bright rising arpeggio (longer and brighter on a run) */
  crackle=function(level){if(!audio())return;const t=ac.currentTime+.01;
    const o=ac.createOscillator(),lfo=ac.createOscillator(),lg=ac.createGain(),bp=ac.createBiquadFilter(),g=ac.createGain();o.type='sawtooth';o.frequency.setValueAtTime(95,t);o.frequency.exponentialRampToValueAtTime(190,t+.18);
    lfo.type='square';lfo.frequency.value=38;lg.gain.value=55;lfo.connect(lg).connect(o.frequency);bp.type='bandpass';bp.Q.value=4;bp.frequency.setValueAtTime(1400,t);bp.frequency.exponentialRampToValueAtTime(6200,t+.2);
    env(g,t,.06+.02*level,.006,.2);o.connect(bp).connect(g).connect(master);o.start(t);lfo.start(t);o.stop(t+.26);lfo.stop(t+.26);
    for(let i=0;i<3+level;i++){const s=ac.createBufferSource();s.buffer=noise;const hp=ac.createBiquadFilter();hp.type='highpass';hp.frequency.value=3500+Math.random()*3000;const ng=ac.createGain(),tt=t+.02+i*(.03+Math.random()*.025);
      env(ng,tt,.035+.012*level,.002,.025);s.connect(hp).connect(ng).connect(master);s.start(tt,Math.random()*.5);s.stop(tt+.06)}
    const N=[1318.51,1661.22,1975.53,2637.02];for(let i=0;i<Math.min(4,1+level);i++)ping(t+.16+i*.065,N[i],.05);
    if(level>=3){bell(t+.42,1318.51,.07,1.3);bell(t+.42,1975.53,.05,1.1);riser(t,.22)}};

  /* ================= iteration 7 ================= */
  /* the bar runs right up to the badge dock, keeping a 14px gap, and follows the dock as its count appears */
  function fitLP(){if(!dock||!lp)return;const d=dock.offsetLeft,w=Math.max(160,d-14-lp.offsetLeft);lp.style.setProperty('width',w+'px','important')}
  if(window.ResizeObserver)new ResizeObserver(fitLP).observe(dock);HOOK.enter.push(()=>setTimeout(fitLP,0));setTimeout(fitLP,300);

  /* ================= iteration 8 · Today you learnt ================= */
  (function(){const ty=$('.sc[data-sc="learnt"] .tyl2');if(!ty)return;
    const hd=ty.querySelector('.hd2');if(hd&&!hd.querySelector('.bgs'))hd.insertAdjacentHTML('beforeend','<div class="bgs"><div class="row">'+[['badge_first_phrase.png','-8deg'],['badge_first_word.png','4deg'],['firsts_badge.png','-2deg']].map(([f,r],i)=>`<img src="assets/d1/${f}" alt="" style="--i:${i};--r:${r}">`).join('')+'</div><small>3 firsts earned</small></div>');
    const P_=['Part 1 · ','Part 2 · ','Part 3 · '];ty.querySelectorAll('.pt').forEach((e,i)=>e.classList.add('p'+(i+1)));ty.querySelectorAll('.pt .tx small').forEach((e,i)=>{if(!/^Part/.test(e.textContent))e.textContent=P_[i]+e.textContent});
    const h2=ty.querySelector('h2');if(h2&&!ty.querySelector('.sub2'))h2.insertAdjacentHTML('afterend','<p class="sub2">All three parts of Day 1, done.</p>');
    const lsc=$('.sc[data-sc="learnt"]');
    HOOK.enter.push(b=>{if(b.id!=='learnt')return;ty.classList.remove('go');lsc.classList.remove('go');void ty.offsetWidth;ty.classList.add('go');lsc.classList.add('go');const bs=[...ty.querySelectorAll('.ln2>span>b')];
      bs.forEach((el,i)=>{const t=el.dataset.t||(el.dataset.t=el.textContent.trim()),m=t.match(/^(\d+)(.*)$/);if(!m)return;const to=+m[1],rest=m[2];el.textContent='0'+rest;
        setTimeout(()=>countUp(el,to,v=>v+rest,700),560+i*140)});
      [...ty.querySelectorAll('.pt')].forEach((p,i)=>setTimeout(()=>{if(B[cur].id==='learnt')snd('whoosh',.18)},1150+i*300));
      setTimeout(()=>{if(B[cur].id==='learnt')snd('prog_tick',.4)},2250);
      /* once everything is in: confetti falls over the page */
      setTimeout(()=>{if(B[cur].id!=='learnt')return;let c=lsc.querySelector('#cfL');if(c)c.remove();lsc.insertAdjacentHTML('beforeend','<div id="cfL" style="position:absolute;inset:0;pointer-events:none;z-index:9"></div>');
        if(typeof makeConf==='function'){makeConf('#cfL',90,13);$$('#cfL .cf').forEach(e=>{const d=parseFloat(e.style.animationDuration)||4,dl=parseFloat(e.style.animationDelay)||0;e.style.animationDuration=Math.max(1.8,d-1.2).toFixed(2)+'s';e.style.animationDelay=(dl*.35).toFixed(2)+'s'})}
        if(window.celebrate)window.celebrate()},2700)})})();

  /* ================= iteration 9 (2026-12-03) ================= */
  const ICN={pen:'<svg viewBox="0 0 24 24"><path d="M4 20h4L19.5 8.5a2.1 2.1 0 0 0-4-4L4 16v4Z" fill="none" stroke="#C9BDFF" stroke-width="2" stroke-linejoin="round"/></svg>',
    ok:'<svg viewBox="0 0 24 24"><path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#5BE3A6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    retry:'<svg viewBox="0 0 24 24"><path d="M4 12a8 8 0 1 0 2.4-5.7M4 4v4.5h4.5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    ear:'<svg viewBox="0 0 24 24"><path d="M8 9a4.5 4.5 0 1 1 9 0c0 2.6-2.4 3.4-3 5.4-.4 1.4-1 3.6-3.6 3.6M10.5 10a2 2 0 0 1 3.6-1.2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    vol:'<svg viewBox="0 0 24 24"><path d="M4 9.5v5h3.5L12 18V6L7.5 9.5H4Z" fill="currentColor"/><path d="M15.5 9.5a3.5 3.5 0 0 1 0 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    warn:'<svg viewBox="0 0 24 24"><path d="M12 7.5v6M12 17h.01" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    noise:'<svg viewBox="0 0 24 24"><path d="M3 12h2M7 8v8M11 5v14M15 9v6M19 7v10M21 12h0" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    mic:'<svg viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21M4 4l16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    play:'<svg viewBox="0 0 24 24"><path d="M4 9.5v5h3.5L12 18V6L7.5 9.5H4ZM15.5 9.5a3.5 3.5 0 0 1 0 5M18 7a7 7 0 0 1 0 10" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'};
  const nToast=(txt)=>{const t=document.createElement('div');t.className='ntoast';t.innerHTML=`<i>${ICN.ok}</i>${txt}`;scr.appendChild(t);requestAnimationFrame(()=>t.classList.add('on'));setTimeout(()=>{t.classList.remove('on');setTimeout(()=>t.remove(),400)},1800)};

  /* ---- 2 · the learner's name: dotted, tappable, editable ---- */
  let UNAME=NAME;
  function nameDom(){$$('#exP .nm').forEach(e=>{if(e.textContent!==UNAME)e.textContent=UNAME});const es=$('#exS');if(es&&B[cur]&&B[cur].ex===0)es.textContent=`Hi Sarah, mera naam ${UNAME} hai`;
    const nm=$('#exP .nm');if(nm&&!nm.nextElementSibling?.classList.contains('nmEd')){nm.insertAdjacentHTML('afterend',`<button class="nmEd" aria-label="Change your name">${ICN.pen}</button>`);nm.nextElementSibling.onclick=e=>{e.stopPropagation();openName()};nm.onclick=e=>{e.stopPropagation();openName()}}}
  function applyName(n){const old=UNAME;if(!n||n===old)return;UNAME=n;
    const w=document.createTreeWalker(scr,NodeFilter.SHOW_TEXT);const hits=[];let x;while(x=w.nextNode())if(x.nodeValue.includes(old))hits.push(x);hits.forEach(t=>t.nodeValue=t.nodeValue.split(old).join(n));nameDom()}
  HOOK.enter.push(b=>{if(b.ex===0)setTimeout(nameDom,0)});
  $('#mic').addEventListener('click',()=>setTimeout(nameDom,0));
  scr.insertAdjacentHTML('beforeend',`<div id="nmScrim"></div><div id="nmSh"><div class="gr"></div><h4>What should Sarah call you?</h4><p>Sarah and your coaches use this name in every lesson.</p>
    <div class="heard"></div><div class="fld"><input id="nmIn" maxlength="20" autocomplete="off" spellcheck="false"><button class="clr" aria-label="Clear">×</button></div><div class="err"></div>
    <button class="save">Save name</button><button class="cnl">Cancel</button></div>`);
  const nmSh=$('#nmSh'),nmIn=$('#nmIn');let nmWasPlaying=false;
  function openName(pre,heard){nmSh.classList.toggle('fromHeard',!!heard);nmSh.querySelector('.heard').innerHTML=heard?`Sarah heard <b>“${heard}”</b>. If that’s your name, save it below.`:'';
    nmIn.value=pre||UNAME;nmSh.querySelector('.err').textContent='';nmWasPlaying=!v.paused;v.pause();body.classList.add('nmOpen');setTimeout(()=>{nmIn.focus();nmIn.select()},380)}
  function closeName(){body.classList.remove('nmOpen');nmIn.blur();if(nmWasPlaying&&!waiting)v.play().catch(()=>{})}
  nmSh.querySelector('.clr').onclick=()=>{nmIn.value='';nmIn.focus()};
  nmSh.querySelector('.cnl').onclick=closeName;$('#nmScrim').onclick=closeName;
  nmSh.querySelector('.save').onclick=()=>{const n=nmIn.value.trim().replace(/\s+/g,' ');
    if(!n){nmSh.querySelector('.err').textContent='Please type your name';return}if(!/^[\p{L}][\p{L} .'-]*$/u.test(n)){nmSh.querySelector('.err').textContent='Use letters only';return}
    const cap=n.replace(/(^|\s)\p{Ll}/gu,m=>m.toUpperCase());applyName(cap);closeName();nToast('Name updated to '+cap)};
  nmIn.addEventListener('keydown',e=>{if(e.key==='Enter')nmSh.querySelector('.save').click()});

  /* ---- 3 · notebook binding, redrawn: punched holes, fine wire coils over the edge ---- */
  scr.insertAdjacentHTML('beforeend','<svg width="0" height="0" style="position:absolute"><defs><linearGradient id="rgW" x1="0" x2="1"><stop offset="0" stop-color="#7D7999"/><stop offset=".42" stop-color="#F4F2FB"/><stop offset=".7" stop-color="#B7B3CC"/><stop offset="1" stop-color="#5F5B7C"/></linearGradient></defs></svg>');
  const COIL='<svg viewBox="0 0 12 30"><rect x="3.4" y="17.2" width="5.2" height="7.2" rx="2.6" fill="#07060D"/><rect x="3.6" y="23.6" width="4.8" height="1" rx=".5" fill="#FFFFFF17"/>'+
    '<path d="M6.6 14.2 6.3 19" stroke="#000" stroke-opacity=".45" stroke-width="2.4" stroke-linecap="round"/>'+
    '<path d="M6 20.6C5.6 14 5.3 6.6 7.5 3.7c1.4-1.8 3.2-.9 3 2.6L10.2 12" fill="none" stroke="url(#rgW)" stroke-width="1.9" stroke-linecap="round"/>'+
    '<path d="M5.5 15.5C5.3 10 5.6 6 7.2 4.2" fill="none" stroke="#FFFFFFA6" stroke-width=".55" stroke-linecap="round"/></svg>';
  const rg=$('#sheet .rings');if(rg){rg.innerHTML=Array.from({length:14},(_,i)=>`<i style="--i:${i}">${COIL}</i>`).join('')}

  /* ---- 4 · word card: example first, in English; the En / हि toggle swaps it ---- */
  const shs=$$('#sheet .shs');if(shs[0]&&/Meaning/i.test(shs[0].textContent))shs[0].classList.add('mean');
  const exs=shs.find(e=>/Example/i.test(e.textContent));
  if(exs){exs.classList.add('exs');const she=exs.querySelector('.she'),HI=she.innerHTML,EN='She has a lot of <mark>confidence</mark> in her ability to pass the exam.';
    const tg=[...$$('#sheet .shl span')];const setL=l=>{tg.forEach((t,i)=>t.classList.toggle('on',(l==='en')===(i===0)));exs.classList.add('swap');setTimeout(()=>{she.innerHTML=l==='en'?EN:`<span class="hi">${HI}</span>`;exs.classList.remove('swap')},180)};
    setL('en');tg.forEach((t,i)=>t.onclick=e=>{e.stopPropagation();setL(i===0?'en':'hi')});HOOK.enter.push(b=>{if(b.id==='sheet')setL('en')})}

  /* ---- 6 · reading cards are just the sentence ---- */
  HOOK.enter.push(b=>body.classList.toggle('exr',b.ex>=1));

  /* ---- 6 · speaking edge cases (reading, your name, pronunciation) ---- */
  let OUT='ok',tries=0,eT=[];const TT=(f,ms)=>eT.push(setTimeout(f,ms));HOOK.enter.push(()=>{tries=0;closeFb()});HOOK.jump.push(()=>{eT.forEach(clearTimeout);eT=[];body.classList.remove('rec')});
  const HEARD={0:'Hi Sarah, my name is Priya',1:'I want to be a good English teacher',2:'I will practise English sometimes',3:'My speaking is getting better',w0:'fluid',w1:'sneaker',w2:'practical'};
  scr.insertAdjacentHTML('beforeend','<div id="fbk"></div>');const fbk=$('#fbk');
  function closeFb(){body.classList.remove('fbkOn','wrongS','lowvol')}
  function target(b){if(b.wi!==undefined)return PW[b.wi][0];return $$('#exP .w').map(e=>e.textContent).join(' ').replace(/\s+/g,' ').trim()}
  function showFb(kind,b){tries++;const isP=b.wi!==undefined,key=isP?'w'+b.wi:b.ex,heard=HEARD[key]||'',T_=target(b);
    const F={partial:{c:'#FFC96E',ic:'warn',t:'Almost there',p:'A few words didn’t come through clearly. They’re marked in amber on the card.',a:['retry','listen']},
      different:isP?{c:'#FF7A7A',ic:'warn',t:'That’s a different word',p:'Please say the word shown on the card.',ex:`<div class="q hd2"><small>We heard</small><b>“${heard}”</b></div><div class="q"><small>Try saying</small><b>${T_}</b></div>`,a:['retry','listen']}
        :b.ex===0?{c:'#A8A1FF',ic:'ear',t:`Did you say “Priya”?`,p:'If that’s your name, we’ll use it in every lesson from now on.',a:['name','retry']}
        :{c:'#FF7A7A',ic:'warn',t:'That’s a different sentence',p:'Please say the sentence shown on the card.',ex:`<div class="q hd2"><small>We heard</small><b>“${heard}”</b></div><div class="q"><small>Try saying</small><b>${T_}</b></div>`,a:['retry','listen']},
      quiet:{c:'#8EC5FF',ic:'vol',t:'We couldn’t hear you',p:'Hold your phone a little closer and speak up.',ex:'<div class="mtr">'+[5,8,6,10,7,4,3,3,3,3,3,3,3,3,3,3,3,3].map((h,i)=>`<i class="${i<5?'on':''}" style="--h:${h*2}px;animation-delay:${i*60}ms"></i>`).join('')+'<em></em><span>aim here</span></div>',a:['retry']},
      noisy:{c:'#FFC96E',ic:'noise',t:'It’s a bit noisy around you',p:'Background sound made it hard to hear you. A quieter spot helps, or just try again.',a:['retry','skip']},
      nomic:{c:'#A8A1FF',ic:'mic',t:'Allow microphone access',p:'Stimuler needs your microphone to hear you speak and check your pronunciation.',ex:'<ol><li><b>1</b>Tap “Allow” when your phone asks</li><li><b>2</b>Or open Settings › Stimuler › Microphone</li></ol>',a:['allow','skip']}}[kind];
    let acts=F.a.slice();if(tries>=2&&kind!=='nomic'&&!acts.includes('skip')){acts=acts.length>1?[acts[0],'skip']:[...acts,'skip']}
    const L={retry:['pri',ICN.retry+'Try again'],listen:['sec',ICN.play+'Listen first'],skip:['sec','Skip for now'],allow:['pri','Allow microphone'],name:['pri','Yes, update my name']};
    if(kind==='different'&&b.ex===0)acts=['name','retry'];
    fbk.style.setProperty('--fc',F.c);
    fbk.innerHTML=`<div class="hd"><i class="ic" style="color:${F.c}">${ICN[F.ic]}</i><h4>${F.t}</h4></div><p>${F.p}</p>${F.ex?`<div class="ex">${F.ex}</div>`:''}${tries>=2&&kind!=='nomic'?'<div class="note">No pressure. If you skip, this comes back in your review later.</div>':''}
      <div class="acts">${acts.map((a,i)=>`<button class="${i===0?'pri':L[a][0]==='pri'?'sec':L[a][0]}" data-a="${a}">${L[a][1]}</button>`).join('')}</div>`;
    fbk.querySelectorAll('button').forEach(btn=>btn.onclick=e=>{e.stopPropagation();const a=btn.dataset.a;
      if(a==='retry'){closeFb();$$('#exP .w').forEach(s=>s.classList.remove('ok','dim'));if(isP)setP('idle',0);micBusy=false}
      else if(a==='listen'){say(T_)}
      else if(a==='skip'){closeFb();micBusy=false;if(isP){setP('idle',0);showScene('practice');setTicks(b.wi+1);setTimeout(()=>jump(cur+1),1400)}else jump(cur+1)}
      else if(a==='allow'){OUT='ok';edgSet('ok');closeFb();micBusy=false;nToast('Microphone is on')}
      else if(a==='name'){closeFb();micBusy=false;openName('Priya','Priya')}});
    setTimeout(()=>body.classList.add('fbkOn'),30);snd(kind==='nomic'?'tile_tap':'gem',.3)}
  function runEdge(b){const kind=OUT;if(kind==='nomic'){showFb(kind,b);return}
    const isP=b.wi!==undefined;micBusy=true;
    const red=()=>{body.classList.add('wrongS');edge.style.setProperty('--ec','#FF6B6BD9');edge.style.setProperty('--ec2','#FF6B6B4D');
      eg.animate([{opacity:0},{opacity:.9,offset:.12},{opacity:.45,offset:.3},{opacity:.85,offset:.45},{opacity:.6}],{duration:900,easing:'ease-out',fill:'forwards'});snd('tile_tap',.4)};
    if(kind==='quiet'){body.classList.add('lowvol');$('#lowv').textContent='We can barely hear you…';TT(()=>{$('#lowv').textContent='Speak a little louder'},1100)}
    if(isP){setP('rec');TT(()=>setP('ana'),1700);TT(()=>{setP('idle',0);if(kind==='different')red();body.classList.remove('lowvol');showFb(kind,b)},2600);return}
    body.classList.remove('hint','miss');const sp=$$('#exP .w');sp.forEach(s=>s.classList.remove('ok','dim'));body.classList.add('rec');
    if(kind==='partial')sp.forEach((s,i)=>TT(()=>{if(i%3!==1)s.classList.add('ok')},350+i*230));
    TT(()=>{body.classList.remove('rec','lowvol');if(kind==='partial')sp.forEach((s,i)=>{if(i%3===1)s.classList.add('dim')});if(kind==='different')red();showFb(kind,b)},kind==='quiet'?2400:600+sp.length*230)}
  scr.insertAdjacentHTML('beforeend','<div id="lowv"></div>');
  const _close9=closeFb;closeFb=function(){_close9();eg.getAnimations().forEach(a=>a.cancel())};
  $('#mic').addEventListener('click',e=>{const b=B[cur];if(OUT==='ok'||!b||b.ex===undefined||!waiting||micBusy)return;e.stopImmediatePropagation();runEdge(b)},true);
  $('#pMic').addEventListener('click',e=>{const b=B[cur];if(OUT==='ok'||!b||b.wi===undefined||pst!=='idle'||body.classList.contains('fbkOn'))return;e.stopImmediatePropagation();runEdge(b)},true);
  /* panel: pick what the next mic attempt does */
  const EDG={ok:'Correct',partial:'Unclear words',different:'Different sentence',quiet:'Too quiet',noisy:'Noisy',nomic:'No mic access'};
  function edgSet(k){OUT=k;$$('#edgW button').forEach(x=>x.classList.toggle('cur',x.dataset.s===k))}
  const anchor=document.querySelector('#sndW')||document.querySelector('#goals');
  if(anchor){anchor.insertAdjacentHTML('afterend','<div id="edgW"><div class="gl">Speaking attempt · edge cases</div><div class="gb sndSw">'+Object.entries(EDG).map(([k,n])=>`<button data-s="${k}" class="${k==='ok'?'cur':''}">${n}</button>`).join('')+'</div><div class="tip">Pick one, then tap the mic on any speaking screen.</div></div>');
    $$('#edgW button').forEach(b=>b.onclick=e=>{e.stopPropagation();edgSet(b.dataset.s)})}
  window.EDGE=edgSet;
  const bvFix=()=>$$('.sc[data-sc="lisa"] .fixs .r+.r .eb2').forEach(e=>{if(/^Better$/i.test(e.textContent.trim()))e.textContent='Better version'});bvFix();HOOK.enter.push(b=>{if(b.id==='lisa')setTimeout(bvFix,0)});

  /* ================= iteration 10 ================= */
  /* 3 in a row: the jumping Sarah, same entrance */
  const chImg=()=>$$('.sc[data-sc="streak3"] .cheer img').forEach(i=>{if(!/cel_sunburst/.test(i.src))i.src='assets/d1/cel_sunburst.jpg'});chImg();HOOK.enter.push(b=>{if(b.id==='streak3')chImg()});
  /* quiz pictures: the full-resolution originals (16:9), shown whole; a blurred copy fills the full-bleed area */
  const QHD=['q45_1','q45_2','q45_3','q45_4','q45_5'];const qwrap=$('.sc[data-sc="quiz"] .qimg');if(qwrap&&!qwrap.querySelector('.qbg'))qwrap.insertAdjacentHTML('afterbegin','<img class="qbg" alt="">');
  const _rq10=renderQ;renderQ=function(){_rq10();const k=QHD[QS.i]||'q45_1',src=`assets/d1/${k}.jpg`;$('#qImg').src=src;const bg=qwrap&&qwrap.querySelector('.qbg');if(bg)bg.src=src};
  QHD.forEach(k=>{const i=new Image();i.src=`assets/d1/${k}.jpg`});

  /* ================= iteration 11 ================= */
  /* the ⋮ menu: flag, badges (with count) and bookmarks drop down from it */
  (function(){const dk=$('#bdock');if(!dk||dk.classList.contains('mn'))return;dk.classList.add('mn');
    const bd=dk.querySelector('.bd'),fg=dk.querySelector('.fg'),sp=dk.querySelector('.sep');if(sp)sp.remove();
    dk.insertAdjacentHTML('afterbegin','<button class="kbb" aria-label="More"><svg viewBox="0 0 24 24"><circle cx="12" cy="5.5" r="1.9" fill="#F5F4FA"/><circle cx="12" cy="12" r="1.9" fill="#F5F4FA"/><circle cx="12" cy="18.5" r="1.9" fill="#F5F4FA"/></svg></button><div class="menu"></div>');
    const mn=dk.querySelector('.menu');mn.appendChild(bd);mn.insertAdjacentHTML('beforeend','<span class="db bm" aria-label="Saved words"><svg viewBox="0 0 24 24"><path d="M6.5 3.5h11v17l-5.5-4-5.5 4v-17Z" fill="none" stroke="#F5F4FA" stroke-width="1.7" stroke-linejoin="round"/></svg></span>');mn.appendChild(fg);
    let auto=null;const open=v=>{clearTimeout(auto);dk.classList.toggle('open',v)};
    dk.querySelector('.kbb').onclick=e=>{e.stopPropagation();open(!dk.classList.contains('open'))};
    mn.onclick=e=>e.stopPropagation();let collecting=false;scr.addEventListener('click',e=>{if(collecting||e.target.closest('#frise'))return;open(false)});HOOK.enter.push(()=>{if(!auto&&!collecting)open(false)});
    /* a new badge: the menu opens, the badge flies into its star, then the menu folds back */
    const _col=collect;collect=function(from){collecting=true;open(true);setTimeout(()=>_col(from),520);auto=setTimeout(()=>{auto=null;collecting=false;dk.classList.remove('open')},3200)};
    setTimeout(fitLP,0)})();
  /* the tap pointer, redrawn: a clean hand with a ripple at the fingertip */
  const hw=$('#hW');if(hw){hw.setAttribute('viewBox','0 0 48 48');hw.innerHTML='<circle class="hrp" cx="17" cy="8" r="5" fill="none" stroke="#FFFFFF" stroke-width="1.4"/><circle class="hrp hrp2" cx="17" cy="8" r="5" fill="none" stroke="#FFFFFF" stroke-width="1.2"/>'+
    '<path d="M14 9a3 3 0 0 1 6 0v12.2l9.4 2c2.1.45 3.5 2.45 3.2 4.6l-1.2 8.4c-.3 2.1-2.1 3.6-4.2 3.6h-9.5c-1.4 0-2.7-.65-3.5-1.8l-6.6-9c-1.25-1.7.45-3.95 2.45-3.2L14 27.9Z" fill="#FFFFFF" stroke="#1A1726" stroke-width="1.3" stroke-linejoin="round"/>'+
    '<path d="M20 22.5v4.2M24.4 23.4v3.8M28.6 24.4v3" fill="none" stroke="#B9B5CC" stroke-width="1.2" stroke-linecap="round"/>'}

  /* ================= iteration 14 ================= */
  /* quiz complete: the ring as five steps, one per question, filling in turn while the score counts up */
  (function(){const br=$('.sc[data-sc="qdone"] .bring');if(!br)return;const C=104,Rr=92;
    const pt=a=>[C+Rr*Math.cos(a*Math.PI/180),C+Rr*Math.sin(a*Math.PI/180)];
    const arc=(a0,a1)=>{const [x0,y0]=pt(a0),[x1,y1]=pt(a1);return `M${x0.toFixed(2)} ${y0.toFixed(2)} A${Rr} ${Rr} 0 0 1 ${x1.toFixed(2)} ${y1.toFixed(2)}`};
    let h='<defs><linearGradient id="qsegG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3FB89F"/><stop offset="1" stop-color="#86DCC8"/></linearGradient></defs>';
    for(let i=0;i<5;i++){const a0=-90+i*72+5,a1=a0+62;h+=`<path class="tk" d="${arc(a0,a1)}"/><path class="sg" pathLength="1" d="${arc(a0,a1)}"/>`}
    br.insertAdjacentHTML('afterbegin',`<svg class="qseg" viewBox="0 0 208 208">${h}</svg>`);const sg=[...br.querySelectorAll('.qseg .sg')],num=$('#qdN'),dl=br.querySelector('.dl');
    let T=[];HOOK.enter.push(b=>{if(b.id!=='qdone')return;T.forEach(clearTimeout);T=[];const wrong=new Set((QS.wrong||[]).map(w=>w[0])),n=QZ.length-wrong.size;
      sg.forEach((p,i)=>{p.className.baseVal='sg '+(wrong.has(i)?'no':'ok')});num.textContent='0';if(dl){dl.textContent='Your score';dl.classList.remove('perfect')};T.push(setTimeout(()=>{num.textContent='0'},30))
      let k=0;sg.forEach((p,i)=>T.push(setTimeout(()=>{p.classList.add('on');if(!wrong.has(i)){k++;num.textContent=k;snd('score_tick',.4)}else snd('tile_tap',.3)},350+i*260)));
      T.push(setTimeout(()=>{const r=P(br);sparkAt(r.x+r.w/2,r.y+r.h/2,n===5?16:8,['#86DCC8','#FFFFFF','#FFC96E'],[96,130],5);if(dl&&n===5){dl.textContent='Perfect score';dl.classList.add('perfect')}},350+5*260+150))})})();

  /* ================= iteration 15b · Today you learnt, richer ================= */
  (function(){const ty=$('.sc[data-sc="learnt"] .tyl2');if(!ty)return;
    const IC=[['#8B84FF2E','<path d="M5 6h14a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2h-8l-4 3.5V17H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2z" fill="none" stroke="#A8A1FF" stroke-width="2" stroke-linejoin="round"/>'],
      ['#5B9BF02E','<path d="M4 10v4M8 7v10M12 4v16M16 8v8M20 11v2" fill="none" stroke="#8EC5FF" stroke-width="2" stroke-linecap="round"/>'],
      ['#3FB89F2E','<path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#86DCC8" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>']];
    ty.querySelectorAll('.ln2>span').forEach((sp,i)=>{if(!sp.querySelector('.lic'))sp.insertAdjacentHTML('afterbegin',`<em class="lic" style="--ib:${IC[i][0]}"><svg viewBox="0 0 24 24">${IC[i][1]}</svg></em>`)});
    const pts=[...ty.querySelectorAll('.pt')];
    if(pts[0]){const t=pts[0].querySelector('.tx span');if(t&&!pts[0].querySelector('.fc3')){t.innerHTML='You said your name to Sarah';t.insertAdjacentHTML('afterend','<div class="fc3"><img src="assets/sarah.png" alt=""><img src="assets/john.png" alt=""><img src="assets/lisa.png" alt=""><em>Sarah, John &amp; Lisa</em></div>')}}
    if(pts[1]){const b=pts[1].querySelector('.tx b'),t=pts[1].querySelector('.tx span');if(b&&!b.classList.contains('wch')){b.classList.add('wch');b.innerHTML=[['fluent','#5BE3A6'],['speaker','#B3E25F'],['practice','#FFC96E']].map(([w,c])=>`<span style="--c:${c}"><i></i>${w}</span>`).join('')}
      if(t)t.innerHTML='Best score <span class="hl94">94%</span> on “fluent”'}
    if(pts[2]){const b=pts[2].querySelector('.tx b'),t=pts[2].querySelector('.tx span');if(b&&!b.classList.contains('fml')){b.classList.add('fml');b.innerHTML='<i>will</i><em>+</em><i>base verb</i>'}
      if(t&&!t.querySelector('.sc45'))t.insertAdjacentHTML('beforeend','<span class="sc45">4/5</span>')}
  })();
  return{award,bump,setLP,snd,setCombo,win}})();
window.award=EG.award;
\'\'\'

'''+tail.replace("    s=R(s,\"/* ---------- Build ---------- */\",JS+\"/* ---------- Build ---------- */\")","    s=R(s,\"/* ---------- Build ---------- */\",JS+\"/* ---------- Build ---------- */\")\n    s=R(s,'<script>','<script src=\"assets/d1/firsts.js\"></script>\\n<script>')")
# iteration 16 (2026-12-04) lives in d10/iter16.py
import sys as _s;_s.path.insert(0,'d10');import iter16;out=iter16.inject(out)
open('/Users/padminibarik/conductor/workspaces/roadmap-lesson/madison/.context/d10/engage.py','w').write(out)
print('written',len(out))
