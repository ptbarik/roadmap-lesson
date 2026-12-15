import json,os,html,shutil
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__));DL=os.path.expanduser('~/Downloads/Day 1 scene videos')
S=json.load(open(os.path.join(D,'shots.json')));E=html.escape
os.makedirs(os.path.join(DL,'stills'),exist_ok=True)
for s in S:Image.open(os.path.join(D,'src',s['k']+'.jpg')).resize((540,960)).save(os.path.join(DL,'stills',s['k']+'.jpg'),quality=85)
col={'SARAH':'#A79BFF','JOHN':'#6FC3FF','LISA':'#FFD84D'}
rows=''
for s in S:
    vids=''
    for t in (1,2):
        f=f"takes/{s['k']} {s['title']} - take {t}.mp4"
        ok=os.path.exists(os.path.join(DL,f))
        vids+=(f'<figure><video src="{E(f)}" poster="stills/{s["k"]}.jpg" muted loop playsinline autoplay data-in="{s["in"]}" data-slot="{s["slot"]}"></video><figcaption>Take {t}</figcaption></figure>' if ok else f'<figure><div class="miss">Take {t} not ready</div><figcaption>Take {t}</figcaption></figure>')
    rows+=(f'<section><div class="meta"><div class="n">{E(s["k"])}</div><h2>{E(s["title"])}</h2><div class="sp" style="color:{col.get(s["speaker"],"#ccc")}">{E(s["speaker"])}</div>'
      f'<p class="line">{E(s["line"])}</p><p class="t"><b>{s["slot"]:.2f}s</b> on screen · clip {s["dur"]}s · use from {s["in"]}s</p><p class="act">{E(s["action"])}</p><p class="cam">Camera: {E(s["camera"])}</p></div>'
      f'<figure><img src="stills/{s["k"]}.jpg"><figcaption>Still</figcaption></figure>{vids}</section>')
page=f'''<!doctype html><html><head><meta charset="utf-8"><title>Day 1 scene videos · review</title><style>
body{{margin:0;background:#0D0B16;color:#F5F4FA;font:15px/1.5 Inter,-apple-system,sans-serif;padding:40px}}
h1{{font-size:40px;margin:0 0 6px;letter-spacing:-.02em}} .sub{{color:#A29EB8;margin:0 0 20px;max-width:900px}}
.bar{{display:flex;gap:10px;margin-bottom:28px}} .bar button{{background:#17142A;color:#F5F4FA;border:1px solid #6C63FF66;border-radius:999px;padding:8px 16px;font:600 14px Inter,sans-serif;cursor:pointer}} .bar button.on{{background:#6C63FF}}
section{{display:flex;gap:18px;align-items:flex-start;background:#15121F;border-radius:20px;padding:22px;margin-bottom:18px;box-shadow:inset 0 0 0 1px #FFFFFF10}}
.meta{{width:330px;flex-shrink:0}} .n{{font-weight:700;font-size:20px}} h2{{margin:2px 0 4px;font-size:22px}} .sp{{font-size:12px;font-weight:700;letter-spacing:.1em}}
.line{{color:#C9C5DA}} .t{{color:#8F8AA8;font-size:13px}} .t b{{color:#F5F4FA}} .act{{color:#E2DFEE}} .cam{{color:#A29EB8;font-size:13px}}
figure{{margin:0;display:flex;flex-direction:column;gap:6px}} figure img,figure video,.miss{{width:270px;height:480px;border-radius:14px;object-fit:cover;background:#000}}
.miss{{display:flex;align-items:center;justify-content:center;color:#8F8AA8}} figcaption{{color:#A29EB8;font-size:13px;text-align:center}}
</style></head><body><h1>Day 1 scene videos</h1><p class="sub">Each image next to its two AI takes (silent; Sarah/John/Lisa's voice plays on top in the flow). <b>Full take</b> loops the whole clip. <b>As in the flow</b> plays only the part that will be used, for exactly as long as the image is on screen.</p>
<div class="bar"><button id="full" class="on">Full take</button><button id="slot">As in the flow</button></div>{rows}
<script>
let mode='full';const V=[...document.querySelectorAll('video')];
function setMode(m){{mode=m;document.getElementById('full').classList.toggle('on',m=='full');document.getElementById('slot').classList.toggle('on',m=='slot');V.forEach(v=>{{v.currentTime=m=='slot'?+v.dataset.in:0;v.play()}})}}
document.getElementById('full').onclick=()=>setMode('full');document.getElementById('slot').onclick=()=>setMode('slot');
V.forEach(v=>v.addEventListener('timeupdate',()=>{{if(mode=='slot'){{const a=+v.dataset.in,b=a+ +v.dataset.slot;if(v.currentTime>=b||v.currentTime<a-0.05){{v.currentTime=a}}}}}}));
</script></body></html>'''
open(os.path.join(DL,'Review all takes.html'),'w').write(page);print('ok')
