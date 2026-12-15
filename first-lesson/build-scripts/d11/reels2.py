# Step inside · Reels 2.0 (2026-12-04): every photo moment carries a graphic that shows what Sarah is saying,
# timed to her words. One visual language: frosted dark cards, small coloured eyebrows, items that rise in word by word,
# all inside the clear band under the faces and above Sarah's dock (y ≈ 430–610). Applied to the Reels (Photos) HTML.

CSS = r'''
/* ===== Reels 2.0 · voiceover graphics ===== */
/* the older per-scene graphics step aside; Reels 2.0 draws its own */
html body .sc[data-sc=conf],html body .sc[data-sc=weeks],html body .sc[data-sc=life],html body .sc[data-sc=speak],html body .sc[data-sc=lots],html body .sc[data-sc=john],html body .sc[data-sc=lisa]{visibility:hidden!important}
#g2{position:absolute;inset:0;z-index:5;pointer-events:none}
.g2g{position:absolute;left:24px;width:364px;bottom:300px;opacity:0;transform:translateY(16px) scale(.98);transition:opacity .45s var(--eio),transform .7s cubic-bezier(.2,1.25,.4,1)}
.g2g.in{opacity:1;transform:none}
.g2g.out{opacity:0;transform:translateY(-8px);transition:opacity .35s var(--eio),transform .45s var(--eio)}
.g2c{position:relative;border-radius:22px;padding:16px 18px;background:linear-gradient(180deg,#1E1B2CE6,#15131FF0);-webkit-backdrop-filter:blur(18px) saturate(140%);backdrop-filter:blur(18px) saturate(140%);
  box-shadow:inset 0 1px 0 #FFFFFF1A,0 24px 48px -22px #000E}
.g2c+.g2c{margin-top:10px}
.g2 .gEb{display:flex;align-items:center;gap:6px;font:600 11px/14px var(--F);letter-spacing:.12em;text-transform:uppercase;color:#C9BDFF}
.g2 .gEb.m{color:#86DCC8}.g2 .gEb.s{color:#8EC5FF}.g2 .gEb.g{color:#FFC96E}
.g2 .it{opacity:0;transform:translateY(8px);transition:opacity .4s var(--eio),transform .55s cubic-bezier(.2,1.3,.4,1)}
.g2 .it.in{opacity:1;transform:none}
.g2 .ic{width:30px;height:30px;border-radius:10px;flex-shrink:0;display:grid;place-items:center;background:#FFFFFF12}
.g2 .ic svg{width:16px;height:16px}
.g2 .row{display:flex;align-items:center;gap:12px}
.g2 .row+.row{margin-top:12px}
.g2 .t1{font:600 16px/21px var(--F);color:#F5F4FA}
.g2 .t2{font:400 13px/18px var(--F);color:#A29EB8}
/* meters (confidence & fluency) */
.g2 .mt{flex:1}
.g2 .mt .hd{display:flex;justify-content:space-between;font:600 14px/18px var(--F);color:#F5F4FA}
.g2 .mt .hd em{font-style:normal;color:#86DCC8;font-variant-numeric:tabular-nums}
.g2 .mt .tr{height:8px;border-radius:999px;background:#FFFFFF14;margin-top:8px;overflow:hidden}
.g2 .mt .tr b{display:block;height:100%;width:6%;border-radius:inherit;background:linear-gradient(90deg,#6C63FF,#A39CFF 55%,#86DCC8);box-shadow:0 0 12px #8B84FF88;transition:width 1.6s cubic-bezier(.3,.7,.2,1)}
.g2 .mt.in .tr b{width:var(--w)}
/* week strip */
.g2 .wk{display:flex;align-items:center;justify-content:space-between;margin-top:12px;position:relative}
.g2 .wk::before{content:"";position:absolute;left:14px;right:14px;top:13px;height:2px;background:#FFFFFF14}
.g2 .wk .ln{position:absolute;left:14px;top:13px;height:2px;width:0;background:linear-gradient(90deg,#8B84FF,#86DCC8);transition:width 1.6s cubic-bezier(.4,0,.2,1)}
.g2 .wk.go .ln{width:calc(100% - 28px)}
.g2 .wk span{position:relative;display:flex;flex-direction:column;align-items:center;gap:6px;font:500 12px/14px var(--F);color:#A29EB8}
.g2 .wk span i{width:28px;height:28px;border-radius:50%;background:#1E1B2C;box-shadow:inset 0 0 0 1.5px #FFFFFF26;display:grid;place-items:center;transition:background .35s,box-shadow .35s}
.g2 .wk span.on i{background:#8B84FF;box-shadow:0 0 14px #8B84FF88}
.g2 .wk span.on:last-child i{background:#3FC48C;box-shadow:0 0 16px #3FC48C99}
.g2 .wk span i svg{width:13px;height:13px;opacity:0;transition:opacity .3s}
.g2 .wk span.on i svg{opacity:1}
/* notifications and chat bubbles */
.g2 .nt{display:flex;align-items:flex-start;gap:10px}
.g2 .av{width:34px;height:34px;border-radius:50%;flex-shrink:0;display:grid;place-items:center;font:700 12px var(--F);color:#0D0B16;background:var(--c,#FFC96E)}
.g2 .nt .bx{flex:1;min-width:0}
.g2 .nt .bx .n{display:flex;justify-content:space-between;font:600 13px/16px var(--F);color:#F5F4FA}
.g2 .nt .bx .n time{font:400 12px var(--F);color:#8F8AA8}
.g2 .nt .bx p{font:400 14px/19px var(--F);color:#E2DFEE;margin-top:3px}
.g2 .rxn{display:flex;gap:8px;margin-top:10px}
.g2 .rxn span{height:28px;padding:0 10px;border-radius:999px;background:#FFFFFF12;display:inline-flex;align-items:center;gap:5px;font:500 13px var(--F);color:#F5F4FA}
.g2 .bub{max-width:78%;padding:9px 13px;border-radius:16px 16px 16px 6px;background:#FFFFFF14;font:400 15px/20px var(--F);color:#F5F4FA}
.g2 .bub.me{margin-left:auto;border-radius:16px 16px 6px 16px;background:#6C63FF;color:#fff}
.g2 .bub+.bub{margin-top:8px}
.g2 .who{font:500 11px/14px var(--F);color:#8F8AA8;margin:10px 0 4px}
.g2 .who.r{text-align:right}
/* voice note */
.g2 .vn{display:inline-flex;align-items:center;gap:8px;height:36px;padding:0 12px 0 6px;border-radius:999px;background:#6C63FF;color:#fff;font:500 12px var(--F)}
.g2 .vn.them{background:#FFFFFF14}
.g2 .vn .pl{width:24px;height:24px;border-radius:50%;background:#FFFFFF2E;display:grid;place-items:center}
.g2 .vn .pl svg{width:10px;height:10px}
.g2 .wv{display:inline-flex;align-items:center;gap:2px;height:18px}
.g2 .wv i{width:2.5px;border-radius:2px;background:currentColor;height:var(--h);opacity:.9}
.g2 .in .wv i,.g2 .wv.live i{animation:wv .9s ease-in-out infinite alternate;animation-delay:var(--d)}
@keyframes wv{to{transform:scaleY(.45)}}
/* skills trio */
.g2 .sk{display:flex;gap:8px}
.g2 .sk span{flex:1;height:44px;border-radius:14px;background:#FFFFFF0D;box-shadow:inset 0 0 0 1px #FFFFFF14;display:flex;align-items:center;justify-content:center;gap:6px;font:500 14px var(--F);color:#A29EB8;transition:all .5s cubic-bezier(.2,1.3,.4,1)}
.g2 .sk span svg{width:15px;height:15px}
.g2 .sk.hl span{opacity:.45;transform:scale(.94)}
.g2 .sk.hl span.k{opacity:1;flex:1.6;transform:scale(1.04);color:#fff;background:linear-gradient(180deg,#7C74FF,#5B53E6);box-shadow:0 10px 28px -8px #6C63FFAA,inset 0 1px 0 #FFFFFF40}
/* counter */
.g2 .ctr{display:flex;align-items:center;justify-content:space-between}
.g2 .ctr b{font:600 28px/32px var(--F);letter-spacing:-.02em;color:#F5F4FA;font-variant-numeric:tabular-nums}
.g2 .ctr b small{font:500 14px var(--F);color:#A29EB8;margin-left:4px}
.g2 .duo{display:flex}
.g2 .duo img,.g2 .duo span{width:34px;height:34px;border-radius:50%;box-shadow:0 0 0 2px #1A1726;object-fit:cover}
.g2 .duo span{margin-left:-8px;display:grid;place-items:center;background:#86DCC8;color:#0D0B16;font:700 12px var(--F)}
/* list with ticks */
.g2 .ls .row{padding:2px 0}
.g2 .ls .ok{margin-left:auto;width:22px;height:22px;border-radius:50%;background:#3FC48C26;display:grid;place-items:center;opacity:0;transform:scale(.4);transition:all .45s cubic-bezier(.2,1.6,.4,1) .25s}
.g2 .ls .it.in .ok{opacity:1;transform:none}
.g2 .ls .ok svg{width:12px;height:12px}
/* grammar fix */
.g2 .fx{font:500 19px/27px var(--F);color:#F5F4FA;margin-top:10px}
.g2 .fx .bad{position:relative;color:#F5F4FA;transition:color .4s}
.g2 .fx .bad::after{content:"";position:absolute;left:-2px;right:-2px;top:55%;height:2px;border-radius:2px;background:#FF8A8A;transform:scaleX(0);transform-origin:0 50%;transition:transform .45s cubic-bezier(.6,.05,.3,1)}
.g2 .fx.cut .bad{color:#FF9A9A}.g2 .fx.cut .bad::after{transform:scaleX(1)}
.g2 .gr{display:grid;grid-template-rows:0fr;transition:grid-template-rows .55s cubic-bezier(.3,.8,.2,1)}
.g2 .gr.in{grid-template-rows:1fr}
.g2 .gr>div{overflow:hidden}
.g2 .fx2{font:600 21px/28px var(--F);color:#fff;padding-top:12px;margin-top:12px;border-top:1px solid #FFFFFF14}
.g2 .fx2 u{text-decoration:none;color:#86DCC8;background:linear-gradient(#86DCC8,#86DCC8) no-repeat 0 100%/0 2px;transition:background-size .6s .25s}
.g2 .gr.in .fx2 u{background-size:100% 2px}
.g2 .rule{display:inline-flex;align-items:center;gap:6px;margin-top:12px;height:28px;padding:0 10px;border-radius:999px;background:#3FB89F1F;box-shadow:inset 0 0 0 1px #3FB89F4D;font:600 12px var(--F);color:#86DCC8}
/* icons inside labels and chips */
.g2 .gEb svg{width:14px;height:14px;flex-shrink:0}
.g2 .rule svg{width:12px;height:12px;flex-shrink:0}
.g2 .rxn span{white-space:nowrap}
.g2 .g2c{padding:14px 16px}
body[data-b=john] .g2g{bottom:352px}
/* ===== Reels 2.0 · minimal graphics (no cards): frosted icon discs, thin rings, single bubbles, plain type on a soft shadow ===== */
.g2g::before{content:"";position:absolute;left:-24px;right:-24px;top:-46px;bottom:-30px;z-index:-1;pointer-events:none;background:radial-gradient(ellipse 70% 62% at 50% 62%,#0D0B16C7,#0D0B1600 72%)}
.g2 .cen{display:flex;align-items:center;justify-content:center;gap:10px}
.g2 .lbl{font:500 16px/21px var(--F);color:#fff;text-shadow:0 1px 14px #000C}
.g2 .lbl.sm2{font-size:14px;color:#E2DFEE}
.g2 .sm{font:400 13px/18px var(--F);color:#D7D3E6;text-shadow:0 1px 10px #000C;margin-top:2px}
.g2 .disc{width:44px;height:44px;border-radius:50%;flex-shrink:0;display:grid;place-items:center;background:#FFFFFF1A;-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);box-shadow:inset 0 0 0 1px #FFFFFF2E,0 10px 24px -12px #000C;transition:all .5s cubic-bezier(.2,1.3,.4,1)}
.g2 .disc svg{width:20px;height:20px}.g2 .disc svg *{stroke:#fff!important}
.g2 .disc.v{background:#6C63FFCC;box-shadow:0 0 20px #6C63FF88}
.g2 .ln1{display:flex;align-items:center;gap:12px}
.g2 .wl{display:inline-flex;color:#fff;opacity:.9}.g2 .wl .wv{height:22px}
.g2 .emo{font-size:22px;margin-left:auto}
.g2 .gl{display:flex;align-items:center;gap:10px;padding:10px 14px 10px 10px;border-radius:20px;background:#15131F99;-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);box-shadow:inset 0 0 0 1px #FFFFFF1F}
.g2 .gl .av{width:30px;height:30px;font-size:11px}
.g2 .me{padding:10px 14px;border-radius:20px 20px 6px 20px;background:#6C63FF;color:#fff;font:500 15px/20px var(--F);box-shadow:0 10px 24px -12px #6C63FFAA}
.g2 .rg{position:relative;width:96px;display:flex;flex-direction:column;align-items:center}
.g2 .rg svg{width:84px;height:84px;transform:rotate(-90deg);overflow:visible}
.g2 .rg .tk{fill:none;stroke:#FFFFFF24;stroke-width:4}
.g2 .rg .ar{fill:none;stroke:url(#g2rg);stroke-width:4;stroke-linecap:round;stroke-dasharray:1 1;stroke-dashoffset:1;transition:stroke-dashoffset 1.6s cubic-bezier(.3,.7,.2,1);filter:drop-shadow(0 0 6px #8B84FF99)}
.g2 .rg.in .ar{stroke-dashoffset:calc(1 - var(--v))}
.g2 .rg b{position:absolute;top:28px;left:0;right:0;text-align:center;font:600 20px/26px var(--F);color:#fff;text-shadow:0 1px 10px #000A}
.g2 .rg span{margin-top:8px;font:500 13px/16px var(--F);color:#E2DFEE;text-shadow:0 1px 10px #000C}
.g2 .wk span{text-shadow:0 1px 10px #000C;color:#D7D3E6}
.g2 .wk span i{width:12px;height:12px;background:#FFFFFF33;box-shadow:none}
.g2 .wk::before{top:5px}.g2 .wk .ln{top:5px}
.g2 .wk span.on i{background:#A39CFF;box-shadow:0 0 10px #8B84FF}
.g2 .wk span.on:last-child i{background:#5BE3A6;box-shadow:0 0 12px #3FC48C}
.g2 .sk2{display:flex;justify-content:center;gap:34px}
.g2 .sk2>div,.g2 .tri>div{display:flex;flex-direction:column;align-items:center;gap:8px}
.g2 .sk2 em,.g2 .tri em{font:500 13px/16px var(--F);font-style:normal;color:#E2DFEE;text-shadow:0 1px 10px #000C;transition:all .5s}
.g2 .sk2>div{transition:all .5s}
.g2 .sk2.hl>div:not(.k){opacity:.4;transform:scale(.9)}
.g2 .sk2.hl .k .disc{width:60px;height:60px;background:#6C63FFDD;box-shadow:0 0 0 6px #6C63FF33,0 0 28px #6C63FF99}
.g2 .sk2.hl .k .disc svg{width:26px;height:26px}
.g2 .sk2.hl .k em{color:#fff;font-weight:600}
.g2 .tri{display:flex;justify-content:center;gap:30px}
.g2 .big{display:flex;align-items:baseline;gap:10px;margin-top:16px}
.g2 .big b{font:300 40px/44px var(--F);letter-spacing:-.02em;color:#fff;text-shadow:0 1px 14px #000C}
.g2 .big b small{font:500 16px var(--F);margin-left:4px;color:#E2DFEE}
.g2 .big span{font:400 14px var(--F);color:#D7D3E6;text-shadow:0 1px 10px #000C}
.g2 .fx{font:500 22px/30px var(--F)!important;text-shadow:0 1px 14px #000C}
.g2 .fx2{font:600 24px/32px var(--F)!important;border-top:0!important;padding-top:6px!important;margin-top:2px!important;text-shadow:0 1px 14px #000C}
.g2 .rule{background:#3FB89F33!important;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}

/* map: you → work, personal life */
.g2 .net{position:relative;height:178px}
.g2 .net>svg{position:absolute;left:0;top:0;width:364px;height:150px;overflow:visible}
.g2 .net .lk{fill:none;stroke:#FFFFFF59;stroke-width:1.5;stroke-dasharray:1 1;stroke-dashoffset:1;transition:stroke-dashoffset .9s cubic-bezier(.4,0,.2,1)}
.g2 .net.l1 .l1,.g2 .net.l2 .l2{stroke-dashoffset:0}
.g2 .nd{position:absolute;display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center}
.g2 .nd em{font:600 14px/18px var(--F);font-style:normal;color:#fff;text-shadow:0 1px 12px #000C}
.g2 .nd small{font:400 12px/16px var(--F);color:#D7D3E6;text-shadow:0 1px 10px #000C;max-width:130px}
.g2 .nd.you{left:160px;top:90px}.g2 .nd.n1{left:22px;top:0;width:100px}.g2 .nd.n2{right:22px;top:0;width:100px}
/* bars */
.g2 .cap{text-transform:uppercase;letter-spacing:.12em;font-weight:600;font-size:11px;color:#C9BDFF;margin-bottom:12px}
.g2 .bars{display:flex;flex-direction:column;gap:12px}
.g2 .br{display:grid;grid-template-columns:78px 1fr auto;align-items:center;gap:10px}
.g2 .br em{font:500 14px/18px var(--F);font-style:normal;color:#E2DFEE;text-shadow:0 1px 10px #000C}
.g2 .br i{height:10px;border-radius:999px;background:#FFFFFF1A;overflow:hidden}
.g2 .br i b{display:block;height:100%;width:0;border-radius:inherit;background:#FFFFFF66;transition:width 1.1s cubic-bezier(.3,.7,.2,1)}
.g2 .br.in i b{width:var(--w)}
.g2 .br.k i b{background:linear-gradient(90deg,#6C63FF,#A39CFF 60%,#86DCC8);box-shadow:0 0 14px #8B84FF88}
.g2 .br .tg{font:600 11px/14px var(--F);letter-spacing:.06em;color:#86DCC8;opacity:0;transition:opacity .4s}
.g2 .bars.hl .br:not(.k){opacity:.45;transition:opacity .5s}
.g2 .bars.hl .br.k em{color:#fff;font-weight:600}.g2 .bars.hl .br.k .tg{opacity:1}
.g2 .bars.hl .br.k i{height:12px}
/* a week of speaking */
.g2 .cols{display:flex;align-items:flex-end;justify-content:space-between;height:120px;padding:0 6px}
.g2 .cl{display:flex;flex-direction:column;align-items:center;gap:8px;height:100%;justify-content:flex-end;width:30px}
.g2 .cl i{width:22px;height:0;border-radius:8px 8px 4px 4px;background:#FFFFFF40;transition:height .8s cubic-bezier(.2,1.2,.4,1)}
.g2 .cl.in i{height:calc(var(--h) * .9)}
.g2 .cl:last-child i{background:linear-gradient(180deg,#86DCC8,#6C63FF);box-shadow:0 0 16px #8B84FF88}
.g2 .cl em{font:500 12px var(--F);font-style:normal;color:#D7D3E6;text-shadow:0 1px 10px #000C}
.g2 .wkc .big{margin-top:12px}

'''

