# End-to-end Day 1 prototypes: three flows, each from Sarah's hello to Home.
import sys,os,re
sys.path.insert(0,'d10')
from base2 import base,R
OUT='d10/1st-lesson-iteration-2';os.makedirs(OUT,exist_ok=True)
LAYS3=[('e','Dock · top'),('c','Top centre'),('b','Top left')]

# 1 · Baseline with three Sarah + caption layouts
s=base('base','Baseline','Sarah + caption layouts',layouts=LAYS3)
import rev2;s=rev2.apply(s)
import ds;s=ds.apply(s)
open(f'{OUT}/baseline.html','w',encoding='utf-8').write(s);print('baseline',len(s))

# 2 · Step inside, full flow (reuses Direction A, then calms the scenes for Parts 2 and 3)
src=open('d9/make_A.py',encoding='utf-8').read()
src=src.replace("sys.path.insert(0,'d9');from base import base,R","sys.path.insert(0,'d10');from base2 import base,R")
src=src.replace("s=base('a','Step inside','immersive, story-led')","s=base('imm','Step inside','immersive, story-led')")
src=src.replace('"buildGoal();applyLayout(LAY,false);","buildGoal();buildA();applyLayout(LAY,false);"','"buildGoal();rev1Scenes();applyLayout(LAY,false);","buildGoal();rev1Scenes();buildA();applyLayout(LAY,false);"')
src=src.replace("open('prototype/dir-a.html','w',encoding='utf-8').write(s)","open('d10/1st-lesson-iteration-2/immersive.html','w',encoding='utf-8').write(s)")
exec(compile(src,'make_A2','exec'),{'__name__':'a2'})
p=f'{OUT}/immersive.html';s=open(p,encoding='utf-8').read()
s=R(s,"buildGoal();rev1Scenes();if(hasRun&&cur>=0)","buildGoal();rev1Scenes();buildA();if(hasRun&&cur>=0)")
s=R(s,"</style>","body[data-s=corner] .bt{font-size:23px;line-height:31px}body[data-s=corner] .bt.hi{font-size:21px;line-height:32px}body[data-s=corner] .bt small{font-size:15px;line-height:20px}\n</style>")
s=R(s,"</style>","#scn,#chap{transition:opacity .7s var(--eio)}body.app #scn,body.app #chap,body.bk #scn{opacity:0}\n</style>")
open(p,'w',encoding='utf-8').write(s);print('immersive',len(s))

# 3 · Baseline + See it: baseline layouts and cards, See it's karaoke captions, meaning-on-tap and strongest visuals
src=open('d9/make_B.py',encoding='utf-8').read()
ns={'__name__':'b2'}
src=src.replace("sys.path.insert(0,'d9');from base import base,R","sys.path.insert(0,'d10');from base2 import base,R")
src=src.replace("s=base('b','See it','visual-first, concept-led')","s=base('vis','Baseline + See it','visual-first, concept-led',layouts="+repr(LAYS3)+")")
src=src.replace("s=R(s,\"</style>\",CSS+\"</style>\")","pass")
src=src.replace("s=R(s,'<div id=\"bubble\">','<div id=\"gloss\"></div><div id=\"glossTip\">Tap a highlighted word for its meaning</div>\\n  <div id=\"bubble\">')","pass")
src=src.replace("s=R(s,\"/* ---------- Build ---------- */\",JS+\"/* ---------- Build ---------- */\")","pass")
src=src.replace("s=R(s,\"buildGoal();applyLayout(LAY,false);\",\"buildGoal();buildB();applyLayout(LAY,false);\")","pass")
src=src.replace("open('prototype/dir-b.html','w',encoding='utf-8').write(s);print('B built',len(s))","")
exec(compile(src,'make_B2','exec'),ns)
s,CSS,JS=ns['s'],ns['CSS'],ns['JS']
# drop See it's own caption placement; the baseline layouts place the captions
CSS='\n'.join(l for l in CSS.split('\n') if not l.startswith('body[data-s=corner] #bubble') and not l.startswith('body[data-s=corner] .bt'))
CSS=CSS.replace("body[data-s=corner][data-b=conf] #glossTip{opacity:1}","")
CSS+='''
/* See it visuals sit a little lower under the baseline's Sarah + caption */
.sc[data-sc=conf],.sc[data-sc=weeks],.sc[data-sc=tip],.sc[data-sc=speak],.sc[data-sc=john],.sc[data-sc=lisa]{top:40px}
#glossHint{position:absolute;left:0;right:0;z-index:15;text-align:center;font:500 12px var(--F);color:var(--t3);opacity:0;transition:opacity .5s}
body[data-s=corner][data-b=conf] #glossHint{opacity:1}
body[data-lay=e] #glossHint{top:216px}body[data-lay=c] #glossHint{top:330px}body[data-lay=b] #glossHint{top:216px}
'''
JS=JS.replace("LAYS.y={corner:[164,108,84],up:[164,108,84],exit:[-120,108,84],shift:0};","")
s=R(s,"</style>",CSS+"</style>")
s=R(s,'<div id="bubble">','<div id="gloss"></div><div id="glossHint">Tap a highlighted word for its meaning</div>\n  <div id="bubble">')
KEEP=['life','lots','first','dict','done','next']
JS+="\nfunction buildM(){const keep={};"+repr(KEEP)+".forEach(k=>keep[k]=$(`.sc[data-sc=\"${k}\"]`).innerHTML);buildB();Object.entries(keep).forEach(([k,h])=>$(`.sc[data-sc=\"${k}\"]`).innerHTML=h)}\n"
s=R(s,"/* ---------- Build ---------- */",JS+"/* ---------- Build ---------- */")
s=R(s,"buildGoal();rev1Scenes();applyLayout(LAY,false);","buildGoal();rev1Scenes();buildM();applyLayout(LAY,false);")
s=R(s,"buildGoal();rev1Scenes();if(hasRun&&cur>=0)","buildGoal();rev1Scenes();buildM();if(hasRun&&cur>=0)")
open(f'{OUT}/visual.html','w',encoding='utf-8').write(s);print('visual',len(s))

