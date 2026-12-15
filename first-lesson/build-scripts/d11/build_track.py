import subprocess,os
FF=open('../ffpath.txt').read().strip()
TOTAL=157.56
# (clip, clip_in, clip_out, lesson_start)
CLIPS=[('v01',0,33.66,5.47),('v06',0,16.94,39.40),('v02',0,11.88,63.57),('v02',11.88,24.94,84.19),('v03',0,10.62,99.42),('v04',0,6.12,112.19),('v05',0,17.79,120.12),('v07',0,1.30,138.15),('v08',0,1.0,139.45),('v09',0,1.0,140.45),('v10',0,12.76,141.53)]
VF="scale=540:540,fps=30,setsar=1,format=yuv420p"
def run(a):subprocess.run([FF,'-v','error','-y']+a,check=True)
segs=[];t=0.0;n=0
def freeze(src,at,dur):
    global n;n+=1;o=f'seg/s{n:02d}.mp4'
    png=f'seg/f{n:02d}.png';run(['-ss',str(at),'-i',f'src/{src}.mp4','-frames:v','1','-vf','scale=540:540',png])
    run(['-loop','1','-framerate','30','-t',str(dur),'-i',png,'-f','lavfi','-t',str(dur),'-i','anullsrc=r=44100:cl=stereo','-map','0:v','-map','1:a','-vf',VF,'-t',str(dur),'-c:v','libx264','-crf','20','-preset','veryfast','-c:a','aac','-b:a','128k',o]);segs.append(o)
def clip(src,a,b):
    global n;n+=1;o=f'seg/s{n:02d}.mp4';d=b-a
    has_a=subprocess.run([FF,'-i',f'src/{src}.mp4'],capture_output=True,text=True).stderr.count('Audio:')>0 and src not in('v08','v09')
    inp=['-ss',str(a),'-t',str(d),'-i',f'src/{src}.mp4']
    if has_a: run(inp+['-vf',VF,'-af','aresample=44100,aformat=channel_layouts=stereo','-c:v','libx264','-crf','20','-preset','veryfast','-c:a','aac','-b:a','128k','-t',str(d),o])
    else: run(inp+['-f','lavfi','-t',str(d),'-i','anullsrc=r=44100:cl=stereo','-map','0:v','-map','1:a','-vf',VF,'-c:v','libx264','-crf','20','-preset','veryfast','-c:a','aac','-b:a','128k','-t',str(d),o])
    segs.append(o)
for src,a,b,st in CLIPS:
    if st>t+0.01: freeze(src,a,st-t)
    clip(src,a,b);t=st+(b-a)
# tail: hold v10's last frame, with the recording's own audio for the bookend
n+=1;o=f'seg/s{n:02d}.mp4';d=TOTAL-t
png='seg/tail.png';run(['-sseof','-0.15','-i','src/v10.mp4','-frames:v','1','-vf','scale=540:540',png])
run(['-loop','1','-framerate','30','-t',str(d),'-i',png,'-ss',str(t),'-t',str(d),'-i','../prototype/assets/lesson2.mp4','-map','0:v','-map','1:a','-vf',VF,'-t',str(d),'-c:v','libx264','-crf','20','-preset','veryfast','-c:a','aac','-b:a','128k','-ar','44100','-ac','2',o]);segs.append(o)
open('seg/list.txt','w').write(''.join(f"file '{os.path.basename(s)}'\n" for s in segs))
run(['-f','concat','-safe','0','-i','seg/list.txt','-c:v','libx264','-crf','21','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart','lesson3.mp4'])
print('done',len(segs))
