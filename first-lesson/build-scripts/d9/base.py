# Shared base for the three Day 1 directions: the v3 engine trimmed to N1–N3 (Introduction), plus hooks.
import re
def R(s,a,b,cnt=1):
    assert a in s,'MISSING '+a[:90];return s.replace(a,b,cnt)
def base(dir_key,dir_name,dir_sub):
    s=open('prototype/option-d3.html',encoding='utf-8').read()
    # 1 · keep the Introduction only (N1–N3): drop everything after the "Introduction Done" bookend
    i=s.index(" {id:'onto',");j=s.index(" {id:'home',");j=s.index('\n',j)+1
    s=s[:i]+s[j:]
    s=R(s,"$('#review').onclick=()=>{const k=BK[B[cur].id];if(k&&k.cta)jump(cur+1)};","$('#review').onclick=()=>{if(B[cur].id==='bookend')body.classList.add('done')};")
    s=re.sub(r'<div class="over" id="end">.*?</div>','<div class="over" id="end"><h2>That\'s the Introduction</h2><p>N1 to N3 complete. In the app, Part 2 (pronunciation) starts next.</p><button class="cta" id="again">Watch again</button></div>',s,count=1,flags=re.S)
    # 2 · panel: direction switch instead of the layout switch
    i=s.index('<div id="lsw">');j=s.index('</div></div>',i)+12
    DIRS=[('option-d3.html','Baseline','v3'),('dir-a.html','A','Step inside'),('dir-b.html','B','See it'),('dir-c.html','C','Do it')]
    sw='<div id="lsw"><div class="gl">Direction</div><div class="gb">'+''.join(f'<a href="{h}" class="{"cur" if h==f"dir-{dir_key}.html" else ""}"><b>{k}</b>{n}</a>' for h,k,n in DIRS)+'</div></div>'
    s=s[:i]+sw+s[j:]
    s=s.replace('#lsw button{','#lsw a{text-decoration:none;',1).replace('#lsw button b{','#lsw a b{',1).replace('#lsw button.cur{','#lsw a.cur{',1).replace('#lsw button.cur b{','#lsw a.cur b{',1)
    s=re.sub(r'<div class="sub">.*?</div>',f'<div class="sub">{dir_name} · {dir_sub}</div>',s,count=1)
    s=R(s,'<title>Stimuler Day 1 · Option D v3</title>',f'<title>Stimuler Day 1 · Direction {dir_key.upper()} · {dir_name}</title>')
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
    s=R(s,"let LAY=(Q.get('layout')||'a').toLowerCase();if(!LAYS[LAY])LAY='a';",f"let LAY='{ {'a':'z','b':'y','c':'x'}[dir_key] }';")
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
    return s
