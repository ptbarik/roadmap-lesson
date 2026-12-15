# Revision 3 (all flows): illustrated quiz, new celebration art, a redesigned "Today you learnt",
# vertical Reading/Speaking/Listening, and voice notes that fit their pills.
def R(s,a,b,cnt=1):
    assert a in s,'MISSING '+a[:90];return s.replace(a,b,cnt)
CSS='''
/* ===== rev3 · quiz: the illustration spans the same width as the answers ===== */
.qimg{left:24px!important;top:152px!important;width:364px!important;height:205px!important;border-radius:20px!important;box-shadow:inset 0 0 0 1px #FFFFFF1F,0 24px 48px -28px #000!important}
.qimg::after{content:"";position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 0 0 1px #FFFFFF1A;pointer-events:none}
.qimg img{transition:opacity .35s,transform .6s var(--ease)}
.qs{top:372px!important;font-size:21px!important;line-height:29px!important}
.qopts{top:454px!important}
.qo{height:58px!important}
/* ===== rev3 · 3 in a row: Sarah cut out, standing in a soft violet glow on the page itself ===== */
.cglow{display:block!important;left:16px!important;top:150px!important;width:380px!important;height:400px!important;border-radius:50%;background:radial-gradient(ellipse at 50% 46%,#7A6CFF66 0%,#5A4FD833 38%,#6C63FF00 70%)!important;animation:cglo 3s ease-in-out infinite alternate}
@keyframes cglo{to{transform:scale(1.06);opacity:.85}}
.cheer{left:86px!important;top:92px!important;width:240px!important;height:472px!important;border-radius:0!important;overflow:visible!important;box-shadow:none!important}
.cheer img{object-fit:contain!important;filter:drop-shadow(0 0 1.5px #C9C3FF88) drop-shadow(0 22px 34px #000b)!important}
.sc[data-sc=streak3] .ttl3{top:576px!important}.sc[data-sc=streak3] .sub3{top:622px!important}
/* ===== rev3 · Reading / Speaking / Listening, stacked ===== */
.sk3{flex-direction:column;gap:14px;height:auto!important;top:350px!important}
.sk3 span{min-width:210px;text-align:center;padding:16px 28px;font-size:20px}
.sk3.hl span{transform:scale(.9)}
.sk3.hl span.k{transform:scale(1.18)}
.sk3s{top:610px!important;font-size:16px}
/* ===== rev3 · voice notes fit their pills ===== */
.vstk .vn{width:auto!important;padding-right:16px;gap:12px}
.vstk .vn .bars{flex:none}
.vstk .vn .dur{flex:none}
/* ===== rev3 · Today you learnt (v2: a visual recap) ===== */
.tyl2{position:absolute;left:20px;width:372px;top:128px}
.tyl2 .hd2{display:flex;align-items:flex-end;justify-content:space-between;height:150px;position:relative}
.tyl2 .kk{display:inline-flex;padding:5px 11px;border-radius:999px;background:#5BE3A61F;color:var(--mint);font:600 11px/14px var(--F);letter-spacing:.08em;text-transform:uppercase}
.tyl2 h2{margin:10px 0 6px;font:600 32px/38px var(--F);letter-spacing:-.02em}
.tyl2 .me{position:absolute;right:-2px;bottom:-16px;height:150px;filter:drop-shadow(0 0 1px #C9C3FF88) drop-shadow(0 16px 24px #000a);animation:hop 1.2s var(--spring) both}
.tyl2 .ln2{display:flex;align-items:center;gap:10px;margin:22px 0 18px;padding:12px 14px;border-radius:16px;background:#FFFFFF08;box-shadow:inset 0 0 0 1px #FFFFFF12;font:500 13px var(--F);color:var(--t2)}
.tyl2 .ln2 b{font:600 16px var(--F);color:#fff;margin-right:3px}.tyl2 .ln2 i{width:1px;height:18px;background:#FFFFFF1A}
.tyl2 .pt{display:flex;align-items:center;gap:14px;padding:10px 12px 10px 10px;margin-bottom:10px;border-radius:20px;background:linear-gradient(180deg,#1E2236,#171A2A);box-shadow:inset 0 1px 0 #FFFFFF14,inset 0 0 0 1px #FFFFFF0D,0 18px 36px -22px #000;opacity:0;transform:translateY(14px);transition:opacity .5s var(--d),transform .8s var(--spring) var(--d)}
.sc.on .tyl2 .pt{opacity:1;transform:none}
.tyl2 .im{position:relative;width:92px;height:72px;border-radius:14px;overflow:hidden;flex:none}
.tyl2 .im img{width:100%;height:100%;object-fit:cover}
.tyl2 .im em{position:absolute;left:6px;top:6px;width:20px;height:20px;border-radius:50%;background:#0D0B16CC;font:600 11px/20px var(--F);text-align:center;font-style:normal}
.tyl2 .tx{flex:1;display:flex;flex-direction:column;gap:3px;min-width:0}
.tyl2 small{font:600 10.5px/14px var(--F);letter-spacing:.08em;text-transform:uppercase;color:var(--t2)}
.tyl2 .tx b{font:600 16px/21px var(--F)}.tyl2 .tx span{font:400 13px/17px var(--F);color:var(--t2)}.tyl2 .tx u{text-decoration:none;color:var(--mint)}
.tyl2 .ok{width:26px;height:26px;border-radius:50%;background:#5BE3A626;display:grid;place-items:center;flex:none}
/* ===== rev3 · Today you learnt (v1, unused) ===== */
.tyl{position:absolute;left:24px;width:364px}
.tyl .kick{display:flex;justify-content:center}
.tyl .kick span{display:inline-flex;align-items:center;gap:8px;padding:6px 12px;border-radius:999px;background:#5BE3A61F;color:var(--mint);font:600 12px/16px var(--F);letter-spacing:.08em;text-transform:uppercase}
.tyl h2{margin:14px 0 6px;text-align:center;font:600 30px/36px var(--F);letter-spacing:-.02em}
.tyl .sub{text-align:center;font:400 15px/22px var(--F);color:var(--t2)}
.tst{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:26px}
.tst div{padding:18px 8px 16px;border-radius:18px;background:#FFFFFF0A;box-shadow:inset 0 0 0 1px #FFFFFF14;text-align:center;opacity:0;transform:translateY(10px);transition:opacity .5s var(--d),transform .7s var(--spring) var(--d)}
.sc.on .tst div{opacity:1;transform:none}
.tst b{display:block;font:600 24px/28px var(--F);letter-spacing:-.02em}.tst span{font:500 12px/16px var(--F);color:var(--t2)}
.tst div:nth-child(1) b{color:#C9C3FF}.tst div:nth-child(2) b{color:#FFD46B}.tst div:nth-child(3) b{color:var(--mint)}
.ttl2{margin-top:16px;padding:6px 18px 6px 16px;border-radius:24px;background-image:linear-gradient(180deg,#1C1930,#15131F);box-shadow:inset 0 0 0 1px #FFFFFF14}
.trow{position:relative;display:flex;gap:14px;padding:18px 0;opacity:0;transform:translateX(-10px);transition:opacity .5s var(--d),transform .7s var(--ease) var(--d)}
.sc.on .trow{opacity:1;transform:none}
.trow+.trow{border-top:1px solid #FFFFFF0D}
.trow .nd{position:relative;flex:none;width:28px;display:flex;justify-content:center}
.trow .nd i{width:26px;height:26px;border-radius:50%;background:#5BE3A626;display:grid;place-items:center;margin-top:2px}
.trow .tx{flex:1;display:flex;flex-direction:column;gap:6px}
.trow small{font:600 11px/14px var(--F);letter-spacing:.08em;text-transform:uppercase;color:var(--t2)}
.trow b{font:600 17px/22px var(--F)}
.trow .ch{display:flex;flex-wrap:wrap;gap:6px}
.trow .ch span{padding:4px 10px;border-radius:999px;background:#FFFFFF0D;box-shadow:inset 0 0 0 1px #FFFFFF1A;font:500 13px/18px var(--F);color:#D9D6E8}
.trow .ch span.y{background:#5BE3A614;box-shadow:inset 0 0 0 1px #5BE3A655;color:var(--mint)}
/* ===== rev3 · card surface from the Call Jobs artifact: --card gradient, a fine top highlight, no border ===== */
body .card,body .glass,body .sumx,body .fixs,body .note,body .scn2,body .jrow2,body .lc,body .tyl2 .pt,body .board,body #qsheet,body .ttl2,body .prc,body .pw,body .qrev,body .lt,body .week,body .hd2c,body .hex,body #exc{
  background:linear-gradient(180deg,#1E2236 0%,#171A2A 100%)!important;border-color:transparent!important;
  box-shadow:inset 0 1px 0 #FFFFFF12,0 24px 48px -26px #000C!important;-webkit-backdrop-filter:none;backdrop-filter:none}
body.rec #exc{box-shadow:inset 0 0 0 1.5px #8B84FF,inset 0 1px 0 #FFFFFF12,0 0 40px #8B84FF22!important}
body.success #exc{box-shadow:inset 0 0 0 1.5px var(--mint),inset 0 1px 0 #FFFFFF12,0 0 40px #5BE3A622!important}
body #sheet{background:linear-gradient(180deg,#1E2236 0%,#171A2A 100%)!important;box-shadow:inset 0 1px 0 #FFFFFF12!important}
body .qo:not(.right):not(.wrong):not(.sel){background:linear-gradient(180deg,#1E2236 0%,#171A2A 100%)!important;box-shadow:inset 0 1px 0 #FFFFFF12!important;border-color:transparent!important}
/* the navigation bar is the artifact's .nbar: same card surface, radius 24 */
body #player{background:linear-gradient(180deg,#1E2236 0%,#171A2A 100%)!important;border:0!important;border-radius:24px!important;box-shadow:inset 0 1px 0 #FFFFFF14,0 12px 32px #00000073!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
#player button:focus,#player button:focus-visible{outline:none!important}
/* translate on: a calm violet state, the language badge tucked on the corner */
body.hion #pT{background:#8B84FF2E!important;color:#C9BDFF}
body.hion #pT svg{color:#C9BDFF}
#pT .hb{right:-3px!important;top:-3px!important;min-width:18px!important;height:18px!important;border-radius:9px!important;box-shadow:0 0 0 2px #1A1D2F;font:600 10px/18px var(--F)!important;color:#fff;text-align:center}
/* English reads easier with 2px more between words; Hindi keeps its natural spacing */
body{word-spacing:2px}
.cap.hi,.bt.hi{word-spacing:0}
.cap.hi small,.bt.hi small{word-spacing:2px}
/* Sarah's words are medium, not semibold */
body .cap,body .bt,body.reel .bt{font-weight:500!important}
body .cap em,body .bt em{font-weight:500!important}

/* ===== rev3 · bookmark a sentence: a glass pill flies into a small book beside the mic, the book opens, counts, closes, then leaves ===== */
#pocket2{position:absolute;z-index:14;width:52px;height:52px;border-radius:50%;background:#FFFFFF1A;-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);box-shadow:inset 0 1px 0 #FFFFFF1F,0 10px 24px #00000052;display:grid;place-items:center;opacity:0;transform:scale(.4);pointer-events:none;transition:opacity .3s var(--eio),transform .5s cubic-bezier(.2,.9,.3,1.5)}
#pocket2.in{opacity:1;transform:scale(1)}
#pocket2 .pk-bk{grid-area:1/1;position:relative;width:32px;height:22px;perspective:170px;transform:translateX(-8px)}
#pocket2 .pk-lf{position:absolute;left:16px;top:1px;width:15px;height:20px;box-sizing:border-box}
#pocket2 .pk-pr,#pocket2 .pk-fb{border:1.8px solid #F5F4FA}
#pocket2 .pk-pr{border-left-width:.9px;border-radius:1px 3.5px 3.5px 1px;opacity:0}
#pocket2 .pk-cv{transform-origin:0 50%;transform-style:preserve-3d}
#pocket2 .pk-cv b{position:absolute;inset:0;box-sizing:border-box;backface-visibility:hidden;-webkit-backface-visibility:hidden}
#pocket2 .pk-ff{background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 15 20' fill='none' stroke='%23F5F4FA' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M.9 16.8V3.1A2.2 2.2 0 0 1 3.1.9H11.5A2.6 2.6 0 0 1 14.1 3.5V16.5A2.6 2.6 0 0 1 11.5 19.1H3.2A2.28 2.28 0 0 1 3.2 14.54H14.1'/%3E%3Cpath d='M4.7 5.3H10M4.7 8.7H8' stroke-width='1.6'/%3E%3C/svg%3E") 50% 50%/100% 100% no-repeat}
#pocket2 .pk-fb{transform:rotateY(180deg);border-right-width:.9px;border-radius:3.5px 1px 1px 3.5px}
#pocket2 .pk-pr::before,#pocket2 .pk-pr::after,#pocket2 .pk-fb::before,#pocket2 .pk-fb::after{content:"";position:absolute;height:1.6px;border-radius:1px;background:#F5F4FA;left:50%;margin-left:-3px;width:6px}
#pocket2 .pk-pr::before,#pocket2 .pk-fb::before{top:3.6px}#pocket2 .pk-pr::after,#pocket2 .pk-fb::after{top:7.2px}
#pk-count{position:absolute;right:-3px;top:-3px;min-width:18px;height:18px;padding:0 5px;box-sizing:border-box;border-radius:9px;background:#A8A1FF;color:#140F3A;font:600 11px/18px var(--F);text-align:center;opacity:0}
#pk-count.tick{opacity:1;animation:pktick .45s cubic-bezier(.2,.9,.3,1.7)}@keyframes pktick{from{transform:scale(.3)}}
.pk-ghost{position:absolute;z-index:15;height:36px;padding:0 14px 0 12px;display:inline-flex;align-items:center;gap:6px;border-radius:999px;color:#F5F4FA;background:#FFFFFF1A;-webkit-backdrop-filter:blur(14px) saturate(1.4);backdrop-filter:blur(14px) saturate(1.4);box-shadow:0 10px 24px #00000052;font:500 13px/16px var(--F);white-space:nowrap;pointer-events:none;will-change:transform}
.pk-ghost::before{content:"";position:absolute;inset:0;border-radius:inherit;padding:1px;pointer-events:none;background:linear-gradient(135deg,#ffffff8c 0%,#ffffff1a 42%,#ffffff0f 60%,#A8A1FF99 100%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0)}
.pk-ghost svg{width:14px;height:16px;flex-shrink:0}
#exBm.on{background:#8B84FF!important}#exBm.on path{fill:#fff}

/* ===== rev3 · speak prompt: one instruction above the mic, a separate quiet skip button below ===== */
html body #mic{top:744px!important}
html body #tts2{top:696px!important;font:500 15px/20px var(--F)!important;color:#F5F4FA!important;letter-spacing:0}
html body #cant{left:50%!important;right:auto!important;top:862px!important;transform:translateX(-50%);display:inline-flex;align-items:center;gap:6px;height:34px;padding:0 14px 0 12px;border-radius:999px;
  background:#FFFFFF0F;box-shadow:inset 0 0 0 1px #FFFFFF14;font:500 13px/16px var(--F)!important;color:#A29EB8!important;white-space:nowrap;cursor:pointer}
html body #cant svg{width:14px;height:14px;flex-shrink:0}
html body #cant:active{background:#FFFFFF1A}

/* ===== rev3 · reading card sits closer to Sarah's line, with room above the mic ===== */
html body #exc{top:372px!important}
/* Step inside's "Your turn" tag only pops in once it's actually your turn */
html body #exc::before{content:"Your turn";position:absolute;left:20px;right:auto;top:-12px;padding:4px 10px;border-radius:999px;background:var(--mint);color:#062014;font:700 11px/14px var(--F);letter-spacing:.06em;text-transform:uppercase;z-index:2;
  opacity:0;transform:translateY(6px) scale(.8);transform-origin:0 50%;transition:opacity .3s var(--eio),transform .5s var(--spring)}
html body.wait:not(.rec):not(.success) #exc::before{opacity:1;transform:none}
/* sound picker in the side panel */
#sndW{margin-top:1.4vh}#sndW .gl{font:500 min(1.3vh,11px) var(--F);letter-spacing:.08em;text-transform:uppercase;color:#777;margin-bottom:.8vh}
#sndW .gl:not(:first-child){margin-top:1.2vh}.sndSw{display:flex;flex-wrap:wrap;gap:6px}.sndSw button{cursor:pointer;font:500 min(1.4vh,12px) var(--F);color:#9a9a9a;padding:4px 8px;border-radius:6px;outline:1px solid #ffffff22;background:none;border:0}
.sndSw button.cur{background:var(--v);color:#fff;outline:0}

/* caption card centring (value set in JS) */
#bubble .spk,#bubble .bt{translate:0 var(--cy,0px);transition:translate .35s var(--eio)}

/* Lisa's ring is yellow in both flows (her text accents stay mint) */
html body[data-coach=lisa] #rt,html body[data-coach=lisa] #rp{stroke:#FFC96E!important}
html body[data-coach=lisa] #sarah .ph{box-shadow:0 0 0 2px #161828,0 0 20px #FFC96E55!important}
/* the day counter: 1/3 sits on one baseline */
.bnum .f{align-items:baseline!important}
.bnum .n{display:inline-grid!important;width:auto!important;min-width:38px;height:auto!important}
.bnum .n i{position:static!important;grid-area:1/1}
.bnum .f small{font:600 40px/1 var(--F)!important;letter-spacing:-.02em;margin-left:3px!important}
/* headline words in the Paper style: violet gradient with a soft glow */
.shw h4,.pwd{background-image:linear-gradient(90deg,#6C63FF 0%,#A8A1FF 100%)!important;-webkit-background-clip:text!important;background-clip:text!important;color:transparent!important;filter:drop-shadow(0 0 5px #A8A1FF4D)}
/* ===== rev3 · Sarah's clean lesson videos inside the circle ===== */
#v{width:100%!important;height:100%!important;object-fit:cover;object-position:50% 30%;transform:none!important}
/* ===== rev3 · "You do most of the talking" lines up with Sarah's bubble ===== */
.youtalk{justify-content:flex-start!important;left:24px!important;right:auto!important}
/* ===== rev3 · tap-the-word: Sarah's own subtitle line, with the word inline ===== */
#word{display:none!important}
.sc[data-sc=word] #wcard{display:none!important}
#caps{pointer-events:none}#caps .cap.on em.tapw{pointer-events:auto;cursor:pointer}
.cap em.tapw{position:relative;display:inline-block;border-radius:10px;padding:0 8px;margin:0 -2px;transition:all .5s var(--ease)}
body.lit .cap em.tapw,body[data-b=sheet] .cap em.tapw{background:#FFD46B26;box-shadow:inset 0 0 0 1.5px #FFD46B,0 0 26px #FFD46B44;color:#FFF3D6!important}
body.lit .cap em.tapw *{color:#FFF3D6!important}
.cap em.tapw::after{content:"";position:absolute;inset:-6px;border-radius:14px;border:2px solid #FFD46B88;opacity:0;pointer-events:none}
body.lit.wait .cap em.tapw::after{animation:ping 1.6s ease-out infinite}
#wcard{height:auto!important;padding:22px 24px 26px}
#wcard>.eb2{position:static!important;display:block;margin-bottom:12px}
.wsub{font:500 22px/36px var(--F);color:#E4E1F2;text-wrap:pretty}
.wsub .sw{border-bottom:1.5px dotted #FFFFFF40;transition:color .5s,border-color .5s}
.wsub .wk{position:relative;display:inline-block;line-height:30px;padding:0 6px;margin:0 -2px;border-radius:9px;border-bottom:1.5px dotted #FFFFFF40;cursor:pointer;transition:all .5s var(--ease)}
body.lit .wsub .sw,body[data-b=sheet] .wsub .sw{color:#6E6A88;border-color:#FFFFFF14}
body.lit .wsub .wk,body[data-b=sheet] .wsub .wk{background:#FFD46B26;box-shadow:inset 0 0 0 1.5px #FFD46B,0 0 26px #FFD46B44;color:#FFF3D6;border-bottom-color:transparent;font-weight:600}
.wsub .wk::after{content:"";position:absolute;inset:-7px;border-radius:14px;border:2px solid #FFD46B88;opacity:0;pointer-events:none}
body.lit.wait .wsub .wk::after{animation:ping 1.6s ease-out infinite}
'''
LEARNT='''      <div class="tyl2">
        <div class="hd2"><div><div class="kk">Day 1 · complete</div><h2>Today you learnt</h2></div></div>
        <div class="ln2"><span><b>12</b> phrases spoken</span><i></i><span><b>94%</b> best word</span><i></i><span><b>4/5</b> grammar</span></div>
        <div class="pt" style="--d:.2s"><div class="im"><img src="assets/d1/n1.jpg" alt=""><em>1</em></div><div class="tx"><small>Introduction</small><b>Met your coaches</b><span>Sarah, John &amp; Lisa · said your name</span></div><i class="ok">CK</i></div>
        <div class="pt" style="--d:.38s"><div class="im"><img src="assets/d1/n3.jpg" alt=""><em>2</em></div><div class="tx"><small>Pronunciation</small><b>fluent · speaker · practice</b><span>Best score 94% on “fluent”</span></div><i class="ok">CK</i></div>
        <div class="pt" style="--d:.56s"><div class="im"><img src="assets/d1/n2.jpg" alt=""><em>3</em></div><div class="tx"><small>Grammar</small><b>will + base verb</b><span>“I will <u>become</u> fluent”</span></div><i class="ok">CK</i></div>
      </div>
'''
CK='<svg width="14" height="14" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#5BE3A6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
JS=r'''
/* ===== rev3 · quiz illustrations ===== */
['n1','n2','n3','n4','n5'].forEach((k,i)=>{if(QZ[i])QZ[i].img=k});
/* tap-the-word: the subtitle line comes back with "confidence" inline */
(function(){const wc=document.querySelector('#wcard');if(!wc)return;wc.querySelectorAll('.sline2').forEach(e=>e.remove());
  const t='I will help you build the {confidence} and fluency to speak English naturally.';
  const p=document.createElement('p');p.className='wsub';p.innerHTML=t.split(' ').map(w=>w==='{confidence}'?'<span class="wk" id="wInline">confidence</span>':`<span class="sw">${w}</span>`).join(' ');
  wc.appendChild(p);document.querySelector('#wInline').onclick=e=>{e.stopPropagation();document.querySelector('#word').click()};
  const eb=wc.querySelector('.eb2');if(eb)eb.textContent='Tap any word you don\u2019t know'})();
HOOK.tick.push(()=>{const b=B[cur];if(!b||b.id!=='word')return;
  let w=document.querySelector('#caps .cap.on em.tapw');
  if(!w){const e=[...document.querySelectorAll('#caps .cap.on em')].find(e=>/confidence/i.test(e.textContent));if(e){e.classList.add('tapw');e.onclick=ev=>{ev.stopPropagation();document.querySelector('#word').click()};w=e}}
  const h=document.querySelector('#hW');if(!w){h.style.opacity=0;return}h.style.opacity='';
  const S=document.querySelector('#screen').getBoundingClientRect(),r=w.getBoundingClientRect(),k=S.width/412;
  h.style.left=((r.left-S.left)/k+r.width/k*.55).toFixed(1)+'px';h.style.top=((r.top-S.top)/k+r.height/k*.45).toFixed(1)+'px'});
(function(){const im=document.querySelector('.cheer img');if(im)im.src='assets/d1/cel_b_cut.png'})();

/* bookmark: same timeline and easing as the Call Jobs notes pocket. Pill 0-950ms, cover opens 260-880, count ticks at 950, held to 1650, closes 1650-2270, then the book leaves */
(function(){const scr=document.querySelector('#screen'),bm=document.querySelector('#exBm');if(!scr||!bm)return;
  scr.insertAdjacentHTML('beforeend','<div id="pocket2" aria-hidden="true"><span class="pk-bk"><i class="pk-lf pk-pr"></i><i class="pk-lf pk-cv"><b class="pk-ff"></b><b class="pk-fb"></b></i></span><span id="pk-count">1</span></div>');
  const pk=document.querySelector('#pocket2'),bk=pk.querySelector('.pk-bk'),cv=pk.querySelector('.pk-cv'),pr=pk.querySelector('.pk-pr'),cnt=pk.querySelector('#pk-count');let saved=0,run=0;
  const E3=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,c01=(x,a,b)=>Math.max(0,Math.min(1,(x-a)/(b-a))),L=(a,b,u)=>a+(b-a)*u;
  const P=e=>{const S=scr.getBoundingClientRect(),r=e.getBoundingClientRect(),k=S.width/412;return{x:(r.left-S.left)/k,y:(r.top-S.top)/k,w:r.width/k,h:r.height/k}};
  function place(){const m=document.querySelector('#mic');let x=270,y=790;if(m&&getComputedStyle(m).opacity>.5){const r=P(m);x=r.x+r.w+20;y=r.y+r.h/2-26}pk.style.left=x+'px';pk.style.top=y+'px'}
  function book(t){const open=E3(c01(t,260,880))-E3(c01(t,1650,2270));bk.style.transform=`translateX(${-8*(1-open)}px)`;cv.style.transform=`rotateY(${-180*open}deg)`;pr.style.opacity=c01(open,.3,.7);pk.style.background=open>.05?'#FFFFFF26':''}
  function save(){const id=++run;place();pk.classList.add('in');saved++;cnt.textContent=saved;cnt.classList.remove('tick');
    const f=P(bm),tg=P(pk),g=document.createElement('div');g.className='pk-ghost';
    g.innerHTML='<svg viewBox="0 0 14 16"><path d="M2 1.5h10v13L7 11l-5 3.5z" fill="#A8A1FF"/></svg>Sentence saved';scr.appendChild(g);
    g.style.left=(f.x+f.w/2-g.offsetWidth/2)+'px';g.style.top=(f.y+f.h/2-18)+'px';
    const dx=tg.x+tg.w/2-(f.x+f.w/2),dy=tg.y+tg.h/2-(f.y+f.h/2),t0=performance.now();let ticked=false;
    (function fr(now){if(id!==run){g.remove();return}const t=now-t0,p=E3(c01(t,0,950));let px,py,ps,po;
      if(p<.28){const u=p/.28;px=0;py=L(0,-20,u);ps=L(.9,1.12,u);po=u}else{const u=(p-.28)/.72;px=L(0,dx,u);py=L(-20,dy,u);ps=L(1.12,.3,u);po=L(1,.3,u)}
      if(t>=950){po=0;if(!ticked){ticked=true;void cnt.offsetWidth;cnt.classList.add('tick')}}
      g.style.transform=`translate(${px}px,${py}px) scale(${ps})`;g.style.opacity=po;book(t);
      if(t<2300)requestAnimationFrame(fr);else{g.remove();setTimeout(()=>{if(id===run){pk.classList.remove('in');cnt.classList.remove('tick')}},450)}})(t0)}
  bm.onclick=e=>{e.stopPropagation();const on=!bm.classList.contains('on');bm.classList.toggle('on',on);if(on)save()};
})();

/* "Can't speak now" reads as a skip action, not a second instruction */
(function(){const c=document.querySelector('#cant');if(c)c.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="#A29EB8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 6l7 6-7 6M13 6l7 6-7 6"/></svg>Can\u2019t speak now? Skip'})();

/* sounds: three options each for the celebration, a right answer and a wrong answer, picked in the side panel */
(function(){const OPT={cel:{label:'Celebration sound',def:'chime',o:{chime:'Chime',fanfare:'Fanfare',sparkle:'Sparkle'},f:k=>'cel_'+k},
    ok:{label:'Correct answer',def:'bright',o:{bright:'Bright',pop:'Pop',sparkle:'Sparkle'},f:k=>'ok_'+k},
    no:{label:'Wrong answer',def:'buzz',o:{buzz:'Buzz',thud:'Thud',down:'Low notes'},f:k=>'no_'+k}};
  const pick={};Object.keys(OPT).forEach(g=>{const v=localStorage.getItem('snd_'+g);pick[g]=OPT[g].o[v]?v:OPT[g].def});
  const A={};const load=k=>{if(!A[k]){A[k]=new Audio(`assets/sfx/${k}.m4a`);A[k].preload='auto'}return A[k]};
  const play=(k,vol=1)=>{const a=load(k);a.volume=vol;try{a.currentTime=0;a.play().catch(()=>{})}catch(e){}};
  const snd=(g,vol)=>play(OPT[g].f(pick[g]),vol);
  Object.values(OPT).forEach(G=>Object.keys(G.o).forEach(k=>load(G.f(k))));
  if(typeof SFX!=='undefined'){SFX.celebrate={play:()=>{snd('cel');return Promise.resolve()},pause(){},set currentTime(x){}}}
  window.celebrate=()=>snd('cel');
  HOOK.enter.push(b=>{if(b.id==='bookend')setTimeout(()=>snd('cel'),350)});
  const g=document.querySelector('#goals');
  if(g){g.insertAdjacentHTML('afterend','<div id="sndW">'+Object.entries(OPT).map(([gk,G])=>`<div class="gl">${G.label}</div><div class="gb sndSw" data-g="${gk}">${Object.entries(G.o).map(([k,n])=>`<button data-s="${k}" class="${k===pick[gk]?'cur':''}">${n}</button>`).join('')}</div>`).join('')+'</div>');
    document.querySelectorAll('.sndSw button').forEach(b=>b.onclick=e=>{e.stopPropagation();const gk=b.parentElement.dataset.g;pick[gk]=b.dataset.s;localStorage.setItem('snd_'+gk,pick[gk]);
      b.parentElement.querySelectorAll('button').forEach(x=>x.classList.toggle('cur',x===b));snd(gk,gk==='cel'?1:.85)})}
  const qb=document.querySelector('#qBtn');if(qb){let pre=true;
    qb.addEventListener('click',()=>{pre=QS.lock},true);
    qb.addEventListener('click',()=>{if(pre||!QS.lock)return;setTimeout(()=>{if(document.querySelector('#qO .qo.right'))snd('ok',.85);else if(document.querySelector('#qO .qo.wrong'))snd('no',.8)},30)})}
})();

/* the exercise card sits evenly between Sarah's caption (its final one-line state) and "Tap to speak" */
(function(){const place=()=>{const e=document.querySelector('#exc');if(!e||!body.classList.contains('ex'))return;const h=e.offsetHeight,top=312,bot=696;
  e.style.setProperty('top',Math.round(top+Math.max(16,(bot-top-h)/2))+'px','important')};
  HOOK.enter.push(()=>requestAnimationFrame(()=>requestAnimationFrame(place)))})();

/* the top caption card (Dock · top): Sarah's name and line sit centred in the card, whatever the line length; translation makes the block taller, so it simply moves up */
(function(){let last='';HOOK.tick.push(()=>{const B=document.querySelector('#bubble');if(!B||body.dataset.lay!=='e'||!body.classList.contains('bub')){if(last){last='';B&&B.style.removeProperty('--cy')}return}
  const t=B.querySelector('.bt.on'),sp=B.querySelector('.spk');if(!t||!sp)return;
  const H=B.offsetHeight,top=sp.offsetTop,blk=(t.offsetTop+t.offsetHeight)-top,dy=Math.max(0,Math.round((H-blk)/2-top));
  const k=dy+'';if(k!==last){last=k;B.style.setProperty('--cy',dy+'px')}})})();
/* translations keep the highlighted words: the matching Hindi words get the same highlight */
const HIEM={'नमस्ते! मैं सारा हूँ, आपकी इंग्लिश कोच।':['सारा'],'मैं आपका आत्मविश्वास बढ़ाने में मदद करूँगी':['आत्मविश्वास'],'और सहजता से इंग्लिश बोलने में भी।':['सहजता'],
 'कुछ हफ़्तों के अभ्यास से,':['कुछ हफ़्तों'],'आप लोगों को हैरान करने लगेंगे':['लोगों को हैरान'],'कि आप काम पर कितना अच्छा बोलते हैं':['काम पर'],'और अपनी निजी ज़िंदगी में भी।':['निजी ज़िंदगी'],
 'अगर आपको मेरी बात समझने में मदद चाहिए,':['समझने'],'बस यहाँ अनुवाद आइकन पर टैप करें।':['अनुवाद'],'है बोलना।':['बोलना'],'यह ऐप आपको खूब बोलने में मदद करता है,':['खूब बोलने'],
 'और इसी तरह हम साथ मिलकर निपुण बनेंगे।':['साथ मिलकर निपुण'],'चलिए, कुछ आसान से शुरू करते हैं, जैसे अपना नाम बताना':['आसान'],'जैसे मैं कहती हूँ, मेरा नाम सारा है':['मेरा नाम सारा है'],
 'बहुत बढ़िया! आपने ऐप में अपना पहला वाक्य बोल दिया।':['पहला वाक्य'],'अगर आपको किसी शब्द का मतलब नहीं पता,':['मतलब'],'तो उस पर टैप करके मतलब देखें।':['टैप करके'],
 'अब "confidence" शब्द पर टैप करके उसका मतलब देखें।':['"confidence"'],'बढ़िया! आप इसे बाद के लिए अपनी डिक्शनरी में सेव भी कर सकते हैं।':['अपनी डिक्शनरी'],'अब मैं आपको टीम से मिलवाती हूँ':['टीम'],
 'नमस्ते, मैं जॉन हूँ। मैं आपका वोकैब और रोलप्ले कोच रहूँगा।':['जॉन','वोकैब','रोलप्ले'],'और हम आपको रोज़ की असली परिस्थितियों को संभालना सिखाएँगे।':['रोज़ की असली परिस्थितियों'],
 'चाहे काम हो, मीटिंग हो या दोस्तों के साथ।':['काम','मीटिंग','दोस्तों के साथ'],'नमस्ते, मैं लीसा हूँ।':['लीसा'],'मैं आपकी ग्रामर कोच रहूँगी और वाक्य समझने में मदद करूँगी':['ग्रामर'],
 'और बोलते समय उन्हें सही तरह इस्तेमाल करना सिखाऊँगी।':['सही तरह'],'देखिए, यहाँ पूरी टीम है जो आप पर विश्वास करती है।':['पूरी टीम'],'हम मिलकर आपको आपके इंग्लिश लक्ष्यों तक जल्दी पहुँचाएँगे।':['हम मिलकर'],
 'चलिए, आपकी अपनी सीखने की यात्रा बनाकर यह लेसन पूरा करते हैं।':['सीखने की यात्रा'],'इसके लिए आपको तीन वाक्य पढ़ने होंगे':['तीन वाक्य'],'जिनसे मैं आपका इंग्लिश स्तर समझ पाऊँगी।':['इंग्लिश स्तर'],
 'यह तो कमाल था!':['कमाल'],'आपने अपना पहला Stimuler लेसन पूरा कर लिया।':['पहला Stimuler लेसन'],'आगे, मैं आपको कुछ मज़ेदार एक्सरसाइज़ दूँगी':['मज़ेदार एक्सरसाइज़'],'हम आपकी अपनी सीखने की यात्रा बनाएँगे।':['सीखने की यात्रा']};
if(typeof render==='function'){const _render=render;render=function(c,hi,mode){const h=_render(c,hi,mode);if(!hi||!h||!c||!HIEM[c[1]])return h;
  const k=h.indexOf('<small>');let main=k<0?h:h.slice(0,k);const rest=k<0?'':h.slice(k);
  HIEM[c[1]].forEach(w=>{main=main.replace(w,'<em>'+w+'</em>')});return main+rest}}
'''
def apply(s):
    s=R(s,"</style>",CSS+"</style>")
    i=s.index('    <div class="sc" data-sc="learnt">');i=s.index('\n',i)+1;j=s.index('      <button class="cta3 gold" id="ltGo">',i)
    s=s[:i]+LEARNT.replace('CK',CK)+s[j:]
    import re
    s=R(s,"{id:'word',n:'Tap the word',t:66.9,s:'corner',","{id:'word',n:'Tap the word',t:66.9,s:'full',")
    s=R(s,'<video id="v" src="assets/lesson2.mp4" playsinline preload="auto"></video>','<video id="v" src="assets/lesson3c.mp4" playsinline preload="auto"></video>')
    s=re.sub(r'function setCrop\(c\)\{[^\n]*\}','function setCrop(c){}',s,count=1)
    s=re.sub(r'const COVER=\[[^\n]*\];','const COVER=[];',s,count=1)
    s=R(s,'<img id="qImg" src="assets/d1/q1.jpg" alt="">','<img id="qImg" src="assets/d1/n1.jpg" alt="">')
    s=R(s,"/* ---------- Build ---------- */",JS+"/* ---------- Build ---------- */")
    # Final challenge target: the arrow's tail is real fletching, two mirrored vanes and a nock along the shaft
    s=s.replace('<line x1="52" y1="52" x2="92" y2="12" stroke="#EDE9F8" stroke-width="4" stroke-linecap="round"/><path d="M84 12l6-12 4 8z M92 20l12-6-8-4z" fill="#5BE3A6"/><path d="M86 10l8-8 2 4zM94 18l8-8 0 4z" fill="#3FC48C"/>',
      '<g transform="translate(52 52) rotate(-45)"><path d="M33 -2.2 L43 -13 L58 -13 L50 -2.2 Z" fill="#5BE3A6"/><path d="M33 2.2 L43 13 L58 13 L50 2.2 Z" fill="#3FC48C"/><line x1="0" y1="0" x2="57" y2="0" stroke="#EDE9F8" stroke-width="4" stroke-linecap="round"/><rect x="54" y="-3.2" width="6" height="6.4" rx="2" fill="#B9B3D6"/></g>')
    return s
