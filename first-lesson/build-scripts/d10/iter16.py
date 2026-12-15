# Iteration 16 (2026-12-04), injected into d10/engage.py by d10/engage_new.py.
# 1 · Part 2 opens with a story: "What we heard" (title + byline first, then the infographic), then the practice card
# 2 · pronounce scores are red / yellow / green by score; two low tries lead to warm-up words that sound alike, then the word again
# 3 · the card glows with the screen edge (red when it's wrong)
# 4 · Today you learnt: no stat tiles; each part opens with what you did (retries, warm-ups, fixes), then folds away
# 5 · translate tip: Sarah's own caption sits in the card and flips English ↔ Hindi; the tooltip is clearer
# 6 · Introduction complete: a soft blue fade over the photo, a cleaner card, numbers that roll in

CSS = r'''
/* ===== iteration 16 (2026-12-04) ===== */
/* ---- 2 · score colour: red < 50, yellow 50–79, green 80+ ---- */
html body .sc[data-sc=pron] .gnum[data-band=r] b{color:#FF7A7A!important}
html body .sc[data-sc=pron] .gnum[data-band=y] b{color:#FFD25E!important}
html body .sc[data-sc=pron] .gnum[data-band=g] b{color:#5BE3A6!important}
html body .sc[data-sc=pron] .gnum b{transition:color .35s}
html body .sc[data-sc=pron][data-band=y][data-st=ok] .pw{box-shadow:inset 0 0 0 1.5px #FFD25E,0 0 40px #FFD25E1F!important}
html body .sc[data-sc=pron][data-band=r] .pw{box-shadow:inset 0 0 0 1.5px #FF7A7A,0 0 40px #FF6B6B26!important}
html body #pVer.gj svg path{fill:none!important;stroke:#86DCC8!important}
html body .pfly2.ex .tx svg path[fill=none]{stroke:#86DCC8!important}
html body #pVer.lo{background:#FF6B6B1A;color:#FF9A9A;box-shadow:inset 0 0 0 1px #FF6B6B59,0 0 18px #FF6B6B1F}
html body #pVer.lo svg path{stroke:#FF9A9A!important;fill:none!important}
.sc[data-st=lo] .pmic{animation:breathe 2s ease-in-out infinite}
.sc[data-st=wu] .pmic .ic{opacity:0}.sc[data-st=wu] .pmic .arr{opacity:1}
.sc[data-st=wu] .pmic{background-image:linear-gradient(180deg,#7DF2BF,#3FC48C);box-shadow:0 0 0 9px #5BE3A62E,0 14px 34px -10px #3FC48C}
html body .sc[data-sc=pron][data-st=wu] #pSt{opacity:0}
html body .sc[data-sc=pron][data-st=lo] #pSt{color:#FF9A9A}
/* warm-up: the word's tricky part is marked, a small path shows where you are */
#pWord .wuh{font-style:normal;color:#FFD25E;text-shadow:0 0 18px #FFD25E55}
#wuPath{position:absolute;left:0;right:0;top:416px;display:flex;justify-content:center;align-items:center;gap:6px;opacity:0;transform:translateY(6px);transition:opacity .4s,transform .5s cubic-bezier(.2,1.3,.4,1);pointer-events:none;z-index:4}
body.wuOn #wuPath{opacity:1;transform:none}
#wuPath span{height:28px;padding:0 11px;border-radius:999px;display:inline-flex;align-items:center;gap:5px;font:600 13px var(--F);color:#A29EB8;background:#FFFFFF0A;box-shadow:inset 0 0 0 1px #FFFFFF14;transition:all .35s}
#wuPath span.cur{color:#F5F4FA;background:#6C63FF2E;box-shadow:inset 0 0 0 1.5px #A8A1FF}
#wuPath span.done{color:#86DCC8;background:#3FB89F1A;box-shadow:inset 0 0 0 1px #3FB89F59}
#wuPath span.done::before{content:"";width:10px;height:10px;background:no-repeat center/10px url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M5 12.5 9.5 17 19 7.5' fill='none' stroke='%2386DCC8' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E")}
#wuPath span.tg{color:#F5F4FA}
#wuPath i{width:12px;height:1.5px;background:#FFFFFF2E;border-radius:2px}
#fbk .wuw{display:flex;align-items:center;gap:8px;flex-wrap:nowrap}
#fbk .wuw span{flex:1;min-width:0;padding:10px 8px;border-radius:14px;background:#FFFFFF08;box-shadow:inset 0 0 0 1px #FFFFFF0F;text-align:center;display:flex;flex-direction:column;gap:2px}
#fbk .wuw span b{font:600 18px/22px var(--F);color:#F5F4FA}
#fbk .wuw span b em{font-style:normal;color:#FFD25E}
#fbk .wuw span small{font:400 12px/14px var(--F);color:#8F8AA8}
#fbk .wuw span.tg{background:#6C63FF1F;box-shadow:inset 0 0 0 1px #A8A1FF66}
#fbk .wuw>i{font-style:normal;color:#8F8AA8;font-size:14px}
/* ---- 3 · the card glows with the screen edge ---- */
.cgl{position:absolute;inset:0;border-radius:inherit;pointer-events:none;opacity:0;z-index:3;
  box-shadow:inset 0 0 0 1.5px var(--gc,#7FE7FF),inset 0 0 26px color-mix(in srgb,var(--gc,#7FE7FF) 30%,transparent),0 0 34px color-mix(in srgb,var(--gc,#7FE7FF) 50%,transparent),0 0 90px color-mix(in srgb,var(--gc,#7FE7FF) 22%,transparent)}
/* ---- 1 · Part 2 · What we heard ---- */
.sc[data-sc=pintro] .pi{position:absolute;left:28px;right:28px;top:168px;text-align:center}
.sc[data-sc=pintro] .pik{font:600 12px/16px var(--F);letter-spacing:.1em;text-transform:uppercase;color:#A8A1FF}
.sc[data-sc=pintro] .pih{font:600 30px/36px var(--F);letter-spacing:-.02em;color:#F5F4FA;margin:10px 0 0}
.sc[data-sc=pintro] .pis{font:400 16px/23px var(--F);color:#A29EB8;margin:10px 0 0}
.sc[data-sc=pintro] .pis b{font-weight:600;color:#E2DFEE}
.sc[data-sc=pintro] .pig{position:absolute;left:20px;width:372px;top:318px;border-radius:26px;padding:18px 18px 16px;
  background:radial-gradient(ellipse 90% 60% at 50% 0%,#8B84FF1A,#8B84FF00 70%),linear-gradient(180deg,#1E1B2C,#15131F);box-shadow:inset 0 1px 0 #FFFFFF14,inset 0 0 0 1px #FFFFFF0D,0 30px 60px -30px #000C}
.sc[data-sc=pintro] .pgh{display:flex;align-items:center;gap:10px}
.sc[data-sc=pintro] .pgh img{width:30px;height:30px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 2px #1E1B2C,0 0 0 3px #8B84FF66}
.sc[data-sc=pintro] .pgh span{font:600 14px/18px var(--F);color:#E2DFEE;flex:1}
.sc[data-sc=pintro] .pgh span small{display:block;font:400 12px/16px var(--F);color:#8F8AA8}
.sc[data-sc=pintro] .pgh em{font:500 12px var(--F);font-style:normal;color:#8F8AA8;font-variant-numeric:tabular-nums}
.sc[data-sc=pintro] .pwv{position:relative;display:flex;align-items:center;gap:3px;height:40px;margin:16px 0 4px}
.sc[data-sc=pintro] .pwv i{flex:1;border-radius:2px;background:#FFFFFF1F;height:var(--h);transition:background .25s}
.sc[data-sc=pintro] .pwv i.on{background:#A8A1FF}
.sc[data-sc=pintro] .pwv i.on.y{background:#FFD25E}.sc[data-sc=pintro] .pwv i.on.r{background:#FF7A7A}
.sc[data-sc=pintro] .pwv{display:none!important}
.sc[data-sc=pintro] .ptx{font:500 22px/68px var(--F);color:#FFFFFF33;margin-top:10px;letter-spacing:-.005em;word-spacing:.12em}
.sc[data-sc=pintro] .ptx .w{position:relative;display:inline-block;transition:color .3s}
.sc[data-sc=pintro] .ptx .w.lit{color:#E2DFEE}
.sc[data-sc=pintro] .ptx .w.wk.lit{color:var(--c)}
.sc[data-sc=pintro] .ptx .w.wk::after{content:"";position:absolute;left:0;right:0;bottom:16px;height:2px;border-radius:2px;background:var(--c);transform:scaleX(0);transform-origin:0 50%;transition:transform .45s cubic-bezier(.2,.8,.2,1)}
.sc[data-sc=pintro] .ptx .w.wk.lit::after{transform:none}
.sc[data-sc=pintro] .ptx .w .tg{position:absolute;left:50%;top:-2px;transform:translateX(-50%) translateY(6px) scale(.6);height:20px;padding:0 7px;border-radius:999px;background:var(--c);color:#17151F;
  font:700 11px/20px var(--F);opacity:0;transition:opacity .3s,transform .45s cubic-bezier(.2,1.6,.4,1);white-space:nowrap;box-shadow:0 4px 14px -4px var(--c)}
.sc[data-sc=pintro] .ptx .w.lit .tg{opacity:1;transform:translateX(-50%)}
.sc[data-sc=pintro] .pgf{display:flex;align-items:center;gap:14px;margin-top:14px;padding-top:14px;box-shadow:inset 0 1px 0 #FFFFFF0F;font:500 12px var(--F);color:#8F8AA8;opacity:0;transition:opacity .5s}
.sc[data-sc=pintro] .pgf span{display:inline-flex;align-items:center;gap:6px}
.sc[data-sc=pintro] .pgf span i{width:8px;height:8px;border-radius:50%}
.sc[data-sc=pintro] .pgf em{margin-left:auto;font-style:normal;font-weight:600;color:#E2DFEE}
.sc[data-sc=pintro].fin .pgf{opacity:1}
.sc[data-sc=pintro] .pi>*,.sc[data-sc=pintro] .pig,.sc[data-sc=pintro] #piGo{opacity:0}
.sc[data-sc=pintro].go .pik{animation:ltUp .5s cubic-bezier(.2,.9,.3,1) .1s both}
.sc[data-sc=pintro].go .pih{animation:ltUp .6s cubic-bezier(.2,.9,.3,1) .22s both}
.sc[data-sc=pintro].go .pis{animation:ltUp .6s cubic-bezier(.2,.9,.3,1) .4s both}
.sc[data-sc=pintro].go .pig{animation:ltUp .7s cubic-bezier(.2,.9,.3,1) .9s both}
.sc[data-sc=pintro].fin #piGo{animation:ltUp .6s cubic-bezier(.2,.9,.3,1) .2s both}
/* ---- 4 · Today you learnt: a report that opens one part at a time ---- */
html body .sc[data-sc=learnt] .tyl2.v16 .ln2{display:none!important}
html body .sc[data-sc=learnt] .tyl2.v16{top:124px!important}
html body .sc .tyl2.v16 .pt{flex-wrap:wrap!important;align-items:center;animation:none!important;opacity:0;transform:translateY(18px);transition:opacity .5s,transform .65s cubic-bezier(.2,.9,.3,1),background .5s,box-shadow .5s!important;cursor:pointer}
html body .sc .tyl2.v16 .pt .im{animation:none!important}
html body .sc .tyl2.v16 .pt.shw{opacity:1;transform:none}
html body .sc .tyl2.v16 .pt.open{box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--pc) 45%,transparent),0 20px 50px -24px color-mix(in srgb,var(--pc) 45%,transparent)!important}
.tyl2.v16 .pt.p1{--pc:#A8A1FF}.tyl2.v16 .pt.p2{--pc:#8EC5FF}.tyl2.v16 .pt.p3{--pc:#86DCC8}
.tyl2.v16 .dt{flex-basis:100%;display:grid;grid-template-rows:0fr;transition:grid-template-rows .55s cubic-bezier(.3,.8,.2,1)}
.tyl2.v16 .pt.open .dt{grid-template-rows:1fr}
.tyl2.v16 .dti{overflow:hidden;min-height:0}
.tyl2.v16 .dtb{padding-top:14px;margin-top:14px;box-shadow:inset 0 1px 0 #FFFFFF12;display:flex;flex-direction:column;gap:10px}
.tyl2.v16 .dtb>*{opacity:0;transform:translateY(8px);transition:opacity .35s,transform .45s cubic-bezier(.2,.9,.3,1)}
.tyl2.v16 .pt.open .dtb>*{opacity:1;transform:none}
.tyl2.v16 .pt.open .dtb>*:nth-child(2){transition-delay:.08s}.tyl2.v16 .pt.open .dtb>*:nth-child(3){transition-delay:.16s}.tyl2.v16 .pt.open .dtb>*:nth-child(4){transition-delay:.24s}.tyl2.v16 .pt.open .dtb>*:nth-child(5){transition-delay:.32s}
.tyl2.v16 .rw{display:flex;align-items:center;gap:10px;font:500 14px/18px var(--F);color:#C9C5DA}
.tyl2.v16 .rw .ri{width:26px;height:26px;border-radius:50%;flex:none;display:grid;place-items:center;background:color-mix(in srgb,var(--pc) 16%,transparent)}
.tyl2.v16 .rw .ri svg{width:14px;height:14px}
.tyl2.v16 .rw .rl{flex:1;min-width:0}
.tyl2.v16 .rw .rv{font:600 14px/18px var(--F);color:#F5F4FA;display:inline-flex;align-items:center;gap:5px;white-space:nowrap}
.tyl2.v16 .rw .rv .dot{width:8px;height:8px;border-radius:50%;background:#5BE3A6}
.tyl2.v16 .rw .rv .dot.am{background:#FFD25E}.tyl2.v16 .rw .rv .dot.sk{background:#FFFFFF2E}
.tyl2.v16 .rw.amb{color:#FFD9A0}.tyl2.v16 .rw.amb .ri{background:#FFC96E1F}
.tyl2.v16 .wb{display:grid;grid-template-columns:66px 1fr 104px;align-items:center;gap:10px;font:600 14px/18px var(--F);color:#F5F4FA}
.tyl2.v16 .wb .tr{position:relative;height:8px;border-radius:99px;background:#FFFFFF12;overflow:hidden}
.tyl2.v16 .wb .tr i{position:absolute;left:0;top:0;bottom:0;border-radius:99px;width:0;transition:width .9s cubic-bezier(.2,.8,.2,1)}
.tyl2.v16 .wb .tr i.b0{background:#FFFFFF2E}
.tyl2.v16 .wb .tr i.b1{background:var(--c);box-shadow:0 0 10px color-mix(in srgb,var(--c) 60%,transparent)}
.tyl2.v16 .wb .vv{text-align:right;color:var(--c);font-variant-numeric:tabular-nums}
html body .tyl2.v16 .wb .vv small{display:block;font:500 11px/13px var(--F)!important;color:#86DCC8!important;text-transform:none!important;letter-spacing:0!important;white-space:nowrap}
.tyl2.v16 .wu{font:500 12px/16px var(--F);color:#FFD9A0;margin:-4px 0 0 76px}
.tyl2.v16 .qs{display:flex;gap:6px}
.tyl2.v16 .qs i{flex:1;height:30px;border-radius:10px;display:grid;place-items:center;font:600 12px var(--F);font-style:normal;background:#3FB89F24;color:#86DCC8;box-shadow:inset 0 0 0 1px #3FB89F4D}
.tyl2.v16 .qs i.fx{background:#FFC96E1F;color:#FFD9A0;box-shadow:inset 0 0 0 1px #FFC96E4D}
.tyl2.v16 .fxl{font:500 13px/18px var(--F);color:#A29EB8}
.tyl2.v16 .fxl s{color:#FF9A9A;text-decoration-thickness:1.5px}.tyl2.v16 .fxl b{color:#86DCC8;font-weight:600}
.tyl2.v16 .ok1{font:500 13px/18px var(--F);color:#86DCC8;display:flex;align-items:center;gap:6px}
html body .sc[data-sc=learnt].v16.go #ltGo{animation:none!important;opacity:0;transform:translateY(14px);transition:opacity .5s,transform .6s cubic-bezier(.2,.9,.3,1)}
html body .sc[data-sc=learnt].v16.rdy #ltGo{opacity:1;transform:none}
/* ---- 5 · translate tip: Sarah's caption in the card ---- */
html body .tflip.capx{left:28px!important;width:356px!important;height:176px!important}
html body .tflip.capx .fa,html body .tflip.capx .fb{padding:20px 22px;gap:10px!important;justify-content:center}
html body .tflip.capx .ck{font:600 11px/14px var(--F);letter-spacing:.1em;text-transform:uppercase;color:#A29EB8;display:flex;align-items:center;gap:6px}
html body .tflip.capx .ck i{width:6px;height:6px;border-radius:50%;background:#A8A1FF;box-shadow:0 0 8px #A8A1FF}
html body .tflip.capx .fb .ck{color:#C9BDFF}
html body .tflip.capx b{font:600 22px/30px var(--F)!important;letter-spacing:-.01em!important;text-align:center;color:#F5F4FA!important;transition:opacity .25s}
html body .tflip.capx b em{font-style:normal;color:#A8A1FF}
html body .tflip.capx .fb b{font-size:21px!important}
html body .tflip.capx small.en2{font:400 14px/19px var(--F);color:#8F8AA8;text-align:center}
html body.capbox #caps,html body.capbox #bubble{opacity:0!important;transition:opacity .35s}
html body #tip{left:14px!important;top:744px!important;padding:11px 16px 11px 12px!important;border-radius:14px!important;background:linear-gradient(180deg,#7A72FF,#5B52F0)!important;
  box-shadow:0 12px 30px -8px #6C63FFCC,inset 0 1px 0 #FFFFFF40!important;font:600 15px/18px var(--F)!important;color:#FFFFFF!important;display:flex;align-items:center;gap:8px}
html body #tip svg{width:18px;height:18px;flex:none}
html body #tip::after{background:#5B52F0!important;box-shadow:none!important;left:24px!important}
html body.showhand #tip{animation:tip16 1.8s ease-in-out .5s infinite}
@keyframes tip16{0%,100%{translate:0 0}50%{translate:0 -5px}}
/* ---- 6 · Introduction complete ---- */
#scn .blu{position:absolute;inset:0;z-index:3;pointer-events:none;opacity:0;transition:opacity 1.4s var(--eio);
  background:linear-gradient(180deg,#0D0B1659 0%,#1624664D 28%,#1C2E8073 52%,#1A2870BF 74%,#0F1538F2 92%,#0D0B16 100%)}
body[data-b=done] #scn .blu{opacity:1}
html body .sumx{border-radius:26px!important;padding:20px 20px 18px!important;background:radial-gradient(ellipse 90% 70% at 0% 0%,#5B9BF02E,#5B9BF000 60%),linear-gradient(180deg,#1C1D38E6,#13132AF2)!important;
  box-shadow:inset 0 1px 0 #FFFFFF26,inset 0 0 0 1px #9CCBFF1F,0 30px 60px -28px #000E!important}
html body .sumx .eb2{display:flex;align-items:center;gap:8px;color:#9CCBFF!important}
html body .sumx .eb2 .ck{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;background:#5BE3A6;box-shadow:0 0 12px #5BE3A666}
html body .sumx .eb2 .ck svg{width:12px;height:12px}
html body .sumx .t3{gap:0!important;margin-top:16px!important;padding:14px 0!important;border-radius:18px;background:#FFFFFF0A;box-shadow:inset 0 0 0 1px #FFFFFF0D}
html body .sumx .t3 div{background:none!important;border-radius:0!important;padding:0 6px!important;box-shadow:inset 1px 0 0 #FFFFFF14}
html body .sumx .t3 div:first-child{box-shadow:none}
html body .sumx .t3 b{font:600 30px/34px var(--F)!important;letter-spacing:-.02em;height:34px;display:flex!important;justify-content:center}
html body .sumx .t3 span{font:500 12px/16px var(--F)!important;color:#A9B4D6!important}
.od{display:inline-block;height:34px;overflow:hidden;vertical-align:top;font-style:normal}
.od .odc{font-style:normal;display:flex;flex-direction:column;transform:translateY(0);transition:transform 1.25s cubic-bezier(.2,.75,.15,1)}
.od .odc i{font-style:normal;height:34px;line-height:34px;display:block;text-align:center}
.od.sl{opacity:.55;padding:0 1px}
'''