ICONS = {
 'chart':'<svg viewBox="0 0 24 24"><path d="M4 19V5M4 19h16M8 15l3.5-4 3 2.5L20 7" fill="none" stroke="#C9BDFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 'check':'<svg viewBox="0 0 24 24"><path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 'okm':'<svg viewBox="0 0 24 24"><path d="M5 12.5 9.5 17 19 7.5" fill="none" stroke="#5BE3A6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 'cal':'<svg viewBox="0 0 24 24"><rect x="3.5" y="5" width="17" height="15" rx="3" fill="none" stroke="#8EC5FF" stroke-width="1.8"/><path d="M3.5 10h17M8 3v4M16 3v4" fill="none" stroke="#8EC5FF" stroke-width="1.8" stroke-linecap="round"/></svg>',
 'mic':'<svg viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3" fill="none" stroke="#86DCC8" stroke-width="1.8"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21" fill="none" stroke="#86DCC8" stroke-width="1.8" stroke-linecap="round"/></svg>',
 'book':'<svg viewBox="0 0 24 24"><path d="M5 5.5A1.5 1.5 0 0 1 6.5 4H19v14H6.5A1.5 1.5 0 0 0 5 19.5v-14ZM5 19.5A1.5 1.5 0 0 0 6.5 21H19" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
 'ear':'<svg viewBox="0 0 24 24"><path d="M8 9a4.5 4.5 0 1 1 9 0c0 2.6-2.4 3.4-3 5.4-.4 1.4-1 3.6-3.6 3.6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
 'spk':'<svg viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
 'play':'<svg viewBox="0 0 12 12"><path d="M3 1.8v8.4L10 6z" fill="#fff"/></svg>',
 'bag':'<svg viewBox="0 0 24 24"><rect x="3" y="7.5" width="18" height="12" rx="2.5" fill="none" stroke="#8EC5FF" stroke-width="1.8"/><path d="M9 7.5V5.5a1.5 1.5 0 0 1 1.5-1.5h3A1.5 1.5 0 0 1 15 5.5v2M3 13h18" fill="none" stroke="#8EC5FF" stroke-width="1.8"/></svg>',
 'meet':'<svg viewBox="0 0 24 24"><path d="M4 5h11a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2H9l-4 3.5V14H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z" fill="none" stroke="#C9BDFF" stroke-width="1.8" stroke-linejoin="round"/></svg>',
 'ppl':'<svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.2" fill="none" stroke="#FFC96E" stroke-width="1.8"/><path d="M3 19.5c.6-3.3 3-5.2 6-5.2s5.4 1.9 6 5.2M16.5 14.3c2.4.2 4 1.8 4.5 4.6" fill="none" stroke="#FFC96E" stroke-width="1.8" stroke-linecap="round"/><circle cx="17" cy="9" r="2.6" fill="none" stroke="#FFC96E" stroke-width="1.8"/></svg>',
 'cup':'<svg viewBox="0 0 24 24"><path d="M5 9h11v5a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5V9ZM16 10.5h1.5a2.5 2.5 0 0 1 0 5H16M8 3.5v2.5M11 3.5v2.5" fill="none" stroke="#FFC96E" stroke-width="1.8" stroke-linecap="round"/></svg>',
 'spark':'<svg viewBox="0 0 24 24"><path d="M12 3l1.8 5.4L19 10l-5.2 1.6L12 17l-1.8-5.4L5 10l5.2-1.6z" fill="#86DCC8"/></svg>',
}

