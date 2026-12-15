# Step inside v2: real lesson videos, no call screen, and Sarah outside the circle (window / in the scene / split).
import sys,re
def R(s,a,b,cnt=1):
    assert a in s,'MISSING '+a[:90];return s.replace(a,b,cnt)
def apply(s):
    # 1 · the new lesson track (clean source videos, same timeline)
    s=R(s,'<video id="v" src="assets/lesson2.mp4" playsinline preload="auto"></video>','<video id="v" src="assets/lesson3c.mp4" playsinline preload="auto"></video>')
    s=re.sub(r'function setCrop\(c\)\{[^\n]*\}','function setCrop(c){}',s,count=1)
    s=re.sub(r'const COVER=\[[^\n]*\];','const COVER=[];',s,count=1)
    # 2 · no call screen: jump straight into the lesson
    s=re.sub(r'<div class="over" id="start">.*?</div>\n','<div class="over" id="start" style="display:none"><button id="play"></button></div>\n<button id="snd">🔊 Tap for sound</button>\n',s,count=1,flags=re.S)
    CSS='''
/* ===== Step inside v2 ===== */
#v{width:100%!important;height:100%!important;object-fit:cover;transform:none!important}
#snd{position:absolute;left:50%;top:104px;transform:translateX(-50%);z-index:40;padding:9px 16px;border-radius:999px;background:#F5F4FA;color:#0D0B16;font:600 14px var(--F);box-shadow:0 10px 30px -8px #000;display:none}
body.muted #snd{display:block;animation:pop .45s var(--spring)}
/* Sarah outside the circle: shared */
body[data-ps] .person svg{display:none}
body[data-ps] #sarah .ph,body[data-ps] .person .ph{transition:border-radius .6s var(--ease),left .6s var(--ease),right .6s var(--ease),width .6s,box-shadow .6s}
.pname{position:absolute;z-index:15;font:600 11px/14px var(--F);letter-spacing:.1em;text-transform:uppercase;color:#fff;padding:5px 10px;border-radius:999px;background:#0D0B1699;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);opacity:0;transition:opacity .4s,left .9s var(--ease),top .9s var(--ease);pointer-events:none}
.pname i{display:inline-block;width:6px;height:6px;border-radius:50%;background:#FF5A5F;margin-right:6px;vertical-align:1px;animation:pulse2 1.4s infinite}
@keyframes pulse2{50%{opacity:.35}}
/* a · Window: a portrait video card, like a call */
body[data-ps=window] .person .ph{left:44px;width:192px;border-radius:34px;box-shadow:0 0 0 3px #FFFFFF26,0 24px 50px -12px #000c}
body[data-ps=window][data-s=corner] .pname{opacity:1}
/* b · In the scene: Sarah cut out and standing inside the image */
body[data-ps=scene] .person .ph{background:none;border-radius:0;overflow:visible;left:0;top:0;width:280px;height:280px}
body[data-ps=scene] #sarah .ph{filter:drop-shadow(0 18px 30px #000a)}
body[data-ps=scene][data-s=corner] #bubble{left:182px;width:214px;bottom:auto;top:auto;bottom:226px;padding:14px 16px;border-radius:22px 22px 22px 6px;background:#120F22C7;-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);box-shadow:inset 0 0 0 1px #FFFFFF26,0 20px 40px -16px #000;transform-origin:0 100%}
body[data-ps=scene][data-s=corner] .bt{left:16px;right:16px;top:14px;text-align:left;font-size:18px;line-height:25px;text-shadow:none}
body[data-ps=scene][data-s=corner] .bt.hi{font-size:17px;line-height:26px}
body[data-ps=scene][data-s=corner] #scn .scrim{background:linear-gradient(180deg,#0D0B16E6 0%,#0D0B1655 22%,#0D0B1600 45%,#0D0B1633 70%,#0D0B16AA 100%)}
/* c · Split: the scene on top, Sarah's video below */
body[data-ps=split][data-s=corner] #sarah .ph{left:0;top:0;width:280px;height:280px;border-radius:0}
body[data-ps=split][data-s=corner] #sarah .ph::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#0D0B1600 40%,#0D0B16CC 82%,#0D0B16F2)}
body[data-ps=split] .person .ph{left:30px;width:220px;border-radius:30px}
body[data-ps=split][data-s=corner] #scn{bottom:400px}
body[data-ps=split][data-s=corner] #scn .si{inset:-2%;width:104%;height:104%}
body[data-ps=split][data-s=corner] #scn .scrim{background:linear-gradient(180deg,#0D0B16CC 0%,#0D0B1600 30%,#0D0B1600 70%,#0D0B16 100%)}
#scn{transition:opacity .7s var(--eio),bottom .9s var(--ease)}
body[data-ps=split][data-s=corner] #bubble{bottom:118px}
body[data-ps=split][data-s=corner] #stage{transform:translateY(-40px)}
#psw{margin-top:1.2vh}

/* ===== v2.1 · a clean studio when there is no scene behind Sarah ===== */
#scn{background:radial-gradient(ellipse 70% 42% at 50% 34%,#3B33A3 0%,#241E63 38%,#0D0B1600 72%),radial-gradient(ellipse 90% 30% at 50% 100%,#2A2360 0%,#0D0B1600 70%),radial-gradient(circle at 85% 12%,#6C63FF22,#6C63FF00 40%),#0D0B16}
#scn .si[data-k=room]{display:none}
#scn .grain{position:absolute;inset:0;opacity:.06;mix-blend-mode:overlay;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='120' height='120' filter='url(%23n)'/%3E%3C/svg%3E")}
/* the halo that Sarah stands in, on her own */
#halo{position:absolute;left:56px;top:150px;width:300px;height:300px;border-radius:50%;background:radial-gradient(circle,#8B84FF55 0%,#6C63FF22 45%,#6C63FF00 70%);opacity:0;transform:scale(.8);transition:opacity .8s var(--eio),transform 1.2s var(--ease),left 1s var(--ease),top 1s var(--ease),width 1s var(--ease),height 1s var(--ease);z-index:2;pointer-events:none}
body[data-ps=scene][data-s=full] #halo{opacity:1;transform:none}
body[data-ps=scene][data-s=top] #halo{opacity:.8;transform:none;left:116px;top:70px;width:180px;height:180px}
/* her body fades into the floor instead of a hard cut */
body[data-ps=scene] .person .ph{-webkit-mask-image:linear-gradient(180deg,#000 0%,#000 64%,transparent 96%);mask-image:linear-gradient(180deg,#000 0%,#000 64%,transparent 96%)}
body[data-ps=scene] #sarah .ph{filter:drop-shadow(0 0 1px #FFFFFF22) drop-shadow(0 20px 40px #00000099)}
body[data-ps=scene] .person .ph img,body[data-ps=scene] #v{-webkit-mask-image:none}
/* a floor line of light under her when she stands alone */
#floor{position:absolute;left:46px;top:420px;width:320px;height:40px;border-radius:50%;background:radial-gradient(ellipse at 50% 50%,#A79BFF44,#A79BFF00 70%);opacity:0;transition:opacity .8s;z-index:2;pointer-events:none}
body[data-ps=scene][data-s=full] #floor{opacity:1}
body[data-s=full] #scn .scrim,body[data-s=top] #scn .scrim{background:linear-gradient(180deg,#0D0B1666 0%,#0D0B1600 26%,#0D0B1600 66%,#0D0B16D9 100%)!important}
#scn .si{transition:opacity 1.3s var(--eio),filter 1s var(--eio)}
body[data-s=full] #scn .si.on,body[data-s=top] #scn .si.on{filter:blur(16px) brightness(.42) saturate(.85)}
/* cinematic subtitle on its own screens: cleaner, centred under her */
body[data-ps=scene][data-s=full] #caps .cap{text-shadow:0 2px 20px #0D0B16}
'''
    s=R(s,"</style>",CSS+"</style>")
    s=R(s,'<div id="tip">','<div class="pname" id="pname"><i></i>Sarah</div>\n  <div id="tip">')
    s=R(s,'<div class="scrim"></div></div>','<div class="grain"></div><div class="scrim"></div></div><div id="halo"></div><div id="floor"></div>')
    # panel switch for the three presentations
    s=R(s,'</div></div><div id="goals">','</div><div class="gl" style="margin-top:1.2vh">How Sarah appears · keys 1–3</div><div class="gb" id="psw"><button data-p="window"><b>a</b>Window</button><button data-p="scene"><b>b</b>In the scene</button><button data-p="split"><b>c</b>Split</button></div></div><div id="goals">')
    JS=r'''
/* ===== Step inside v2 logic ===== */
const SAF=/^((?!chrome|android|crios|fxios).)*safari/i.test(navigator.userAgent);
const PS={
 window:{corner:[14,104,150],full:[70,170,272],top:[126,92,160],exit:[-170,104,150],nameAt:[38,214]},
 scene:{corner:[-30,606,300],full:[56,150,300],top:[136,96,140],exit:[-330,606,300],nameAt:null},
 split:{corner:[0,505,412],full:[66,180,280],top:[126,92,160],exit:[-420,505,412],nameAt:null}};
let PSN=(Q.get('sarah')||'scene');if(!PS[PSN])PSN='scene';
function setPS(p,re){PSN=p;const c=PS[p];body.dataset.ps=p;
  LAYS.z={corner:c.corner,up:c.corner,exit:c.exit,shift:0};POS.full=c.full;POS.top=c.top;
  const src=p==='scene'?(SAF?'assets/sarah_alpha.mov':'assets/sarah_alpha.webm'):'assets/lesson3c.mp4';
  if(!v.src.endsWith(src)){const t=v.currentTime,pl=!v.paused;v.src=src;v.addEventListener('loadedmetadata',()=>{v.currentTime=t;if(pl)v.play().catch(()=>{})},{once:true})}
  ['S','J','L'].forEach(k=>{const im=$(`#n${k} img`);if(im)im.src=p==='scene'?`assets/cut/${{S:'sarah',J:'john',L:'lisa'}[k]}.png`:`assets/${{S:'sarah',J:'john',L:'lisa'}[k]}.png`});
  const n=$('#pname');if(c.nameAt){n.style.left=c.nameAt[0]+'px';n.style.top=c.nameAt[1]+'px'}
  $$('#psw button').forEach(b=>b.classList.toggle('cur',b.dataset.p===p));
  const u=new URL(location);u.searchParams.set('sarah',p);history.replaceState(null,'',u);
  applyLayout('z',!!re)}
$$('#psw button').forEach(b=>b.onclick=()=>setPS(b.dataset.p,true));
addEventListener('keydown',e=>{const m={'1':'window','2':'scene','3':'split'}[e.key];if(m)setPS(m,true)});
HOOK.enter.push(b=>{$('#pname').textContent='';$('#pname').innerHTML='<i></i>'+({sarah:'Sarah',john:'John',lisa:'Lisa'}[b.coach||'sarah'])});
/* jump straight in: start on load; if the browser blocks sound, play muted and ask for one tap */
function autoStart(){start();setTimeout(()=>{if(v.paused&&!waiting){v.muted=true;body.classList.add('muted');v.play().catch(()=>{})}},350)}
function unmute(){if(!v.muted)return;v.muted=false;body.classList.remove('muted');v.play().catch(()=>{})}
addEventListener('pointerdown',unmute,{capture:true});
'''
    s=R(s,"/* ---------- Build ---------- */",JS+"/* ---------- Build ---------- */")
    s=R(s,"place(sarah,'full',1,true);place(nJ,'offR',0,true);place(nL,'offL',0,true);place(nS,'full',0,true);",
          "setPS(PSN,false);place(sarah,'full',1,true);place(nJ,'offR',0,true);place(nL,'offL',0,true);place(nS,'full',0,true);")
    s=s.replace("requestAnimationFrame(frame);\n</script>","requestAnimationFrame(frame);\nsetTimeout(autoStart,300);\n</script>",1)
    return s
if __name__=='__main__':
    p=sys.argv[1];s=open(p,encoding='utf-8').read();s=apply(s);open(p,'w',encoding='utf-8').write(s);print('imm2 ok',len(s))
