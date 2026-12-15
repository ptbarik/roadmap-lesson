# Step inside (Photos, and so Reels 2.0) · 2026-12-04: Baseline's growth graph over the "few weeks of practice" photos.
# The practice photo stays for the whole line (the surprise photo is no longer used here). Over both, the graph draws in time with Sarah's words: Today → In 4 weeks, then the reactions.

CSS = r'''
/* ===== growth graph over the photos ===== */
html body .sc[data-sc=weeks]{display:none!important}
#scn .si[data-k=practice]{inset:0!important;width:100%!important;height:100%!important;translate:0 -110px;animation:none!important;transform:scale(1)!important}
#wkg{position:absolute;left:24px;width:364px;top:330px;height:244px;z-index:5;pointer-events:none;opacity:0;transform:translateY(14px);transition:opacity .5s var(--eio),transform .7s cubic-bezier(.2,1.1,.3,1)}
#wkg.in{opacity:1;transform:none}
#wkg::before{content:"";position:absolute;left:-40px;right:-40px;top:-110px;bottom:-90px;z-index:-1;background:linear-gradient(180deg,#16182800 0%,#16182899 20%,#161828D4 42%,#161828E0 62%,#161828B3 80%,#16182800 100%)}
#wkg svg{position:absolute;left:0;top:0;width:364px;height:244px;overflow:visible}
#wkg .wkgd{stroke:#FFFFFF2E;stroke-width:1;stroke-dasharray:3 5}
#wkg .wkar{fill:url(#wkgA)}
#wkg .wkln{fill:none;stroke:url(#wkgL);stroke-width:4.5;stroke-linecap:round;stroke-dasharray:1 1;filter:drop-shadow(0 0 10px #F2C94CAA) drop-shadow(0 0 2px #000)}
#wkg .wkd0{fill:#0D0B16;stroke:#F2C94C;stroke-width:2.5;opacity:0;transition:opacity .4s}
#wkg .wkd1{fill:#FFD25E;stroke:#0D0B16;stroke-width:3;paint-order:stroke;filter:drop-shadow(0 0 8px #F2C94CCC);opacity:0;transform-box:fill-box;transform-origin:center;transform:scale(.2);transition:opacity .3s,transform .55s cubic-bezier(.2,1.8,.4,1)}
#wkg.t0 .wkd0{opacity:1}
#wkg .wkd0{fill:#FFFFFF;stroke:#0D0B16;stroke-width:3;paint-order:stroke;filter:drop-shadow(0 0 6px #FFFFFF99);transform-box:fill-box;transform-origin:center;transform:scale(.3);transition:opacity .3s,transform .5s cubic-bezier(.2,1.8,.4,1)}#wkg.t0 .wkd0{transform:none}
#wkg .wkw{fill:#0D0B16;stroke:#FFD25E;stroke-width:2;opacity:0;transform-box:fill-box;transform-origin:center;transform:scale(.3);transition:opacity .25s,transform .45s cubic-bezier(.2,1.8,.4,1)}#wkg .wkw.on{opacity:1;transform:none}#wkg.t1 .wkd1{opacity:1;transform:none}
#wkg .wkl{position:absolute;font:500 14px/18px var(--F);padding:5px 11px;border-radius:999px;background:#0D0B16CC;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);box-shadow:inset 0 0 0 1px #FFFFFF1A;text-shadow:none;opacity:0;transform:translateY(6px);transition:opacity .4s,transform .5s cubic-bezier(.2,1.3,.4,1)}
#wkg .wkl.wkday{left:8px;top:220px;color:#E2DFEE}
#wkg .wkl.wkend{right:-6px;top:-22px;color:#FFD25E;font-weight:600;box-shadow:inset 0 0 0 1px #F2C94C55}
#wkg.t0 .wkl.wkday,#wkg.t1 .wkl.wkend{opacity:1;transform:none}
#wkg .wkr{position:absolute;left:0;display:inline-flex;align-items:center;gap:8px;height:38px;padding:0 16px 0 5px;border-radius:999px;background:#F5F4FA;color:#17151F;font:600 15px var(--F);box-shadow:0 12px 26px -10px #000C;
  opacity:0;transform:translateX(-10px) scale(.9);transform-origin:0 50%;transition:opacity .35s,transform .55s cubic-bezier(.2,1.5,.4,1)}
#wkg .wkr i{width:28px;height:28px;border-radius:50%;background:#ECEAF6;display:grid;place-items:center;font-style:normal;font-size:15px}
#wkg .wkr.r1{top:24px}#wkg .wkr.r2{top:72px}
#wkg .wkr.on{opacity:1;transform:none}
'''

