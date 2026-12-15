# Video version of the 1st lesson: the roadmap lesson with each scene photo replaced by its AI clip (take 1).
# Run from .context:  python3 vid/build_proto.py   →  d10/1st-lesson-video-scenes/index.html (assets already copied + scenes_ai encoded)
import json
SRC='d10/1st-day-roadmap-lesson/index.html';OUT='d10/1st-lesson-video-scenes/index.html'
s=open(SRC,encoding='utf-8').read()
def R(a,b):
    global s
    assert a in s,'MISSING '+a[:80];s=s.replace(a,b,1)
R('<title>1st day roadmap lesson · Stimuler</title>','<title>1st lesson · video scenes · Stimuler</title>')
R('<div id="panel"><h1>1st day roadmap lesson</h1><div class="sub">Stimuler · Day 1, end to end</div>',
  '<div id="panel"><h1>1st lesson · video scenes</h1><div class="sub">Stimuler · Day 1, every scene photo now moves</div>')
i=s.index('<div id="lsw">');j=s.index('<div id="goals">',i)
sw=lambda key,label:(f'<div class="gl" style="margin-top:1.2vh">{label}</div><div class="gb svab" data-ab="{key}">'
   f'<a href="#" data-v="a"><b>A</b>Option A</a><a href="#" data-v="b"><b>B</b>Option B</a></div>')
s=s[:i]+'<div id="lsw">'+sw('social','Social life')+sw('grammar','Grammar coach')+'</div>'+s[j:]
# office and meetings get their own clips again (the photo flow merged them into one slot)
R("['office','meeting'].forEach(k=>{const im=document.querySelector(`#scn img.si[data-k=${k}]`);if(im)im.src='assets/scenes/meetingroom.jpg'});",'')
R("{const i=BG.findIndex(b=>b[1]==='meeting');if(i>=0)BG.splice(i,1)}",'')
# the old loop-video hook must not drive our clips
R("HOOK.tick.push(()=>{$$('#scn video.si').forEach(vd=>{","HOOK.tick.push(()=>{$$('#scn video.si:not(.sv)').forEach(vd=>{")
JS=r'''
/* ===== AI scene videos (take 1): each photo becomes its clip, started on the voice-over clock ===== */
(function(){
const SV={confidence:'01',practice:'02',work:'03',life:'04',speaking:'05',chat:'06',cafe:'07W',office:'08',meeting:'09',dinner:'10',notebook:'11',celebrate:'17'};
const q=new URLSearchParams(location.search);
const AB={social:(q.get('social')||'a').toLowerCase(),grammar:(q.get('grammar')||'a').toLowerCase()};
const AK={dinner:'social',notebook:'grammar'};
const file=k=>SV[k]+(AK[k]?(AB[AK[k]]==='b'?'B':'A'):'');
/* 'work' and 'meetings' share one clip (the meeting), so John's line isn't a blur of cuts */
{const i=BG.findIndex(b=>b[1]==='office'),j=BG.findIndex(b=>b[1]==='meeting');if(i>=0&&j>=0){BG[j][0]=BG[i][0];BG.splice(i,1)}}
const ST={};BG.forEach(([a,k])=>{if(SV[k]&&ST[k]==null)ST[k]=a});
$$('#scn img.si').forEach(im=>{const k=im.dataset.k;if(!SV[k])return;const vd=document.createElement('video');
  vd.className='si sv';vd.dataset.k=k;const f=file(k);vd.dataset.f=f;vd.poster=`assets/scenes_ai/${f}.jpg`;vd.src=`assets/scenes_ai/${f}.mp4`;
  vd.muted=true;vd.playsInline=true;vd.preload='auto';vd.setAttribute('muted','');vd.setAttribute('playsinline','');im.replaceWith(vd)});
let lastT=-1,moved=0,curOn=null;
/* seamless hand-over: when a clip gives way to a later scene, it stays fully up (and keeps playing) underneath
   while the next one fades in on top, then drops away unseen. No dip to dark, no frozen frame. */
const room=$('#scn .si[data-k=room]');
function handOver(){const on=$('#scn .si.on');if(on===curOn)return;const prev=curOn;curOn=on;
  if(prev&&on&&on!==room&&prev.classList.contains('sv')&&(prev.compareDocumentPosition(on)&Node.DOCUMENT_POSITION_FOLLOWING)){
    prev.classList.add('hold');setTimeout(()=>prev.classList.remove('hold'),1000)}}
HOOK.tick.push(t=>{const now=performance.now();if(t!==lastT){moved=now;lastT=t}const run=now-moved<300;handOver();
  $$('#scn video.sv').forEach(vd=>{const k=vd.dataset.k;
    if(!vd.classList.contains('on')){if(vd.classList.contains('hold')&&run){if(vd.paused)vd.play().catch(()=>{})}else if(!vd.paused)vd.pause();return}
    const d=vd.duration||8,tg=Math.max(0,Math.min(d-0.05,t-ST[k]));
    if(Math.abs(vd.currentTime-tg)>0.3)vd.currentTime=tg;
    if(run&&tg<d-0.06){if(vd.paused)vd.play().catch(()=>{})}else if(!vd.paused)vd.pause()})});
function setAB(key,v){AB[key]=v;$$(`.svab[data-ab=${key}] a`).forEach(a=>a.classList.toggle('cur',a.dataset.v===v));
  Object.entries(AK).forEach(([k,kk])=>{if(kk!==key)return;const vd=$(`#scn video.sv[data-k=${k}]`);if(!vd)return;const f=file(k);vd.dataset.f=f;vd.poster=`assets/scenes_ai/${f}.jpg`;vd.src=`assets/scenes_ai/${f}.mp4`});
  const u=new URL(location.href);u.searchParams.set(key,v);history.replaceState(null,'',u)}
$$('.svab a').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();setAB(a.closest('.svab').dataset.ab,a.dataset.v)}));
setAB('social',AB.social);setAB('grammar',AB.grammar);window.SVAB=setAB;
})();
'''
R("window.DS_REELS=1;","window.DS_REELS=1;"+JS)
CSS=('<style>/* AI scene videos: the clip carries the motion, so no Ken Burns and no oversize */'
 'html body #scn video.sv{inset:0!important;width:100%!important;height:100%!important;object-fit:cover;transform:none!important;animation:none!important;translate:0 0!important}'
 'html body #scn video.sv[data-k=practice]{translate:0 -50px!important}'
 'html body #scn video.sv[data-f="10A"]{translate:0 -150px!important}'
 '/* scene to scene: the incoming clip dissolves in on top (later scenes sit later in the DOM), the outgoing one holds underneath */'
 'html body #scn video.sv.hold{opacity:1!important;transition:none!important}'
 'html body.reel #scn video.sv.on{transition:opacity .9s cubic-bezier(.4,0,.2,1),filter 1.1s cubic-bezier(.4,0,.2,1) .12s!important}'
 '</style></head>')
R('</head>',CSS)
open(OUT,'w',encoding='utf-8').write(s);print('ok',len(s))