JS = r'''
  /* ================= iteration 16 (2026-12-04) ================= */
  /* ---- what the learner did, for the report at the end ---- */
  const TRK=window.TRK={ex:{},edges:[],skips:[],why:false,quiz:null,pron:{}};
  const trkReset=()=>{TRK.ex={};TRK.edges=[];TRK.skips=[];TRK.why=false;TRK.quiz=null;TRK.pron={}};
  HOOK.jump.push(b=>{if(b&&b.id==='hello')trkReset()});
  const _sf16=showFb;showFb=function(kind,b){TRK.edges.push({kind,id:b.id});return _sf16(kind,b)};
  fbk.addEventListener('click',e=>{const a=e.target.closest('[data-a]');if(a&&a.dataset.a==='skip'&&B[cur])TRK.skips.push(B[cur].id)},true);
  new MutationObserver(()=>{const b=B[cur];if(b&&b.ex!==undefined&&body.classList.contains('success')&&!TRK.ex[b.ex])TRK.ex[b.ex]={fails:tries}}).observe(body,{attributes:true,attributeFilter:['class']});
  HOOK.enter.push(b=>{if(b.id==='why')TRK.why=true;if(b.id==='qdone')TRK.quiz={wrong:(QS.wrong||[]).map(w=>w[0]),pick:(QS.wrong||[]).map(w=>w[1])}});

  /* ---- 3 · the card glows with the screen edge ---- */
  ['#exc','.sc[data-sc="pron"] .pw'].forEach(s=>{const c=$(s);if(c&&!c.querySelector('.cgl'))c.insertAdjacentHTML('beforeend','<i class="cgl"></i>')});
  const cardEl=()=>{const b=B[cur];if(!b)return null;if(b.wi!==undefined)return $('.sc[data-sc="pron"] .pw .cgl');if(b.ex!==undefined)return $('#exc .cgl');return null};
  function cardGlow(kf,o,col){const g=cardEl();if(!g)return;g.getAnimations().forEach(a=>a.cancel());g.style.setProperty('--gc',col);g.animate(kf,o)}
  const _eg16=edgeGlow;edgeGlow=function(level,col){_eg16(level,col);const pk=[0,.55,.8,1][Math.min(3,level)];
    cardGlow(level>=3?[{opacity:0},{opacity:pk,offset:.06},{opacity:.35,offset:.12},{opacity:pk,offset:.18},{opacity:pk*.8,offset:.5},{opacity:0}]:[{opacity:0},{opacity:pk,offset:.12},{opacity:pk*.7,offset:.45},{opacity:0}],{duration:level>=3?1700:1300,easing:'ease-out'},col)};
  const RKF=[{opacity:0},{opacity:.95,offset:.12},{opacity:.45,offset:.3},{opacity:.9,offset:.45},{opacity:.65}];
  new MutationObserver(()=>{const on=body.classList.contains('wrongS');const g=cardEl();if(on)cardGlow(RKF,{duration:900,easing:'ease-out',fill:'forwards'},'#FF6B6B');else $$('.cgl').forEach(x=>x.getAnimations().forEach(a=>a.cancel()))}).observe(body,{attributes:true,attributeFilter:['class']});
  function redPulse(){edge.style.setProperty('--ec','#FF6B6BD9');edge.style.setProperty('--ec2','#FF6B6B4D');const kf=[{opacity:0},{opacity:.9,offset:.12},{opacity:.4,offset:.35},{opacity:.75,offset:.5},{opacity:0}];
    eg.animate(kf,{duration:1500,easing:'ease-out'});cardGlow(kf,{duration:1500,easing:'ease-out'},'#FF6B6B');const c=$('.sc[data-sc="pron"] .pw');if(c)c.animate([{transform:'translateX(0)'},{transform:'translateX(-7px)'},{transform:'translateX(6px)'},{transform:'translateX(-4px)'},{transform:'translateX(0)'}],{duration:420})}

  /* ---- 2 · score colour and glow by score (iteration 22): 40 and under yellow, 41–80 dark purple, 81 and up green ---- */
  const BAND=s=>s>80?'g':s>40?'p':'y',GCOL=s=>s>80?'#5BE3A6':s>40?'#8B7CFF':'#FFD25E';
  const pSc=$('.sc[data-sc="pron"]'),gnum=pSc&&pSc.querySelector('.gnum');
  function setBand(s){const k=s==null?'':BAND(s);if(gnum)gnum.dataset.band=k;if(pSc)pSc.dataset.band=k}
  const PW0=PW.map(w=>w.slice());
  const recP=wi=>TRK.pron[wi]||(TRK.pron[wi]={low:[],warm:[],final:null});
  const _setP16=setP;setP=function(st,pct){_setP16(st,pct);const b=B[cur];
    if(st==='idle')setBand(null);
    if(st==='ok'&&b&&b.wi!==undefined){const sc=PW[b.wi][2];setBand(sc);recP(b.wi).final=sc}};

  /* ---- 2 · two low tries → the weak sound → two words with that sound → on to the next word ---- */
  const SND=[{part:'ent',say:'ent',ipa:'/ənt/',words:[['student','/ˈstjuːdənt/','ent'],['moment','/ˈməʊmənt/','ent']]},
             {part:'er',say:'er',ipa:'/ər/',words:[['reader','/ˈriːdər/','er'],['teacher','/ˈtiːtʃər/','er']]},
             {part:'tice',say:'tis',ipa:'/tɪs/',words:[['notice','/ˈnəʊtɪs/','tice'],['justice','/ˈdʒʌstɪs/','tice']]}];
  const hl=(w,p)=>{const i=w.lastIndexOf(p);return i<0?w:w.slice(0,i)+`<em class="wuh">${p}</em>`+w.slice(i+p.length)};
  let WU={mode:null,step:0},LOWN=[0,0,0];
  let CG=0;const cu16=(el,to)=>{const g=++CG,t0=performance.now();(function f(n){if(g!==CG)return;const u=clamp01((n-t0)/650);el.textContent=Math.round(to*eOC(u))+'%';if(u<1)requestAnimationFrame(f)})(t0)};
  if(pSc&&!$('#wuPath'))pSc.insertAdjacentHTML('beforeend','<div id="wuPath"></div>');
  const wuP=$('#wuPath'),pwC=$('.sc[data-sc="pron"] .pw');
  if(pwC&&!pwC.querySelector('.wmsg'))pwC.insertAdjacentHTML('beforeend','<div class="wmsg"></div>');
  const wmsg=pwC&&pwC.querySelector('.wmsg');
  function renderPath(wi,k){wuP.innerHTML=SND[wi].words.map((w,i)=>`<span class="${i<k?'done':i===k?'cur':''}">${w[0]}</span>`).join('<i></i>')}
  function swapCard(f){const w=$('#pWord'),ip=$('#pIpa');[w,ip,wmsg].forEach(e=>e&&e.animate([{opacity:1,transform:'none'},{opacity:0,transform:'translateY(-10px)'}],{duration:220,easing:'ease-in',fill:'forwards'}));
    setTimeout(()=>{f();[w,ip,wmsg].forEach((e,i)=>{if(!e)return;e.getAnimations().forEach(a=>a.cancel());e.animate([{opacity:0,transform:'translateY(12px)'},{opacity:1,transform:'none'}],{duration:460,delay:i*70,easing:'cubic-bezier(.2,.9,.3,1)',fill:'backwards'})});snd('whoosh',.18)},230)}
  const story=(on,msg)=>{body.classList.toggle('wuStory',on);if(wmsg)wmsg.innerHTML=msg||''};
  HOOK.enter.push(b=>{story(false);body.classList.remove('wuOn');if(b.wi===undefined)return;const wi=b.wi;PW[wi][0]=PW0[wi][0];PW[wi][1]=PW0[wi][1];PW[wi][2]=PW0[wi][2];
    CG++;LOWN[wi]=0;WU={mode:null,step:0};TRK.pron[wi]={low:[],warm:[],final:null};setBand(null)});
  const IC_LO='<svg viewBox="0 0 24 24"><path d="M12 7v6M12 17h.01" fill="none" stroke-width="3" stroke-linecap="round"/></svg>',IC_OK='<svg viewBox="0 0 24 24"><path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  /* the same glow as any other result: edges and card flash in the score's colour, then fade */
  const glowFor=sc=>edgeGlow(1,GCOL(sc));
  function lowTry(b){const wi=b.wi,n=LOWN[wi]++,sc=[32,36,34][Math.min(n,2)];micBusy=true;$('#pVer').className='';setBand(null);
    setP('rec');TT(()=>setP('ana'),1700);
    TT(()=>{setP('lo',sc);setBand(sc);cu16($('#gPct'),sc);const v=$('#pVer');v.className='lo on';v.innerHTML=IC_LO+'Not quite';
      glowFor(sc);snd('tile_tap',.4);recP(wi).low.push(sc);$('#pSt').textContent=n===0?'Tap “Learn to pronounce”, then try again':'';micBusy=false;
      if(n>=1)TT(()=>weakSound(b),1700)},2600)}
  /* the card tells the story: which part was weak, the sound itself, then two words with that sound */
  function weakSound(b){const wi=b.wi,S=SND[wi];WU={mode:'story',step:0};$('#pVer').className='';setBand(null);setP('idle',0);$('#gPct').textContent='0%';
    swapCard(()=>{$('#pWord').innerHTML=hl(PW0[wi][0],S.part);$('#pLab').textContent='We found your weak spot';story(true,`You were weak at the <b>“${S.say}”</b> sound`)});
    TT(()=>{swapCard(()=>{$('#pWord').innerHTML=`<em class="wuh">${S.say}</em>`;$('#pIpa').textContent=S.ipa;$('#pLab').textContent='Let’s practise this sound';story(true,'Two words that end with this sound')})},2600);
    TT(()=>{WU={mode:'warm',step:0};story(false);body.classList.add('wuOn');showWarm(b,0)},5200)}
  function showWarm(b,k){CG++;const wi=b.wi,w=SND[wi].words[k];PW[wi][0]=w[0];PW[wi][1]=w[1];setP('idle',0);$('#gPct').textContent='0%';$('#pVer').className='';renderPath(wi,k);
    swapCard(()=>{$('#pWord').innerHTML=hl(w[0],w[2]);$('#pIpa').textContent=w[1];$('#pLab').textContent=`Practice ${k+1} of 2 · the “${SND[wi].say}” sound`})}
  function warmTry(b){const wi=b.wi,k=WU.step,sc=[74,88][k];micBusy=true;setP('rec');TT(()=>setP('ana'),1500);
    TT(()=>{setP('wu',sc);setBand(sc);cu16($('#gPct'),sc);const v=$('#pVer');v.className=(sc>80?'ex gj':'ok')+' on';v.innerHTML=IC_OK+(k===1?'Hurray! You got this right':'Good, one more');$('#pSt').textContent='';
      glowFor(sc);snd(k===1?'badge_pop':'gem',.6);if(k===1){const r=P(pwC);sparkAt(r.x+r.w/2,r.y+r.h/2,12,['#86DCC8','#FFFFFF'],[90,150],4)}
      recP(wi).warm.push([SND[wi].words[k][0],sc]);const ps=wuP.querySelectorAll('span');if(ps[k])ps[k].className='done';micBusy=false},2400)}
  function moveOn(b){const wi=b.wi;PW[wi][0]=PW0[wi][0];PW[wi][1]=PW0[wi][1];body.classList.remove('wuOn');WU={mode:'done',step:2};const r=recP(wi);if(r.final==null)r.final=Math.max(...r.low);
    showScene('practice');setTicks(wi+1);setTimeout(()=>{if(B[cur]===b)jump(cur+1)},1400)}
  if(pSc)pSc.addEventListener('click',e=>{if(!e.target.closest('#pMic'))return;const b=B[cur];if(!b||b.wi===undefined||body.classList.contains('fbkOn')||micBusy)return;
    if(WU.mode==='story'){e.stopPropagation();return}
    if(WU.mode==='warm'){e.stopPropagation();if(pst==='idle')warmTry(b);else if(pst==='wu'){WU.step++;if(WU.step<2)showWarm(b,WU.step);else moveOn(b)}return}
    if(WU.mode==='done')return;
    if(pst==='lo'||(pst==='idle'&&OUT==='poor')){e.stopPropagation();lowTry(b)}},true);
  /* reading cards: a low score reads as unclear words */
  const _re16=runEdge;runEdge=function(b){if(OUT==='poor'){if(b.wi!==undefined){lowTry(b);return}OUT='partial';try{_re16(b)}finally{OUT='poor'}return}return _re16(b)};
  (function(){const g=$('#edgW .gb');if(g&&!g.querySelector('[data-s=poor]')){g.insertAdjacentHTML('beforeend','<button data-s="poor">Low score → warm-up</button>');g.lastElementChild.onclick=e=>{e.stopPropagation();edgSet('poor')}}})();
  window.TRKDEMO=()=>{trkReset();TRK.ex={0:{fails:0},1:{fails:1},2:{fails:0},3:{fails:0}};TRK.edges=[{kind:'quiet',id:'read1'},{kind:'poor',id:'w3'}];
    TRK.pron={0:{low:[],warm:[],final:94},1:{low:[],warm:[],final:70},2:{low:[32,36],warm:[['notice',74],['justice',88]],final:36}};TRK.quiz={wrong:[1],pick:[0]};TRK.why=true};

  /* ---- 1 · Part 2 opens with what we heard (iteration 22: the words that slipped, then the top 3) ---- */
  (function(){const ch=$('.sc[data-sc="challenge"]');if(!ch||$('.sc[data-sc="pintro"]'))return;
    /* [word, slipped, score if it is one of the top 3] */
    const S=[['I'],['will'],['become',1],['a'],['fluent',1,58],['English'],['speaker.',1,61],['I'],['will'],['practice',1,42],['English'],['every',1],['day.']];
    const words=S.map(([w,k,sc])=>k?`<span class="w wk${sc?' top':''}">${w.replace('.','')}${sc?`<span class="tg">${sc}%</span>`:''}</span>${w.endsWith('.')?'.':''}`:`<span class="w">${w}</span>`).join(' ');
    const COPY=[['A few words slipped','You spoke <b>4 phrases</b> in your introduction.<br>We marked the words that weren’t quite clear.'],
                ['Let’s start with the top 3','These 3 words matter most in your goal.<br>We’ll practise them first.']];
    ch.insertAdjacentHTML('beforebegin',`<div class="sc" data-sc="pintro"><div class="pi"><div class="pik">Part 2 · What we heard</div><h2 class="pih">${COPY[0][0]}</h2><p class="pis">${COPY[0][1]}</p></div>
      <div class="pig"><div class="pgh"><img src="assets/sarah.png" alt=""><span>Your introduction<small>Sarah listened to every word</small></span></div><div class="ptx">${words}</div></div>
      <button class="cta3" id="piGo">Practice these words</button></div>`);
    const sc=$('.sc[data-sc="pintro"]'),ws=[...sc.querySelectorAll('.ptx .w')],pi=sc.querySelector('.pi'),h=sc.querySelector('.pih'),bl=sc.querySelector('.pis');let PT=[],raf=0;
    $('#piGo').onclick=()=>go('practice');
    const i0=BI('practice');if(i0>0&&BI('pIntro')<0)B.splice(i0,0,{id:'pIntro',n:'Part 2 · what we heard',t:999,s:'none',sc:'pintro',app:1,gate:1});
    APP.pIntro=()=>{};
    const at=(ms,f)=>PT.push(setTimeout(()=>{if(B[cur]&&B[cur].id==='pIntro')f()},ms));
    HOOK.enter.push(b=>{PT.forEach(clearTimeout);PT=[];cancelAnimationFrame(raf);if(b.id!=='pIntro')return;
      sc.classList.remove('go','fin','st2','exp','tags');pi.classList.remove('sw');h.textContent=COPY[0][0];bl.innerHTML=COPY[0][1];ws.forEach(x=>x.classList.remove('lit'));void sc.offsetWidth;sc.classList.add('go');
      /* 1 · Sarah's line plays back; the words that slipped turn yellow as they pass */
      const D=1700;let t0=0,lastW=-1;const step=n=>{if(B[cur].id!=='pIntro')return;if(!t0)t0=n;const u=clamp01((n-t0)/D),nw=Math.floor(u*ws.length);
        for(let k=lastW+1;k<=Math.min(ws.length-1,nw);k++){ws[k].classList.add('lit');if(ws[k].classList.contains('wk'))snd('score_tick',.35);lastW=k}
        if(u<1)raf=requestAnimationFrame(step);else ws.forEach(x=>x.classList.add('lit'))};
      at(1300,()=>{raf=requestAnimationFrame(step)});
      /* 2 · the words change: we'll start with the top 3 */
      at(4300,()=>{pi.classList.add('sw')});
      at(4650,()=>{h.textContent=COPY[1][0];bl.innerHTML=COPY[1][1];pi.classList.remove('sw');sc.classList.add('st2');snd('whoosh',.2)});
      /* 3 · the lines open up and the 3 scores rise above their words */
      at(5050,()=>sc.classList.add('exp'));
      at(5800,()=>{sc.classList.add('tags');snd('gem',.35)});
      at(6500,()=>sc.classList.add('fin'))})})();

  /* ---- 4 · Today you learnt: each part opens with what you did, then folds away ---- */
  (function(){const ty=$('.sc[data-sc="learnt"] .tyl2'),lsc=$('.sc[data-sc="learnt"]');if(!ty)return;ty.classList.add('v16');lsc.classList.add('v16');
    const pts=[...ty.querySelectorAll('.pt')];pts.forEach(p=>{if(!p.querySelector('.dt'))p.insertAdjacentHTML('beforeend','<div class="dt"><div class="dti"><div class="dtb"></div></div></div>')});
    const SV={mic:'<path d="M12 3.5a3 3 0 0 1 3 3v5a3 3 0 0 1-6 0v-5a3 3 0 0 1 3-3ZM6.5 11a5.5 5.5 0 0 0 11 0M12 16.5V20" fill="none" stroke="var(--pc)" stroke-width="2" stroke-linecap="round"/>',
      book:'<path d="M5 5.5A1.5 1.5 0 0 1 6.5 4H19v14H6.5A1.5 1.5 0 0 0 5 19.5v-14ZM5 19.5A1.5 1.5 0 0 0 6.5 21H19" fill="none" stroke="var(--pc)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
      bm:'<path d="M6.5 3.5h11v17l-5.5-4-5.5 4v-17Z" fill="none" stroke="var(--pc)" stroke-width="2" stroke-linejoin="round"/>',
      rt:'<path d="M4 12a8 8 0 1 0 2.4-5.7M4 4v4.5h4.5" fill="none" stroke="#FFC96E" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
      ok:'<path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#86DCC8" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'};
    const ri=k=>`<i class="ri"><svg viewBox="0 0 24 24">${SV[k]}</svg></i>`;
    const KN={quiet:'too quiet',partial:'unclear words',different:'different sentence',noisy:'noisy room',nomic:'mic off',poor:'low score'};
    const col=s=>s>=80?'#5BE3A6':s>=50?'#FFD25E':'#FF7A7A';
    function data(){const P1=['turn','read1','read2','read3'];const hasEx=Object.keys(TRK.ex).length>0;
      const ex=[0,1,2,3].map(i=>TRK.ex[i]||(hasEx?null:{fails:0}));const e1=TRK.edges.filter(e=>P1.includes(e.id)),s1=TRK.skips.filter(id=>P1.includes(id));
      const said=ex.filter(Boolean).length,read=[1,2,3].map(i=>ex[i]?(ex[i].fails?'am':''):'sk');
      const pr=[0,1,2].map(i=>{const r=TRK.pron[i];return{w:PW0[i][0],before:[58,61,42][i],final:r&&r.final!=null?r.final:PW0[i][2],low:r?r.low:[],warm:r?r.warm:[]}});
      const q=TRK.quiz||{wrong:[1],pick:[0]};return{said,read,e1,s1,pr,q}}
    function fill(){const d=data(),[a,b,c]=pts.map(p=>p.querySelector('.dtb'));
      const kinds=[...new Set(d.e1.map(e=>KN[e.kind]||e.kind))];
      a.innerHTML=`<div class="rw">${ri('mic')}<span class="rl">Said your name</span><span class="rv">${UNAME}</span></div>
        <div class="rw">${ri('book')}<span class="rl">Sentences read</span><span class="rv">${d.read.map(k=>`<i class="dot ${k}"></i>`).join('')}&nbsp;${d.read.filter(k=>k!=='sk').length}/3</span></div>
        <div class="rw">${ri('bm')}<span class="rl">Word saved</span><span class="rv">confidence</span></div>`+
        (d.e1.length?`<div class="rw amb">${ri('rt')}<span class="rl">${d.e1.length} extra ${d.e1.length>1?'tries':'try'} · ${kinds.join(', ')}</span><span class="rv">fixed</span></div>`:'<div class="ok1"><svg width="14" height="14" viewBox="0 0 24 24">'+SV.ok+'</svg>Every line on the first try</div>')+
        (d.s1.length?`<div class="rw amb">${ri('rt')}<span class="rl">${d.s1.length} skipped · back in your review</span></div>`:'');
      b.innerHTML=d.pr.map((p,i)=>`<div class="wb" style="--c:${col(p.final)}"><span>${p.w}</span><span class="tr"><i class="b0" data-w="${p.before}"></i><i class="b1" data-w="${p.final}"></i></span><span class="vv"><span class="cu" data-to="${p.final}">0%</span><small>+${Math.max(0,p.final-p.before)}</small></span></div>`+
        (p.warm.length?`<div class="wu">${p.low.length} low tries → practised ${p.warm.map(w=>w[0]).join(' & ')}</div>`:'')).join('');
      const wr=new Set(d.q.wrong);const fx=d.q.wrong.map((qi,k)=>{const Q=QZ[qi];return Q?`<div class="fxl">Fixed: <s>${Q.o[d.q.pick[k]]??''}</s> → <b>${Q.o[Q.a]}</b>${TRK.why&&k===0?' · you opened “Know why”':''}</div>`:''}).join('');
      c.innerHTML=`<div class="qs">${QZ.map((_,i)=>`<i class="${wr.has(i)?'fx':''}">${wr.has(i)?'↺':'✓'} ${i+1}</i>`).join('')}</div>
        <div class="rw">${ri('ok')}<span class="rl">${QZ.length-wr.size} right first time${wr.size?` · ${wr.size} fixed`:''}</span><span class="rv">${QZ.length-wr.size}/${QZ.length}</span></div>${fx}`;
      /* the collapsed rows, from the same data */
      const s0=pts[0].querySelector('.tx span');if(s0)s0.textContent=`${d.said} phrases · ${d.read.filter(k=>k!=='sk').length}/3 read · 1 word saved`;
      const ch=pts[1].querySelectorAll('.wch span');ch.forEach((e,i)=>e.style.setProperty('--c',col(d.pr[i].final)));
      const s1=pts[1].querySelectorAll('.tx>span')[0];const wu=d.pr.find(p=>p.warm.length);
      if(s1)s1.innerHTML=wu?`“${wu.w}” <span class="hl94" style="color:#FF9A9A!important">${wu.low[0]}%</span> → <span class="hl94">${wu.final}%</span> after warm-up`:`Best score <span class="hl94">${Math.max(...d.pr.map(p=>p.final))}%</span> on “${d.pr.reduce((m,p)=>p.final>m.final?p:m).w}”`;
      const s3=pts[2].querySelector('.sc45');if(s3)s3.textContent=`${QZ.length-wr.size}/${QZ.length}`}
    function open(p,on){p.classList.toggle('open',on);if(!on)return;const bt=p.querySelectorAll('.wb');
      bt.forEach((r,i)=>{const b0=r.querySelector('.b0'),b1=r.querySelector('.b1');b0.style.width='0';b1.style.width='0';setTimeout(()=>{b0.style.width=b0.dataset.w+'%'},120+i*120);setTimeout(()=>{b1.style.width=b1.dataset.w+'%'},420+i*120);
        const cu=r.querySelector('.cu');setTimeout(()=>countUp(cu,+cu.dataset.to,x=>x+'%',800),420+i*120)})}
    let LT=[],ready=false,step=-1;
    function next(){LT.forEach(clearTimeout);LT=[];if(B[cur].id!=='learnt')return;if(step>=0)open(pts[step],false);step++;
      if(step>=pts.length){LT.push(setTimeout(finish,450));return}
      const p=pts[step];LT.push(setTimeout(()=>{p.classList.add('shw');snd('whoosh',.18)},step?380:0));LT.push(setTimeout(()=>{open(p,true);snd('prog_tick',.35)},step?720:340));LT.push(setTimeout(next,(step?720:340)+2700))}
    function finish(){if(B[cur].id!=='learnt')return;ready=true;lsc.classList.add('rdy');snd('prog_tick',.4);
      let c=lsc.querySelector('#cfL');if(c)c.remove();lsc.insertAdjacentHTML('beforeend','<div id="cfL" style="position:absolute;inset:0;pointer-events:none;z-index:9"></div>');
      if(typeof _mc16==='function'){_mc16('#cfL',90,13);$$('#cfL .cf').forEach(e=>{const d=parseFloat(e.style.animationDuration)||4,dl=parseFloat(e.style.animationDelay)||0;e.style.animationDuration=Math.max(1.8,d-1.2).toFixed(2)+'s';e.style.animationDelay=(dl*.35).toFixed(2)+'s'})}
      if(_cel16)_cel16()}
    /* the older 2.7s confetti waits for the report to finish */
    const _mc16=typeof makeConf==='function'?makeConf:null;if(_mc16)makeConf=function(sel,...a){if(sel==='#cfL'&&!ready)return;return _mc16(sel,...a)};
    let _cel16=null;setTimeout(()=>{_cel16=window.celebrate||null;if(_cel16)window.celebrate=function(){if(B[cur]&&B[cur].id==='learnt'&&!ready)return;return _cel16.apply(this,arguments)}},0);
    pts.forEach((p,i)=>p.addEventListener('click',e=>{e.stopPropagation();if(!ready){if(i===step)next();return}const on=!p.classList.contains('open');pts.forEach(x=>open(x,false));if(on)open(p,true)}));
    HOOK.enter.push(b=>{LT.forEach(clearTimeout);LT=[];if(b.id!=='learnt')return;ready=false;step=-1;lsc.classList.remove('rdy');pts.forEach(p=>{p.classList.remove('shw','open')});fill();LT.push(setTimeout(next,650))})})();

  /* ---- 5 · translate tip: Sarah's caption in the card, flipping English ↔ Hindi ---- */
  (function(){let fl=[];
    const setup=()=>{fl=$$('.tflip');fl.forEach(f=>{if(f.classList.contains('capx'))return;f.classList.add('capx');const a=f.querySelector('.fa'),b=f.querySelector('.fb');if(!a||!b)return;
      a.innerHTML='<b class="en"></b>';b.innerHTML='<b class="hi"></b><small class="en2"></small>'});
    const tp=$('#tip');if(tp&&!tp.querySelector('svg'))tp.innerHTML='<svg viewBox="0 0 24 24"><path d="M4 5h9M8.5 3v2M6 5c.6 3 2.6 5.6 5.5 7M11 5c-.8 3.6-3.2 6.4-6.5 8" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/><path d="m12.5 20 3.8-9 3.8 9M13.9 17h4.8" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>Tap here to translate'};setup();
    let key='';HOOK.enter.push(b=>{if(b.sc==='tip'){setup();key=''}});
    HOOK.tick.push(t=>{const b=B[cur],on=!!(b&&b.sc==='tip'&&hasRun&&t>=23.55);body.classList.toggle('capbox',on);if(!on)return;
      const c=capAt(t);if(!c[0])return;const k=c[0];
      $$('.tlr span').forEach((s,i)=>s.classList.toggle('on',t>=27.6?i===1:i===0));
      if(k===key)return;key=k;const en=c[0].replace(/<br[^>]*>/g,' '),plain=en.replace(/<\/?em>/g,'');
      fl.forEach(f=>{const e=f.querySelector('b.en'),h=f.querySelector('b.hi'),s=f.querySelector('small.en2');if(!e)return;
        [e,h].forEach(x=>x.animate([{opacity:0,transform:'translateY(6px)'},{opacity:1,transform:'none'}],{duration:320,easing:'ease-out'}));e.innerHTML=en;h.textContent=c[1];s.textContent=plain})});
    HOOK.jump.push(()=>{key=''})})();

  /* ---- 6 · Introduction complete: a soft blue fade over the photo, numbers that roll in ---- */
  (function(){const setup=()=>{const scn=$('#scn');if(scn&&!scn.querySelector('.blu'))scn.insertAdjacentHTML('beforeend','<i class="blu"></i>');
    $$('.sumx').forEach(cd=>{if(cd.dataset.v16)return;cd.dataset.v16=1;const eb=cd.querySelector('.eb2');if(eb&&!eb.querySelector('.ck'))eb.insertAdjacentHTML('afterbegin','<i class="ck"><svg viewBox="0 0 24 24"><path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#062014" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg></i>');
      const bs=[...cd.querySelectorAll('.t3 b')];
      bs.forEach(b=>{const t=b.dataset.t||(b.dataset.t=b.textContent.trim());b.innerHTML=[...t].map(ch=>/\d/.test(ch)?`<em class="od"><em class="odc" data-d="${ch}">${Array.from({length:20},(_,i)=>`<i>${i%10}</i>`).join('')}</em></em>`:`<em class="od sl">${ch}</em>`).join('')});
      let was=false;const roll=on=>{cd.querySelectorAll('.odc').forEach((c,i)=>{if(!on){c.style.transition='none';c.style.transform='translateY(0)';void c.offsetWidth;c.style.transition='';return}
        c.style.transitionDelay=(.25+i*.14)+'s';c.style.transform=`translateY(${-(10+ +c.dataset.d)*34}px)`});if(on)[0,1,2,3,4].forEach(k=>setTimeout(()=>snd('score_tick',.3),400+k*170))};
      new MutationObserver(()=>{const on=cd.classList.contains('in');if(on!==was){was=on;roll(on)}}).observe(cd,{attributes:true,attributeFilter:['class']})})};setup();HOOK.enter.push(b=>{if(b.sc==='done')setup()})})();
'''

