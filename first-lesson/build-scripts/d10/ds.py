# Baseline · Stimuler design system (Paper "Stimuler · Design system", 05 · Components).
# Cards: surface-1 at 70%, one top glow in the role colour (16%), a white-a8 hairline on the top edge, no stroke.
# Chips: choice chip (white-a8, label 500; chosen = indigo 16% fill, indigo-400 1.5px edge, check). Status chip 32 for "done".
def R(s,a,b,cnt=1):
    assert a in s,'MISSING '+a[:90];return s.replace(a,b,cnt)
CSS='''
/* ================= Stimuler design system · baseline ================= */
:root{--ds-surface:#1A1726B3;--ds-hair:#FFFFFF14;--ds-indigo:#8B84FF29;--ds-mint:#3FB89F29;--ds-sky:#5B9BF029;--ds-gold:#F0A32F29;
  --ds-glow:radial-gradient(ellipse 80% 45% at 50% 0%,var(--g,var(--ds-indigo)) 0%,#00000000 100%)}
html body #bubble,html body .card,html body .glass,html body .sumx,html body .fixs,html body .note,html body .scn2,html body .jrow2,html body .lc,html body .board,html body #qsheet,
html body .ttl2,html body .prc,html body .pw,html body .qrev,html body .lt,html body .week,html body .hd2c,html body .hex,html body .said3,html body .dsp,html body .tyl2 .pt{
  background:var(--ds-glow),var(--ds-surface)!important;border:0!important;border-radius:24px;
  box-shadow:inset 0 1px 0 var(--ds-hair),0 12px 28px -20px #0009!important;-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px)}
html body #exc{background:var(--ds-glow),var(--ds-surface)!important;border-color:transparent!important;box-shadow:inset 0 1px 0 var(--ds-hair),0 12px 28px -20px #0009!important}
html body.rec #exc{box-shadow:inset 0 0 0 1.5px #8B84FF,inset 0 1px 0 var(--ds-hair),0 0 40px #6C63FF33!important}
html body.success #exc{--g:var(--ds-mint);box-shadow:inset 0 0 0 1.5px #3FB89F,inset 0 1px 0 var(--ds-hair)!important}
/* role glows: mint for progress and wins, sky for voice */
html body .said3,html body .sumx{--g:var(--ds-mint)}
html body .note{--g:var(--ds-sky)}
html body .said3{border-top-left-radius:24px}
/* type follows the system: overline 12/16 600 +.08em, headline 17/24 500 */
html body #bubble .spk,html body .eb2{font:600 12px/16px var(--F)!important;letter-spacing:.08em!important;color:#A8A1FF!important;text-transform:uppercase}

/* ---------- speaking: three choice chips, Speaking is chosen ---------- */
.sk3 span{position:relative;display:flex!important;align-items:center;justify-content:center;gap:8px;min-width:220px;height:52px;padding:0 24px!important;border-radius:999px!important;
  background:linear-gradient(180deg,#FFFFFF1C 0%,#FFFFFF08 100%)!important;-webkit-backdrop-filter:blur(16px) saturate(1.4);backdrop-filter:blur(16px) saturate(1.4);
  box-shadow:inset 0 1px 0 #FFFFFF2E,0 10px 24px -10px #0008!important;font:500 17px/24px var(--F)!important;color:#F5F4FA!important;filter:none!important}
/* the glass rim: bright at the top-left, fading round, a hint of indigo at the bottom-right */
.sk3 span::after{content:"";position:absolute;inset:0;border-radius:inherit;padding:1px;pointer-events:none;
  background:linear-gradient(135deg,#FFFFFF8C 0%,#FFFFFF1A 42%,#FFFFFF0F 60%,#A8A1FF99 100%);
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0)}
.sk3.hl span{opacity:.38!important;transform:scale(.94)!important;filter:none!important}
.sk3.hl span.k{opacity:1!important;transform:scale(1.1)!important;background:linear-gradient(180deg,#8B84FF52 0%,#6C63FF2E 100%)!important;
  box-shadow:inset 0 1px 0 #FFFFFF40,0 0 36px #6C63FF55,0 10px 24px -10px #000A!important;color:#fff!important}
.sk3.hl span.k::after{background:linear-gradient(135deg,#FFFFFFB3 0%,#C9BDFF66 40%,#8B84FF4D 60%,#A8A1FF 100%)}
.sk3 span.k::before{content:"";width:18px;height:18px;flex-shrink:0;display:none;
  background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M5 12.5 9.5 17 19 7.5' fill='none' stroke='%23A8A1FF' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain no-repeat}
.sk3.hl span.k::before{display:block}
.sk3s{color:#A29EB8!important;font:500 15px/20px var(--F)!important}

/* ---------- "You do most of the talking": a mint status chip, right edge on the voice notes ---------- */
.youtalk{left:auto!important;right:24px!important;justify-content:flex-end!important}
.youtalk span{height:32px;padding:0 12px!important;gap:8px!important;border-radius:999px;background:#3FB89F24!important;box-shadow:none!important;color:#86DCC8!important;font:500 14px/20px var(--F)!important}
.youtalk span svg{width:16px;height:16px;flex-shrink:0}

/* ---------- work and personal life: photo cards ---------- */
.dsl{position:absolute;left:24px;width:364px;height:164px;--from:translateY(20px)}
html body .dsp{position:relative;width:100%;height:100%;overflow:hidden;padding:0!important;background:#0D0B16!important;box-shadow:inset 0 1px 0 #FFFFFF14,0 12px 28px -20px #0009!important;-webkit-backdrop-filter:none;backdrop-filter:none}
.dsp img{position:absolute;right:0;top:0;width:176px;height:164px;object-fit:cover;object-position:50% 28%}
.dsl.work .dsp img{object-position:50% 50%}.dsl.pers .dsp img{object-position:62% 30%}
.dsp .tx{position:absolute;left:20px;top:20px;bottom:20px;width:150px;z-index:2;display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:12px}
.dsp .tg{height:24px;padding:0 8px;border-radius:999px;display:inline-flex;align-items:center;font:600 12px/16px var(--F);letter-spacing:.08em;text-transform:uppercase}
.dsp .tg{position:relative;height:28px!important;padding:0 12px!important;background:linear-gradient(180deg,#FFFFFF24,#FFFFFF0D)!important;-webkit-backdrop-filter:blur(14px) saturate(1.4);backdrop-filter:blur(14px) saturate(1.4);box-shadow:inset 0 1px 0 #FFFFFF33,0 6px 16px -8px #0009}
.dsp .tg::after{content:"";position:absolute;inset:0;border-radius:inherit;padding:1px;pointer-events:none;background:linear-gradient(135deg,#FFFFFF8C 0%,#FFFFFF1A 42%,#FFFFFF0F 60%,#A8A1FF99 100%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0)}
.dsp .tg.w{color:#C6E1FF}.dsp .tg.p{color:#FFDCA0}
.dsp b{margin-top:10px;font:500 17px/24px var(--F);color:#F5F4FA}
.dsp .q{font:500 18px/25px var(--F);color:#F5F4FA;letter-spacing:-.01em;text-wrap:balance}
.dsp .rp{margin-top:auto;height:36px;padding:0 14px 0 6px;border-radius:999px;background:#FFFFFF1F;display:inline-flex;align-items:center;gap:8px;font:500 13px/16px var(--F);color:#F5F4FA}
.dsp .rp i.pl{width:26px;height:26px;border-radius:50%;background:#6C63FF;display:grid;place-items:center}
.dsp .rp .br{display:flex;align-items:center;gap:2px}.dsp .rp .br s{width:2px;border-radius:1px;background:#F5F4FA;display:block}
.dsl.work.in.hl{opacity:.55}
/* John: the café is a photo card, the places are rows with photo thumbnails */
html body .sc[data-sc=john] .scn2{position:relative;overflow:hidden;padding:0 0 18px!important;background:radial-gradient(ellipse 80% 45% at 50% 100%,#5B9BF01F 0%,#00000000 100%),#1A1726!important;-webkit-backdrop-filter:none;backdrop-filter:none}
.sc[data-sc=john] .scn2 .ph{display:block;width:100%;height:156px;object-fit:cover;object-position:50% 30%;margin-bottom:16px}
.sc[data-sc=john] .scn2>*:not(.ph){margin-left:20px;margin-right:20px}
.sc[data-sc=john] .jw>.a.early:first-child{top:300px!important;left:24px!important;width:364px!important}
.sc[data-sc=john] .words2{top:622px!important}
.sc[data-sc=john] .jrow2 img.th{width:56px!important;height:56px!important;border-radius:16px;object-fit:cover;object-position:50% 25%;flex-shrink:0;box-shadow:inset 0 0 0 1px #FFFFFF14}
.tyl2 .hd2{height:96px!important}
/* places: photo cards, tilted, dealt one after another */
.sc[data-sc=john] .jrow2{display:none!important}
.pcd{position:absolute;width:196px;height:248px;border-radius:28px;overflow:hidden;box-shadow:inset 0 1px 0 #FFFFFF24,0 28px 50px -18px #000E;--from:translateY(60px) scale(.86);transition:opacity .55s var(--eio),transform .9s cubic-bezier(.2,.9,.3,1.15)!important}
.pcd img{width:100%;height:100%;object-fit:cover;object-position:50% 28%;display:block}
.pcd span{position:absolute;left:12px;bottom:12px;height:30px;padding:0 12px;border-radius:999px;display:inline-flex;align-items:center;background:#0D0B1699;-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);box-shadow:inset 0 1px 0 #FFFFFF1F;font:500 14px/20px var(--F);color:#F5F4FA}
.pcd.p2 img{object-position:80% 40%}
.pcd.p1{left:26px;top:300px;rotate:-7deg}.pcd.p2{left:190px;top:352px;rotate:6deg;z-index:2}.pcd.p3{left:74px;top:478px;rotate:-3deg;z-index:3}
/* "Let's begin." and the other lines when Sarah is on top: just text, no box */
html body[data-s=top] #bubble{background:none!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
/* what's ahead: two small cards on the flow's card recipe, dealt one after another */
.sc[data-sc=next]>.card{display:none!important}
html body .ahc{position:absolute;width:212px;border-radius:24px;padding:20px;box-sizing:border-box;display:flex;flex-direction:column;align-items:flex-start;gap:8px;
  background:radial-gradient(ellipse 80% 45% at 50% 0%,var(--g) 0%,#00000000 100%),#1A1726!important;box-shadow:inset 0 1px 0 #FFFFFF14,0 12px 28px -18px #000A!important;
  --from:translateY(60px) scale(.9);transition:opacity .55s var(--eio),transform 1s cubic-bezier(.2,.9,.3,1.12)!important}
.ahc em{height:24px;padding:0 10px;border-radius:999px;display:inline-flex;align-items:center;font:600 12px/16px var(--F);font-style:normal;letter-spacing:.08em;text-transform:uppercase}
.ahc b{font:500 20px/26px var(--F);letter-spacing:-.01em;color:#F5F4FA}
.ahc small{font:400 14px/20px var(--F);color:#A29EB8}
.ahc.n1{--g:#8B84FF33;left:30px;top:398px;rotate:-5deg}.ahc.n1 em{background:#6C63FF29;color:#A8A1FF}
.ahc.n2{--g:#3FB89F33;left:170px;top:526px;rotate:4deg;z-index:2}.ahc.n2 em{background:#3FB89F29;color:#86DCC8}
/* lesson complete: medal and rays centred between Sarah's card and the summary; quieter glow; line icons */
.sc[data-sc=done] .rays{opacity:.26!important}
.sc[data-sc=done] .medal{translate:0 -41px}.sc[data-sc=done]>div.a:first-child{translate:0 -57px}
.sc[data-sc=done] .medal{filter:drop-shadow(0 10px 14px #0009) saturate(.85)!important}
.dr svg.li{width:22px;height:22px;flex-shrink:0}
/* Lisa and other mint moments: the green-glow card from Paper (corner light, deep gradient, mint label and ring) */
html body[data-coach=lisa] #bubble{background:radial-gradient(ellipse 100% 90% at 100% 0%,#3FB89F33 0%,#3FB89F00 70%),linear-gradient(180deg,#1E1B2C 0%,#15131F 100%)!important;box-shadow:inset 0 1px 0 #FFFFFF12,0 12px 28px -20px #0009!important}
html body[data-coach=lisa] #bubble .spk{color:#86DCC8!important}
html body[data-coach=lisa] .bt em{color:#86DCC8!important}
html body .said3,html body .sumx,html body.success #exc{background:radial-gradient(ellipse 100% 90% at 100% 0%,#3FB89F33 0%,#3FB89F00 70%),linear-gradient(180deg,#1E1B2C 0%,#15131F 100%)!important}
html body .sc[data-sc=done] .card{background:radial-gradient(ellipse 100% 90% at 100% 0%,#3FB89F2E 0%,#3FB89F00 70%),linear-gradient(180deg,#1E1B2C 0%,#15131F 100%)!important}
html body[data-coach=lisa] #washL{opacity:.45!important}
/* weeks: Today and In 4 weeks are just words on the graph */
html body .tp.txt{padding:0!important;background:none!important;box-shadow:none!important;font:500 16px/20px var(--F)!important;color:#A29EB8!important}
html body .tp.txt i{display:none!important}
html body .tp.gold.txt{color:#FFC96E!important}
/* word meaning + save, one step: Sarah's "save it to your dictionary" plays over the sheet and the Save button is highlighted */
html body[data-b=sheet] #save:not(.saved){position:relative;box-shadow:0 0 0 2px #A8A1FF,0 0 28px #8B84FF99!important;animation:svpulse 1.6s ease-in-out infinite}
html body[data-b=sheet] #save:not(.saved)::after{content:"";position:absolute;inset:-6px;border-radius:999px;border:2px solid #A8A1FF;opacity:0;animation:svping 1.6s ease-out infinite;pointer-events:none}
@keyframes svpulse{50%{transform:scale(1.04)}}
@keyframes svping{0%{opacity:.8;transform:scale(.96)}100%{opacity:0;transform:scale(1.14)}}
html body #save.saved{background:#3FB89F!important;color:#05221B!important;box-shadow:0 0 24px #3FB89F66!important;transition:background .3s,box-shadow .3s}
html body #save.saved svg path{stroke:#05221B}
/* Today you learnt: the recap rows are plain cards, no green glow */
html body .tyl2 .pt{background:#1A1726B3!important;box-shadow:inset 0 1px 0 #FFFFFF14,0 12px 28px -20px #0009!important}
'''
JS=r'''
/* ===== Stimuler design system · baseline scenes ===== */
/* merge "Word meaning" and "Saved to dictionary": the sheet carries Sarah's save line, then Save goes straight on to the team */
(function(){const si=B.findIndex(b=>b.id==='sheet'),di=B.findIndex(b=>b.id==='dict');if(si<0||di<0)return;
  Object.assign(B[si],{n:'Word meaning · save it',t:88.05,hold:91.6});delete B[si].nobub;B.splice(di,1)})();
let svDone=false,svGo=false,svWait=0;
const SVI='<svg width="14" height="16" viewBox="0 0 14 16"><path d="M2 1.5h10v13L7 11l-5 3.5z" fill="none" stroke="#0D0B16" stroke-width="1.8" stroke-linejoin="round"/></svg>';
function svNext(){svGo=false;const ti=B.findIndex(b=>b.id==='team');if(ti>=0&&B[cur].id==='sheet')jump(ti)}
function svSave(){if(B[cur].id!=='sheet'||svDone)return;svDone=true;const b=$('#save');b.classList.add('saved');
  b.innerHTML='<svg width="16" height="16" viewBox="0 0 24 24"><path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#05221B" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>Saved to dictionary';
  const bd=window.award?window.award('word'):0;svWait=performance.now()+bd;
  if(waiting)setTimeout(svNext,Math.max(750,bd));else svGo=true}
setTimeout(()=>{$('#save').onclick=svSave;$('#scrim').onclick=svSave},0);
HOOK.enter.push(b=>{if(b.id!=='sheet')return;svDone=false;svGo=false;const e=$('#save');e.classList.remove('saved');e.innerHTML=SVI+'Save word to dictionary'});
HOOK.tick.push(()=>{if(svGo&&waiting&&B[cur]&&B[cur].id==='sheet'&&performance.now()>=svWait)setTimeout(svNext,450),svGo=false});
function dsScenes(){const g=G[GOAL],S=k=>$(`.sc[data-sc="${k}"]`);if(!g||window.DS_REELS)return;
  const br=[6,10,14,8,12,16,9,6,11].map(h=>`<s style="height:${h}px"></s>`).join('');
  const card=(cls,at,top,img,tg,tgc,c)=>`<div class="dsl ${cls} a" data-at="${at}" style="top:${top}px"><div class="dsp"><img src="assets/scenes/${img}.jpg" alt="">
    <div class="tx"><span class="tg ${tgc}">${tg}</span><span class="q">“${c.line}”</span></div></div></div>`;
  S('life').innerHTML=card('work',18.6,404,'work','Work','w',g.work)+card('pers',20.0,584,'life','Personal life','p',{line:'Let\u2019s meet for dinner tonight?'});
  const sn=$('.sc[data-sc="john"] .scn2');if(sn&&!sn.querySelector('.ph')&&false)sn.insertAdjacentHTML('afterbegin','<img class="ph" src="assets/scenes/cafe.jpg" alt="">');
  ['office','meeting','dinner'].forEach((k,i)=>{const im=$$('.sc[data-sc="john"] .jrow2 img')[i];if(im){im.src=`assets/scenes/${k}.jpg`;im.className='th'}});
  const jw=$('.sc[data-sc="john"]');if(jw&&!jw.querySelector('.pcd')){
    [['p1',107.1,'meetingroom','Your team stand-up'],['p2',108.15,'meeting','Presenting to a client'],['p3',108.95,'dinner','Dinner with friends']].forEach(([c,at,img,t])=>
      jw.insertAdjacentHTML('beforeend',`<div class="pcd ${c} a" data-at="${at}"><img src="assets/scenes/${img}.jpg" alt=""><span>${t}</span></div>`))}
  S('next').innerHTML=`<div class="ahc n1 a" data-at="146.5"><em>Next</em><b>Fun exercises</b><small>Built from what you just said</small></div>
    <div class="ahc n2 a" data-at="151.5"><em>Soon</em><b>Your learning journey</b><small>Planned around your level</small></div>`;
  /* John's first scenario follows the learner's goal */
  const SCN={career:['g_career','Career','Your first job interview','So, tell me about yourself.',['experience','strengths','team']],
    ielts:['g_ielts','IELTS speaking','Part 1: Your hometown','Where are you from?',['describe','compare','opinion']],
    personal:['cafe','Daily life','Ordering at a café','Hi! What can I get you today?',['menu','order','bill']],
    travel:['g_travel','Travel','At the airport','May I see your passport?',['boarding','gate','luggage']],
    school:['g_school','School','Your class presentation','Can you tell us about your project?',['explain','example','summary']]}[GOAL]||null;
  const sn2=$('.sc[data-sc="john"] .scn2');if(SCN&&sn2){sn2.innerHTML=`<img class="ph" src="assets/scenes/${SCN[0]}.jpg" style="object-position:50% ${{g_school:'62%',g_ielts:'38%',g_travel:'42%'}[SCN[0]]||'30%'}" alt=""><em class="tag j">${SCN[1]}</em><div class="ttl">${SCN[2]}</div><div class="qt">${SCN[3]}</div>`;
    const lr=$('.sc[data-sc="john"] .words2 .lr');if(lr)lr.innerHTML=SCN[4].map((w,i)=>`<span class="${i?'':'on'}">${w}</span>`).join('')}
  /* lesson complete: line icons, medal centred in the gap */
  const LI={mic:'<rect x="9" y="3.5" width="6" height="11" rx="3"/><path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v2.5"/>',book:'<path d="M12 6.5C10.3 5.2 8 4.5 4.5 4.5v13c3.5 0 5.8.7 7.5 2 1.7-1.3 4-2 7.5-2v-13c-3.5 0-5.8.7-7.5 2zM12 6.5v13"/>',
    lines:'<rect x="4.5" y="4" width="15" height="16" rx="2.5"/><path d="M8 9h8M8 12.5h8M8 16h5"/>'};
  $$('.sc[data-sc="done"] .dr img').forEach((im,i)=>{const k=['mic','book','lines'][i];im.outerHTML=`<svg class="li" viewBox="0 0 24 24" fill="none" stroke="#F5F4FA" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">${LI[k]}</svg>`});
  const yt=$('.sc[data-sc="lots"] .youtalk span');
  if(yt)yt.innerHTML='<svg viewBox="0 0 24 24"><path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#86DCC8" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>You do most of the talking';
}
'''
def apply(s,reels=False):
    s=R(s,"</style>",CSS+"</style>")
    s=R(s,"/* ---------- Build ---------- */",("window.DS_REELS=1;\n" if reels else "")+JS+"/* ---------- Build ---------- */")
    s=s.replace("rev1Scenes();","rev1Scenes();dsScenes();")
    return s
