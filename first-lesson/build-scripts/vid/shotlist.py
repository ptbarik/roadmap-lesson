import sys,json,html
sys.path.insert(0,'/Users/padminibarik/conductor/workspaces/roadmap-lesson/madison/.context/pmcp');from paper import Paper
p=Paper();PID='Pa7';E=lambda s:html.escape(s,quote=True);F='font-family:Inter'
ST=json.load(open('/tmp/alts/final_styles.json'));IMG=[v['backgroundImage'][4:-1] for v in ST['styles'].values()];Q=ST['quotes']
# (num, topic, speaker, line_idx, slot_start, slot_end, gen_len, in_point, action, camera, notes, img_pos)
S=[
('01','Confidence','Sarah',0,8.75,13.75,6,'0.0s','She keeps talking into the handheld mic, smiling. A small nod, and her free hand opens in one relaxed gesture. Natural blinks, hair moves slightly.','Locked-off. At most a very slow drift in (under 5%).','Test done. Next take: gentler camera, as you asked.','50% 50%'),
('02','A few weeks of practice','Sarah',1,13.75,18.25,6,'0.0s','She speaks into her phone like a voice note, lips moving. She glances up as if thinking, then smiles. Leaves sway in the background.','Locked-off, light handheld feel.','','50% 50%'),
('03','At work','Sarah',2,18.25,19.9,3,'0.5s','She looks up from the laptop, laughs and talks to someone just off camera, with a small head tilt.','Locked-off.','Only 1.7s on screen, so the action has to start right away.','50% 50%'),
('04','Personal life','Sarah',3,19.9,22.25,4,'0.5s','Friends on the grass chat and laugh. The guy in the cap raises his drink, and the one in green talks with his hands. Sun flare flickers through the trees.','Slow sideways drift, left to right.','','50% 50%'),
('05','Fluent by speaking','Sarah',4,30.1,34.25,5,'0.0s','Hands hold the phone. The thumb taps, the phone tilts slightly toward the face as if about to speak. The screen stays the same (no new UI).','Locked-off, shallow focus.','Risk: AI can change the screen. If it does, use the take where the screen holds.','50% 50%'),
('06','Speak a lot, together','Sarah',5,34.25,38.95,6,'0.0s','She laughs and talks to him. He looks up from the tablet, answers and nods. A real back-and-forth.','Locked-off.','','50% 50%'),
('07','Real-life scenarios','John',6,102.75,107.45,6,'0.0s','The waiter takes the order on his phone. The man at the table points at the menu and talks to him, and the waiter nods and types.','Locked-off.','The image is landscape. Default: 9:16 crop on the waiter and the seated man. Option: recompose to tall first so all three people stay in.','72% 50%'),
('08','At work','John',7,107.45,108.1,3,'1.0s','He laughs and points at the laptop screen. She leans in and replies.','Locked-off.','Only 0.65s on screen. We use 1.0–1.65s of the clip, where the motion is.','50% 50%'),
('09','Meetings','John',8,108.1,108.95,3,'1.0s','The presenter points at the board, then turns to the colleague and keeps talking.','Locked-off.','Only 0.85s on screen.','50% 50%'),
('10 A','Social life · option A','John',9,108.95,110.2,3,'0.8s','At the café table she playfully taps his nose, and both laugh.','Locked-off.','Only 1.25s on screen. Seen through glass, so keep the reflection.','50% 50%'),
('10 B','Social life · option B','John',9,108.95,110.2,3,'0.8s','Friends at the outdoor lunch table laugh. The man in the jacket tells a story with his hands.','Locked-off.','Only 1.25s on screen.','50% 50%'),
('11 A','Grammar coach · option A','Lisa',10,114.05,118.7,6,'0.0s','He smiles, starts explaining something, nods and gestures with one hand.','Locked-off.','','50% 50%'),
('11 B','Grammar coach · option B','Lisa',10,114.05,118.7,6,'0.0s','The hand keeps writing in chalk and finishes the word ENGLISH, then lifts away.','Locked-off, close-up.','Risk: AI can garble the letters. Keep the take where ENGLISH reads cleanly.','50% 50%'),
('17','Lesson complete','Sarah',11,141.7,146.2,6,'0.0s','She laughs, throws her hands up and does a small happy bounce. Her hair swings.','Locked-off.','','50% 50%'),
]
SUM=sum(s[6] for s in S);C1=SUM*0.069504
X,Y,W=-5531,-99,2400
ab=p.json('create_artboard',{'pageId':PID,'name':'Video shot list · Day 1','styles':{'width':f'{W}px','height':'fit-content','backgroundColor':'#0D0B16','display':'flex','flexDirection':'column','gap':'28px','padding':'56px 56px 64px','boxSizing':'border-box'}})
A=ab['id'];p.call('update_styles',{'updates':[{'nodeIds':[A],'styles':{'left':f'{X}px','top':f'{Y}px'}}]})
def lab(t):return f'<div style="{F};font-size:12px;line-height:15px;font-weight:600;letter-spacing:0.12em;color:#A79BFF">{E(t)}</div>'
def para(t,w=None,c='#C9C5DA',sz=16,lh=24):return f'<div style="{F};font-size:{sz}px;line-height:{lh}px;color:{c};{f"width:{w}px;" if w else ""}">{t}</div>'
# header
STYLE=('Natural, candid live-action footage that continues this exact photo. Keep every person’s face, clothes, lighting and background exactly as they are. '
 'Camera: locked-off on a tripod, or at most a very slow, barely noticeable drift. No zooms, no cuts. The movement comes from the people: natural talking, small gestures, blinking, breathing. '
 'No text, captions, logos or new people. Quiet ambient sound only.')
