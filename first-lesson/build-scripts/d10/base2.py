# Shared base for the three Day 1 directions: the v3 engine trimmed to N1–N3 (Introduction), plus hooks.
import re,rev1,rev3
def R(s,a,b,cnt=1):
    assert a in s,'MISSING '+a[:90];return s.replace(a,b,cnt)
def base(dir_key,dir_name,dir_sub,layouts=None,full=True):
    s=open('prototype/option-d3.html',encoding='utf-8').read()
    # 1 · keep the Introduction only (N1–N3): drop everything after the "Introduction Done" bookend
    s=R(s," home:()=>T(()=>body.classList.add('done'),4500),","")
    s=re.sub(r'<div class="over" id="end">.*?</div>','<div class="over" id="end"><h2>That\'s Day 1</h2><p>Introduction, pronunciation and grammar done.</p><button class="cta" id="again">Watch again</button></div>',s,count=1,flags=re.S)
    # 2 · panel: direction switch instead of the layout switch
    i=s.index('<div id="lsw">');j=s.index('</div></div>',i)+12
    DIRS=[('baseline.html','1','Baseline','base'),('immersive-reels.html','2','Step inside','imm')]
    sw='<div id="lsw"><div class="gl">Flow · <a href="index.html" style="color:#A79BFF;padding:0;outline:0;background:none">all</a></div><div class="gb">'+''.join(f'<a href="{h}" class="{"cur" if c==dir_key else ""}"><b>{k}</b>{n}</a>' for h,k,n,c in DIRS)+'</div>'
    if layouts: sw+='<div class="gl" style="margin-top:1.2vh">Sarah + caption · keys 1–3</div><div class="gb">'+''.join(f'<button data-l="{l}"><b>{chr(97+i)}</b>{n}</button>' for i,(l,n) in enumerate(layouts))+'</div>'
    sw+='</div>'
    s=s[:i]+sw+s[j:]
    s=s.replace('#lsw button{','#lsw a,#lsw button{text-decoration:none;',1).replace('#lsw button b{','#lsw a b,#lsw button b{',1).replace('#lsw button.cur{','#lsw a.cur,#lsw button.cur{',1).replace('#lsw button.cur b{','#lsw a.cur b,#lsw button.cur b{',1)
    s=re.sub(r'<div class="sub">.*?</div>',f'<div class="sub">{dir_name} · {dir_sub}</div>',s,count=1)
    s=R(s,'<title>Stimuler Day 1 · Option D v3</title>',f'<title>Stimuler Day 1 · {dir_name}</title>')
    if layouts:
        km='{'+','.join(f"'{i+1}':'{l}'" for i,(l,n) in enumerate(layouts))+'}'
        s=R(s,"addEventListener('keydown',e=>{const m={'1':'a','2':'b','3':'c','4':'d','5':'e'}[e.key];if(m)applyLayout(m,true)});","addEventListener('keydown',e=>{const m="+km+"[e.key];if(m)applyLayout(m,true)});")
    else:
        s=R(s,"$$('#lsw button').forEach(b=>b.onclick=()=>applyLayout(b.dataset.l,true));","")
        s=R(s,"addEventListener('keydown',e=>{const m={'1':'a','2':'b','3':'c','4':'d','5':'e'}[e.key];if(m)applyLayout(m,true)});","")
    # 3 · hooks, pause points and chapters
    s=R(s,"const body=document.body,","const HOOK={tick:[],enter:[],jump:[],caption:[],chapter:[]};function hook(k,...a){(HOOK[k]||[]).forEach(f=>f(...a))}\nconst body=document.body,")
    s=R(s,"    setCap(t);ring(t);\n  }","    setCap(t);ring(t);hook('tick',t);\n  }")
    s=R(s,"  if(isEx)fillEx(b);","  if(isEx)fillEx(b);hook('enter',b);")
    s=R(s,"function jump(i,play=true){","function jump(i,play=true){hook('jump',B[i]);")
    s=R(s,"/* ---------- Build ---------- */",'''
/* Pause points: the voiceover stops for a moment of participation, then carries on. */
const PAUSES=[];let pauseNow=null;
HOOK.tick=(HOOK.tick||[]).concat([t=>{if(waiting||!hasRun)return;for(const p of PAUSES){if(!p.done&&t>=p.t&&t<p.t+.6&&B[cur]&&!B[cur].app){p.done=true;pauseNow=p;holdNow();p.show();break}}}]);
HOOK.jump=(HOOK.jump||[]).concat([b=>{for(const p of PAUSES)if(p.t>=b.t-.01)p.done=false;pauseNow=null}]);
function resume(){if(!pauseNow)return;const p=pauseNow;pauseNow=null;if(p.hide)p.hide();release();v.play().catch(()=>{})}
/* Chapters: N1 Meet Sarah → N2 Your coaches (to question 1/3) → N3 Your level (2/3, 3/3, done) */
const CH=[['N1','Meet Sarah',5.4,91.7],['N2','Your coaches',91.7,139.5],['N3','Your level',139.5,157.6]];
HOOK.tick.push(t=>{let k=0;CH.forEach((c,i)=>{const p=Math.max(0,Math.min(1,(t-c[2])/(c[3]-c[2])));document.documentElement.style.setProperty('--c'+i,p);if(t>=c[2])k=i});if(body.dataset.ch!=String(k)){body.dataset.ch=k;hook('chapter',k)}});
/* ---------- Build ---------- */''')
    if layouts:
        ok=[l for l,n in layouts]
        s=R(s,"let LAY=(Q.get('layout')||'a').toLowerCase();if(!LAYS[LAY])LAY='a';",f"let LAY=(Q.get('layout')||'{ok[0]}').toLowerCase();if(!{ok}.includes(LAY))LAY='{ok[0]}';")
    else:
        s=R(s,"let LAY=(Q.get('layout')||'a').toLowerCase();if(!LAYS[LAY])LAY='a';","let LAY='z';")
    # 4 · shared improvements from the research: "Can't speak now" and word-level colour feedback
    s=R(s,'<div id="tts2">Tap to speak</div>','<div id="tts2">Tap to speak</div>\n  <button id="cant">Can\'t speak now</button>')
    s=R(s,"</style>","""#cant{left:0;right:0;top:866px;text-align:center;font:500 13px var(--F);color:var(--t2);opacity:0;pointer-events:none;transition:opacity .3s;z-index:9}
body.mic.wait:not(.rec):not(.success) #cant{opacity:1;pointer-events:auto}
#exP .w.dim{color:#FFC96E}#exP .w.ok{color:var(--mint)}
</style>""")
    s=R(s,"$('#sx').onclick=","$('#cant').onclick=()=>{const b=B[cur];if(b.ex!==undefined&&waiting&&!micBusy)jump(cur+1)};\n$('#sx').onclick=")
    # replace the CSS-text helper so directions can wrap caption words for kinetic reveals
    s=s.replace("el.classList.toggle('hi',hi);el.innerHTML=html;","el.classList.toggle('hi',hi);el.innerHTML=html;hook('caption',el);",1)
    s=s.replace("el.classList.toggle('hi',hi);el.innerHTML=h2;","el.classList.toggle('hi',hi);el.innerHTML=h2;hook('caption',el);",1)
    s=rev1.apply(s)
    s=rev3.apply(s)
    import engage;s=engage.apply(s)
    return s