PATCHES = [
    # verdict chip: green 80+, yellow 50–79 (red low tries are drawn by iteration 16)
    ("sc>=70?['gd','Good job',", "sc>=80?['ex gj','Great job',"),
    ("['ok','Nearly there',", "['ok','Almost there',"),
    ("sc>=70?'Nice! You got this right'", "sc>=80?'Nice! You got this right'"),
    ("sayCol:sc>=70?", "sayCol:sc>=80?"),
]

def inject(out):
    a = "html body.lowvol .sc[data-sc=pron] #pSt{opacity:0}\n"
    assert out.count(a) == 1, ('css marker', out.count(a))
    out = out.replace(a, a + CSS)
    a = "  return{award,bump,setLP,snd,setCombo,win}})();"
    assert out.count(a) == 1, ('js marker', out.count(a))
    out = out.replace(a, JS + a)
    for x, y in PATCHES:
        assert x in out, 'PATCH ' + x
        out = out.replace(x, y)
    import re
    out, n = re.subn(r"u\.onclick=\(\)=>\{if\(QS\.lock\|\|QS\.sel===null\)return;QS\.sel=null;\$\$\('#qO \.qo'\)\.forEach\(x=>x\.classList\.remove\('sel','placed'\)\);u\.className='bl empty';u\.textContent='(.)';\$\('#qBtn'\)\.disabled=true\}",
        lambda m: "u.onclick=()=>{if(QS.lock||QS.sel===null)return;QS.sel=null;$$('#qO .qo').forEach(x=>x.classList.remove('sel','placed'));if(qFly){qFly.remove();qFly=null}u.style.color='';qSet(u,'bl empty','"+m.group(1)+"');$('#qBtn').disabled=true}", out)
    assert n == 1, ('blank tap', n)
    assert "'''" not in CSS + JS
    return out

