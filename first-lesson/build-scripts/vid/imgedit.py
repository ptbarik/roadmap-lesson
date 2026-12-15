# usage: python3 imgedit.py <in.jpg> <out.png> <aspect> "<prompt>" [model]
import sys,json,base64,os,urllib.request
src,out,asp,prompt=sys.argv[1:5];model=sys.argv[5] if len(sys.argv)>5 else 'google/gemini-3-pro-image'
KEY=open(os.path.expanduser('~/.config/stimuler/openrouter.key')).read().strip()
b64=base64.b64encode(open(src,'rb').read()).decode()
body={'model':model,'modalities':['image','text'],'image_config':{'aspect_ratio':asp,'image_size':'2K'},
 'messages':[{'role':'user','content':[{'type':'image_url','image_url':{'url':'data:image/jpeg;base64,'+b64}},{'type':'text','text':prompt}]}]}
r=urllib.request.urlopen(urllib.request.Request('https://openrouter.ai/api/v1/chat/completions',json.dumps(body).encode(),{'Authorization':'Bearer '+KEY,'Content-Type':'application/json'}),timeout=600)
j=json.load(r);m=j['choices'][0]['message']
imgs=m.get('images') or []
if not imgs:print('NO IMAGE',json.dumps(j)[:800]);sys.exit(1)
open(out,'wb').write(base64.b64decode(imgs[0]['image_url']['url'].split(',',1)[1]))
print('saved',out,'cost',j.get('usage',{}).get('cost'))
