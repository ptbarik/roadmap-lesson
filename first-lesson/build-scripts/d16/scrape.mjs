// node scrape.mjs queries.json out.json — headless Chrome on Unsplash free search, returns [id, alt] per query
import { spawn } from 'node:child_process'; import { writeFileSync, readFileSync, rmSync } from 'node:fs';
const [QF,OUTF]=process.argv.slice(2);const Q=JSON.parse(readFileSync(QF,'utf8'));
const port=9500+Math.floor(Math.random()*80),prof='/tmp/uprof'+port;
const chrome=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new',`--remote-debugging-port=${port}`,`--user-data-dir=${prof}`,'--window-size=1400,2400','about:blank'],{stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));let t;
for(let i=0;i<80&&!t;i++){await sleep(250);try{t=(await(await fetch(`http://127.0.0.1:${port}/json`)).json()).find(x=>x.type==='page')}catch{}}
const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let id=0;const P=new Map();
ws.onmessage=m=>{const d=JSON.parse(m.data);if(d.id&&P.has(d.id)){P.get(d.id)(d);P.delete(d.id)}};
const send=(method,params={})=>new Promise(r=>{const i=++id;P.set(i,r);ws.send(JSON.stringify({id:i,method,params}))});
const ev=async e=>{const r=await send('Runtime.evaluate',{expression:e,returnByValue:true});return r.result?.result?.value};
await send('Network.setUserAgentOverride',{userAgent:'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'});
const out={};
for(const [key,qs] of Object.entries(Q)){out[key]=[];
 for(const q of qs){await send('Page.navigate',{url:`https://unsplash.com/s/photos/${encodeURIComponent(q)}?license=free&orientation=portrait`});await sleep(4000);
  await ev('window.scrollTo(0,1500)');await sleep(1500);
  const r=await ev(`[...document.querySelectorAll('img')].filter(i=>/images\\.unsplash\\.com\\/photo-/.test(i.src)&&i.alt&&i.naturalWidth>100).map(i=>[i.src.match(/photo-[0-9a-f-]+/)[0],i.alt])`)||[];
  for(const x of r) if(!out[key].some(y=>y[0]===x[0])) out[key].push(x);
  console.error(key,q,r.length)}}
writeFileSync(OUTF,JSON.stringify(out,null,1));ws.close();chrome.kill();try{rmSync(prof,{recursive:true,force:true})}catch{};process.exit(0);
