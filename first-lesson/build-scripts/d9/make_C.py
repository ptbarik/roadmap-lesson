# Direction C · "Do it": interactive, guided. Sarah pauses for one light move at a time; your answers shape the lesson.
import sys;sys.path.insert(0,'d9');from base import base,R
s=base('c','Do it','interactive, guided')
CSS='''
/* ================= Direction C · Do it ================= */
/* Sarah top-left with her line beside her; the bottom belongs to you */
body[data-lay=x][data-s=corner] #stage{transform:translateY(-70px)}
body[data-lay=x][data-s=corner] #bubble{left:142px;width:246px;top:118px;transform-origin:0 0}
body[data-lay=x][data-s=corner] #caps{transform:translate(30px,-340px) scale(.8)}
/* move tracker: six small moves in this lesson */
#moves{position:absolute;left:0;right:0;top:100px;display:flex;justify-content:center;gap:6px;z-index:21;transition:opacity .4s}
#moves i{width:22px;height:5px;border-radius:3px;background:#FFFFFF1F;transition:all .5s var(--spring)}
#moves i.on{background:var(--mint);box-shadow:0 0 8px #5BE3A688}
#moves i.now{background:var(--v);animation:pulse2 1.2s ease-in-out infinite}
@keyframes pulse2{50%{opacity:.45}}
body.bk #moves,body.ex #moves{opacity:0}
/* your move */
#ask{position:absolute;left:12px;right:12px;bottom:18px;z-index:19;padding:18px 18px 18px;border-radius:28px;background:#15131FF2;-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);box-shadow:inset 0 0 0 1px #8B84FF55,0 -20px 50px -10px #000c;transform:translateY(120%);transition:transform .65s var(--ease)}
#ask.on{transform:none}
#ask .yl{display:flex;align-items:center;gap:8px;font:600 11px/14px var(--F);letter-spacing:.1em;text-transform:uppercase;color:var(--mint)}
#ask .yl i{width:8px;height:8px;border-radius:50%;background:var(--mint);animation:pulse2 1.2s infinite}
#ask .q{font:600 20px/27px var(--F);letter-spacing:-.01em;margin:8px 0 14px}
#ask .q .gap{display:inline-block;min-width:76px;border-bottom:2px solid var(--v2);text-align:center;color:var(--mint);transition:all .3s}
#ask .op{display:flex;flex-wrap:wrap;gap:8px}
#ask .op button{padding:12px 16px;border-radius:16px;background:#FFFFFF0D;box-shadow:inset 0 0 0 1px #FFFFFF1F;font:500 15px var(--F);transition:all .3s var(--ease)}
#ask .op button:active{transform:scale(.96)}
#ask .op button.pick{background:#8B84FF2E;box-shadow:inset 0 0 0 1.5px var(--v)}
#ask .op button.right{background:#5BE3A61F;box-shadow:inset 0 0 0 1.5px var(--mint);color:var(--mint)}
#ask .op button.wrong{background:#FF8A8A1A;box-shadow:inset 0 0 0 1.5px #FF8A8A;color:#FFB3B3;animation:shake .35s}
@keyframes shake{25%{transform:translateX(-5px)}75%{transform:translateX(5px)}}
#ask .op.img{display:grid;grid-template-columns:repeat(3,1fr)}
#ask .op.img button{padding:0;height:110px;border-radius:16px;overflow:hidden;position:relative}
#ask .op.img img{width:100%;height:100%;object-fit:cover;transition:transform .5s}
#ask .op.img span{position:absolute;left:6px;bottom:6px;padding:3px 8px;border-radius:999px;background:#0D0B16B3;font:600 11px var(--F)}
#ask .fb{display:flex;align-items:center;gap:10px;margin-top:14px;font:500 14px/20px var(--F);color:var(--t2);opacity:0;transform:translateY(6px);transition:all .4s}
#ask .fb.on{opacity:1;transform:none}#ask .fb b{color:var(--mint);font-weight:600}
#ask .fb img{width:26px;height:26px;border-radius:50%;object-fit:cover}
body.asking #sarah .ph{animation:lis 1.6s ease-in-out infinite}
@keyframes lis{50%{box-shadow:0 0 0 6px #5BE3A633,0 0 30px #5BE3A655}}
body.asking #player{opacity:0!important;pointer-events:none!important}
/* "you told me" chips that stay in the lesson */
.mine{position:absolute;right:24px;padding:8px 12px;border-radius:14px 14px 4px 14px;background:var(--v5);font:500 14px var(--F);box-shadow:0 10px 20px -10px #000;--from:translateY(10px) scale(.9)}
.mine{opacity:0;transform:translateY(10px) scale(.9);transition:all .5s var(--spring)}.mine.in{opacity:1;transform:none}
.cl{position:absolute;left:24px;width:364px;padding:20px;border-radius:24px;background-image:linear-gradient(180deg,#1C1930,#15131F);box-shadow:inset 0 0 0 1px #FFFFFF14}
.cl .s2{font:600 22px/30px var(--F);margin-top:8px}.cl .s2 .gap{display:inline-block;min-width:96px;border-bottom:2px dashed #FFFFFF55;text-align:center;color:var(--mint)}
'''
s=R(s,"</style>",CSS+"</style>")
s=R(s,'<div id="tip">','<div id="moves"><i></i><i></i><i></i><i></i><i></i><i></i></div>\n  <div id="ask"><div class="yl"><i></i>Your move</div><div class="q"></div><div class="op"></div><div class="fb"></div></div>\n  <div id="tip">')
JS=r'''
/* ================= Direction C logic ================= */
LAYS.x={corner:[24,114,104],up:[24,114,104],exit:[-150,114,104],shift:-70};
const MOVES=[];function mark(k){const m=$$('#moves i');m.forEach((e,i)=>{e.classList.toggle('on',MOVES.includes(i));e.classList.toggle('now',i===k&&!MOVES.includes(i))})}
function ask(o){const A=$('#ask');A.querySelector('.q').innerHTML=o.q;const op=A.querySelector('.op');op.className='op'+(o.img?' img':'');
  op.innerHTML=o.opts.map((x,i)=>o.img?`<button data-i="${i}"><img src="assets/scenes/${x[1]}.jpg" alt=""><span>${x[0]}</span></button>`:`<button data-i="${i}">${x}</button>`).join('');
  const fb=A.querySelector('.fb');fb.classList.remove('on');fb.innerHTML='';
  let done=false;op.querySelectorAll('button').forEach(btn=>btn.onclick=e=>{e.stopPropagation();if(done)return;const i=+btn.dataset.i;
    if(o.right!==undefined&&i!==o.right&&!o.lenient){btn.classList.add('wrong');fb.innerHTML=`<img src="assets/sarah.png" alt="">${o.hint}`;fb.classList.add('on');return}
    done=true;btn.classList.add(o.right===undefined?'pick':'right');if(o.gap)A.querySelector('.q .gap').textContent=o.opts[i];
    fb.innerHTML=`<img src="assets/sarah.png" alt=""><span>${o.say(i)}</span>`;fb.classList.add('on');MOVES.push(o.k);mark(-1);if(o.after)o.after(i);
    setTimeout(resume,o.wait||1500)});
  A.classList.add('on');body.classList.add('asking');mark(o.k)}
function unask(){$('#ask').classList.remove('on');body.classList.remove('asking')}
const PICK={};
const P=(t,o)=>PAUSES.push({t,show:()=>ask(o),hide:unask});
P(13.7,{k:0,q:'Which sounds most like you today?',opts:['I pause a lot','I translate in my head','I go quiet in meetings'],say:i=>['Pauses fade with practice. <b>We’ll train quick replies.</b>','Very common. <b>We’ll help you think in English.</b>','We’ll start small, so <b>speaking up feels easy.</b>'][i],after:i=>PICK.pain=i});
P(21.2,{k:1,q:'Where do you want to speak better first?',opts:['💼 At work','👋 With friends','✈️ When I travel'],say:i=>`Got it. I’ll bring in <b>${['work','everyday','travel'][i]} situations</b> first.`,after:i=>{PICK.where=i;const c=$('#mineW');if(c){c.textContent=['💼 Work first','👋 Friends first','✈️ Travel first'][i];c.classList.add('in')}}});
P(32.22,{k:2,q:'Guess first. The fastest way to fluency is…',opts:['Reading','Listening','Speaking'],right:2,lenient:true,say:i=>i===2?'<b>You got it.</b> Let’s hear me say it.':'Good guess, but <b>listen to this…</b>',wait:1300});
P(109.8,{k:4,q:'Where would you say “Can I see the menu?”',img:1,opts:[['Café','cafe'],['Office','office'],['Meeting','meeting']],right:0,hint:'Hmm, think about where you order food.',say:()=>'<b>Exactly.</b> John will roleplay this with you.'});
P(118.2,{k:5,q:'Lisa’s turn. Fix it: I will <span class="gap">____</span> fluent.',opts:['becomes','became','become'],right:2,gap:1,hint:'After “will”, use the base verb.',say:()=>'<b>Correct.</b> will + base verb. Always.'});
HOOK.enter.push(b=>{if(b.id==='word')mark(3);if(b.id==='dict'&&!MOVES.includes(3)){MOVES.push(3);mark(-1)}});
HOOK.jump.push(b=>{unask()});
function buildC(){
 const S=k=>$(`.sc[data-sc="${k}"]`);
 S('life').insertAdjacentHTML('beforeend','<div class="mine" id="mineW" style="top:640px"></div>');
 S('lisa').innerHTML=`<div class="cl a" data-at="114.2" style="top:300px"><div class="eb2">Learner said</div><div class="s2">I will <s style="color:#FF9A9A">becomes</s> a fluent English speaker.</div></div>
   <div class="cl a" data-at="116.7" style="top:440px"><div class="eb2" style="color:var(--mint)">Can you fix it?</div><div class="s2">I will <span class="gap">?</span> a fluent English speaker.</div></div>`;
}
'''
s=R(s,"/* ---------- Build ---------- */",JS+"/* ---------- Build ---------- */")
s=R(s,"buildGoal();applyLayout(LAY,false);","buildGoal();buildC();applyLayout(LAY,false);")
open('prototype/dir-c.html','w',encoding='utf-8').write(s);print('C built',len(s))
