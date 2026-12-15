# Step inside v3: real videos, no call screen, no progress bar.
# Sarah is a cut-out only when a photo is behind her; otherwise she sits in a circle. Two versions: Sarah below / Sarah on top.
import re
def R(s,a,b,cnt=1):
    assert a in s,'MISSING '+a[:90];return s.replace(a,b,cnt)
def apply(s,ver):
    s=re.sub(r'<video id="v" src="[^"]*" playsinline preload="auto"></video>','<video id="v" playsinline preload="auto"></video>',s,count=1)

    s=re.sub(r'<div class="over" id="start">.*?</div>\n','<div class="over" id="start" style="display:none"><button id="play"></button></div>\n<button id="snd">🔊 Tap for sound</button>\n',s,count=1,flags=re.S)
    top=ver=='top'
    CSS=f'''
/* ===== Step inside v3 · {'Sarah on top' if top else 'Sarah below'} ===== */
#chap{{display:none!important}}
/* the photo stops 1px short of the screen edge, so the rounded, scaled frame never shows a sliver of it */
#scn{{inset:1px!important;border-radius:inherit}}
#scn .si.on{{animation:kb2 16s ease-in-out infinite alternate!important}}
@keyframes kb2{{0%{{transform:scale(1.04)}}100%{{transform:scale(1.12) translate(-1%,-1%)}}}}
#v{{width:100%!important;height:100%!important;object-fit:cover;transform:none!important}}
#snd{{position:absolute;left:50%;top:104px;transform:translateX(-50%);z-index:40;padding:9px 16px;border-radius:999px;background:#F5F4FA;color:#0D0B16;font:600 14px var(--F);box-shadow:0 10px 30px -8px #000;display:none}}
body.muted #snd{{display:block}}
/* a clean studio where there is no photo */
#scn{{background:none}}
.glo{{display:block!important}}
#scn .scrim{{opacity:0;transition:opacity .8s var(--eio),background 1s}}body.hasbg #scn .scrim{{opacity:1}}
#scn .si[data-k=room]{{display:none}}
body[data-s=full] #scn .si.on,body[data-s=top] #scn .si.on,body.app #scn .si.on,body.bk #scn .si.on{{opacity:0}}
#scn .si{{transition:opacity 1.3s var(--eio),filter 1s var(--eio)}}
body[data-s=full] #scn .scrim,body[data-s=top] #scn .scrim{{background:linear-gradient(180deg,#0D0B1666 0%,#0D0B1600 26%,#0D0B1600 66%,#0D0B16D9 100%)!important}}
/* Sarah in a circle: she is cut out of her office and sits on a soft violet disc */
/* in a circle Sarah looks exactly as in the baseline: her own video, her own room */
#v2{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 30%;transition:opacity .3s var(--eio);z-index:1}}
body.img[data-s=corner] #v2{{opacity:0}}
#sarah,#sarah .ph{{transition:transform var(--move) var(--ease),opacity .35s var(--eio)}}
#sarah .ph{{transition:border-radius .5s var(--ease),box-shadow .5s,filter .5s}}
#sarah.swap{{opacity:0!important}}
/* Sarah over a photo: no circle, she stands in the picture and fades out at the chest */
body.img[data-s=corner] #sarah svg{{display:none}}
body.img[data-s=corner] #sarah .ph{{background:none!important;border-radius:0;overflow:visible;left:0;top:0;width:280px;height:280px;box-shadow:none;filter:drop-shadow(0 16px 30px #0009);-webkit-mask-image:linear-gradient(180deg,#000 0%,#000 62%,transparent 94%);mask-image:linear-gradient(180deg,#000 0%,#000 62%,transparent 94%)}}
/* caption: one glass bubble beside her */
body[data-s=corner] #bubble{{padding:14px 16px;border-radius:22px;background:#120F22D1;-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);box-shadow:inset 0 0 0 1px #FFFFFF24,0 20px 40px -16px #000}}
body[data-s=corner] .bt{{left:16px;right:16px;top:14px;text-align:left;font-size:18px;line-height:25px;text-shadow:none}}
body[data-s=corner] .bt.hi{{font-size:17px;line-height:26px}}
body[data-s=corner] .bt small{{font-size:14px;line-height:19px}}
/* ===== v3.1 · caption card: the same card as "You said" ===== */
body[data-s=corner] #bubble{{background:linear-gradient(135deg,#2B2744F5,#1A1730F5)!important;box-shadow:inset 0 0 0 1.5px #8B84FF,0 22px 44px -18px #000!important;-webkit-backdrop-filter:none;backdrop-filter:none;padding:0!important}}
body[data-s=corner] #bubble .spk{{display:block;position:absolute;left:18px;top:14px;font:600 11px/14px var(--F);letter-spacing:.1em;text-transform:uppercase;color:#A29EB8}}
body[data-coach=john] #bubble .spk{{color:#8EC5FF}}body[data-coach=lisa] #bubble .spk{{color:var(--mint)}}
body[data-s=corner] .bt{{left:18px!important;right:18px!important;top:36px!important;font:600 18px/25px var(--F)!important;color:#fff!important}}
body[data-s=corner] .bt.hi{{font-size:17px!important;line-height:26px!important}}
body[data-s=corner] .bt em{{color:#FFE08A}}
/* the scene ends in a solid, full-width dark base under Sarah and the controls */
body.hasbg #scn .scrim{{background:linear-gradient(180deg,#0D0B16CC 0%,#0D0B1600 18%,#0D0B1600 46%,#0D0B16C7 68%,#0D0B16F7 82%,#0D0B16 100%)!important}}
#scn .si{{inset:-6%!important;width:112%!important;height:112%!important}}
#bubble{{transition:opacity .45s var(--eio),transform .9s var(--ease),height .45s var(--ease),top .8s var(--ease),bottom .8s var(--ease)}}
'''
    if not top:
        CSS+='''
body[data-s=corner] #bubble{top:auto;transform-origin:0 100%}
body[data-s=corner]:not(.img) #bubble{left:136px;width:252px;bottom:146px;border-radius:22px 22px 22px 6px}
body.img[data-s=corner] #bubble{left:178px;width:218px;bottom:318px;border-radius:22px 22px 22px 6px}
body.showhand[data-s=corner]:not(.img) #bubble{bottom:190px}
/* translate tip: the language chips get their own space, high up */
.sc[data-sc=tip] .langw{top:330px!important}
'''
    else:
        CSS+='''
body[data-s=corner] #bubble{bottom:auto;transform-origin:0 0}
body[data-s=corner]:not(.img) #bubble{left:136px;width:252px;top:116px;border-radius:6px 22px 22px 22px}
body.img[data-s=corner] #bubble{left:196px;width:200px;top:132px;border-radius:6px 22px 22px 22px}
/* everything Sarah talks about sits below her */
body[data-s=corner] #stage{transform:translateY(118px)}
#stage{transition:opacity .45s,transform .9s var(--ease)}
body.img[data-s=corner] #scn .scrim{background:linear-gradient(180deg,#0D0B16F2 0%,#0D0B16B3 26%,#0D0B1600 46%,#0D0B1600 70%,#0D0B16CC 100%)!important}
'''
    s=R(s,"</style>",CSS+"</style>")
    POSJS = ("{cut:[-26,500,270],circ:[22,676,104],circUp:[22,612,96],exit:[-330,676,104],shift:0}" if not top
             else "{cut:[-34,92,250],circ:[22,108,104],circUp:[22,108,104],exit:[-260,108,104],shift:118}")
    JS=r'''
/* ===== Step inside v3 logic ===== */
const SAF=/^((?!chrome|android|crios|fxios).)*safari/i.test(navigator.userAgent);
v.src=SAF?'assets/sarah_alpha.mov':'assets/sarah_alpha.webm';
const v2=document.createElement('video');v2.id='v2';v2.src='assets/lesson3c.mp4';v2.muted=true;v2.playsInline=true;v2.preload='auto';v.after(v2);
HOOK.tick.push(()=>{if(!v2)return;if(v.paused){if(!v2.paused)v2.pause()}else{if(v2.paused)v2.play().catch(()=>{});v2.playbackRate=v.playbackRate}
  if(Math.abs(v2.currentTime-v.currentTime)>.18)v2.currentTime=v.currentTime;
  body.classList.toggle('hasbg',!!(bgNow&&bgNow!=='room'&&B[cur]&&!B[cur].app&&B[cur].s==='corner'))});
const SP3=__POS__;
let imgNow=null;
function setImg(on,now){if(on===imgNow)return;const first=imgNow===null;imgNow=on;
  const go=()=>{body.classList.toggle('img',on);LAYS.z={corner:on?SP3.cut:SP3.circ,up:on?SP3.cut:SP3.circUp,exit:SP3.exit,shift:SP3.shift};applyLayout('z',false);
    const b=B[cur];if(b&&b.s==='corner')place(sarah,b.lift&&!on?'cornerUp':'corner',1,true);requestAnimationFrame(fitBubble)};
  if(first||now){go();return}
  sarah.classList.add('swap');setTimeout(()=>{go();requestAnimationFrame(()=>sarah.classList.remove('swap'))},300)}
HOOK.tick.push(t=>{const b=B[cur];const on=!!(b&&b.s==='corner'&&!b.app&&bgNow&&bgNow!=='room');setImg(on)});
HOOK.jump.push(()=>{imgNow=null});
/* no big type over the photos: it covers faces and the photo already says it */
const _bA=buildA;buildA=function(){_bA();const S=k=>$(`.sc[data-sc="${k}"]`);
  S('conf').innerHTML='';S('speak').innerHTML='';S('weeks').querySelectorAll('.hero').forEach(e=>e.remove());S('john').querySelectorAll('.kick').forEach(e=>e.remove())};
function fitBubble(){const e=$('.bt.on');if(e)$('#bubble').style.height=(e.offsetHeight+(body.dataset.s==='corner'?52:28))+'px'}
/* keep punctuation with the word before it, so a comma never starts a line */
HOOK.caption.push(el=>{el.querySelectorAll('.ww').forEach(w=>{if(/^[,.;:!?…]/.test(w.textContent)){const p=w.previousSibling;if(p&&p.nodeType===1){const wr=document.createElement('span');wr.style.whiteSpace='nowrap';p.before(wr);wr.append(p,w)}}});requestAnimationFrame(fitBubble)});
function autoStart(){start();setTimeout(()=>{if(v.paused&&!waiting){v.muted=true;body.classList.add('muted');v.play().catch(()=>{})}},350)}
function unmute(){if(!v.muted)return;v.muted=false;body.classList.remove('muted');v.play().catch(()=>{})}
addEventListener('pointerdown',unmute,{capture:true});
'''.replace('__POS__',POSJS)
    s=R(s,"/* ---------- Build ---------- */",JS+"/* ---------- Build ---------- */")
    s=s.replace("requestAnimationFrame(frame);\n</script>","requestAnimationFrame(frame);\nsetImg(false,true);setTimeout(autoStart,300);\n</script>",1)
    other='immersive-top.html' if not top else 'immersive.html'
    s=R(s,'</div></div><div id="goals">',f'</div><div class="gl" style="margin-top:1.2vh">Step inside</div><div class="gb"><a href="immersive-reels.html" class=""><b>R</b>Reels</a><a href="immersive.html" class="{"" if top else "cur"}"><b>a</b>Sarah below</a><a href="immersive-top.html" class="{"cur" if top else ""}"><b>b</b>Sarah on top</a></div></div><div id="goals">')
    s=s.replace('<title>Stimuler Day 1 · Step inside</title>',f'<title>Stimuler Day 1 · Step inside · {"Sarah on top" if top else "Sarah below"}</title>')
    return s
