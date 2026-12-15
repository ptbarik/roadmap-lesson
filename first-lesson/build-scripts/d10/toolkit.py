# Toolkit · 1st lesson (2026-12-04). Modelled on the roleplay team's toolkit (stimuler-roleplay-journey.vercel.app/toolkit/):
# a hub of part cards; each part opens one phone + that part's state chips. Every chip drives the REAL prototype in the phone
# (baseline.html or immersive-reels2.html inside an iframe), so each state is exactly what ships.
# Writes OUT/toolkit.html. Link a part with #progress, a state with #progress/charge.
import json

B = 'baseline.html?name=Padmini'
R2 = 'immersive-reels2.html?name=Padmini'

# steps: ['js', code] runs inside the phone · ['wait', ms] · ['click', css selector]
def go(beat, t=None, reset=False):
    s = []
    if reset: s += [['js', "jump(BI('turn'))"], ['wait', 250]]
    s += [['js', f"jump(BI('{beat}'))" + (f";v.currentTime={t}" if t is not None else '')]]
    return s

PARTS = [
 dict(k='progress', n='01', t='Progress bar', d='One short bar per part, how it charges on a right answer, streaks and the quiet life in between.', src=B,
  groups=[
   ('The bar', [
    dict(k='perpart', l='One bar per part', sw='#8B84FF', when='Each part (Introduction, Pronunciation, Grammar) gets its own short bar that fills from empty, so every target feels close. It resets when a new part starts.',
         run=go('read2')),
    dict(k='idle', l='In between · a current', sw='#C9BDFF', when='When nothing is happening, a soft current runs along the fill every few seconds with a tiny crackle at the tip. It never leaves the filled part.',
         run=go('read2')+[['wait',600]]),
    dict(k='streak', l='Streak label', sw='#FFC96E', when='Two or more right answers in a row turn the bar gold and show "N IN A ROW" above its left edge.',
         run=go('quiz')+[['wait',700],['js','EG.setCombo(4)']]),
   ]),
   ('On a right answer', [
    dict(k='charge', l='Charge · 1', sw='#7FE7FF', when='The fill takes the win colour for a beat, a fine arc runs along it, sparks lift off the tip and the screen edges glow in the same colour.',
         run=go('read1')+[['wait',900],['js','EG.win({level:1})']]),
    dict(k='two', l='2 in a row', sw='#5BE3C8', when='Brighter and a little longer; a gentle edge glow.',
         run=go('read1')+[['wait',900],['js','EG.win({level:2})']]),
    dict(k='three', l='3 in a row · gold', sw='#FFC96E', when='Gold. The fill flickers, faint lightning touches the screen edges. Saved for real streaks.',
         run=go('read1')+[['wait',900],['js','EG.win({level:3})']]),
    dict(k='score', l='Scoring · red → green', sw='#3FD68C', when='While the pronunciation ring fills, the bar takes the same red-to-green gradient, then settles back when the result chip lands.',
         run=go('w1')+[['wait',700],['js',"EDGE('ok')"],['click','#pMic']]),
   ]),
  ]),
 dict(k='firsts', n='02', t='Firsts & badges', d='The small firsts that drop in during the call, the big one at the end, and where badges go.', src=B,
  groups=[
   ('Firsts', [
    dict(k='phrase', l='First phrase', sw='#5B9BF0', when='After the learner says their first sentence. A card drops in, the badge spins in, then it flies into the ⋮ menu.',
         run=go('first',reset=True)),
    dict(k='word', l='First word saved', sw='#3FC48C', when='After "Save word to dictionary". Same drop-in, with the word badge.',
         run=go('sheet',reset=True)+[['wait',1300],['click','#save']]),
    dict(k='lesson', l='First lesson · Rise', sw='#F2649F', when='Full screen, once Sarah finishes "…your first Stimuler lesson." The badge rises, lands with confetti, and Done tucks it away.',
         run=go('done',145.9,reset=True)),
   ]),
   ('Where badges live', [
    dict(k='menu', l='⋮ menu', sw='#8B84FF', when='The top-right ⋮ opens a small column: badges (with a count), saved words, report. A new badge opens it on its own, flies in, then it folds back.',
         run=go('read2')+[['wait',600],['click','#bdock .kbb']]),
   ]),
  ]),
 dict(k='speaking', n='03', t='Speaking card & edge cases', d='The read-aloud card and everything that can go wrong when someone speaks.', src=B,
  groups=[
   ('The card', [
    dict(k='turn', l='Your turn', sw='#5BE3A6', when='The card waits for the learner: listen and bookmark on the left, the YOUR TURN tab on the right, the mic breathing below.',
         run=[['js',"EDGE('ok')"]]+go('read1')+[['wait',1500]]),
    dict(k='rec', l='Listening', sw='#8B84FF', when='Words turn mint as they are heard; Sarah gets listening rings.',
         run=[['js',"EDGE('ok')"]]+go('read1')+[['wait',1500],['click','#mic'],['wait',700]]),
    dict(k='ok', l='Correct', sw='#3FC48C', when='The card outline turns mint, the gem flies up and the bar charges.',
         run=[['js',"EDGE('ok')"]]+go('read1')+[['wait',1500],['click','#mic']]),
   ]),
   ('When it goes wrong', [
    dict(k='partial', l='Unclear words', sw='#FFC96E', when='Some words did not come through. They turn amber on the card. Try again · Listen first.',
         run=go('read1')+[['wait',1500],['js',"EDGE('partial')"],['click','#mic']]),
    dict(k='different', l='Different sentence', sw='#FF7A7A', when='They said something else. The card and the screen edges glow red, the words shake, and a sheet asks them to say the sentence shown on the card, with "We heard" next to "Try saying". Try again · Listen first.',
         run=go('read1')+[['wait',1500],['js',"EDGE('different')"],['click','#mic']]),
    dict(k='quiet', l='Too quiet', sw='#8EC5FF', when='They speak too softly. While they talk the mic barely moves and a line under it says "We can barely hear you…", then "Speak a little louder". After, a sheet with a level meter shows where to aim. Try again.',
         run=go('read1')+[['wait',1500],['js',"EDGE('quiet')"],['click','#mic']]),
    dict(k='noisy', l='Noisy room', sw='#FFC96E', when='Background sound drowned them out. Only "Try again" (there is no skipping).',
         run=go('read1')+[['wait',1500],['js',"EDGE('noisy')"],['click','#mic']]),
    dict(k='nomic', l='No mic access', sw='#A8A1FF', when='The microphone is blocked. Two steps to allow it, and one button: Allow microphone.',
         run=go('read1')+[['wait',1500],['js',"EDGE('nomic')"],['click','#mic']]),
   ]),
  ]),
 dict(k='name', n='04', t='Your name', d='The name in the first sentence, and how a learner fixes it.', src=B,
  groups=[('States', [
    dict(k='dotted', l='Dotted name', sw='#A8A1FF', when='The name from onboarding sits in the sentence with a dotted underline and a small pencil, so it reads as editable.',
         run=[['js',"EDGE('ok')"]]+go('turn',55.9)),
    dict(k='edit', l='Change name', sw='#8B84FF', when='Tapping the name or pencil opens "What should Sarah call you?" with the name filled in. Save updates it everywhere.',
         run=go('turn',55.9)+[['wait',700],['click','#exP .nmEd']]),
    dict(k='heard', l='Did you say Priya?', sw='#FFC96E', when='If they say a different name, Sarah asks. "Yes, update my name" opens the sheet with the heard name.',
         run=go('turn',55.9)+[['wait',1300],['js',"EDGE('different')"],['click','#mic']]),
  ])]),
 dict(k='pron', n='05', t='Pronunciation', d='Practice words, the score ring and the result chip that flies into the bar.', src=B,
  groups=[('States', [
    dict(k='open', l='Word opens into its card', sw='#8B84FF', when='From the practice sentence, the next word lifts out of its chip and grows into the pronounce card.',
         run=[['js',"EDGE('ok')"]]+go('practice')),
    dict(k='ready', l='Ready', sw='#A8A1FF', when='The word, its IPA and "Learn to pronounce". Tap the mic to speak.', run=go('w1')),
    dict(k='ex', l='Green · 94% (81 and up)', sw='#3FD68C', when='81% and up: the score turns green and the screen edges and the card flash green together, then fade. "Excellent!" flies to the bar.',
         run=[['js',"EDGE('ok')"]]+go('w1')+[['wait',600],['click','#pMic']]),
    dict(k='gd', l='Purple · 70% (41–80)', sw='#8B7CFF', when='41% to 80%: the score turns purple and the edges and card flash dark purple, then fade. No border is left on the card.', run=[['js',"EDGE('ok')"]]+go('w2')+[['wait',600],['click','#pMic']]),
    dict(k='nt', l='Purple · 66%', sw='#A79BFF', when='Same purple flash, a little lower; "Almost there, keep going" shows above the bar.', run=[['js',"EDGE('ok')"]]+go('w3')+[['wait',600],['click','#pMic']]),
    dict(k='red', l='Yellow · 32% (40 and under)', sw='#FFD25E', when='40% and under: the score turns yellow, the edges and card flash yellow and fade, "Not quite", and the mic waits for another try.',
         run=[['js',"EDGE('poor')"]]+go('w3')+[['wait',600],['click','#pMic']]),
    dict(k='diff', l='Different word', sw='#FF7A7A', when='The card glows red and a sheet asks for the word shown: "We heard fluid" next to "Try saying fluent".', run=go('w1')+[['wait',600],['js',"EDGE('different')"],['click','#pMic']]),
    dict(k='soft', l='Too soft', sw='#8EC5FF', when='The mic barely moves, "We can barely hear you…" then "Speak a little louder", then the level-meter sheet.', run=go('w1')+[['wait',600],['js',"EDGE('quiet')"],['click','#pMic']]),
  ]),
  ('Low score → practise the sound', [
    dict(k='lo2', l='Weak spot', sw='#FFD25E', when='After a second low score the card tells the story: the weak part of the word turns yellow, "You were weak at the “tis” sound". The mic and score step aside.',
         run=[['js',"EDGE('poor')"]]+go('w3')+[['wait',600],['click','#pMic'],['wait',3400],['click','#pMic'],['wait',4600]]),
    dict(k='snd', l='The sound', sw='#FFD25E', when='The card shows the sound on its own, "tis" /tɪs/, with "Two words that end with this sound".',
         run=[['js',"EDGE('poor')"]]+go('w3')+[['wait',600],['click','#pMic'],['wait',3400],['click','#pMic'],['wait',7300]]),
    dict(k='wu', l='Practice word 1', sw='#A79BFF', when='"Practice 1 of 2": notice, with "tice" in yellow and a small path below (notice · justice). The mic comes back.',
         run=[['js',"EDGE('poor')"]]+go('w3')+[['wait',600],['click','#pMic'],['wait',3400],['click','#pMic'],['wait',9900]]),
    dict(k='wuok', l='Practice word 1 said', sw='#8B7CFF', when='74%: a purple flash, "Good, one more", and a tick on the path.',
         run=[['js',"EDGE('poor')"]]+go('w3')+[['wait',600],['click','#pMic'],['wait',3400],['click','#pMic'],['wait',9900],['click','#pMic']]),
    dict(k='again', l='Practice word 2 · then move on', sw='#5BE3A6', when='justice scores 88%: a green flash and "Hurray! You got this right". The arrow moves on to the next word (no retry of the original).',
         run=[['js',"EDGE('poor')"]]+go('w3')+[['wait',600],['click','#pMic'],['wait',3400],['click','#pMic'],['wait',9900],['click','#pMic'],['wait',2700],['click','#pMic'],['wait',900],['click','#pMic']]),
    dict(k='wuf', l='For "fluent" and "speaker"', sw='#A79BFF', when='Each word has its own sound: "ent" (student, moment) for fluent, "er" (reader, teacher) for speaker.',
         run=[['js',"EDGE('poor')"]]+go('w1')+[['wait',600],['click','#pMic'],['wait',3400],['click','#pMic'],['wait',7300]]),
  ])]),
 dict(k='word', n='06', t='Word & dictionary', d='Tap a word, read it in a notebook card, save it.', src=B,
  groups=[('States', [
    dict(k='tap', l='Tap the word', sw='#F2B43C', when='Sarah\'s caption highlights "confidence" with an amber marker and a pointer that taps.', run=go('word',73.5)+[['wait',1500]]),
    dict(k='card', l='Notebook card · English', sw='#8B84FF', when='Spiral-bound card: the word, listen, an English example first, similar words, Save.', run=go('sheet')),
    dict(k='hi', l='Example in Hindi', sw='#A8A1FF', when='The En / हि toggle swaps only the meaning; the example stays in English.', run=go('sheet')+[['wait',1200],['js',"document.querySelectorAll('#sheet .shl span')[1].click()"]]),
    dict(k='any', l='Tap any word', sw='#A79BFF', when='Any word in Sarah\'s subtitles can be tapped. Sarah pauses and a sheet rises: the word, how to say it, listen, the meaning, and the line Sarah said.',
         run=go('conf',9.6)+[['wait',1300],['js',"(()=>{const t=[...document.querySelectorAll('#bubble .bt.on .tw,#caps .cap.on .tw')].find(x=>/confidence/i.test(x.textContent));if(t)t.click()})()"]]),
    dict(k='anyhi', l='Meaning in Hindi', sw='#A79BFF', when='The En / हि toggle switches only the meaning; Sarah\'s line stays in English.',
         run=go('conf',9.6)+[['wait',1300],['js',"(()=>{const t=[...document.querySelectorAll('#bubble .bt.on .tw,#caps .cap.on .tw')].find(x=>/confidence/i.test(x.textContent));if(t)t.click()})()"],['wait',800],['js',"document.querySelectorAll('#wsh .wlang span')[1].click()"]]),
    dict(k='anysave', l='Word saved · toast', sw='#5BE3A6', when='Save turns green, a toast says "confidence added to your dictionary", the bookmark in the ⋮ menu counts it, and the lesson carries on.',
         run=go('conf',9.6)+[['wait',1300],['js',"(()=>{const t=[...document.querySelectorAll('#bubble .bt.on .tw,#caps .cap.on .tw')].find(x=>/confidence/i.test(x.textContent));if(t)t.click()})()"],['wait',900],['click','#wsh .wsave']]),
    dict(k='saved', l='Saved', sw='#3FC48C', when='Save turns mint, "Saved to dictionary", and the first-word badge drops in.', run=go('sheet',reset=True)+[['wait',1200],['click','#save']]),
  ])]),
 dict(k='quiz', n='07', t='Grammar quiz', d='A picture, a blank, three tiles: right, wrong, streaks and the result.', src=B,
  groups=[('States', [
    dict(k='q', l='Question', sw='#8B84FF', when='Full-bleed picture, the sentence with a blank, three word tiles.', run=go('quiz')),
    dict(k='placed', l='Tile placed', sw='#A8A1FF', when='The tapped tile glides and grows into the blank while the sentence\'s words slide to make room; its old spot stays as a dashed outline.', run=go('quiz')+[['wait',900],['js',"document.querySelectorAll('#qO .qo')[1].click()"]]),
    dict(k='swap', l='Change the tile / take it back', sw='#A8A1FF', when='Tapping another tile swaps it in the same smooth way; tapping the filled blank sends the word back and the sentence closes up.', run=go('quiz')+[['wait',900],['js',"document.querySelectorAll('#qO .qo')[1].click()"],['wait',900],['js',"document.querySelectorAll('#qO .qo')[2].click()"],['wait',900],['click','#qS u']]),
    dict(k='right', l='Correct', sw='#3FC48C', when='Mint blank, a sweep of light, the bar charges and a mint sheet says why.',
         run=go('quiz')+[['wait',900],['js',"document.querySelectorAll('#qO .qo')[1].click()"],['wait',500],['click','#qBtn']]),
    dict(k='wrong', l='Wrong · know why', sw='#FF8A8A', when='The blank shakes red; a sheet offers the right answer and "Know why".',
         run=go('quiz')+[['wait',900],['js',"document.querySelectorAll('#qO .qo')[0].click()"],['wait',500],['click','#qBtn']]),
    dict(k='three', l='3 in a row', sw='#FFC96E', when='Sarah jumps in a sunburst sky; confetti.', run=go('streak3')),
    dict(k='done', l='Quiz complete', sw='#86DCC8', when='The score ring, then Accuracy · Best streak · Time tiles that count up.', run=go('qdone')),
  ])]),
 dict(k='milestones', n='08', t='Milestones', d='The end of each part, loading the next, and the end of the day.', src=B,
  groups=[('States', [
    dict(k='one', l='1/3 · Introduction done', sw='#FFC96E', when='Chrome numbers rise once; the CTA goes straight to loading Part 2.', run=go('bookend')),
    dict(k='two', l='2/3 · Reading done', sw='#FFC96E', when='Same chrome numbers for Part 2.', run=go('readDone')),
    dict(k='three', l='3/3 · Grammar done', sw='#5BE3A6', when='Day 1 complete.', run=go('gramDone')),
    dict(k='load', l='Loading next part', sw='#8B84FF', when='"Part 2 · Pronunciation" with a short charging bar.', run=go('load2')),
    dict(k='chal', l='Part 3 · Final challenge', sw='#FFC96E', when='Title and byline first, then two quiz cards play a glimpse of what\'s next: one gets the right answer, then the other gets a wrong pick, shakes, and shows the right answer. It loops until "Complete final challenge".', run=go('challenge')),
    dict(k='heard', l='Part 2 · What we heard', sw='#A8A1FF', when='The title and byline come first ("3 words to polish"), then your introduction plays back: the waveform fills and the words that weren\'t clear get their scores (fluent 58%, speaker 61%, practice 42%). Then "Practice these words" opens the practice card.', run=go('pIntro')),
    dict(k='learnt', l='Today you learnt · report', sw='#86DCC8', when='One part at a time: each card opens with what you did (name, sentences, word saved; each word before → after; each question), then folds away and the next comes in. Then confetti and the button. Tap any card to open it again.', run=go('learnt')),
    dict(k='learnt2', l='Report with extra practice', sw='#FFC96E', when='The same report after a harder run: one extra try on a sentence (too quiet), "practice" 38% → 82% after two warm-up words, and one quiz answer fixed with Know why.', run=[['js','TRKDEMO()']]+go('learnt')),
  ])]),
 dict(k='reels', n='09', t='Step inside · Reels 2.0', d='Graphics that show what Sarah is saying over the photos.', src=R2,
  groups=[('Moments', [
    dict(k='conf', l='Confidence & fluency', sw='#A39CFF', when='"…build the confidence and fluency…" Two rings fill on their words.', run=go('conf',8.95)),
    dict(k='growth', l='Growth graph', sw='#F2C94C', when='"With a few weeks of practice, you will start to surprise people." Today → In 4 weeks, then reactions.', run=go('weeks',14.0)),
    dict(k='map', l='Work & personal life', sw='#C9BDFF', when='"…at work and in your personal life." A small map grows out from You.', run=go('life',18.3)),
    dict(k='bars', l='Speaking is fastest', sw='#86DCC8', when='"The best way to become fluent… is by speaking." Speaking takes the longest bar.', run=go('speak',30.4)),
    dict(k='week', l='A week of speaking', sw='#86DCC8', when='"This app helps you speak a lot…" Seven days of minutes, today highest.', run=go('lots',34.4)),
    dict(k='cafe', l='Café role-play', sw='#FFC96E', when='John: "…real-life scenarios…" Two lines at a café.', run=go('john',103.0)),
    dict(k='places', l='Work · meetings · social', sw='#8EC5FF', when='"Be it at work, meetings and social life." Three icons, one per word.', run=go('john',107.3)),
    dict(k='lisa', l='Grammar fix', sw='#86DCC8', when='Lisa: "becomes" is struck and "become" takes its place.', run=go('lisa',114.3)),
  ])]),
]

