# 1st day roadmap lesson (2026-12-04): a standalone, shareable copy of Step inside · Photos plus its own toolkit.
# Run after d10/build.py:  python3 d10/build_roadmap.py   →  d10/1st-day-roadmap-lesson/{index.html, toolkit.html, assets/}
import os, sys, shutil, json, copy
sys.path.insert(0, 'd10')
import toolkit

SRC = 'd10/1st-lesson-iteration-2'
OUT = 'd10/1st-day-roadmap-lesson'
os.makedirs(OUT, exist_ok=True)

# ---- assets: only what the photo flow uses ----
SKIP = {'scenes_mv', 'scenes_g', 'scenes_v', 'lesson2.mp4'}
dst = f'{OUT}/assets'
if os.path.exists(dst): shutil.rmtree(dst)
shutil.copytree(f'{SRC}/assets', dst, ignore=lambda d, names: [n for n in names if d.endswith('/assets') and n in SKIP])

# ---- the lesson: Step inside · Photos, renamed, no links to the other flows ----
s = open(f'{SRC}/immersive-reels.html', encoding='utf-8').read()
def R(a, b):
    global s
    assert a in s, 'MISSING ' + a[:70]; s = s.replace(a, b, 1)
R('<title>Stimuler Day 1 · Step inside · Reels</title>', '<title>1st day roadmap lesson · Stimuler</title>')
R('<div id="panel"><h1>Day 1 · Visual first</h1><div class="sub">Step inside · immersive, story-led</div>',
  '<div id="panel"><h1>1st day roadmap lesson</h1><div class="sub">Stimuler · Day 1, end to end</div>')
i = s.index('<div id="lsw">'); j = s.index('<div id="goals">', i)
s = s[:i] + ('<div id="lsw"><div class="gl">Toolkit</div><div class="gb"><a href="toolkit.html" class="cur" style="text-decoration:none">'
             '<b>T</b>Every state &amp; edge case →</a></div></div>') + s[j:]
open(f'{OUT}/index.html', 'w', encoding='utf-8').write(s)

# ---- the toolkit for this flow ----
L = 'index.html?name=Padmini'
go = toolkit.go
P = [copy.deepcopy(p) for p in toolkit.PARTS if p['k'] != 'reels']
for p in P: p['src'] = L
byk = {p['k']: p for p in P}
def add(part, group, *states):
    g = next((g for g in byk[part]['groups'] if g[0] == group), None)
    if g is None: byk[part]['groups'].append((group, list(states)))
    else: g[1].extend(states)

# more edge cases on the existing parts
add('speaking', 'When it goes wrong',
    dict(k='cancel', l='Cancel mid-recording', sw='#A29EB8', when='While recording, ✕ stops it and resets the words, so they can start again.',
         run=[['js', "EDGE('ok')"]] + go('read1') + [['wait', 1500], ['click', '#mic'], ['wait', 900], ['click', '#sx']]))
add('name', 'States',
    dict(k='empty', l='Empty name', sw='#FF8A8A', when='Saving an empty name shows "Please type your name" under the field; letters only.',
         run=go('turn', 55.9) + [['wait', 700], ['click', '#exP .nmEd'], ['wait', 500], ['js', "document.querySelector('#nmIn').value=''"], ['click', '#nmSh .save']]),
    dict(k='saved', l='Name updated', sw='#3FC48C', when='Saving replaces the name everywhere it appears and confirms with a small toast.',
         run=go('turn', 55.9) + [['wait', 700], ['click', '#exP .nmEd'], ['wait', 500], ['js', "document.querySelector('#nmIn').value='Padma'"], ['click', '#nmSh .save']]))
add('quiz', 'States',
    dict(k='why', l='Know why · walkthrough', sw='#C9BDFF', when='After a wrong answer, "Know why" opens a blackboard on an easel. A pointer moves to the corrected sentence and taps it; on Next it moves to the explanation and taps; then to the tip.',
         run=go('why')),
    dict(k='redo', l='Correct your mistake', sw='#FFC96E', when='"Continue" after a wrong answer brings the question back, labelled "Correct your mistake".',
         run=go('quiz') + [['wait', 900], ['js', "document.querySelectorAll('#qO .qo')[0].click()"], ['wait', 500], ['click', '#qBtn'], ['wait', 1300], ['click', '#qCont']]))
add('firsts', 'Where badges live',
    dict(k='count', l='Badge count', sw='#A8A1FF', when='Once a badge is in, a violet dot sits on ⋮ and the badge icon carries a count.',
         run=go('first', reset=True) + [['wait', 5600], ['click', '#bdock .kbb']]))