CSS += r'''
/* ===== iteration 18 (2026-12-04) · Today you learnt: one card at a time, photos that grow with their card ===== */
html body #screen .sc .tyl2.v16 .sub2{display:none!important}
html body #screen .sc .tyl2.v16 .hd2{height:84px!important;margin-bottom:20px!important}
/* Part 2's words: plain text, each led by a dot in its score colour (no chips) */
html body #screen .tyl2.v16 .wch{gap:14px!important}
html body #screen .tyl2.v16 .wch span{height:auto!important;padding:0!important;background:none!important;box-shadow:none!important;border-radius:0!important;gap:6px!important;font:600 15px/22px var(--F)!important}
html body #screen .tyl2.v16 .wch span i{width:7px!important;height:7px!important;box-shadow:none!important}
html body #screen .sc[data-sc=learnt] .tyl2.v16{top:70px!important}
html body #screen .sc .tyl2.v16 .pt,html body #screen .sc .tyl2.v16 .pt .im{animation:none!important}
html body #screen .sc .tyl2.v16 .pt{opacity:0;transform:translateY(18px);display:grid!important;grid-template-columns:80px minmax(0,1fr);column-gap:14px!important;row-gap:0!important;align-items:stretch!important}
html body #screen .sc .tyl2.v16 .pt.shw{opacity:1;transform:none}
html body #screen .sc .tyl2.v16 .pt .im.rc{grid-column:1;grid-row:1;width:80px!important;height:auto!important;min-height:80px;align-self:stretch}
html body #screen .sc .tyl2.v16 .pt .im.rc img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 25%}
html body #screen .sc .tyl2.v16 .pt .tx{grid-column:2;grid-row:1;align-self:center;min-width:0}
html body #screen .sc .tyl2.v16 .pt .dt{grid-column:1/span 2;grid-row:2}
html body #screen .sc .tyl2.v16 .pt .fc3{display:none!important}
html body #screen .sc .tyl2.v16 .pt>.ok{display:none!important}
html body #screen .tyl2.v16 .wb{grid-template-columns:70px minmax(0,1fr) 56px}
html body #screen .tyl2.v16 .wu{margin:-4px 0 0 0}
html body #screen .tyl2.v16 .qs{gap:5px}
html body #screen .tyl2.v16 .qs i{height:28px;font-size:11px}

/* ===== iteration 17 (2026-12-04) ===== */
html body .tflip.capx{height:150px!important}
html body .tflip.capx .fa,html body .tflip.capx .fb{gap:8px!important}
html body.capbox #caps,html body.capbox #bubble{transition:opacity .3s ease-out!important}
/* translate: the player rises first, then the tooltip settles just above the translate button */
html body #screen #player{transition:opacity .5s var(--eio),transform .6s cubic-bezier(.2,.9,.3,1)!important}
html body #screen #tip{top:778px!important;left:16px!important;transform:translateY(10px) scale(.96)!important;transform-origin:30px 100%;transition:opacity .4s ease-out .45s,transform .55s cubic-bezier(.2,1.3,.4,1) .45s!important}
html body.showhand #screen #tip{transform:none!important}
html body #screen #tip::after{left:31px!important}
html body.showhand #screen #tip{animation:tip16 1.8s ease-in-out 1.1s infinite!important}
/* the ⋮ menu: smaller circles that sit inside the pill with even room around them */
html body #screen #bdock.mn.open{height:150px!important}
html body #screen #bdock.mn .menu{padding:5px 0 8px!important;gap:8px!important}
html body #screen #bdock.mn .menu .db{width:28px!important;height:28px!important;min-width:28px!important;background:#FFFFFF12!important}
html body #screen #bdock.mn .menu .db svg{width:15px!important;height:15px!important}
html body #screen #bdock.mn .cnt{top:-6px!important;right:-8px!important}
/* word card: the meaning comes back, above the example; the En / हि toggle switches only the meaning */
html body #screen #sheet .shs.mean{display:flex!important}
html body #screen #sheet .shs.mean .shm{margin-top:8px!important;font:400 16px/23px var(--F)!important;color:#CFCBE3!important;transition:opacity .2s}
html body #screen #sheet .shs.mean.swap .shm{opacity:0}
html body #screen #sheet .shs.mean .shm.hi{font-size:16px!important;line-height:25px!important}
html body #screen #sheet .shs+.shs{margin-top:20px!important}
html body #screen #sheet .shs.exs .she{font-size:18px!important;line-height:27px!important;margin-top:2px!important}
html body #screen #sheet .shs.mean .eb2{display:none!important}
/* a shorter notebook, so Sarah's caption keeps clear of it when a badge drops in: similar words sit on one line with their label */
html body #screen #sheet .shs.sim{flex-direction:row!important;align-items:center!important;gap:12px!important}
html body #screen #sheet .shs.sim .eb2{margin:0!important;flex:none}
html body #screen #sheet .shs.sim .shc{margin:0!important}
html body #screen #sheet .shs+.shs{margin-top:16px!important}
html body #screen #sheet .shs.mean .shm{margin-top:0!important}
html body #screen #sheet .shs.exs,html body #screen #sheet .shs.mean{gap:0!important}
/* Introduction complete: no box around the number row, only the dividers between the numbers */
html body #screen .sumx .t3{background:none!important;box-shadow:none!important;padding:6px 0 0!important}
html body #screen .sumx .t3>div{background:none!important;border-radius:0!important;box-shadow:inset 1px 0 0 #FFFFFF1A!important}
html body #screen .sumx .t3>div:first-child{box-shadow:none!important}
'''

