# Stimuler · first lesson (Day 1) · flow design prototypes

Everything that makes up the Day 1 lesson prototype: the playable builds the team reviews, plus the scripts that generate them.

The lesson runs in three parts, each closed by a 1/3 · 2/3 · 3/3 step screen:

1. **Introduction**: Sarah introduces herself and the coaches (John, Lisa), with the learner's first spoken sentence and the tap-a-word dictionary.
2. **Pronunciation**: three words, with a score ring, glow bands and help after low tries.
3. **Grammar**: Lisa's correction, then a short quiz.

It ends with "Today you learnt" and the first-lesson badge.

## The prototypes

Each folder is a self-contained static site (open `index.html`). All three are live.

| Folder | Live link | What it is |
|---|---|---|
| [`1st-lesson-iteration-2/`](1st-lesson-iteration-2/) | https://1st-lesson-iteration-2-stimuler2.vercel.app | The working hub. Compares the design directions side by side, plus the toolkit. |
| [`1st-day-roadmap-lesson/`](1st-day-roadmap-lesson/) | https://1st-day-roadmap-lesson.vercel.app | The shareable lesson (Step inside · Photos), with its own toolkit of every state and edge case. |
| [`1st-lesson-video-scenes/`](1st-lesson-video-scenes/) | https://1st-lesson-video-scenes.vercel.app | The same lesson with every scene photo replaced by a short AI video clip synced to the voice-over. A/B switch for Social life and Grammar coach. |

### Pages inside `1st-lesson-iteration-2/`

| Page | Direction |
|---|---|
| `index.html` | Overview of the directions |
| `baseline.html` | Baseline. Sarah's video with the in-app cards. `?layout=b`, `c` and `e` are the layout variants. |
| `immersive-reels.html` | Step inside · Photos. Full-bleed scene photos with the coach docked at the bottom. |
| `immersive-reels2.html` | Step inside · Reels 2.0. Photos with voice-timed graphics. |
| `toolkit.html` | Toolkit. Every part of the lesson as a list of states, each opened in a live phone frame. |
| `visual.html`, `immersive*.html` | Older directions; most now redirect to the current ones. |

## Run locally

The lesson seeks inside its videos, so it needs a server that supports byte ranges (`python -m http.server` doesn't). From this folder:

```
node build-scripts/vid/tools/rs.mjs 1st-lesson-video-scenes 8080
# then open http://localhost:8080/?name=YourName
```

Swap the folder name to run either of the other prototypes. In the desktop view, the side panel switches beats. The keys are Space (pause), ← → (change beat) and R (restart).

## Related

- **Scene videos** (the clips used in the video version, all takes, prompts): [`../day1-scene-videos/`](../day1-scene-videos/)
- **Paper design file** "Day 1 lesson" (screens, image alternatives, video shot list): https://app.paper.design/file/01M6E627MQ8CKBBB7RZZ5FAJVJ (requires access to the Stimuler Paper workspace)

## `build-scripts/`

These are the Python and Node scripts that generate the builds above. They're here for reference, to see how each screen and interaction is put together. They read from a larger local working folder (raw videos, audio, earlier drafts) that isn't in this repo, so they won't run as-is.

| Folder | What's there |
|---|---|
| `d10/` | The main build (`build.py`): the design system, the engagement layer (`engage_new.py`, `iter16.py`), the dictionary (`dict16.py`), the toolkit (`toolkit.py`) and `build_roadmap.py` |
| `d9/` | The original direction builders (`make_A.py`, `make_B.py`) |
| `d11/` | The Step inside versions (`imm3.py`, `imm4.py`), Reels 2.0 (`reels2.py`) and the growth graph (`growth.py`) |
| `d16/`, `d17/` | Photo sourcing and the synthesised sound effects |
| `vid/` | The scene-video pipeline: generation (`gen.py`, `batch.py`), the image edit (`imgedit.py`), the video-version builder (`build_proto.py`) and test tools |

The API key for video generation is never stored in this repo. The scripts read it from a private file on the designer's machine.

## Notes

- The scene photos are free Unsplash images, used as stand-ins for Stimuler-owned imagery. Credits are in `*/assets/scenes/CREDITS.txt`.
- The lesson videos of Sarah, John and Lisa are Stimuler content.
