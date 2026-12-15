// node shots.mjs <outdir> <url> '[["name",time,waitMs],...]' — jump the lesson to each VO time and capture #screen
import { spawn } from 'node:child_process'; import { writeFileSync, mkdirSync, rmSync } from 'node:fs';
const [OUT,URL_,PL]=process.argv.slice(2);const PLAN=JSON.parse(PL);mkdirSync(OUT,{recursive:true});
const port=9400+Math.floor(Math.random()*90),prof=`/tmp/vprof${port}`;
const chrome=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new',`--remote-debugging-port=${port}`,`--user-data-dir=${prof}`,'--autoplay-policy=no-user-gesture-required','--mute-audio','--window-size=1440,900','about:blank'],{stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));let t;
for(let i=0;i<60&&!t;i++){await sleep(250);try{t=(await(await fetch(`http://127.0.0.1:${port}/json`)).json()).find(x=>x.type==='page')}catch{}}
const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let id=0;const P=new Map(),errors=[];
ws.onmessage=m=>{const d=JSON.parse(m.data);if(d.id&&P.has(d.id)){P.get(d.id)(d);P.delete(d.id)}if(d.method==='Runtime.exceptionThrown')errors.push(JSON.stringify(d.params.exceptionDetails).slice(0,400))};
const send=(method,params={})=>new Promise(r=>{const i=++id;P.set(i,r);ws.send(JSON.stringify({id:i,method,params}))});
const ev=async e=>(await send('Runtime.evaluate',{expression:e,returnByValue:true})).result?.result?.value;
await send('Runtime.enable');await send('Emulation.setDeviceMetricsOverride',{width:1440,height:900,deviceScaleFactor:1,mobile:false});
await send('Page.navigate',{url:URL_});await sleep(3000);await ev(`document.querySelector('#play')&&document.querySelector('#play').click()`);await sleep(1500);
const rect=await ev(`(()=>{const r=document.querySelector('#screen').getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()`);
const info=[];
for(const [n,x,w] of PLAN){
  if(x!=null)await ev(`(()=>{let i=0;B.forEach((b,j)=>{if(b.t!=null&&b.t<=${x})i=j});jump(i);setTimeout(()=>{document.querySelector('#v').currentTime=${x}},250)})()`);
  await sleep(w||1800);
  info.push([n,await ev(`(()=>{const v=document.querySelector('#scn .si.on');return v?[v.tagName,v.dataset.k,v.currentTime!=null?+(+v.currentTime||0).toFixed(2):null,v.paused,(v.src||'').split('/').pop(),+document.querySelector('#v').currentTime.toFixed(2)]:null})()`)]);
  const r=await send('Page.captureScreenshot',{format:'jpeg',quality:82,clip:{x:rect[0],y:rect[1],width:rect[2],height:rect[3],scale:1}});writeFileSync(`${OUT}/${n}.jpg`,Buffer.from(r.result.data,'base64'))}
console.log(JSON.stringify({info,errors},null,0));ws.close();chrome.kill();try{rmSync(prof,{recursive:true,force:true})}catch{};process.exit(0);