def wv(n=16, seed=3):
    import random
    r = random.Random(seed)
    return '<span class="wv">' + ''.join(f'<i style="--h:{r.randint(5,18)}px;--d:{i*60}ms"></i>' for i in range(n)) + '</span>'

def html():
    I = ICONS
    W = lambda k: I[k].replace('#C9BDFF','#fff').replace('#8EC5FF','#fff').replace('#86DCC8','#fff').replace('#FFC96E','#fff').replace('currentColor','#fff')
    def ring(lbl, v, at):
        return (f'<div class="rg it" data-at="{at}" style="--v:{v}"><svg viewBox="0 0 80 80"><circle class="tk" cx="40" cy="40" r="34"/>'
                f'<circle class="ar" cx="40" cy="40" r="34" pathLength="1"/></svg><b data-cnt="{int(v*100)}">0%</b><span>{lbl}</span></div>')
    G = []
    # 1 · confidence & fluency: two thin rings
    G.append(f'<div class="g2g" data-t="8.95,13.6"><div class="cen" style="gap:34px">{ring("Confidence",.84,9.6)}{ring("Fluency",.78,11.4)}</div>'
             f'<div class="cen it" data-at="12.5" style="margin-top:14px"><span class="wl">{wv(22,5)}</span><span class="lbl sm2">Speaking naturally</span></div></div>')
    # 2 · (the growth graph from growth.py carries "a few weeks of practice … surprise people")
    # 3 · at work · in your personal life: a small map that grows from you
    G.append(f'<div class="g2g" data-t="18.3,22.2"><div class="net">'
             f'<svg viewBox="0 0 364 150"><path class="lk l1" pathLength="1" d="M182 112 C150 112 110 96 72 52"/><path class="lk l2" pathLength="1" d="M182 112 C214 112 254 96 292 52"/></svg>'
             f'<div class="nd you"><span class="disc v">{W("spk")}</span><em>You</em></div>'
             f'<div class="nd n1 it" data-at="18.55"><span class="disc">{W("bag")}</span><em>At work</em><small>Speak up in the stand-up</small></div>'
             f'<div class="nd n2 it" data-at="19.6"><span class="disc">{W("ppl")}</span><em>Personal life</em><small>Plans, stories, small talk</small></div>'
             f'</div></div>')
    # 5 · the best way to fluency is speaking: what builds fluency fastest
    G.append(f'<div class="g2g" data-t="30.4,34.15"><div class="sm cap">What builds fluency fastest</div><div class="bars" data-hl="32.85">'
             f'<div class="br it" data-at="30.7" style="--w:38%"><em>Reading</em><i><b></b></i></div>'
             f'<div class="br it" data-at="31.0" style="--w:46%"><em>Listening</em><i><b></b></i></div>'
             f'<div class="br k it" data-at="31.3" style="--w:100%"><em>Speaking</em><i><b></b></i><span class="tg">Fastest</span></div></div></div>')
    # 6 · speak a lot, together: a week of speaking minutes
    cols = ''.join(f'<div class="cl it" data-at="{34.6+i*0.28:.2f}" style="--h:{h}%"><i></i><em>{d}</em></div>' for i,(d,h) in enumerate(zip('MTWTFSS',[38,52,46,64,72,58,100])))
    G.append(f'<div class="g2g" data-t="34.4,38.9"><div class="wkc"><div class="cols">{cols}</div>'
             f'<div class="big it" data-at="36.9"><b data-cnt="12">0<small>min</small></b><span>spoken today, together</span></div></div></div>')
    # 7 · real-life scenarios: a café, two lines
    G.append(f'<div class="g2g" data-t="103.0,107.35"><div class="ln1"><span class="disc">{W("cup")}</span><div class="lbl">At a café</div></div>'
             f'<div class="gl it" data-at="103.6" style="width:max-content;max-width:80%;margin-top:12px"><div class="lbl">Hi! What can I get you?</div></div>'
             f'<div class="it" data-at="104.8" style="display:flex;justify-content:flex-end;margin-top:8px"><div class="me">A cappuccino, please.</div></div></div>')
    # 8 · work, meetings, social life: three discs that light up on each word
    G.append(f'<div class="g2g" data-t="107.3,110.1"><div class="tri">'
             f'<div class="it" data-at="107.45"><span class="disc">{W("bag")}</span><em>Work</em></div><div class="it" data-at="108.1"><span class="disc">{W("meet")}</span><em>Meetings</em></div><div class="it" data-at="108.95"><span class="disc">{W("ppl")}</span><em>Social life</em></div></div></div>')
    # 9 · Lisa: just the sentence, corrected in place
    G.append('<div class="g2g" data-t="114.3,118.6"><div class="sm" style="letter-spacing:.12em;text-transform:uppercase;font-weight:600;color:#86DCC8">Grammar</div>'
             '<div class="fx it" data-at="114.5" data-cut="115.9">I will <span class="bad">becomes</span> fluent.</div>'
             '<div class="gr" data-at="116.6"><div><div class="fx2">I will <u>become</u> fluent.</div><span class="rule">will + base verb</span></div></div></div>')
    defs = '<svg width="0" height="0" style="position:absolute"><defs><linearGradient id="g2rg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#A39CFF"/><stop offset="1" stop-color="#86DCC8"/></linearGradient></defs></svg>'
    return '<div id="g2" class="g2">' + defs + ''.join(G) + '</div>'

