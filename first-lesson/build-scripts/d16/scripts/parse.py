import re,glob,json,sys,html
D=sys.argv[1]
out={}
for f in glob.glob(D+'/html/*.html'):
    s=open(f).read()
    for m in re.finditer(r'data-item-grid--video-player-item-id-value="(\d+)"(.*?)class="item-grid-video-player__overlay-link"',s,re.S):
        i,b=m.group(1),m.group(2)
        g=lambda p:(re.search(p,b,re.S) or [None,None])[1]
        out[i]=dict(video=g(r'<video src="([^"]+)"'),img=g(r'<img src="([^"]+)"'),w=g(r'width="(\d+)"'),h=g(r'height="(\d+)"'),
          slug=g(r'href="/free-stock-video/([^"]+)-\d+/"'),desc=html.unescape((g(r'overlay-video-description">\s*(.*?)\s*</span>') or '').strip()))
json.dump(out,open(D+'/catalog.json','w'),indent=1)
print(len(out))
for i,v in sorted(out.items(),key=lambda x:x[1]['slug'] or ''):
    if v['h'] and v['w'] and int(v['h'])>int(v['w']): print('V',i,v['slug'],'|',v['desc'][:110])