steps=[('1','Source image','The full-size version of each pick (the flow’s 900×1600 file, or the Unsplash original), cropped to tall 9:16, the phone frame.'),
 ('2','Prompt','The same style block for every shot, plus that shot’s action line from the table below. You can edit both here.'),
 ('3','Generate','Google Gemini Omni 1.2 Flash via OpenRouter, image to video. 720p, 9:16. The clip is a little longer than the slot, at least 3s.'),
 ('4','2 takes each','Two versions per image, shown side by side on a review page so you can pick.'),
 ('5','Trim + clean','Cut the picked take to the slot from its in point, remove the generated sound, and compress it for the browser. The still stays as the poster frame, so the clip never flashes black.'),
 ('6','Video prototype','A separate copy of the flow with its own link. Each clip starts when its image would have appeared and plays once under the voice-over. A/B toggle for Social life and Grammar coach. The zoom version and the frozen links stay as they are.')]
h=(f'<div style="display:flex;flex-direction:column;gap:10px">{lab("DAY 1 · SCENE VIDEOS")}'
 f'<div style="{F};font-size:48px;line-height:56px;font-weight:600;letter-spacing:-0.02em;color:#F5F4FA">Video shot list</div>'
 +para('Each final image becomes a short live-action clip that plays while Sarah, John or Lisa says the line. The person moves and the camera stays gentle. Edit anything on this board (action, camera, length) and I’ll generate from it.',1500,'#A29EB8',19,30)+'</div>'
 '<div style="display:flex;gap:16px">'+''.join(
 f'<div style="display:flex;flex-direction:column;gap:10px;width:358px;padding:22px;border-radius:18px;background:#17142A;box-sizing:border-box">'
 f'<div style="display:flex;align-items:center;gap:10px"><div style="width:28px;height:28px;border-radius:14px;background:#6C63FF;display:flex;align-items:center;justify-content:center;{F};font-size:13px;font-weight:700;color:#FFFFFF">{n}</div>'
 f'<div style="{F};font-size:17px;line-height:22px;font-weight:600;color:#F5F4FA">{E(t)}</div></div>'+para(E(d),314,'#A29EB8',14,21)+'</div>' for n,t,d in steps)+'</div>'
 f'<div style="display:flex;gap:16px">'
 f'<div style="display:flex;flex-direction:column;gap:10px;width:1450px;padding:24px;border-radius:18px;background:#17142A;box-shadow:inset 0 0 0 1px #6C63FF55;box-sizing:border-box">{lab("STYLE BLOCK · STARTS EVERY PROMPT")}'+para('“'+E(STYLE)+'”',1400,'#E2DFEE',16,25)+'</div>'
 f'<div style="display:flex;flex-direction:column;gap:10px;width:678px;padding:24px;border-radius:18px;background:#17142A;box-sizing:border-box">{lab("COST · CREDIT LEFT $41.59")}'
 +para(f'14 clips, {SUM}s total at $0.07/s: <b style="color:#F5F4FA">about ${C1:.2f} per take</b>. Two takes each: <b style="color:#F5F4FA">about ${2*C1:.2f}</b>. Retakes of single shots cost ${0.069504*3:.2f}–${0.069504*6:.2f} each.',630,'#C9C5DA',16,25)+'</div></div>')
