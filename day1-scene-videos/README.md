# Day 1 · scene videos

Short AI-generated clips that replace the still scene photos in the first lesson. Each clip plays while Sarah, John or Lisa says the line, so the visual moves with the voice-over instead of slowly zooming.

**Live prototype:** https://1st-lesson-video-scenes.vercel.app
(side panel switches Social life and Grammar coach between option A and B; or add `?social=b&grammar=b` to the link)

## What's in this folder

| Folder | What it is |
|---|---|
| `in-flow/` | The exact clips used in the prototype (take 1), already trimmed so second 0 = the moment the scene appears. Silent, 720×1280, H.264. Each has a `-poster.jpg` (first frame) to show while the video loads. |
| `all-takes/` | Every generated take, untrimmed and silent (2 takes per shot), including versions not used in the flow. |
| `source-frames/` | The 9:16 still each clip was generated from. |
| `prompts.json` | The prompt used: one shared style block plus each shot's action and camera line. |

## Clips used in the flow

| Clip | Scene | Voice | Line | On screen | Photo |
|---|---|---|---|---|---|
| [01-confidence.mp4](in-flow/01-confidence.mp4) | Confidence | Sarah | “I will help you build the confidence and fluency to speak English naturally.” | 0:08.75 → 0:13.75 (5.00s) | https://unsplash.com/photos/amonwat-dumkrut-u6RJY5F3yM8 |
| [02-a-few-weeks-of-practice.mp4](in-flow/02-a-few-weeks-of-practice.mp4) | A few weeks of practice (under the growth graph) | Sarah | “With a few weeks of practice, you will start to surprise people” | 0:13.75 → 0:18.25 (4.50s) | Chidera Faustina Okeke, https://unsplash.com/photos/1760349553632-3b6b2fc819bf |
| [03-at-work.mp4](in-flow/03-at-work.mp4) | At work | Sarah | “…with how well you speak at work” | 0:18.25 → 0:19.90 (1.65s) | https://unsplash.com/photos/1664764731538-69a2b571e5a6 |
| [04-personal-life.mp4](in-flow/04-personal-life.mp4) | Personal life | Sarah | “…and in your personal life.” | 0:19.90 → 0:22.25 (2.35s) | Ashford Marx, https://unsplash.com/photos/1770230901477-5e90b1c67be1 |
| [05-fluent-by-speaking.mp4](in-flow/05-fluent-by-speaking.mp4) | Fluent by speaking | Sarah | “Remember, the best way to become fluent in English is by speaking.” | 0:30.10 → 0:34.25 (4.15s) | Stimuler mockup (call with Sarah) |
| [06-speak-a-lot-together.mp4](in-flow/06-speak-a-lot-together.mp4) | Speak a lot, together | Sarah | “This app helps you speak a lot, and that’s how we get fluent together.” | 0:34.25 → 0:38.95 (4.70s) | Brooke Cagle, https://unsplash.com/photos/brooke-cagle--uHVRvDr7pg |
| [07-real-life-scenarios.mp4](in-flow/07-real-life-scenarios.mp4) | Real-life scenarios (woman orders from the waiter) | John | “…handle real-life scenarios you face every day.” | 1:42.75 → 1:47.45 (4.70s) | Photo supplied by the design team; man removed with an AI image edit |
| [08-work-and-meetings.mp4](in-flow/08-work-and-meetings.mp4) | Work + meetings (one clip for both words) | John | “…meetings…” | 1:47.45 → 1:48.95 (1.50s) | Sable Flow, https://unsplash.com/photos/1681949222860-9cb3b0329878 |
| [09-social-life-option-a.mp4](in-flow/09-social-life-option-a.mp4) | Social life · option A | John | “…and social life.” | 1:48.95 → 1:50.20 (1.25s) | Alexander Mass, https://unsplash.com/photos/1741232116917-43f1a0e151bc |
| [09-social-life-option-b.mp4](in-flow/09-social-life-option-b.mp4) | Social life · option B | John | “…and social life.” | 1:48.95 → 1:50.20 (1.25s) | Tsimur Asayonak, https://unsplash.com/photos/1745316387172-d29950feffb3 |
| [10-grammar-coach-option-a.mp4](in-flow/10-grammar-coach-option-a.mp4) | Grammar coach · option A | Lisa | “I’ll be your grammar coach helping you understand sentences and how to use them correctly.” | 1:54.05 → 1:58.70 (4.65s) | https://unsplash.com/photos/bui-hoang-long-5FUDMOtYiTs |
| [10-grammar-coach-option-b.mp4](in-flow/10-grammar-coach-option-b.mp4) | Grammar coach · option B | Lisa | “I’ll be your grammar coach helping you understand sentences and how to use them correctly.” | 1:54.05 → 1:58.70 (4.65s) | Antoinette Plessis, https://unsplash.com/photos/1663866702581-a9712aed5c93 |
| [11-lesson-complete.mp4](in-flow/11-lesson-complete.mp4) | Lesson complete | Sarah | “That was amazing. You completed your first Stimuler lesson.” | 2:21.70 → 2:26.20 (4.50s) | https://unsplash.com/photos/1656530440669-d3999b9a48ea |

Times are on the lesson's voice-over clock. "Work" and "meetings" share one clip (the meeting) so John's line isn't a run of very quick cuts.

## How they play in the flow

- Each clip starts the moment its scene appears and stays in sync with the voice-over (pause, skip and scrub keep it in step).
- Clips are silent; the coach's voice plays on top.
- Scene to scene, the next clip dissolves in over ~0.9s on top of the previous one, which keeps playing underneath until it's covered (no dip to dark, no frozen frame).
- No zoom or Ken Burns on the clips; the camera is locked-off and the people carry the motion.

## How they were made

- Model: Google Gemini Omni 1.2 Flash (image to video), via OpenRouter. 720p, 9:16, 3–6s per clip, first frame = the source photo.
- Real-life scenarios: the man in the original photo was removed with Google Gemini 3 Pro Image before generating, so the shot is just the woman ordering and the waiter.
- Generated sound was removed.

Photos are free Unsplash images (unsplash.com/license) used as stand-ins for Stimuler-owned imagery; the people in them are real, so treat these clips as prototype material, not final product assets.