HTML = '''<div id="wkg"><svg viewBox="0 0 364 244"><defs><linearGradient id="wkgA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2C94C" stop-opacity=".34"/><stop offset=".7" stop-color="#F2C94C" stop-opacity=".06"/><stop offset="1" stop-color="#F2C94C" stop-opacity="0"/></linearGradient>
<linearGradient id="wkgL" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFE7A3"/><stop offset=".55" stop-color="#FFD25E"/><stop offset="1" stop-color="#FFC23A"/></linearGradient>
<clipPath id="wkgC"><rect class="wkcr" x="0" y="-20" width="0" height="280"/></clipPath></defs>
<line class="wkgd" x1="0" y1="34" x2="364" y2="34"/><line class="wkgd" x1="0" y1="120" x2="364" y2="120"/><line class="wkgd" x1="0" y1="206" x2="364" y2="206"/>
<path class="wkar" clip-path="url(#wkgC)" d="M36 206 C 120 202 196 186 254 146 C 296 116 318 78 336 34 L336 244 L36 244 Z"/>
<path class="wkln w2" pathLength="1" d="M36 206 C 120 202 196 186 254 146 C 296 116 318 78 336 34"/>
<g class="wkwk"></g>
<circle class="wkd0" cx="36" cy="206" r="7"/><circle class="wkd1" cx="336" cy="34" r="9"/></svg>
<span class="wkl wkday">Today</span><span class="wkl wkend">In 4 weeks</span>
<span class="wkr r1"><i>😮</i>Is that you?</span><span class="wkr r2"><i>👏</i>So clear!</span></div>'''

JS = r'''
/* growth graph: drawn by the voiceover clock. It starts at Today and climbs, slowly then steeply, to In 4 weeks */
(function(){$('#screen').insertAdjacentHTML('beforeend',WKG_HTML);const g=$('#wkg'),l2=g.querySelector('.w2'),cr=g.querySelector('.wkcr'),r1=g.querySelector('.r1'),r2=g.querySelector('.r2'),wk=g.querySelector('.wkwk');
  /* a small dot for each week along the line, lit as the line passes */
  const L=l2.getTotalLength(),WF=[.34,.6,.8],wd=WF.map(f=>{const p=l2.getPointAtLength(L*f),c=document.createElementNS('http://www.w3.org/2000/svg','circle');c.setAttribute('cx',p.x.toFixed(1));c.setAttribute('cy',p.y.toFixed(1));c.setAttribute('r','4');c.setAttribute('class','wkw');wk.appendChild(c);return[c,f]});
  const A=13.95,Z=18.2,D0=14.25,C0=14.5,D1=16.0;
  const ez=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,cl=x=>Math.max(0,Math.min(1,x));
  HOOK.tick.push(t=>{const b=B[cur],on=!!(b&&!b.app&&hasRun&&t>=A&&t<Z);g.classList.toggle('in',on);
    const c=ez(cl((t-C0)/(D1-C0)));
    l2.style.strokeDashoffset=(1-c).toFixed(4);const p=c>0?l2.getPointAtLength(L*c):{x:36};cr.setAttribute('width',p.x.toFixed(1));
    wd.forEach(([d,f])=>d.classList.toggle('on',on&&c>=f));
    g.classList.toggle('t0',on&&t>=D0);g.classList.toggle('t1',on&&t>=D1);r1.classList.toggle('on',on&&t>=16.35);r2.classList.toggle('on',on&&t>=16.95)});
})();
'''

def apply(s):
    import json
    # the practice photo, then the surprise photo
    a = "[13.75,'surprise']"
    assert a in s, 'BG timeline'
    s = s.replace(a, "[13.75,'practice']", 1)
    a = '<img class="si" data-k="surprise"'
    if a in s:
        s = s.replace(a, '<img class="si" data-k="practice" src="assets/scenes/practice.jpg" alt="">' + a, 1)
    else:
        s = s.replace('/* ---------- Build ---------- */', "(function(){const r=document.querySelector('#scn img.si[data-k=surprise]');if(r){const i=r.cloneNode();i.dataset.k='practice';i.src='assets/scenes/practice.jpg';r.before(i)}})();\n/* ---------- Build ---------- */", 1)
    s = s.replace('</style>', CSS + '\n</style>', 1)
    s = s.replace('/* ---------- Build ---------- */', 'const WKG_HTML=' + json.dumps(HTML) + ';\n' + JS + '/* ---------- Build ---------- */', 1)
    return s
