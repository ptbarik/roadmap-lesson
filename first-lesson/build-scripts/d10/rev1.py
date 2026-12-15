# Revision 1 (baseline feedback, 2026-11-25): bigger Sarah in the top dock, lighter scenes, +2px subtitles, no orphans.
def R(s,a,b,cnt=1):
    assert a in s,'MISSING '+a[:90];return s.replace(a,b,cnt)
CSS='''
/* ===== rev1 · subtitles +2px, everywhere ===== */
.bt{font-size:20px;line-height:28px}.bt.hi{font-size:18px;line-height:27px}
.bt small,.cap small{font-size:15px;line-height:20px}
.cap{font-size:26px;line-height:33px}.cap.hi{font-size:23px;line-height:34px}
body[data-s=corner] .bt{font-size:18px;line-height:25px}body[data-s=corner] .bt.hi{font-size:17px;line-height:26px}
body[data-s=corner] .bt small{font-size:14.5px;line-height:19px}
/* ===== rev1 · never leave a word hanging on its own line ===== */
#screen{text-wrap:pretty}
.bt,.cap,.bt small,.cap small,.ttl3,.sub3,.hero,.big,.yours,.morph{text-wrap:balance}
/* ===== rev1 · top dock: Sarah large enough to see her face ===== */
body[data-lay=e][data-s=corner] #stage{transform:translateY(-10px)}
body[data-lay=e][data-s=corner] #bubble{min-height:128px;padding-left:136px;top:110px}
body[data-lay=e][data-s=corner] .bt{left:136px}
body[data-lay=e][data-s=corner] #bubble .spk{left:136px;top:18px}
/* ===== rev1 · confidence: hesitation melts into confident speech ===== */
.hz{position:absolute;padding:9px 16px;border-radius:999px;font:500 17px var(--F);color:#A29EB8;background:#FFFFFF0A;box-shadow:inset 0 0 0 1.5px #FFFFFF26;border:0;transition:opacity .6s var(--eio) var(--d,0s),transform .9s var(--ease) var(--d,0s),filter .6s var(--d,0s)}
.hz{--from:translateY(14px) scale(.85)}
.hz.in{animation:hzw 2.4s ease-in-out infinite;animation-delay:var(--w,0s)}
@keyframes hzw{0%,100%{translate:0 0;rotate:var(--r,0deg)}25%{translate:-2px 1px}50%{translate:1px -2px;rotate:calc(var(--r,0deg) + 1.5deg)}75%{translate:2px 1px}}
.cfx.hl .hz{opacity:0!important;filter:blur(6px);transform:translateY(30px) scale(.8)!important;transition-delay:calc(var(--d,0s)*.4)}
.cf2{position:absolute;left:0;right:0;display:flex;justify-content:center}
.cf2 span{padding:12px 20px;border-radius:999px;background:linear-gradient(180deg,#7A71FF,#5F55F5);box-shadow:0 14px 30px -12px #5F55F5;font:600 18px var(--F);color:#fff;opacity:0;transform:translateY(20px) scale(.9);transition:opacity .5s var(--d),transform .8s var(--spring) var(--d)}
.cfx.hl .cf2 span{opacity:1;transform:none}
/* ===== rev1 · a few weeks: you are here, then here ===== */
.yh{position:absolute;left:24px;width:364px;height:300px}
.yh svg{position:absolute;inset:0;overflow:visible}
.yh .pth{stroke-dasharray:1 1;stroke-dashoffset:1;transition:stroke-dashoffset 1.4s var(--ease)}
.yh.in .pth{stroke-dashoffset:0}
.yh .ptA,.yh .ptB{position:absolute;display:flex;flex-direction:column;align-items:center;gap:10px}
.yh .dt{border-radius:50%}
.yh .ptA .dt{width:18px;height:18px;background:#615C78;box-shadow:0 0 0 6px #FFFFFF0D}
.yh .ptB .dt{width:34px;height:34px;background:radial-gradient(circle at 35% 30%,#FFF3C4,#FFC96E);box-shadow:0 0 0 8px #FFC96E22,0 0 40px #FFC96E88;transform:scale(.2);opacity:0;transition:all .8s var(--spring)}
.yh.hl .ptB .dt{transform:none;opacity:1}
.yh .lb{font:600 13px/16px var(--F);letter-spacing:.08em;text-transform:uppercase;color:var(--t2)}
.yh .ptB .lb{color:#FFD46B;opacity:0;transition:opacity .5s .3s}.yh.hl .ptB .lb{opacity:1}
.yh .bars{display:flex;align-items:center;gap:3px;height:26px}.yh .bars i{width:3px;border-radius:2px}
.yh .ptA .bars i{background:#615C78}
.yh .ptB .bars i{background:#FFD46B;animation:vb 1.1s ease-in-out infinite alternate;opacity:0;transition:opacity .4s .5s}.yh .ptB .bars i:nth-child(odd){animation-delay:.3s}.yh.hl .ptB .bars i{opacity:1}
.rx2{position:absolute;padding:8px 14px;border-radius:999px;background:#F5F4FA;color:#0D0B16;font:600 15px var(--F);box-shadow:0 12px 26px -10px #000;--from:scale(.4) translateY(10px);transition:opacity .3s,transform .6s var(--spring)!important}
/* ===== rev1 · translate: the word turns into your language ===== */
.tflip{position:absolute;left:56px;width:300px;height:170px;perspective:900px}
.tflip .fi{position:absolute;inset:0;transform-style:preserve-3d;transition:transform 1s var(--ease)}
.tflip .fa,.tflip .fb{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;border-radius:28px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;background-image:linear-gradient(180deg,#1C1930,#15131F);box-shadow:inset 0 0 0 1px #FFFFFF1A,0 30px 50px -24px #000}
.tflip .fb{transform:rotateY(180deg);box-shadow:inset 0 0 0 1.5px var(--v),0 0 50px #8B84FF33}
.tflip b{font:600 42px/48px var(--F);letter-spacing:-.02em}.tflip small{font:500 14px var(--F);color:var(--t2)}
.tflip .fa b{color:#FFF3D6}
.tflip.hl .fi,body.hion .tflip .fi{transform:rotateY(180deg)}
.tlr{position:absolute;left:0;right:0;display:flex;justify-content:center;gap:8px}
.tlr span{padding:8px 14px;border-radius:999px;background:#FFFFFF0D;box-shadow:inset 0 0 0 1px #FFFFFF1A;font:500 15px/18px var(--F);color:var(--t2);opacity:0;transform:translateY(10px);transition:opacity .4s var(--d),transform .6s var(--spring) var(--d)}
.tlr.in span{opacity:1;transform:none}.tlr span.on{background:#8B84FF2E;box-shadow:inset 0 0 0 1.5px var(--v);color:#fff}
/* ===== rev1 · speaking: three chips, one wins ===== */
.sk3{position:absolute;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:10px;height:120px}
.sk3 span{padding:12px 20px;border-radius:999px;background:#FFFFFF0D;box-shadow:inset 0 0 0 1.5px #FFFFFF26;font:600 18px var(--F);color:#D9D6E8;transition:all .8s var(--ease)}
.sk3.hl span{opacity:.18;transform:scale(.82);filter:blur(1px)}
.sk3.hl span.k{opacity:1;filter:none;transform:scale(1.45);background:#5BE3A61F;box-shadow:inset 0 0 0 1.5px var(--mint),0 0 40px #5BE3A633;color:#fff}
.sk3s{position:absolute;left:0;right:0;text-align:center;font:500 15px var(--F);color:var(--mint);opacity:0;transform:translateY(8px);transition:all .6s var(--ease) .4s}
.sk3.hl+.sk3s{opacity:1;transform:none}
/* ===== rev1 · speak a lot: one question, your voice keeps going ===== */
.q1{position:absolute;left:24px;display:flex;flex-direction:column;gap:6px}
.q1 small{font:600 11px/14px var(--F);letter-spacing:.08em;text-transform:uppercase;color:var(--v2)}
.q1 .bub{max-width:280px}
.vstk{position:absolute;right:24px;display:flex;flex-direction:column;align-items:flex-end;gap:10px}
.vstk .vn{transform-origin:100% 50%}.vstk .vn .bars i{animation:vb 1.1s ease-in-out infinite alternate}.vstk .vn .bars i:nth-child(odd){animation-delay:.3s}
.vstk .vn.a{--from:translateX(20px) scale(.9)}
.youtalk{position:absolute;left:0;right:0;display:flex;justify-content:center}
.youtalk span{display:inline-flex;align-items:center;gap:8px;padding:9px 16px;border-radius:999px;background:#5BE3A61A;box-shadow:inset 0 0 0 1px #5BE3A666;color:var(--mint);font:600 15px var(--F)}
'''
JS=r'''
/* ===== rev1 scenes ===== */
LAYS.e={corner:[24,124,104],up:[24,124,104],exit:[-130,124,104],shift:-10};
const CONF2={career:['Let me explain.','Here’s my update.','I have an idea.'],ielts:['In my opinion…','For example…','To sum up…'],personal:['Guess what happened!','I’d love that.','Let me tell you.'],travel:['A table for two, please.','Where’s the station?','Can I get the bill?'],school:['I have a question.','I think the answer is…','Can I go first?']};
function rev1Scenes(){
 const g=G[GOAL],S=k=>$(`.sc[data-sc="${k}"]`),BARS=n=>Array.from({length:n},(_,i)=>`<i style="height:${6+((i*53)%18)}px"></i>`).join('');
 const HZ=[['umm…',70,350,-4],['uhh…',236,330,3],['I… I…',40,440,2],['how do I say…',190,430,-2],['ehm…',120,520,4],['…',290,505,-3]];
 S('conf').innerHTML=`<div class="cfx" data-hl="11.3" style="position:absolute;inset:0">
   ${HZ.map((h,i)=>`<span class="hz a" data-at="${(9.3+i*.18).toFixed(2)}" style="left:${h[1]}px;top:${h[2]}px;--r:${h[3]}deg;--w:${(i*.3).toFixed(1)}s;--d:${(i*.06).toFixed(2)}s">${h[0]}</span>`).join('')}
   ${(CONF2[GOAL]||CONF2.career).map((t,i)=>`<div class="cf2" style="top:${370+i*70}px"><span style="--d:${(.25+i*.22).toFixed(2)}s">${t}</span></div>`).join('')}</div>`;
 S('weeks').innerHTML=`<div class="yh a" data-at="14.15" data-hl="15.85" style="top:330px;--from:translateY(0)">
   <svg width="364" height="300" viewBox="0 0 364 300"><path class="pth" d="M52 236C120 236 140 120 300 74" fill="none" stroke="#FFFFFF33" stroke-width="2.5" stroke-dasharray="1 1" pathLength="1"/></svg>
   <div class="ptA" style="left:12px;top:210px"><span class="bars">${BARS(6)}</span><span class="dt"></span><span class="lb">Today</span></div>
   <div class="ptB" style="left:248px;top:22px"><span class="bars">${BARS(10)}</span><span class="dt"></span><span class="lb">In 4 weeks</span></div></div>
   <div class="rx2 a" data-at="16.3" style="left:40px;top:300px">😮 Is that you?</div><div class="rx2 a" data-at="16.9" style="left:96px;top:352px">👏 So clear!</div>`;
 S('tip').innerHTML=`<div class="tflip a" data-at="23.9" data-hl="27.6" style="top:380px"><div class="fi"><div class="fa"><b>confidence</b><small>Don’t know this word?</small></div><div class="fb"><b>आत्मविश्वास</b><small>confidence</small></div></div></div>
   <div class="tlr a" data-at="26.8" style="top:586px;--from:translateY(0)"><span style="--d:0s">English</span><span class="on" style="--d:.1s">हिन्दी</span><span style="--d:.2s">தமிழ்</span><span style="--d:.3s">বাংলা</span></div>`;
 S('speak').innerHTML=`<div class="sk3 a" data-at="30.4" data-hl="32.85" style="top:400px"><span>Reading</span><span class="k">Speaking</span><span>Listening</span></div><div class="sk3s" style="top:520px">The fastest way to fluency</div>`;
 S('lots').innerHTML=`<div class="q1 a" data-at="34.5" style="top:350px"><small>Sarah asks</small><div class="bub">${g.chat[0]}</div></div>
   <div class="vstk" style="top:450px">${[[7,'0:04',35.1],[11,'0:07',35.9],[15,'0:12',36.7]].map(v=>`<div class="vn a" data-at="${v[2]}"><span class="pl">${ICO.play}</span><span class="bars">${BARS(v[0])}</span><span class="dur">${v[1]}</span></div>`).join('')}</div>
   <div class="youtalk a" data-at="37.4" style="top:650px"><span>🎙️ You do most of the talking</span></div>`;
}
'''
def apply(s):
    s=R(s,"</style>",CSS+"</style>")
    s=R(s,"/* ---------- Build ---------- */",JS+"/* ---------- Build ---------- */")
    s=R(s,"buildGoal();applyLayout(LAY,false);","buildGoal();rev1Scenes();applyLayout(LAY,false);")
    s=R(s,"buildGoal();if(hasRun&&cur>=0)","buildGoal();rev1Scenes();if(hasRun&&cur>=0)")
    return s
