import json,os,subprocess,sys,threading
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__))
FF=subprocess.check_output([sys.executable,'-c','import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())']).decode().strip()
DL=os.path.expanduser('~/Downloads/Day 1 scene videos')
STYLE=('Natural, candid live-action footage that continues this exact photo. Keep every person’s face, clothes, lighting and background exactly as they are. '
 'Camera: locked-off on a tripod, or at most a very slow, barely noticeable drift. No zooms, no cuts. The movement comes from the people: natural talking, small gestures, blinking, breathing. '
 'No text, captions, logos or new people. Quiet ambient sound only.')
SHOTS=json.load(open(os.path.join(D,'shots.json')))
TAKES=int(sys.argv[1]) if len(sys.argv)>1 else 2
only=sys.argv[2].split(',') if len(sys.argv)>2 else None
lock=threading.Lock()
def log(*a):
    with lock:print(*a,flush=True)
def job(s,t):
    name=f"{s['k']}_t{t}";raw=os.path.join(D,'out',name+'.mp4')
    if not os.path.exists(raw):
        prompt=f"{STYLE} Action: {s['action']} Camera: {s['camera']}"
        r=subprocess.run([sys.executable,os.path.join(D,'gen.py'),name,os.path.join(D,'src',s['k']+'.jpg'),str(s['dur']),prompt],capture_output=True,text=True)
        last=(r.stdout.strip().splitlines() or ['?'])[-2:]
        if not os.path.exists(raw):log('FAIL',name,r.stdout[-300:],r.stderr[-300:]);return
        log('done',name,' / '.join(last))
    dst=os.path.join(DL,'takes',f"{s['k']} {s['title']} - take {t}.mp4")
    subprocess.run([FF,'-y','-loglevel','error','-i',raw,'-an','-c:v','libx264','-crf','24','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',dst],check=True)
os.makedirs(os.path.join(DL,'takes'),exist_ok=True)
jobs=[(s,t) for s in SHOTS if not only or s['k'] in only for t in range(1,TAKES+1)]
with ThreadPoolExecutor(7) as ex:list(ex.map(lambda a:job(*a),jobs))
log('ALL FINISHED',len(jobs))