JS = r'''
/* ===== Reels 2.0 · voiceover graphics: each group shows inside its time window; items rise on their word ===== */
(function(){const scr=$('#screen');scr.insertAdjacentHTML('beforeend',G2HTML);
  const groups=[...document.querySelectorAll('#g2 .g2g')].map(g=>{const [a,b]=g.dataset.t.split(',').map(Number);return{g,a,b,items:[...g.querySelectorAll('[data-at]')],wk:g.querySelector('[data-wk]'),sk:g.querySelector('[data-hl]'),fx:g.querySelector('[data-cut]'),cnt:[...g.querySelectorAll('[data-cnt]')]}});
  const done=new WeakSet();
  function countUp(el,to){const t0=performance.now(),suf=el.querySelector('small')?el.querySelector('small').outerHTML:'%';(function f(n){const u=Math.min(1,(n-t0)/1400),v=Math.round(to*(1-Math.pow(1-u,3)));el.innerHTML=v+(suf==='%'?'%':suf);if(u<1)requestAnimationFrame(f)})(t0)}
  function frame(t){const b=B[cur],live=b&&!b.app&&hasRun;
    for(const G of groups){const on=live&&t>=G.a&&t<G.b;
      if(on&&!G.g.classList.contains('in')){G.g.classList.remove('out');G.g.classList.add('in')}
      if(!on&&G.g.classList.contains('in')){G.g.classList.remove('in');G.g.classList.add('out')}
      for(const it of G.items){const a=+it.dataset.at,v=on&&t>=a;if(v!==it.classList.contains('in')){it.classList.toggle('in',v);
          if(v)it.querySelectorAll('[data-cnt]').forEach(c=>countUp(c,+c.dataset.cnt));if(v&&it.dataset.cnt)countUp(it,+it.dataset.cnt)}}
      if(G.wk){const ts=G.wk.dataset.wk.split(',').map(Number);G.wk.querySelectorAll('span').forEach((s,i)=>s.classList.toggle('on',on&&t>=ts[i]));G.wk.classList.toggle('go',on&&t>=ts[0])}
      if(G.sk)G.sk.classList.toggle('hl',on&&t>=+G.sk.dataset.hl);
      const net=G.g.querySelector('.net');if(net){const n=net.querySelectorAll('.nd.it');net.classList.toggle('l1',!!(n[0]&&n[0].classList.contains('in')));net.classList.toggle('l2',!!(n[1]&&n[1].classList.contains('in')))}
      if(G.fx)G.fx.classList.toggle('cut',on&&t>=+G.fx.dataset.cut);
      if(!on)G.cnt.forEach(c=>{c.innerHTML='0'+(c.querySelector('small')?c.querySelector('small').outerHTML:'%')})}}
  HOOK.tick.push(frame);HOOK.jump.push(()=>groups.forEach(G=>{G.g.classList.remove('in','out');G.items.forEach(i=>i.classList.remove('in'))}));
})();
'''

def apply(s):
    assert '</style>' in s and '/* ---------- Build ---------- */' in s
    s = s.replace('</style>', CSS + '\n</style>', 1)
    js = 'const G2HTML=' + __import__('json').dumps(html()) + ';\n' + JS
    s = s.replace('/* ---------- Build ---------- */', js + '/* ---------- Build ---------- */', 1)
    s = s.replace('<title>Stimuler Day 1 · Step inside · Reels</title>', '<title>Stimuler Day 1 · Step inside · Reels 2.0</title>')
    return s