# Step inside v3 (2026-11-25): two versions on the real videos; the circle version stays as immersive-v1
import shutil;sys.path.insert(0,'d11');import imm3
shutil.copy(f'{OUT}/immersive.html',f'{OUT}/immersive-v1.html')
t=open(f'{OUT}/immersive.html',encoding='utf-8').read()
open(f'{OUT}/immersive.html','w',encoding='utf-8').write(imm3.apply(t,'bottom'))
open(f'{OUT}/immersive-top.html','w',encoding='utf-8').write(imm3.apply(t,'top'));print('immersive v3 ok')

# Step inside · Reels (2026-11-25)
import imm4
import ds
open(f'{OUT}/immersive-reels.html','w',encoding='utf-8').write(ds.apply(imm4.apply(imm3.apply(t,'bottom')),reels=True));print('reels ok')

# 2026-11-26: Reels is the only Step inside version; the old a/b (and v1) addresses forward to it
RD='<!doctype html><meta charset="utf-8"><title>Step inside</title><meta http-equiv="refresh" content="0;url=immersive-reels.html"><script>location.replace("immersive-reels.html"+location.search)</script>'
for f in ['immersive.html','immersive-top.html','immersive-v1.html']: open(f'{OUT}/{f}','w').write(RD)
print('redirects ok')

# 2026-12-04: Step inside has two versions: Photos (immersive-reels.html) and Reels 2.0 (immersive-reels2.html: photos + a graphic
# for every line Sarah says over a photo). The Videos tab is retired; its address forwards to Reels 2.0.
def sub(s,cur):
    t='<div class="gl" style="margin-top:1.2vh">Step inside · version</div><div class="gb"><a href="immersive-reels.html" class="%s"><b>P</b>Photos</a><a href="immersive-reels2.html" class="%s"><b>R</b>Reels 2.0</a></div>'%('cur' if cur=='p' else '','cur' if cur=='r2' else '')
    a='<a href="immersive-reels.html" class="cur"><b>2</b>Step inside</a></div>'
    assert a in s;return s.replace(a,a+t,1)
rp=f'{OUT}/immersive-reels.html';rs=open(rp,encoding='utf-8').read()
import growth;rs=growth.apply(rs)
import reels2
open(rp,'w',encoding='utf-8').write(sub(rs,'p'));open(f'{OUT}/immersive-reels2.html','w',encoding='utf-8').write(sub(reels2.apply(rs),'r2'))
open(f'{OUT}/immersive-reels-video.html','w').write(RD.replace('immersive-reels.html','immersive-reels2.html'));print('reels 2.0 ok')

# 2026-12-04: the 1st-lesson toolkit (parts × states, each played in the real prototype)
import toolkit;toolkit.build(OUT)