JS += r'''
  /* ---- iteration 17 · word card: meaning in English first; the En / हि toggle switches only the meaning ---- */
  (function(){const ms=$('#sheet .shs.mean'),m=ms&&ms.querySelector('.shm'),tg=[...$$('#sheet .shl span')],ex=$('#sheet .shs.exs .she');if(!m||tg.length<2)return;
    const HI=m.textContent,EN='A strong feeling that you can do something well, or that something will go right.',EX='She has a lot of <mark>confidence</mark> in her ability to pass the exam.';
    const setM=(l,anim)=>{tg.forEach((t,i)=>t.classList.toggle('on',(l==='en')===(i===0)));const f=()=>{m.textContent=l==='en'?EN:HI;m.classList.toggle('hi',l!=='en');if(ex)ex.innerHTML=EX;ms.classList.remove('swap')};if(anim){ms.classList.add('swap');setTimeout(f,180)}else f()};
    $('#sheet .shl').addEventListener('click',e=>{const t=e.target.closest('span');if(!t)return;e.stopPropagation();setM(tg.indexOf(t)===0?'en':'hi',true)},true);
    setM('en');HOOK.enter.push(b=>{if(b.id==='sheet')setTimeout(()=>setM('en'),0)})})();
'''

# 7 · Final challenge (user, 4:20 PM): title and byline on top, the cards below play a glimpse of the quiz:
#     one card gets the right answer, the other a wrong pick and then the correct answer
CSS += r'''
/* ---- 7 · Final challenge: words on top, a playing glimpse of the quiz below ---- */
html body .sc[data-sc=challenge] .chs{display:none!important}
html body .sc[data-sc=challenge] .eb2{top:124px!important}
html body .sc[data-sc=challenge] .ttl3{top:150px!important;font:600 30px/36px var(--F)!important}
html body .sc[data-sc=challenge] .sub3{top:198px!important;font:400 16px/23px var(--F)!important}
.sc[data-sc=challenge] .eb2,.sc[data-sc=challenge] .ttl3,.sc[data-sc=challenge] .sub3,.chx,.sc[data-sc=challenge] #chGo{opacity:0}
.sc[data-sc=challenge].go .eb2{animation:ltUp .5s cubic-bezier(.2,.9,.3,1) .1s both}
.sc[data-sc=challenge].go .ttl3{animation:ltUp .6s cubic-bezier(.2,.9,.3,1) .22s both}
.sc[data-sc=challenge].go .sub3{animation:ltUp .6s cubic-bezier(.2,.9,.3,1) .4s both}
.sc[data-sc=challenge].go .chx{animation:ltUp .8s cubic-bezier(.2,.9,.3,1) .8s both}
.sc[data-sc=challenge].go #chGo{animation:ltUp .6s cubic-bezier(.2,.9,.3,1) 1.6s both}
.chx{position:absolute;left:0;top:296px;width:412px;height:470px}
.chx .cx{position:absolute;left:52px;top:44px;width:300px;padding:20px 18px 18px;border-radius:26px;display:flex;flex-direction:column;gap:10px;
  background:radial-gradient(ellipse 90% 60% at 50% 0%,#8B84FF14,#8B84FF00 70%),linear-gradient(180deg,#221F33,#17151F);box-shadow:inset 0 1px 0 #FFFFFF14,inset 0 0 0 1px #FFFFFF12,0 30px 60px -22px #000;
  transition:transform .75s cubic-bezier(.3,.8,.2,1),opacity .5s,filter .5s}
.chx .cx.fr{transform:rotate(-4deg);z-index:2}
.chx .cx.bk{transform:translate(30px,-28px) rotate(6deg) scale(.93);z-index:1;opacity:.5;filter:brightness(.75)}
.chx .cx.out{transform:translate(-90px,10px) rotate(-12deg) scale(.95);z-index:2;opacity:.7}
.chx .tag{align-self:flex-start;height:26px;padding:0 10px;border-radius:999px;background:#6C63FF26;color:#A8A1FF;font:600 11px/26px var(--F);letter-spacing:.08em;text-transform:uppercase}
.chx .q{font:600 18px/25px var(--F);color:#F5F4FA;margin:2px 0 4px}
.chx .q u{text-decoration:none;display:inline-block;min-width:64px;border-bottom:2px solid #FFFFFF40;text-align:center;color:transparent;transition:color .3s,border-color .3s}
.chx .q u.ok{color:#5BE3A6;border-color:transparent}.chx .q u.no{color:#FF9A9A;border-color:transparent;text-decoration:line-through}
.chx .o{height:42px;padding:0 14px;border-radius:13px;display:flex;align-items:center;justify-content:space-between;font:500 15px var(--F);color:#C4C0D8;background:#FFFFFF0A;box-shadow:inset 0 0 0 1px #FFFFFF14;transition:all .3s}
.chx .o i{width:18px;height:18px;border-radius:50%;display:grid;place-items:center;opacity:0;transform:scale(.4);transition:all .35s cubic-bezier(.2,1.6,.4,1)}
.chx .o i svg{width:11px;height:11px}
.chx .o.ok{background:#5BE3A61A;box-shadow:inset 0 0 0 1.5px #5BE3A6;color:#5BE3A6}.chx .o.ok i{opacity:1;transform:none;background:#5BE3A633}
.chx .o.no{background:#FF6B6B1A;box-shadow:inset 0 0 0 1.5px #FF7A7A;color:#FF9A9A;animation:shk .45s}.chx .o.no i{opacity:1;transform:none;background:#FF6B6B33}
.chx .o.hint{box-shadow:inset 0 0 0 1.5px #5BE3A6,0 0 20px #5BE3A633;color:#5BE3A6}
.chx .vd{height:24px;font:600 13px/24px var(--F);opacity:0;transform:translateY(4px);transition:all .35s}
.chx .vd.on{opacity:1;transform:none}.chx .vd.ok{color:#5BE3A6}.chx .vd.no{color:#FF9A9A}
.chx .hand{position:absolute;width:44px;height:44px;z-index:5;pointer-events:none;opacity:0;transition:left .6s cubic-bezier(.4,0,.2,1),top .6s cubic-bezier(.4,0,.2,1),opacity .3s;filter:drop-shadow(0 6px 10px #000A)}
.chx .hand.on{opacity:1}.chx .hand.tap svg{animation:tap16 .35s ease-in-out}
@keyframes tap16{50%{transform:scale(.86)}}
html body .chx .tgt{left:296px!important;top:-4px!important;z-index:4}
'''
JS += r'''
  /* ---- 7 · Final challenge: a glimpse of the quiz, played on two cards ---- */
  (function(){const sc=$('.sc[data-sc="challenge"]');if(!sc||sc.querySelector('.chx'))return;
    const CK='<svg viewBox="0 0 24 24"><path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#5BE3A6" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
      XX='<svg viewBox="0 0 24 24"><path d="M7 7l10 10M17 7 7 17" fill="none" stroke="#FF9A9A" stroke-width="3.2" stroke-linecap="round"/></svg>';
    const card=(n,q,os)=>`<div class="cx"><span class="tag">Question ${n} of 5</span><div class="q">${q}</div>${os.map(o=>`<div class="o" data-o="${o}">${o}<i></i></div>`).join('')}<div class="vd"></div></div>`;
    sc.insertAdjacentHTML('beforeend',`<div class="chx">${card(4,'My speaking skills will <u>help</u> me get ahead',['to help','helps','help'])}${card(2,'I will <u>become</u> a fluent English speaker',['becomes','became','become'])}
      <svg class="hand" viewBox="0 0 48 48"><path d="M14 9a3 3 0 0 1 6 0v12.2l9.4 2c2.1.45 3.5 2.45 3.2 4.6l-1.2 8.4c-.3 2.1-2.1 3.6-4.2 3.6h-9.5c-1.4 0-2.7-.65-3.5-1.8l-6.6-9c-1.25-1.7.45-3.95 2.45-3.2L14 27.9Z" fill="#FFFFFF" stroke="#1A1726" stroke-width="1.3" stroke-linejoin="round"/></svg></div>`);
    const st=sc.querySelector('.chx'),[K,F]=[...st.querySelectorAll('.cx')],hand=st.querySelector('.hand'),tg=sc.querySelector('.tgt');if(tg)st.appendChild(tg);
    let CT=[];const at=(ms,f)=>CT.push(setTimeout(()=>{if(B[cur]&&B[cur].id==='challenge')f()},ms));
    const reset=c=>{c.querySelectorAll('.o').forEach(o=>{o.className='o';o.querySelector('i').innerHTML=''});const u=c.querySelector('.q u');u.className='';const v=c.querySelector('.vd');v.className='vd';v.textContent=''};
    const handTo=(o)=>{const s=st.getBoundingClientRect(),r=o.getBoundingClientRect(),k=s.width/412;hand.style.left=((r.right-s.left)/k-74)+'px';hand.style.top=((r.top-s.top)/k+16)+'px';hand.classList.add('on')};
    const tap=()=>{hand.classList.remove('tap');void hand.getBoundingClientRect();hand.classList.add('tap');snd('tile_tap',.35)};
    function cycle(t0){const fo=F.querySelectorAll('.o'),ko=K.querySelectorAll('.o');
      at(t0,()=>{reset(F);reset(K);F.className='cx fr';K.className='cx bk';hand.classList.remove('on');hand.style.left='300px';hand.style.top='420px'});
      at(t0+500,()=>handTo(fo[2]));
      at(t0+1200,()=>{tap();fo[2].className='o ok';fo[2].querySelector('i').innerHTML=CK;F.querySelector('.q u').className='ok';const v=F.querySelector('.vd');v.className='vd ok on';v.textContent='✓ Correct answer';snd('gem',.35)});
      at(t0+2500,()=>{hand.classList.remove('on');F.className='cx out';K.className='cx fr'});
      at(t0+2850,()=>{F.className='cx bk'});
      at(t0+3300,()=>handTo(ko[1]));
      at(t0+4000,()=>{tap();ko[1].className='o no';ko[1].querySelector('i').innerHTML=XX;const u=K.querySelector('.q u');u.textContent='helps';u.className='no';const v=K.querySelector('.vd');v.className='vd no on';v.textContent='Oops, not this one'});
      at(t0+5100,()=>{hand.classList.remove('on');ko[2].className='o hint';ko[2].querySelector('i').innerHTML=CK;ko[2].querySelector('i').style.opacity=1;const u=K.querySelector('.q u');u.textContent='help';u.className='ok';const v=K.querySelector('.vd');v.className='vd ok on';v.textContent='The right answer is “help”'});
      at(t0+6900,()=>{K.className='cx out';F.className='cx fr'});
      at(t0+7250,()=>{K.className='cx bk';ko[2].querySelector('i').style.opacity='';cycle(0)})}
    HOOK.enter.push(b=>{CT.forEach(clearTimeout);CT=[];if(b.id!=='challenge')return;sc.classList.remove('go');void sc.offsetWidth;sc.classList.add('go');reset(F);reset(K);F.className='cx fr';K.className='cx bk';hand.classList.remove('on');cycle(1500)})})();
'''

