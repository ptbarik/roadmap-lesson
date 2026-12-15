if(!window.__frz){(function(){const st=setTimeout.bind(window),ct=clearTimeout.bind(window),si=setInterval.bind(window),raf=requestAnimationFrame.bind(window);const T=new Map();let n=1,fz=false,at=0,Q=[];
window.setTimeout=function(f,ms,...a){const id=n++,r={due:performance.now()+(+ms||0),h:0};r.arm=()=>{r.h=st(()=>{if(fz)return;T.delete(id);typeof f==='function'?f(...a):(0,eval)(f)},Math.max(0,r.due-performance.now()))};T.set(id,r);r.arm();return id};
window.clearTimeout=function(id){const r=T.get(id);if(r){ct(r.h);T.delete(id)}};
window.setInterval=function(f,ms,...a){return si(()=>{if(!fz)f(...a)},ms)};
window.requestAnimationFrame=function(cb){if(fz){Q.push(cb);return 0}return raf(t=>{if(fz){Q.push(cb);return}cb(t)})};
const hush=()=>{try{v.pause();v.muted=true}catch(e){}try{speechSynthesis.cancel()}catch(e){}document.querySelectorAll('audio,video').forEach(x=>{try{x.pause()}catch(e){}})};
window.__frz={pause(){if(fz)return;fz=true;at=performance.now();T.forEach(r=>ct(r.h));document.getAnimations().forEach(a=>{if(a.playState==='running'){a.pause();a.__fz=1}});hush()},
  resume(){if(!fz)return;const d=performance.now()-at;fz=false;T.forEach(r=>{r.due+=d;r.arm()});document.getAnimations().forEach(a=>{if(a.__fz){a.__fz=0;a.play()}});const q=Q;Q=[];q.forEach(cb=>raf(cb))}};
  document.addEventListener('click',e=>{if(fz){e.stopPropagation();e.preventDefault()}},true)})()}