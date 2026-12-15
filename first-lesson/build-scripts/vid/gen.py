# usage: python3 gen.py <name> <image> <duration> "<prompt>" [model]
import sys,json,time,base64,os,urllib.request
name,img,dur,prompt=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
model=sys.argv[5] if len(sys.argv)>5 else 'google/gemini-omni-1.2-flash'
KEY=open(os.path.expanduser('~/.config/stimuler/openrouter.key')).read().strip()
H={'Authorization':'Bearer '+KEY,'Content-Type':'application/json'}
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'out')
def req(url,body=None):
    r=urllib.request.Request(url,json.dumps(body).encode() if body else None,H,method='POST' if body else 'GET')
    return urllib.request.urlopen(r,timeout=300)
b64=base64.b64encode(open(img,'rb').read()).decode()
body={'model':model,'prompt':prompt,'frame_images':[{'type':'image_url','image_url':{'url':'data:image/jpeg;base64,'+b64},'frame_type':'first_frame'}],
      'duration':dur,'resolution':'720p','aspect_ratio':'9:16'}
j=json.load(req('https://openrouter.ai/api/v1/videos',body));print(name,'submitted',j.get('id'),flush=True)
poll=j.get('polling_url') or f"/api/v1/videos/{j['id']}"
if poll.startswith('/'):poll='https://openrouter.ai'+poll
while True:
    time.sleep(15);s=json.load(req(poll))
    if s['status'] not in('pending','in_progress'):break
print(name,s['status'],json.dumps(s.get('usage')),s.get('error'),flush=True)
if s['status']=='completed':
    u=(s.get('unsigned_urls') or [f"https://openrouter.ai/api/v1/videos/{j['id']}/content?index=0"])[0]
    open(os.path.join(OUT,name+'.mp4'),'wb').write(req(u).read());print(name,'saved',flush=True)
json.dump(s,open(os.path.join(OUT,name+'.json'),'w'))