# 8 · quiz (user, 4:22 PM): a tile moves into the blank smoothly. The sentence makes room (its words glide to their new
#     places while the blank widens) and the tile glides and grows into the blank, with no overshoot or snap at the end
QUIZ_OLD = """      $$('#qO .qo').forEach(x=>x.classList.toggle('placed',x===e));
      const s=P(e),f=document.createElement('div');f.className='tfly';f.textContent=e.textContent;Object.assign(f.style,{left:s.x+'px',top:s.y+'px',width:s.w+'px',height:s.h+'px'});scr.appendChild(f);
      u.className='bl fill';u.style.visibility='hidden';u.textContent=e.textContent;const t=P(u);
      f.animate([{transform:'none'},{transform:`translate(${t.x-s.x+(t.w-s.w)/2}px,${t.y-s.y+(t.h-s.h)/2}px) scale(${Math.min(1,t.h/s.h)})`}],{duration:320,easing:'cubic-bezier(.3,.9,.3,1.1)'}).onfinish=()=>{f.remove();u.style.visibility=''}}))};"""
QUIZ_NEW16 = """      placeTile(e,u)}))};"""
QUIZ_FN = r"""  /* iteration 16 · placing a tile: the sentence makes room smoothly and the tile glides into the blank */
  function qWrap(){const s=$('#qS');if(!s)return[];[...s.childNodes].forEach(n=>{if(n.nodeType===3&&n.nodeValue.trim()){const fr=document.createDocumentFragment();
      n.nodeValue.split(/(\s+)/).forEach(p=>{if(!p)return;if(/^\s+$/.test(p)){fr.appendChild(document.createTextNode(p));return}const sp=document.createElement('span');sp.className='qw';sp.style.display='inline-block';sp.textContent=p;fr.appendChild(sp)});n.replaceWith(fr)}});
    return[...s.querySelectorAll('.qw,u')]}
  const QE='cubic-bezier(.22,.8,.24,1)',QD=460;let qFly=null;
  const qK=()=>scr.getBoundingClientRect().width/412;
  function qFlip(els,r0){const k=qK();els.forEach((w,i)=>{const r1=w.getBoundingClientRect(),dx=(r0[i].left-r1.left)/k,dy=(r0[i].top-r1.top)/k;if(Math.abs(dx)+Math.abs(dy)>.5)w.animate([{transform:`translate(${dx}px,${dy}px)`},{transform:'none'}],{duration:QD,easing:QE})})}
  function qSet(u,cls,txt){const els=qWrap(),r0=els.map(w=>w.getBoundingClientRect()),k=qK(),w0=u.getBoundingClientRect().width/k;
    u.className=cls;u.textContent=txt;const w1=u.getBoundingClientRect().width/k;qFlip(els,r0);if(Math.abs(w1-w0)>.5)u.animate([{width:w0+'px'},{width:w1+'px'}],{duration:QD,easing:QE})}
  function placeTile(e,u){$$('#qO .qo').forEach(x=>x.classList.toggle('placed',x===e));if(qFly){qFly.remove();qFly=null}
    const s=P(e),f=document.createElement('div');f.className='tfly';f.textContent=e.textContent;Object.assign(f.style,{left:s.x+'px',top:s.y+'px',width:s.w+'px',height:s.h+'px'});scr.appendChild(f);qFly=f;
    u.style.color='transparent';const r0=P(u);qSet(u,'bl fill',e.textContent);const t=P(u);
    const ur=parseFloat(getComputedStyle(u).borderRadius)||12,fs=parseFloat(getComputedStyle(u).fontSize)||23;
    f.animate([{left:s.x+'px',top:s.y+'px',width:s.w+'px',height:s.h+'px',fontSize:'18px',borderRadius:'14px'},
      {left:t.x+'px',top:t.y+'px',width:t.w+'px',height:t.h+'px',fontSize:fs+'px',borderRadius:ur+'px'}],{duration:QD,easing:QE,fill:'forwards'}).onfinish=()=>{if(qFly!==f)return;u.style.color='';f.remove();qFly=null}}
"""
PATCHES.append((QUIZ_OLD, QUIZ_NEW16))
PATCHES.append(("  const _renderQ=renderQ;renderQ=function(){_renderQ();const q=$('.sc[data-sc=\"quiz\"]');q.classList.remove('swap');", QUIZ_FN + "  const _renderQ=renderQ;renderQ=function(){_renderQ();const q=$('.sc[data-sc=\"quiz\"]');q.classList.remove('swap');"))

# ===================== iteration 22 (2026-12-04 evening) =====================
import os as _os, json as _json, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from dict16 import D as _DICT
PATCHES[:] = [
    ("sc>=70?['gd','Good job',", "sc>80?['ex gj','Great job',"),
    ("['ok','Nearly there',", "['ok','Almost there',"),
    ("sc>=70?'Nice! You got this right'", "sc>80?'Nice! You got this right'"),
    ("sayCol:sc>=70?'#86DCC8':'#FFD9A0'", "sayCol:sc>80?'#86DCC8':'#C9BDFF'"),
    # every pronounce result: the same level-1 glow, in the score's colour (40 and under yellow, 41–80 dark purple, 81+ green)
    ("bump(true);win({col:rbAt(sc/100),say:", "bump(true);win({level:1,col:(sc>80?'#5BE3A6':sc>40?'#8B7CFF':'#FFD25E'),say:"),
    ("CC={ex:'#86DCC8',gd:'#9CCBFF',ok:'#FFD9A0'}", "CC={ex:'#86DCC8',gd:'#9CCBFF',ok:'#C9BDFF'}"),
    # no skipping, anywhere
    ("let acts=F.a.slice();if(tries>=2&&kind!=='nomic'&&!acts.includes('skip')){acts=acts.length>1?[acts[0],'skip']:[...acts,'skip']}", "let acts=F.a.filter(a=>a!=='skip');"),
    ("${tries>=2&&kind!=='nomic'?'<div class=\"note\">No pressure. If you skip, this comes back in your review later.</div>':''}", ""),
] + PATCHES[4:]