# new parts for this flow
P.insert(0, dict(k='moments', n='00', t='Lesson moments', d='What shows over the photos while Sarah, John and Lisa talk, line by line.', src=L, groups=[
  ('Sarah', [
    dict(k='hello', l='Hello', sw='#8B84FF', when='Sarah introduces herself, full screen.', run=go('hello', 6.0)),
    dict(k='conf', l='Confidence & fluency', sw='#A39CFF', when='"I will help you build the confidence and fluency…" over a speaker on stage.', run=go('conf', 9.2)),
    dict(k='growth', l='Growth graph', sw='#F2C94C', when='"With a few weeks of practice, you will start to surprise people." The Today dot lands, then the line climbs, slowly and then steeply, to In 4 weeks; a dot lights for each week, then the reactions pop.', run=go('weeks', 14.0)),
    dict(k='life', l='Work & personal life', sw='#9CCBFF', when='"…at work and in your personal life." Two chips over friends at dinner.', run=go('life', 18.4)),
    dict(k='tip', l='Quick tip · translate', sw='#FFC96E', when='"If you ever need help understanding my words…" Sarah\'s own caption sits in the card. "…just tap the translate icon right here": a clear violet tooltip points to the button, and the card flips to her line in Hindi with the English underneath.', run=go('translate', 26.9)),
    dict(k='speak', l='Fluent by speaking', sw='#86DCC8', when='"The best way to become fluent… is by speaking." Speaking takes the focus.', run=go('speak', 31.0)),
    dict(k='lots', l='Speak a lot', sw='#86DCC8', when='"This app helps you speak a lot." Voice notes trade back and forth.', run=go('lots', 35.0)),
  ]),
  ('The team', [
    dict(k='john', l='John steps in', sw='#6FA8F0', when='John slides in: "Hi, I\'m John. I\'ll be your vocab and roleplay coach."', run=go('johnIn', 99.8)),
    dict(k='scen', l='Real-life scenarios', sw='#6FA8F0', when='"…work, meetings, and social life." Place pills over the photo.', run=go('john', 107.6)),
    dict(k='lisa', l='Lisa · grammar fix', sw='#3FC48C', when='Lisa\'s line over a photo; the "You said / Better version" card corrects "becomes" to "become".', run=go('lisa', 116.9)),
    dict(k='team', l='The whole team', sw='#8B84FF', when='Sarah in front, John and Lisa behind, each cut cleanly by a gap ring.', run=go('together', 120.8)),
    dict(k='path', l='Your learning journey', sw='#A8A1FF', when='"Let\'s finish this lesson by creating your personal learning journey."', run=go('path', 128.4)),
    dict(k='done', l='Introduction complete', sw='#5BE3A6', when='A soft blue fade settles over the photo; the summary card\'s numbers roll in like a ticker (phrases spoken, words spoken, sentences read).', run=go('done', 143.8)),
  ]),
]))
P.append(dict(k='player', n='10', t='Captions & player', d='Reading along, translating, and the playback controls.', src=L, groups=[
  ('States', [
    dict(k='hindi', l='Captions in Hindi', sw='#FFC96E', when='The translate button switches Sarah\'s captions to Hindi, with the English under them.', run=go('weeks', 15.4) + [['wait', 400], ['js', 'toggleLang()']]),
    dict(k='en', l='Captions in English', sw='#8B84FF', when='The default: Sarah\'s words appear as she says them, key words highlighted.', run=go('weeks', 15.4) + [['js', "document.body.classList.remove('hion')"]]),
    dict(k='pause', l='Paused', sw='#A29EB8', when='Tap pause in the player bar; the line holds where it is.', run=go('conf', 10.0) + [['wait', 700], ['js', 'v.pause()']]),
    dict(k='speed', l='Playback speed', sw='#A29EB8', when='1.0x → 0.75x → 1.25x for learners who want it slower or faster.', run=go('conf', 10.0) + [['wait', 500], ['click', '#pS']]),
  ]),
]))
P.append(dict(k='endday', n='11', t='End of the day', d='After Today you learnt: the streak, a goal, reminders and the widget, then home.', src=L, groups=[
  ('States', [
    dict(k='daydone', l='Day 1 complete · streak', sw='#F07C2D', when='The day is marked done and the streak flame lights.', run=go('daydone')),
    dict(k='sgoal', l='Set a streak goal', sw='#F07C2D', when='Pick how many days in a row to aim for.', run=go('sgoal')),
    dict(k='remind', l='Reports & reminders', sw='#5BE3A6', when='A daily report and reminder on WhatsApp.', run=go('remind')),
    dict(k='widget', l='Add the widget', sw='#8B84FF', when='The home-screen widget, previewed.', run=go('widget')),
    dict(k='wsteps', l='Widget steps', sw='#8B84FF', when='How to add it, step by step.', run=go('wsteps')),
    dict(k='home', l='Home', sw='#A8A1FF', when='Back to Home, with Day 2 waiting.', run=go('home')),
  ]),
]))
# lesson moments hold still once their graphic has played, so they can be looked at
HOLD = {'hello':900,'conf':2600,'growth':3200,'life':2000,'tip':1600,'speak':2400,'lots':2600,'john':1200,'scen':1500,'lisa':900,'team':1300,'path':1200,'done':1600}
for st in P[0]['groups'][0][1] + P[0]['groups'][1][1]:
    st['run'] = st['run'] + [['wait', HOLD.get(st['k'], 1200)], ['js', 'v.pause()']]
    st['when'] += ' (Held still here; press play in the phone to continue.)'
for i, p in enumerate(P): p['n'] = f'{i+1:02d}'

html = toolkit.HTML.replace('__PARTS__', json.dumps(P, ensure_ascii=False))
html = html.replace('<title>Toolkit · 1st lesson</title>', '<title>Toolkit · 1st day roadmap lesson</title>')
html = html.replace('<a class="back" href="index.html">← Back to the prototypes</a>', '<a class="back" href="index.html">← Open the lesson</a>')
html = html.replace('<h1>Toolkit · 1st lesson</h1>', '<h1>Toolkit · 1st day roadmap lesson</h1>')
html = html.replace('Built from the live prototype (Baseline, and Step inside · Reels 2.0 for the photo graphics).', 'Every state plays in the real lesson.')
open(f'{OUT}/toolkit.html', 'w', encoding='utf-8').write(html)
n = sum(len(g[1]) for p in P for g in p['groups'])
print('roadmap ok ·', len(P), 'parts ·', n, 'states')
