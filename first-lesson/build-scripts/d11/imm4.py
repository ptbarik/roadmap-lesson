# Step inside · Reels: media fills the screen; a compact dock at the bottom holds Sarah (live), her words and the controls.
# When Sarah takes the lead (hello, translate tip, team, your turn) she rises to the centre.
def R(s,a,b,cnt=1):
    assert a in s,'MISSING '+a[:90];return s.replace(a,b,cnt)
CSS='''
/* ================= Step inside · Reels ================= */
#dock{position:absolute;left:0;right:0;top:0;bottom:0;z-index:3;pointer-events:none;opacity:0;transition:opacity .7s var(--eio)}
#dock .vig{position:absolute;inset:0;background:linear-gradient(180deg,#0D0B1699 0%,#0D0B1600 16%)}
/* the fade lands on the bar's own navy, so the bar sits in the page like the Call Jobs call screen */
#dock .fade{position:absolute;left:0;right:0;bottom:0;height:540px;background:linear-gradient(180deg,#16182800 0%,#161828B8 28%,#161828F2 50%,#161828 72%,#171A2A 100%)}
body.reel #screen{background:#161828}
#dock .light{display:none}
body.reel:not(.paused) #dock .light{opacity:1;animation:breathe2 2.6s ease-in-out infinite}
@keyframes breathe2{50%{opacity:.6}}
body.reel #dock{opacity:1}
/* who is speaking */
#dname{position:absolute;left:98px;top:643px;z-index:15;display:flex;flex-direction:column;gap:2px;opacity:0;transform:translateY(6px);transition:opacity .45s var(--eio),transform .6s var(--ease);pointer-events:none}
#dname b{font:600 17px/21px var(--F);color:#fff}#dname span{font:400 14px/18px var(--F);color:#A29EB8}
body.reel #dname{opacity:1;transform:none}
body.reel #sarah .ph{box-shadow:0 0 0 2px #161828,0 0 20px #8B84FF55!important}
/* her words: left-aligned, right under her name */
body.reel #bubble{left:24px!important;width:364px!important;top:712px!important;bottom:auto!important;padding:0!important;background:none!important;box-shadow:none!important;border-radius:0!important;transform-origin:0 0}
body.reel #bubble .spk{display:none!important}
body.reel .bt{left:0!important;right:0!important;top:0!important;text-align:left!important;font:600 19px/25px var(--F)!important;color:#fff!important;text-shadow:none!important}
body.reel .bt.hi{font-size:18px!important;line-height:26px!important}
body.reel .bt em{color:#FFE08A}
body.reel .bt small{font:400 14px/20px var(--F)!important;color:#A29EB8!important;margin-top:8px}
body.reel .bt.hi{font-weight:600!important}
/* the controls: always there in the reel, styled as a floating dock */
body.reel #player{opacity:1;transform:none;pointer-events:auto}
/* the bar is the Call Jobs #bar: 12px from the sides, 16px from the bottom, 68px tall */
body #player{left:12px!important;right:auto!important;width:388px!important;top:833px!important;height:68px!important;border-radius:24px!important;box-shadow:inset 0 1px 0 #FFFFFF14,0 12px 32px #00000073!important}
/* cards: soft top light, fine edge, deep shadow */

#scn video.si{animation:none!important;transform:scale(1.02)}
/* graphics live above the dock, clear of faces */
body.reel #stage{z-index:4}

body.reel .sc[data-sc=weeks] .note{translate:0 185px}
body.reel .sc[data-sc=lots]>div{translate:0 30px}
.sc[data-sc=life] .chipw{display:none!important}
.sc[data-sc=done] .medal{display:none!important}
#ctitle{display:none!important}
/* translate tip: Sarah leads, the language chips sit under her line, the translate button lights up */
.sc[data-sc=tip] .langw{top:612px!important}
body[data-b=translate] #pT{background:#8B84FF33!important;box-shadow:0 0 0 2px #8B84FF,0 0 24px #8B84FF88}
/* John: the places sit right under his line as icon pills; everyone in the dock moves up to make room */
#sarah,#dname,#bubble{transition-property:all}
body.reel[data-b=john] #sarah,body.reel[data-b=john] #dname,body.reel[data-b=john] #bubble{translate:0 -50px}
.jpw{position:absolute;left:24px;top:726px;width:364px;display:flex;flex-wrap:wrap;gap:8px;z-index:5}
.jp{display:inline-flex;align-items:center;gap:10px;height:36px;padding:0 16px 0 5px;border-radius:999px;background:linear-gradient(180deg,#2B2D45F0,#1E2034F0);box-shadow:inset 0 1px 0 #FFFFFF1F,inset 0 0 0 1px #FFFFFF14,0 8px 20px -8px #000;font:600 15px/1 var(--F);color:#fff;word-spacing:1px}
.jp i{width:27px;height:27px;border-radius:50%;background:#4B3FA0;display:grid;place-items:center;flex-shrink:0}
.jp i svg{width:15px;height:15px;fill:none;stroke:#E7E3FF;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.jp.a{--from:translateY(10px) scale(.96)}
/* cards over photos are translucent glass */
body.reel .sumx,body.reel .note,body.reel .fixs{background:linear-gradient(180deg,#22223AD9,#15152AE6)!important;-webkit-backdrop-filter:blur(22px) saturate(140%)!important;backdrop-filter:blur(22px) saturate(140%)!important;box-shadow:inset 0 1px 0 #FFFFFF26,inset 0 0 0 1px #FFFFFF12,0 24px 48px -24px #000A!important}
body.reel .sumx .t3 div{background:#FFFFFF14!important}
body.reel .sumx .eb2,body.reel .note .eb2,body.reel .fixs .eb2{color:#C9BDFF!important;text-shadow:0 1px 8px #0008}
/* Up next: Sarah comes to the top centre, like the learning-journey beat */
.sc[data-sc=next] .sumx{display:none!important}
/* focal points: each photo is framed so faces sit in the clear band under the header, above any pills or cards */
#scn .si[data-k=speaking]{translate:0 -40px}
#scn .si[data-k=chat]{translate:0 -45px}
#scn .si[data-k=confidence]{translate:0 -20px}
#scn .si[data-k=work]{translate:0 -120px}
#scn .si[data-k=office]{translate:0 -90px}
#scn .si[data-k=meeting]{translate:0 -90px}
#scn .si[data-k=surprise]{translate:0 -40px}
#scn .si[data-k=notebook]{translate:0 -30px}
#scn .si[data-k=cafe]{translate:0 -40px}
body.reel .sc[data-sc=lisa] .fixs{translate:0 150px}
/* photo -> Sarah: the photo dims and softens first, then fades; the dark bottom lingers so Sarah never lands on a bright photo */
#scn .si{transition:opacity .9s var(--eio),filter .35s var(--eio)!important}
/* leaving a photo: Sarah waits a beat for the photo to darken, then rises */
body.leave #sarah,body.leave #sarah *{transition-delay:.28s!important}
body:not(.reel) #scn .si{filter:brightness(.28) blur(10px) saturate(.8)!important}
/* arriving on a photo: it surfaces gently from dark while Sarah settles into the dock */
body.reel #scn .si{transition:opacity 1.1s var(--eio),filter 1.1s var(--eio) .12s!important}
#dock{transition:opacity 1.1s var(--eio)!important}
body.reel #dock{transition:opacity .5s var(--eio)!important}
/* voice notes over photos: a quiet shadow */
body.reel .vnx{box-shadow:0 4px 10px -6px #0008!important}
'''
JS=r'''
/* ===== Reels logic ===== */
setImg=function(){};body.classList.remove('img');
LAYS.z={corner:[20.7,630,66.7],up:[20.7,630,66.7],exit:[-90,630,66.7],shift:0};applyLayout('z',false);
B.forEach(b=>{if(b.id==='tip'||b.id==='translate'){b.s='top';b.lift=0}if(b.id==='next'){b.s='full';b.lift=0}if(b.id==='first'){b.s='top'}});
HOOK.chapter=[];
/* John's real-life line uses its own photo here (the baseline keeps the café for its scenario card) */
(function(){const im=document.querySelector('#scn img.si[data-k=cafe]');if(im)im.src='assets/scenes/reallife.jpg'})();
/* John's "work, meetings" use one meeting-room photo, so it holds across both words */
['office','meeting'].forEach(k=>{const im=document.querySelector(`#scn img.si[data-k=${k}]`);if(im)im.src='assets/scenes/meetingroom.jpg'});
{const i=BG.findIndex(b=>b[1]==='meeting');if(i>=0)BG.splice(i,1)}  /* one slot holds the photo through 'meetings': no cross-fade into itself */
/* moving scenes: each photo becomes a short muted loop; only the visible one plays */
const VIDS=[];const _unused=['surprise','work','life','speaking','chat','cafe','meeting','notebook','team','road','desk','ahead','celebrate'];
$$('#scn img.si').forEach(im=>{const k=im.dataset.k;if(!VIDS.includes(k))return;const vd=document.createElement('video');
  vd.className='si';vd.dataset.k=k;vd.src=`assets/scenes_v/${k}.mp4`;vd.poster=im.src;vd.muted=true;vd.loop=true;vd.playsInline=true;vd.preload='auto';vd.setAttribute('muted','');im.replaceWith(vd)});
HOOK.tick.push(()=>{$$('#scn video.si').forEach(vd=>{const on=vd.classList.contains('on');if(on&&vd.paused)vd.play().catch(()=>{});else if(!on&&!vd.paused)vd.pause()})});
let lvT;HOOK.enter.push(b=>{const r=b.s==='corner'&&!b.app;if(!r&&body.classList.contains('reel')){body.classList.add('leave');clearTimeout(lvT);lvT=setTimeout(()=>body.classList.remove('leave'),1200)}body.classList.toggle('reel',r);
  const c=b.coach||'sarah';$('#dname').innerHTML=`<b>${{sarah:'Sarah',john:'John',lisa:'Lisa'}[c]}</b><span>${{sarah:'Your English coach',john:'Vocab & roleplay coach',lisa:'Grammar coach'}[c]}</span>`});
function fitBubble(){const e=$('.bt.on');if(e)$('#bubble').style.height=(e.offsetHeight+(body.classList.contains('reel')?2:28))+'px'}
'''
def apply(s):
    s=R(s,"</style>",CSS+"</style>")
    s=R(s,'<div id="chap">','<div id="dock"><div class="vig"></div><div class="fade"></div><div class="light"></div></div><div id="dname"><b>Sarah</b><span>Your English coach</span></div>\n  <div id="chap">')
    s=R(s,"/* ---------- Build ---------- */",JS+"/* ---------- Build ---------- */")
    s=s.replace('<title>Stimuler Day 1 · Step inside · Sarah below</title>','<title>Stimuler Day 1 · Step inside · Reels</title>')
    # translate tip: the baseline word-flip card
    import re
    s,n=re.subn(r"S\('tip'\)\.innerHTML=`<div class=\"langw.*?`;",lambda m:'S(\'tip\').innerHTML=`<div class="tflip a" data-at="23.9" data-hl="27.6" style="top:380px"><div class="fi"><div class="fa"><b>confidence</b><small>Don’t know this word?</small></div><div class="fb"><b>आत्मविश्वास</b><small>confidence</small></div></div></div>\n   <div class="tlr a" data-at="26.8" style="top:586px;--from:translateY(0)"><span style="--d:0s">English</span><span class="on" style="--d:.1s">हिन्दी</span><span style="--d:.2s">தமிழ்</span><span style="--d:.3s">বাংলা</span></div>`;',s,count=1,flags=re.S);assert n==1
    # Reels is the only Step inside version: drop the a/b sub-switcher
    import re
    s,n=re.subn(r'<div class="gl" style="margin-top:1\.2vh">Step inside</div><div class="gb">.*?</div>','',s,count=1,flags=re.S);assert n==1
    import re
    ICON={'cafe':'<path d="M4 9h11v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M15 11h2a2.5 2.5 0 0 1 0 5h-2"/><path d="M8 3.5c0 1.5 1.5 1.5 1.5 3M11.5 3.5c0 1.5 1.5 1.5 1.5 3"/>',
          'work':'<rect x="3" y="7.5" width="18" height="12" rx="2.5"/><path d="M9 7.5V5.5a1.5 1.5 0 0 1 1.5-1.5h3A1.5 1.5 0 0 1 15 5.5v2"/><path d="M3 13h18"/>',
          'meet':'<path d="M4 5h11a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2H9l-4 3.5V14H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/><path d="M19.5 9.5h.5a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-1V21l-3.5-2.5H11"/>',
          'friends':'<circle cx="9" cy="8" r="3.2"/><path d="M3 19.5c.6-3.3 3-5.2 6-5.2s5.4 1.9 6 5.2"/><circle cx="17" cy="9" r="2.6"/><path d="M16.5 14.3c2.4.2 4 1.8 4.5 4.6"/>'}
    pill=lambda at,k,t:f'<span class="jp a" data-at="{at}"><i><svg viewBox="0 0 24 24">{ICON[k]}</svg></i>{t}</span>'
    john='<div class="jpw">'+pill(107.45,'work','At work')+pill(108.15,'meet','In meetings')+pill(108.95,'friends','With friends')+'</div>'
    s,n=re.subn(r"S\('john'\)\.innerHTML=`.*?`;",lambda m:"S('john').innerHTML=`"+john+"`;",s,count=1,flags=re.S);assert n==1
    first=('<div class="a" data-at="62.2" style="right:24px;top:388px"><div class="vnx"><span class="pl"><svg width="12" height="12" viewBox="0 0 12 12"><path d="M3 1.8v8.4L10 6z" fill="#fff"/></svg></span><span class="bars">'
           +''.join(f'<i style="height:{h}px"></i>' for h in [5,9,14,8,12,18,10,6,13,16,8,5,11,7])+'</span><span class="dur">0:03</span></div></div>'
           '<div class="a" data-at="62.9" style="left:24px;width:364px;top:456px"><div class="said3 glow card"><div class="eb2">You said</div><div class="big2">Hi Sarah, my name is ${NAME}</div><div class="okl">${ICO.check}Clear and confident</div>'
           '<span class="rx a" data-at="63.7"><img src="assets/3d-stim/earned.png" alt=""></span></div></div>')
    s,n=re.subn(r"S\('first'\)\.innerHTML=`.*?`;",lambda m:"S('first').innerHTML=`"+first+"`;",s,count=1,flags=re.S);assert n==1
    dic=('<div class="card a" data-at="88.4" style="left:24px;top:250px;width:364px;padding:20px 18px 12px"><div class="eb2">My dictionary</div><div class="dnew"><img src="assets/3d-stim/learn.png" alt=""><div><b>confidence</b><span>आत्मविश्वास</span></div><em class="pillm">New</em></div>'
         '<div class="dph"><i></i><div><s style="width:130px"></s><s style="width:90px"></s></div></div><div class="dph"><i></i><div><s style="width:100px"></s><s style="width:60px"></s></div></div></div>')
    s,n=re.subn(r"S\('dict'\)\.innerHTML=`.*?`;",lambda m:"S('dict').innerHTML=`"+dic+"`;",s,count=1,flags=re.S);assert n==1
    return s