CSS += r'''
/* ===== iteration 22 (2026-12-04) ===== */
/* 1 · highlighted words in every subtitle are purple */
html body #screen #bubble .bt em:not(.tapw),html body #screen #caps .cap em:not(.tapw){color:#A79BFF!important;-webkit-text-fill-color:#A79BFF!important}
html body.reel[data-s=corner] #screen #bubble .bt em:not(.tapw){background-image:linear-gradient(#A79BFF,#A79BFF)!important}
/* 2 · tap any word in a subtitle */
html body #screen #caps .cap.on .tw,html body #screen #bubble .bt.on .tw{pointer-events:auto;cursor:pointer;border-radius:6px;transition:background .2s}
html body #screen #caps .cap.on .tw:active,html body #screen #bubble .bt.on .tw:active,html body #screen .tw.pick{background:#6C63FF40}
#wsS{position:absolute;inset:0;z-index:70;background:#07060DA6;opacity:0;pointer-events:none;transition:opacity .3s}
body.wsOn #wsS{opacity:1;pointer-events:auto}
#wsh{position:absolute;left:12px;right:12px;bottom:12px;z-index:71;padding:12px 22px 20px;border-radius:28px;
  background:radial-gradient(ellipse 90% 60% at 50% 0%,#8B84FF14,#8B84FF00 70%),linear-gradient(180deg,#221F33,#17151F);box-shadow:inset 0 1px 0 #FFFFFF1A,inset 0 0 0 1px #FFFFFF12,0 -10px 50px -10px #000C;
  transform:translateY(calc(100% + 24px));transition:transform .45s cubic-bezier(.2,.9,.25,1)}
body.wsOn #wsh{transform:none}
#wsh .grb{width:40px;height:4px;border-radius:2px;background:#FFFFFF2E;margin:0 auto 14px}
#wsh .hd{display:flex;align-items:center;gap:12px}
#wsh .wl{flex:1;min-width:0}
#wsh .ww{display:block;font:600 30px/36px var(--F);letter-spacing:-.02em;background:linear-gradient(180deg,#B9B2FF,#7C6CFF);-webkit-background-clip:text;background-clip:text;color:transparent;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#wsh .wi{display:block;font:400 14px/20px var(--F);color:#A29EB8;margin-top:2px}
#wsh .wsp{width:44px;height:44px;flex:none;border-radius:50%;border:0;background:#FFFFFF0F;box-shadow:inset 0 0 0 1px #FFFFFF14;display:grid;place-items:center;cursor:pointer}
#wsh .wsp svg{width:20px;height:20px}
#wsh .wsp.pl{animation:wsp22 .9s ease-out}@keyframes wsp22{30%{box-shadow:inset 0 0 0 1px #A79BFF,0 0 0 6px #6C63FF33}}
#wsh .wlang{flex:none;display:flex;padding:3px;border-radius:999px;background:#FFFFFF0A;box-shadow:inset 0 0 0 1px #FFFFFF14}
#wsh .wlang span{min-width:38px;height:30px;padding:0 10px;border-radius:999px;display:grid;place-items:center;font:600 13px var(--F);color:#A29EB8;cursor:pointer;transition:all .25s}
#wsh .wlang span.on{background:#7C6CFF;color:#FFFFFF}
#wsh .ln{height:1px;background:#FFFFFF12;margin:16px 0}
#wsh .wm{font:500 17px/25px var(--F);color:#F5F4FA;margin:0;transition:opacity .2s;min-height:50px}
#wsh .wm.hi{font-size:16px;line-height:26px}
#wsh .wm.swap{opacity:0}
#wsh .wex{margin-top:16px}
#wsh .wex small{display:block;font:600 11px/14px var(--F);letter-spacing:.12em;text-transform:uppercase;color:#A8A1FF;margin-bottom:6px}
#wsh .wex p{margin:0;font:400 15px/22px var(--F);color:#CFCBE3}
#wsh .wex p b{font-weight:600;color:#A79BFF}
#wsh .wsave{margin-top:20px;width:100%;height:52px;border:0;border-radius:999px;display:flex;align-items:center;justify-content:center;gap:10px;font:600 15px var(--F);cursor:pointer;
  color:#0D0B16;background-image:linear-gradient(180deg,#FFFFFF,#EDEBF6);transition:background .3s,color .3s}
#wsh .wsave svg{width:16px;height:18px}
#wsh .wsave.done{background-image:linear-gradient(180deg,#5BE3A6,#3FB89F);color:#062014}
#wtoast{position:absolute;left:50%;top:54px;z-index:80;transform:translate(-50%,-90px);display:flex;align-items:center;gap:10px;height:48px;padding:0 18px 0 8px;border-radius:999px;white-space:nowrap;
  background:linear-gradient(180deg,#2A2645F2,#1C1930F2);box-shadow:inset 0 1px 0 #FFFFFF1F,inset 0 0 0 1px #A79BFF4D,0 16px 36px -12px #000C;font:500 14px var(--F);color:#E2DFEE;transition:transform .5s cubic-bezier(.2,1.2,.3,1),opacity .3s;opacity:0}
#wtoast.on{transform:translate(-50%,0);opacity:1}
#wtoast i{width:32px;height:32px;border-radius:50%;display:grid;place-items:center;background:#7C6CFF;box-shadow:0 0 14px #7C6CFF88}
#wtoast i svg{width:14px;height:16px}
#wtoast b{color:#FFFFFF;font-weight:600}
html body #screen #bdock .db.bm{position:relative}
html body #screen #bdock .bmc{position:absolute;top:-6px;right:-8px;min-width:16px;height:16px;padding:0 4px;box-sizing:border-box;border-radius:8px;background:#8B84FF;color:#fff;font:700 10px/16px var(--F);text-align:center;box-shadow:0 0 0 2px #1E1B2C;display:none}
html body #screen #bdock .bmc.on{display:block}
/* 4 · the reading card's progress diamonds are purple */
html body #screen #exF i.done,html body #screen #exF i.got{background:linear-gradient(135deg,#C9BDFF,#7C6CFF)!important;box-shadow:0 0 8px #7C6CFF88!important}
html body #screen .gfly{background:linear-gradient(135deg,#C9BDFF,#7C6CFF)!important;box-shadow:0 0 12px #7C6CFF!important}
/* 6 · no skipping; 7 · no bookmark on the reading card */
html body #screen #cant,html body #screen #exBm{display:none!important}
/* 8 · pronounce: score text by band, no border left behind (the glow comes and goes) */
html body #screen .sc[data-sc=pron] .gnum[data-band=y] b{color:#FFD25E!important}
html body #screen .sc[data-sc=pron] .gnum[data-band=p] b{color:#A79BFF!important}
html body #screen .sc[data-sc=pron] .gnum[data-band=g] b{color:#5BE3A6!important}
html body #screen .sc[data-sc=pron] .pw,html body #screen .sc[data-sc=pron][data-band] .pw,html body #screen .sc[data-sc=pron][data-st=ok] .pw{box-shadow:inset 0 1px 0 #FFFFFF14,0 12px 28px -20px #0009!important}
html body #screen #pVer.ok{background:#6C63FF1F!important;color:#C9BDFF!important;box-shadow:inset 0 0 0 1px #8B84FF59!important}
html body #screen #pVer.ok svg path{stroke:#C9BDFF!important;fill:none!important}
html body #screen #pVer.lo{background:#FFD25E1A!important;color:#FFE08A!important;box-shadow:inset 0 0 0 1px #FFD25E59!important}
html body #screen #pVer.lo svg path{stroke:#FFE08A!important}
html body #screen .sc[data-sc=pron][data-st=lo] #pSt{color:#FFE08A!important}
.pfly2.ok{--pc:#C9BDFF}
/* the card tells the warm-up story: a line inside the card while the mic and score step aside */
.sc[data-sc=pron] .pw .wmsg{position:absolute;left:20px;right:20px;bottom:30px;text-align:center;font:500 16px/22px var(--F);color:#CFCBE3;opacity:0;transition:opacity .35s;pointer-events:none}
.sc[data-sc=pron] .pw .wmsg b{color:#FFD25E;font-weight:600}
body.wuStory .sc[data-sc=pron] .pw .wmsg{opacity:1}
body.wuStory #mfx,body.wuStory .sc[data-sc=pron] #ltp,body.wuStory .sc[data-sc=pron] .gauge,body.wuStory .sc[data-sc=pron] #pMic,body.wuStory .sc[data-sc=pron] #pSt,body.wuStory .sc[data-sc=pron] #pVer{opacity:0!important;pointer-events:none!important;transition:opacity .35s}
/* 9 · Part 2 intro: the words that slipped, then the top 3 */
html body #screen .sc[data-sc=pintro] .pgt,html body #screen .sc[data-sc=pintro] .pgf{display:none!important}
html body #screen .sc[data-sc=pintro] .ptx{line-height:44px!important;transition:line-height .9s cubic-bezier(.3,.8,.2,1)}
html body #screen .sc[data-sc=pintro].exp .ptx{line-height:62px!important}
html body #screen .sc[data-sc=pintro] .ptx .w.wk{--c:#FFD25E}
html body #screen .sc[data-sc=pintro] .ptx .w.wk::after{bottom:calc(50% - 14px)!important;height:2px!important}
html body #screen .sc[data-sc=pintro] .ptx{margin-top:22px!important}
html body #screen .sc[data-sc=pintro] .ptx .w .tg{top:calc(50% - 37px)!important;height:20px!important;line-height:20px!important;padding:0 7px!important;font-size:11px!important}
html body #screen .sc[data-sc=pintro] .ptx .w.lit .tg{opacity:0;transform:translateX(-50%) translateY(6px) scale(.6)}
html body #screen .sc[data-sc=pintro].tags .ptx .w.top .tg{opacity:1;transform:translateX(-50%)}
html body #screen .sc[data-sc=pintro].st2 .ptx .w.wk:not(.top){color:#E2DFEE;transition:color .5s}
html body #screen .sc[data-sc=pintro].st2 .ptx .w.wk:not(.top)::after{transform:scaleX(0)}
html body #screen .sc[data-sc=pintro] .pik,html body #screen .sc[data-sc=pintro] .pih,html body #screen .sc[data-sc=pintro] .pis{transition:opacity .3s,transform .4s cubic-bezier(.2,.9,.3,1)}
html body #screen .sc[data-sc=pintro] .pi.sw .pih,html body #screen .sc[data-sc=pintro] .pi.sw .pis{opacity:0!important;transform:translateY(-8px)}
/* 10 · Today you learnt: fewer words, a carousel of the sentences in Part 3 */
html body #screen .tyl2.v16 .pt.p1 .tx>span,html body #screen .tyl2.v16 .pt.p2 .tx>span,html body #screen .tyl2.v16 .pt.p3 .tx>span,html body #screen .tyl2.v16 .ok1,html body #screen .tyl2.v16 .fxl{display:none!important}
html body #screen .tyl2.v16 .pt.p3 .tx b.fml{display:none!important}
.tyl2.v16 .crs{position:relative;height:46px;margin-top:4px;overflow:hidden}
.tyl2.v16 .crs p{position:absolute;left:0;right:0;top:0;margin:0;font:500 15px/22px var(--F);color:#E2DFEE;opacity:0;transform:translateY(14px);transition:opacity .45s,transform .55s cubic-bezier(.2,.9,.3,1)}
.tyl2.v16 .crs p.on{opacity:1;transform:none}.tyl2.v16 .crs p.out{opacity:0;transform:translateY(-14px)}
.tyl2.v16 .crs p em{font-style:normal;color:#A79BFF;font-weight:600}
.tyl2.v16 .crd{display:flex;align-items:center;gap:5px;margin-top:6px}
.tyl2.v16 .crd i{width:5px;height:5px;border-radius:3px;background:#FFFFFF2E;transition:all .3s}
.tyl2.v16 .crd i.on{width:14px;background:#86DCC8}
.tyl2.v16 .crd span{margin-left:auto;height:20px;padding:0 8px;border-radius:999px;background:#FFFFFF0F;color:#E2DFEE;font:600 11px/20px var(--F)}
'''

JS += r'''
  /* ================= iteration 22 (2026-12-04) ================= */
  /* ---- 3 · Lisa's card: "You said" is a whole sentence ---- */
  const lisaFix=()=>$$('.fixs .r span').forEach(e=>{if(!e.classList.contains('eb2')&&/…/.test(e.innerHTML))e.innerHTML=e.innerHTML.replace(/\s*…/,' fluent.')});lisaFix();HOOK.enter.push(b=>{if(b.id==='lisa')setTimeout(lisaFix,0)});

  /* ---- 5 · Introduction complete: words spoken instead of words saved ---- */
  const WSPOKEN=(()=>{try{let n=0;EX.slice(0,4).forEach((e,i)=>{n+=((e.l1||'')+' '+(e.l2||'')).replace(/<[^>]+>/g,' ').trim().split(/\s+/).filter(Boolean).length;if(i===0&&!e.l2)n+=1});return n}catch(e){return 24}})();
  const doneFix=()=>$$('.sumx .t3>div').forEach((d,i)=>{if(i!==1||d.dataset.w22)return;d.dataset.w22=1;const b=d.querySelector('b'),s=d.querySelector('span');if(s)s.textContent='words spoken';if(b){b.dataset.t=String(WSPOKEN);
    if(b.querySelector('.od')){b.innerHTML=[...String(WSPOKEN)].map(ch=>`<em class="od"><em class="odc" data-d="${ch}">${Array.from({length:20},(_,i)=>`<i>${i%10}</i>`).join('')}</em></em>`).join('')}else b.textContent=WSPOKEN}});
  doneFix();HOOK.enter.push(b=>{if(b.sc==='done')setTimeout(doneFix,0)});

  /* ---- 2 · tap any word Sarah says: a sheet with its meaning, and save it ---- */
  (function(){const DICT=__WDICT__;
    const wrap=el=>{if(!el)return;const tw=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);const ns=[];let n;while(n=tw.nextNode())if(!n.parentElement.closest('.tw'))ns.push(n);
      ns.forEach(t=>{if(!/[A-Za-z]/.test(t.nodeValue))return;const fr=document.createDocumentFragment();t.nodeValue.split(/([A-Za-z][A-Za-z'’]*)/).forEach((p,i)=>{if(!p)return;if(i%2){const s=document.createElement('span');s.className='tw';s.textContent=p;fr.appendChild(s)}else fr.appendChild(document.createTextNode(p))});t.replaceWith(fr)})};
    HOOK.caption.push(wrap);$$('#caps .cap,#bubble .bt').forEach(wrap);
    /* some flows draw the subtitles their own way: watch them and make every new word tappable */
    let wrq=0;const mo=new MutationObserver(()=>{if(wrq)return;wrq=requestAnimationFrame(()=>{wrq=0;$$('#caps .cap,#bubble .bt').forEach(wrap)})});
    [$('#caps'),$('#bubble')].forEach(c=>c&&mo.observe(c,{childList:true,subtree:true,characterData:true}));
    const BM='<svg viewBox="0 0 14 16"><path d="M2 1.5h10v13L7 11l-5 3.5z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>',BMF='<svg viewBox="0 0 14 16"><path d="M2 1.5h10v13L7 11l-5 3.5z" fill="#FFFFFF"/></svg>';
    scr.insertAdjacentHTML('beforeend',`<div id="wsS"></div><div id="wsh" role="dialog" aria-label="Word meaning"><div class="grb"></div>
      <div class="hd"><div class="wl"><b class="ww"></b><span class="wi"></span></div><button class="wsp" aria-label="Listen"><svg viewBox="0 0 24 24"><path d="M4 9v6h4l5 4V5L8 9zM16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="#F5F4FA" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
        <div class="wlang"><span class="on" data-l="en">En</span><span data-l="hi">हि</span></div></div>
      <div class="ln"></div><p class="wm"></p><div class="wex"><small>Sarah said</small><p></p></div>
      <button class="wsave">${BM}<span>Save to dictionary</span></button></div><div id="wtoast"><i>${BMF}</i><span></span></div>`);
    const S=$('#wsh'),SS=$('#wsS'),T=$('#wtoast'),wm=S.querySelector('.wm'),save=S.querySelector('.wsave'),SAVED=new Set();let curW=null,lang='en',wasPlaying=false,picked=null,tT=null;
  const key=w=>(w||'').toLowerCase().replace(/’/g,"'");
    const setLang=(l,anim)=>{lang=l;S.querySelectorAll('.wlang span').forEach(x=>x.classList.toggle('on',x.dataset.l===l));const d=DICT[key(curW)]||['','A word Sarah used in this lesson.','इस पाठ में सारा का इस्तेमाल किया गया शब्द'];
      const f=()=>{wm.textContent=l==='en'?d[1]:d[2];wm.classList.toggle('hi',l!=='en');wm.classList.remove('swap')};if(anim){wm.classList.add('swap');setTimeout(f,180)}else f()};
    const setSaved=()=>{const on=SAVED.has(key(curW));save.classList.toggle('done',on);save.innerHTML=on?`<svg viewBox="0 0 24 24" style="width:16px;height:16px"><path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#062014" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Saved to dictionary</span>`:`${BM}<span>Save to dictionary</span>`};
    function open(t){const w=t.textContent,line=t.closest('.cap,.bt');curW=w;const d=DICT[key(w)];
      S.querySelector('.ww').textContent=w.toLowerCase()==='i'?'I':key(w)==='english'?'English':/^(sarah|john|lisa|stimuler)$/.test(key(w))?w[0].toUpperCase()+w.slice(1).toLowerCase():w.toLowerCase();
      S.querySelector('.wi').textContent=d?d[0]:'';
      let txt=line?line.cloneNode(true):null;if(txt){txt.querySelectorAll('small').forEach(x=>{if(line.classList.contains('hi')){}});}
      const en=line?(line.querySelector('small')||line).textContent.replace(/\s+/g,' ').trim():'';
      const esc=x=>x.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));const re=new RegExp('\\b('+w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')\\b');
      S.querySelector('.wex p').innerHTML='“'+esc(en).replace(re,'<b>$1</b>')+'”';
      setLang('en');setSaved();if(picked)picked.classList.remove('pick');picked=t;t.classList.add('pick');
      wasPlaying=!v.paused;v.pause();body.classList.add('wsOn');snd('tile_tap',.4)}
    function close(){body.classList.remove('wsOn');if(picked){picked.classList.remove('pick');picked=null}if(wasPlaying&&!waiting){wasPlaying=false;v.play().catch(()=>{})}}
    window.WORDSHEET=w=>{const t=document.createElement('span');t.textContent=w;open(t)};
    [$('#caps'),$('#bubble')].forEach(c=>c&&c.addEventListener('click',e=>{const t=e.target.closest('.tw');if(!t)return;const b=B[cur];if(!b||b.app||b.id==='word'||b.id==='sheet'||t.closest('em.tapw'))return;e.stopPropagation();e.preventDefault();open(t)},true));
    SS.onclick=e=>{e.stopPropagation();close()};S.onclick=e=>e.stopPropagation();
    S.querySelectorAll('.wlang span').forEach(x=>x.onclick=e=>{e.stopPropagation();if(x.dataset.l!==lang)setLang(x.dataset.l,true)});
    const sp=S.querySelector('.wsp');sp.onclick=e=>{e.stopPropagation();say(curW);sp.classList.remove('pl');void sp.offsetWidth;sp.classList.add('pl')};
    const bm=$('#bdock .db.bm');if(bm&&!bm.querySelector('.bmc'))bm.insertAdjacentHTML('beforeend','<span class="bmc"></span>');const bmc=bm&&bm.querySelector('.bmc');
    save.onclick=e=>{e.stopPropagation();const k=key(curW);if(SAVED.has(k))return;SAVED.add(k);setSaved();snd('gem',.45);
      T.querySelector('span').innerHTML=`<b>${S.querySelector('.ww').textContent}</b> added to your dictionary`;clearTimeout(tT);T.classList.remove('on');void T.offsetWidth;T.classList.add('on');tT=setTimeout(()=>T.classList.remove('on'),2400);
      if(bmc){bmc.textContent=SAVED.size;bmc.classList.add('on')}setTimeout(close,900)};
    HOOK.jump.push(()=>{if(body.classList.contains('wsOn')){wasPlaying=false;close()}})})();

  /* ---- 10 · Today you learnt, Part 3: a carousel of the sentences you completed ---- */
  (function(){const p3=$('.sc[data-sc="learnt"] .tyl2 .pt.p3 .tx');if(!p3||p3.querySelector('.crs'))return;
    const SEN=QZ.map(q=>q.s.replace(/<u>.*?<\/u>/,`<em>${q.o[q.a]}</em>`));
    p3.insertAdjacentHTML('beforeend',`<div class="crs">${SEN.map(x=>`<p>“${x}”</p>`).join('')}</div><div class="crd">${SEN.map(()=>'<i></i>').join('')}<span class="c45">4/5</span></div>`);
    const ps=[...p3.querySelectorAll('.crs p')],ds=[...p3.querySelectorAll('.crd i')];let k=-1,ti=null;
    const show=n=>{ps.forEach((p,i)=>{p.classList.toggle('on',i===n);p.classList.toggle('out',i===k&&i!==n)});ds.forEach((d,i)=>d.classList.toggle('on',i===n));k=n};
    HOOK.enter.push(b=>{clearInterval(ti);if(b.id!=='learnt')return;k=-1;show(0);const wr=(TRK.quiz||{wrong:[1]}).wrong.length;const c=p3.querySelector('.c45');if(c)c.textContent=`${QZ.length-wr}/${QZ.length}`;ti=setInterval(()=>show((k+1)%ps.length),2600)})})();
'''
JS = JS.replace('__WDICT__', _json.dumps(_DICT, ensure_ascii=False))