p.call('write_html',{'targetNodeId':A,'mode':'insert-children','html':h})
COLS=[('#',70),('STILL',150),('TOPIC · LINE',380),('ON SCREEN',190),('CLIP',150),('WHAT HAPPENS',560),('CAMERA',260),('NOTES',400)]
hdr='<div style="display:flex;gap:20px;padding:0 24px">'+''.join(f'<div style="width:{w}px;flex-shrink:0">{lab(c)}</div>' for c,w in COLS)+'</div>'
p.call('write_html',{'targetNodeId':A,'mode':'insert-children','html':hdr})
for i,s in enumerate(S):
    n,topic,spk,li,a,b,g,inp,act,cam,note,pos=s
    col={'Sarah':'#A79BFF','John':'#6FC3FF','Lisa':'#FFD84D'}[spk]
    cells=[
     f'<div style="{F};font-size:22px;line-height:28px;font-weight:700;color:#F5F4FA">{E(n)}</div>',
     f'<div style="width:135px;height:240px;border-radius:12px;overflow:hidden"><img src="{IMG[i]}" style="width:135px;height:240px;object-fit:cover;object-position:{pos}"/></div>',
     f'<div style="display:flex;flex-direction:column;gap:8px"><div style="{F};font-size:20px;line-height:26px;font-weight:600;color:#F5F4FA">{E(topic)}</div>'
     f'<div style="{F};font-size:12px;line-height:15px;font-weight:700;letter-spacing:0.1em;color:{col}">{spk.upper()}</div>'+para(E(Q[li]),380,'#C9C5DA',15,22)+'</div>',
     f'<div style="display:flex;flex-direction:column;gap:6px"><div style="{F};font-size:26px;line-height:32px;font-weight:600;color:#F5F4FA">{b-a:.2f}s</div>'+para(f'{int(a//60)}:{a%60:05.2f} → {int(b//60)}:{b%60:05.2f}',190,'#8F8AA8',13,18)+'</div>',
     f'<div style="display:flex;flex-direction:column;gap:6px"><div style="{F};font-size:26px;line-height:32px;font-weight:600;color:#F5F4FA">{g}s</div>'+para(f'use from {inp}',150,'#8F8AA8',13,18)+'</div>',
     para(E(act),560,'#E2DFEE',16,25),
     para(E(cam),260,'#C9C5DA',15,23),
     para(E(note) if note else '—',400,'#FFB86B' if ('Risk' in note or 'landscape' in note) else '#A29EB8',14,21)]
    row=(f'<div style="display:flex;gap:20px;align-items:flex-start;padding:24px;border-radius:20px;background:#15121F;box-shadow:inset 0 0 0 1px #FFFFFF10">'
         +''.join(f'<div style="width:{w}px;flex-shrink:0">{c}</div>' for c,(_,w) in zip(cells,COLS))+'</div>')
    p.call('write_html',{'targetNodeId':A,'mode':'insert-children','html':row});print(n,flush=True)
p.call('finish_working_on_nodes',{})
json.dump({'artboard':A},open('/Users/padminibarik/conductor/workspaces/roadmap-lesson/madison/.context/vid/shotlist_node.json','w'))
print('done',A,SUM,round(C1,2))
