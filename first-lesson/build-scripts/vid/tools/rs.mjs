// tiny static server with Range support: node rs.mjs <dir> <port>
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';
const [dir,port]=process.argv.slice(2);const T={'.html':'text/html','.js':'text/javascript','.css':'text/css','.jpg':'image/jpeg','.png':'image/png','.mp4':'video/mp4','.webm':'video/webm','.mov':'video/quicktime','.svg':'image/svg+xml','.mp3':'audio/mpeg','.wav':'audio/wav','.woff2':'font/woff2','.json':'application/json'};
http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p.endsWith('/'))p+='index.html';const f=path.join(dir,p);
 fs.stat(f,(e,st)=>{if(e){r.writeHead(404);return r.end()}const ty=T[path.extname(f)]||'application/octet-stream';const rg=q.headers.range;
  if(rg){const [a,b]=rg.replace('bytes=','').split('-');const s=+a,en=b?+b:st.size-1;r.writeHead(206,{'Content-Type':ty,'Content-Range':`bytes ${s}-${en}/${st.size}`,'Accept-Ranges':'bytes','Content-Length':en-s+1});fs.createReadStream(f,{start:s,end:en}).pipe(r)}
  else{r.writeHead(200,{'Content-Type':ty,'Content-Length':st.size,'Accept-Ranges':'bytes'});fs.createReadStream(f).pipe(r)}})}).listen(+port);