HTML = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Toolkit · Stimuler 1st lesson</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Urbanist:wght@700;800&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box}html,body{margin:0;height:100%}
body{font-family:Inter,system-ui,sans-serif;color:#17151F;background:#F6F5FA}
a{color:inherit}
/* hub */
.home{display:none;min-height:100vh;justify-content:center;padding:44px 32px 64px}
body.hub .home{display:flex}body.hub .shell{display:none}
.wrap{width:940px;display:flex;flex-direction:column;gap:22px}
.back{font-size:14px;color:#6A4CF0;text-decoration:none;font-weight:600;align-self:flex-start}
h1{font-family:Urbanist,Inter,sans-serif;font-weight:800;font-size:48px;line-height:52px;letter-spacing:-.02em;margin:0}
.lede{font-size:17px;line-height:26px;color:#4A4658;margin:0;max-width:680px}
.grid{display:flex;flex-wrap:wrap;gap:16px;margin-top:6px}
.card{width:300px;background:#0D0B16;color:#fff;text-decoration:none;border-radius:22px;padding:22px;display:flex;flex-direction:column;gap:8px;transition:transform .15s cubic-bezier(.22,1,.36,1),box-shadow .15s;cursor:pointer;position:relative;overflow:hidden}
.card::after{content:"";position:absolute;right:-40px;top:-40px;width:140px;height:140px;border-radius:50%;background:radial-gradient(circle,#6C63FF55,#6C63FF00 70%)}
.card small{font-size:12px;letter-spacing:.14em;color:#9A96AE;font-weight:600}
.card b{font-family:Urbanist,Inter,sans-serif;font-size:24px;line-height:28px;font-weight:800}
.card span{font-size:14px;line-height:20px;color:#C4C1D4}
.card .n{color:#A39CFF;font-size:12px;font-weight:600;margin-top:2px}
.card:hover{transform:translateY(-2px);box-shadow:0 14px 32px rgba(23,21,31,.25)}
.foot{font-size:13px;color:#8B8798;margin-top:8px}
/* part page */
.shell{display:flex;height:100vh;justify-content:center;align-items:flex-start;gap:56px;padding:28px 40px;overflow:hidden}
.panel{width:430px;display:flex;flex-direction:column;gap:12px;overflow-y:auto;padding-bottom:30px}
.panel h1{font-size:36px;line-height:40px}
.panel .lede{font-size:15px;line-height:22px}
.eyebrow{font-size:12px;font-weight:600;letter-spacing:.14em;color:#6B6880;text-transform:uppercase;margin-top:4px}
.group{display:flex;flex-direction:column;gap:8px;margin-top:8px}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{display:inline-flex;align-items:center;gap:7px;font:inherit;color:#17151F;cursor:pointer;background:#fff;border:1.5px solid #E6E5EE;border-radius:999px;padding:8px 14px;transition:border-color .15s,transform .1s,box-shadow .15s}
.chip b{font-weight:700;font-size:14px;line-height:18px}
.chip .sw{width:10px;height:10px;border-radius:50%;flex-shrink:0}
.chip:hover{border-color:#BDB3FA}.chip:active{transform:scale(.98)}
.chip.on{border-color:#6A4CF0;box-shadow:0 0 0 3px rgba(106,76,240,.14)}
.when{margin-top:14px;padding:16px 18px;border-radius:16px;background:#fff;border:1.5px solid #ECEBF3;min-height:92px}
.when small{display:block;font-size:11px;font-weight:700;letter-spacing:.14em;color:#8B8798;margin-bottom:6px}
.when p{margin:0;font-size:15px;line-height:22px;color:#2A2735}
.when .nm{font-weight:700;color:#17151F}
.note{font-size:12.5px;line-height:18px;color:#8B8798;margin:6px 0 0}
.stage{display:flex;flex-direction:column;align-items:center;gap:12px}
.phone{width:398px;height:876px;border-radius:calc(var(--k,1)*56px);background:#0B0A12;padding:4px;box-shadow:0 0 0 2px #2A2735,0 40px 80px -30px rgba(23,21,31,.6);position:relative;overflow:hidden}
.phone iframe{width:100%;height:100%;border:0;border-radius:calc(var(--k,1)*52px);display:block;background:#0D0B16}
.phone .ld{position:absolute;inset:0;display:grid;place-items:center;color:#A29EB8;font-size:13px;background:#0D0B16;border-radius:52px;transition:opacity .3s}
.phone.ready .ld{opacity:0;pointer-events:none}
.replay{font:600 13px Inter,sans-serif;color:#6A4CF0;background:none;border:0;cursor:pointer}
.ctl{display:flex;align-items:center;gap:8px}
.pz{font:600 13px Inter,sans-serif;color:#FFFFFF;background:#17151F;border:0;border-radius:999px;height:34px;padding:0 16px;cursor:pointer;display:inline-flex;align-items:center;gap:8px}
.pz.on{background:#6A4CF0}
.pz kbd{font:500 11px Inter,sans-serif;color:#FFFFFFA6;border:1px solid #FFFFFF40;border-radius:5px;padding:1px 5px}
.phone.frz::after{content:"Paused";position:absolute;top:calc(var(--k,1)*64px);left:50%;transform:translateX(-50%);font:600 12px Inter,sans-serif;color:#17151F;background:#FFFFFFE6;border-radius:999px;padding:5px 12px;pointer-events:none}
</style></head>
<body class="hub">
<main class="home"><div class="wrap">
  <a class="back" href="index.html">← Back to the prototypes</a>
  <h1>Toolkit · 1st lesson</h1>
  <p class="lede">Every component and state in Stimuler's first lesson, edge cases included. Open a part, tap a state, and watch it play in the real prototype.</p>
  <div class="grid" id="grid"></div>
  <p class="foot">Built from the live prototype (Baseline, and Step inside · Reels 2.0 for the photo graphics). Link a part as toolkit.html#speaking, a state as toolkit.html#speaking/quiet.</p>
</div></main>
<div class="shell">
  <aside class="panel" id="panel"></aside>
  <div class="stage"><div class="phone" id="phone"><iframe id="fr" title="Prototype"></iframe><div class="ld">Loading the prototype…</div></div>
    <div class="ctl"><button class="pz" id="pz">❚❚ Pause <kbd>Space</kbd></button><button class="replay" id="replay">↻ Replay this state</button></div></div>
</div>
<script>
const PARTS=__PARTS__;
const $=s=>document.querySelector(s);const fr=$('#fr'),ph=$('#phone');let cur=null,curState=null,loadedSrc=null,runTok=0;
function hub(){document.body.classList.add('hub');$('#grid').innerHTML=PARTS.map(p=>{const n=p.groups.reduce((a,g)=>a+g[1].length,0);return `<a class="card" href="#${p.k}"><small>PART ${p.n}</small><b>${p.t}</b><span>${p.d}</span><span class="n">${n} states</span></a>`}).join('')}
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
function cw(){return fr.contentWindow}
function ev(code){try{return cw().eval(code)}catch(e){console.warn('kit step',code,e)}}
function ensure(src){return new Promise(res=>{if(loadedSrc===src){res();return}ph.classList.remove('ready');loadedSrc=src;fr.onload=async()=>{await sleep(400);
  ev(`document.getElementById('panel')&&(document.getElementById('panel').style.display='none');document.querySelectorAll('video').forEach(x=>x.muted=true);if(typeof fit==='function')fit();if(!hasRun)begin();`);
  ev(FRZ);
  await sleep(700);ph.classList.add('ready');res()};fr.src=src})}
/* pause: the state's script waits, and inside the phone every timer, animation and sound stops where it is */
const FRZ=__FRZ__;let paused=false;
function setPause(on){paused=on;ph.classList.toggle('frz',on);const b=$('#pz');b.classList.toggle('on',on);b.innerHTML=(on?'▶ Resume':'❚❚ Pause')+' <kbd>Space</kbd>';ev(on?'window.__frz&&__frz.pause()':'window.__frz&&__frz.resume()')}
async function hold(ms){let left=ms;while(left>0){await sleep(40);if(!paused)left-=40}}
/* no voice-over on app screens: after every step the lesson video stays muted, and paused unless the state is a voice-over moment */
const QUIET=`try{v.muted=true;if(B[cur]&&B[cur].app)v.pause();speechSynthesis.cancel()}catch(e){}`;
async function play(p,s){if(paused)setPause(false);const tok=++runTok;curState=s;document.querySelectorAll('.chip').forEach(c=>c.classList.toggle('on',c.dataset.k===s.k));
  $('#when').innerHTML=`<small>WHEN IT HAPPENS</small><p><span class="nm">${s.l}.</span> ${s.when}</p>`;
  history.replaceState(null,'','#'+p.k+'/'+s.k);await ensure(p.src);if(tok!==runTok)return;
  ev(`document.body.classList.remove('fbkOn','nmOpen','qsh','qok');document.querySelectorAll('#bdock').forEach(d=>d.classList.remove('open'))`);
  for(const [kind,a] of s.run){if(tok!==runTok)return;while(paused){await sleep(60);if(tok!==runTok)return}
    if(kind==='js')ev(a);else if(kind==='wait')await hold(a);else if(kind==='click')ev(`(()=>{const e=document.querySelector(${JSON.stringify(a)});if(e)e.click()})()`);
    ev(QUIET);if(kind!=='wait')await hold(120)}}
function part(k,sk){const p=PARTS.find(x=>x.k===k);if(!p){hub();return}document.body.classList.remove('hub');cur=p;
  $('#panel').innerHTML=`<a class="back" href="#">← All parts</a><div class="eyebrow">Part ${p.n}</div><h1>${p.t}</h1><p class="lede">${p.d}</p>`+
    p.groups.map(([g,st])=>`<div class="group"><div class="eyebrow">${g}</div><div class="chips">${st.map(s=>`<button class="chip" data-k="${s.k}"><span class="sw" style="background:${s.sw}"></span><b>${s.l}</b></button>`).join('')}</div></div>`).join('')+
    `<div class="when" id="when"><small>WHEN IT HAPPENS</small><p>Tap a state to play it in the phone.</p></div><p class="note">The phone runs the real prototype, muted. Tap inside it once if you want sound effects.</p>`;
  document.querySelectorAll('.chip').forEach(c=>c.onclick=()=>{const s=p.groups.flatMap(g=>g[1]).find(x=>x.k===c.dataset.k);play(p,s)});
  const first=sk&&p.groups.flatMap(g=>g[1]).find(x=>x.k===sk);ensure(p.src).then(()=>{if(first)play(p,first)})}
function sizePhone(){const h=Math.max(480,Math.min(876,innerHeight-86)),w=Math.round(h*398/876);ph.style.width=w+'px';ph.style.height=h+'px';ph.style.setProperty('--k',(h/876).toFixed(3))}
addEventListener('resize',sizePhone);sizePhone();
$('#replay').onclick=()=>{if(cur&&curState)play(cur,curState)};
$('#pz').onclick=()=>setPause(!paused);
addEventListener('keydown',e=>{if(e.code==='Space'&&!document.body.classList.contains('hub')&&!/INPUT|TEXTAREA/.test(e.target.tagName)){e.preventDefault();setPause(!paused)}});
function route(){const h=location.hash.slice(1);if(!h){hub();return}const [k,s]=h.split('/');part(k,s)}
addEventListener('hashchange',route);hub();route();
</script></body></html>'''

# pause inside the phone (iteration 21): timers, animations and sound freeze; see d10/toolkit_frz.js
import json as _j, os as _o
HTML = HTML.replace('__FRZ__', _j.dumps(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'toolkit_frz.js')).read()))

def build(out):
    open(f'{out}/toolkit.html', 'w', encoding='utf-8').write(HTML.replace('__PARTS__', json.dumps(PARTS, ensure_ascii=False)))
    print('toolkit ok')