CSS += r'''
/* ===== iteration 23 · Lisa is yellow everywhere (her ring on her own and in the team shot, her name, her caption box) ===== */
html:root,html body{--lisa:#FFC96E!important}
html body #screen #nL circle{stroke:#FFC96E!important}
html body[data-coach=lisa] #screen #bubble .spk,html body[data-coach=lisa] #screen #dname b{color:#FFC96E!important}
html body[data-coach=lisa] #screen #bubble{background:radial-gradient(ellipse 100% 90% at 100% 0%,#FFC96E26 0%,#FFC96E00 70%),linear-gradient(180deg,#1E1B2C 0%,#15131F 100%)!important}
'''

CSS += r'''
/* ===== iteration 23 · the card's tab says TRY AGAIN once an attempt didn't land ===== */
html body.retry #screen #exc::before{content:"Try again"}
'''
JS += r'''
  /* ---- iteration 23 · YOUR TURN becomes TRY AGAIN after a miss or a problem sheet, until the card moves on ---- */
  (function(){const _sf23=showFb;showFb=function(kind,b){if(b&&b.ex!==undefined)body.classList.add('retry');return _sf23(kind,b)};
    new MutationObserver(()=>{const b=B[cur];if(b&&b.ex!==undefined&&body.classList.contains('miss'))body.classList.add('retry')}).observe(body,{attributes:true,attributeFilter:['class']});
    HOOK.enter.push(()=>body.classList.remove('retry'))})();
'''

CSS += r'''
/* ===== iteration 24 · Know why: a blackboard on an easel, and a pointer that follows what Lisa explains ===== */
html body #screen .sc[data-sc=why] .board{left:22px!important;width:368px!important;top:118px!important;min-height:370px;box-sizing:border-box;padding:30px 28px 28px!important;border-radius:22px!important;overflow:visible!important;z-index:2;
  background:radial-gradient(ellipse 60% 40% at 25% 20%,#FFFFFF0A,#FFFFFF00 70%),radial-gradient(ellipse 50% 35% at 80% 75%,#FFFFFF07,#FFFFFF00 70%),linear-gradient(180deg,#1C2026,#15181D)!important;
  box-shadow:0 0 0 9px #4A3829,0 0 0 10px #2A1F17,inset 0 0 0 1px #FFFFFF0D,inset 0 2px 18px #0008,0 30px 60px -20px #000E!important}
html body #screen .sc[data-sc=why] .board::before{content:"";position:absolute;inset:-9px;border-radius:30px;pointer-events:none;background:linear-gradient(180deg,#7A5C43,#4A3829 45%,#3A2B20);z-index:-1;
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;padding:9px}
html body #screen .sc[data-sc=why] .board::after{content:"";position:absolute;left:50%;top:-24px;width:26px;height:26px;margin-left:-13px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#8A6A50,#4A3829 70%);box-shadow:0 2px 6px #0009}
html body #screen .sc[data-sc=why] .board .eb2{color:#B9B5A8!important;letter-spacing:.14em}
html body #screen .sc[data-sc=why] .board .fx{color:#F1EFE8;font:600 22px/32px var(--F)!important;text-shadow:0 0 1px #FFFFFF55}
html body #screen .sc[data-sc=why] .board .fx s{color:#FF9EA8!important}
html body #screen .sc[data-sc=why] .board .fx b{color:#8FE8BE!important}
html body #screen .sc[data-sc=why] .board .exp{color:#E6E3DA!important;font:400 17px/27px var(--F)!important}
html body #screen .sc[data-sc=why] .board hr{background:repeating-linear-gradient(90deg,#FFFFFF26 0 10px,#FFFFFF00 10px 16px)!important;height:1.5px!important}
html body #screen .sc[data-sc=why] .board .tipc{background:none!important;box-shadow:inset 0 0 0 1.5px #FFD25E99;border-radius:14px!important;color:#FFE08A!important;padding:10px 14px!important}
html body #screen .sc[data-sc=why][data-step="0"] .board .exw{opacity:.22!important}
html body #screen .sc[data-sc=why][data-step="1"] .board .fxw{opacity:.3!important}
html body #screen .sc[data-sc=why][data-step="2"] .board .fxw,html body #screen .sc[data-sc=why][data-step="2"] .board .exw{opacity:.55!important}
.wsel{position:absolute;left:0;top:0;width:412px;height:917px;pointer-events:none;z-index:1}
.wsel path{fill:none;stroke-linecap:round}
html body #screen .sc[data-sc=why] .toon{z-index:3}
.wstk{position:absolute;left:0;top:0;width:176px;height:176px;z-index:4;pointer-events:none;transform-origin:0 0;opacity:0;transition:opacity .4s;filter:drop-shadow(0 6px 8px #000A)}
.sc[data-sc=why].stk .wstk{opacity:1}
.wstk.tap svg{animation:wtap .5s ease-in-out 2}
@keyframes wtap{50%{transform:translate(5px,5px)}}
'''
JS += r'''
  /* ---- iteration 24 · Know why on a blackboard: an easel behind it and a pointer that follows the explanation ---- */
  (function(){const sc=$('.sc[data-sc="why"]');if(!sc||sc.querySelector('.wstk'))return;const bd=sc.querySelector('.board');
    sc.insertAdjacentHTML('afterbegin','<svg class="wsel" viewBox="0 0 412 917"><defs><linearGradient id="wleg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A4433"/><stop offset="1" stop-color="#2E231B" stop-opacity=".2"/></linearGradient></defs>'+
      '<path d="M108 482 L66 800" stroke="url(#wleg)" stroke-width="12"/><path d="M304 482 L346 800" stroke="url(#wleg)" stroke-width="12"/><path d="M206 490 L206 790" stroke="url(#wleg)" stroke-width="9" opacity=".7"/></svg>');
    sc.insertAdjacentHTML('beforeend','<div class="wstk"><svg viewBox="0 0 176 176" width="176" height="176"><defs><linearGradient id="wstkG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C48A56"/><stop offset="1" stop-color="#6B4428"/></linearGradient></defs>'+
      '<path d="M8 8 L150 150" stroke="url(#wstkG)" stroke-width="7" stroke-linecap="round"/><path d="M8 8 L22 22" stroke="#F4F1E8" stroke-width="7.5" stroke-linecap="round"/>'+
      '<path d="M118 118 L156 156" stroke="#3B2618" stroke-width="10" stroke-linecap="round"/><circle cx="8" cy="8" r="3" fill="#FFFFFF"/></svg></div>');
    const st=sc.querySelector('.wstk');let WT=[];
    const pt=(el,fx,fy)=>{const S=scr.getBoundingClientRect(),k=S.width/412,r=el.getBoundingClientRect();return[(r.left-S.left)/k+r.width/k*fx,(r.top-S.top)/k+r.height/k*fy]};
    /* the tip of the stick sits at the stick's own (8,8); it points up and to the left from the lower right */
    const at=(x,y,ms)=>{st.style.transition=`left ${ms}ms cubic-bezier(.4,0,.2,1),top ${ms}ms cubic-bezier(.4,0,.2,1),opacity .4s`;st.style.left=(x-8)+'px';st.style.top=(y-8)+'px'};
    const tap=()=>{st.classList.remove('tap');void st.offsetWidth;st.classList.add('tap')};
    function lines(el){const S=scr.getBoundingClientRect(),k=S.width/412,rs=[...document.createRange?(()=>{const r=document.createRange();r.selectNodeContents(el);return r.getClientRects()})():[]];
      const out=[];rs.forEach(r=>{const y=(r.bottom-S.top)/k,x0=(r.left-S.left)/k,x1=(r.right-S.left)/k;const L=out.find(o=>Math.abs(o.y-y)<6);if(L){L.x0=Math.min(L.x0,x0);L.x1=Math.max(L.x1,x1)}else out.push({y,x0,x1})});return out.sort((a,b)=>a.y-b.y)}
    function trace(el,start){const L=lines(el);let t=start;L.forEach((l,i)=>{WT.push(setTimeout(()=>at(l.x0+4,l.y+2,i?380:700),t));t+=i?420:760;WT.push(setTimeout(()=>at(l.x1-2,l.y+2,Math.max(500,(l.x1-l.x0)*4.2)),t));t+=Math.max(560,(l.x1-l.x0)*4.2+80)});return t}
    /* iteration 26: one move per step: the stick goes to the top of that section and taps it */
    function point(n){WT.forEach(clearTimeout);WT=[];if(B[cur].id!=='why')return;sc.classList.add('stk');
      const el=n===0?$('#wFix'):n===1?$('#wEx'):$('#wTip');const L=n<2?lines(el):null;
      const [x,y]=n<2&&L&&L.length?[L[0].x0+28,L[0].y+2]:pt(el,.9,.85);
      WT.push(setTimeout(()=>at(x,y,650),180));WT.push(setTimeout(tap,860))}
    const _why24=whyStep;whyStep=function(n){_why24(n);setTimeout(()=>point(n),60)};
    HOOK.enter.push(b=>{if(b.id!=='why'){WT.forEach(clearTimeout);WT=[];sc.classList.remove('stk');return}const [x,y]=pt(bd,1,1);st.style.transition='none';st.style.left=(x+20)+'px';st.style.top=(y-40)+'px'})})();
'''

CSS += r'''
/* ===== iteration 25 · Today you learnt: the three folded cards are the same height ===== */
html body #screen .tyl2.v16 .pt.p3 .tx{position:relative}
html body #screen .tyl2.v16 .crd{position:absolute;top:0;right:0;margin:0!important;height:16px}
html body #screen .tyl2.v16 .crs{height:44px!important;margin-top:6px!important}
html body #screen .tyl2.v16 .pt .im.rc{height:80px!important;min-height:80px!important;align-self:start!important}
html body #screen .tyl2.v16 .pt .tx{min-height:80px;display:flex!important;flex-direction:column;justify-content:center}
'''

CSS += r'''
/* iteration 26 · no peg on top of the blackboard */
html body #screen .sc[data-sc=why] .board::after{display:none!important}
'''
