import numpy as np, wave, subprocess
SR=44100
def env(n,a=.004,d=1.0):
    t=np.arange(n)/SR;e=np.exp(-t/d);k=int(a*SR);e[:k]*=np.linspace(0,1,k);return e
def bell(f,dur=1.2,d=.45,amp=1.0):
    n=int(dur*SR);t=np.arange(n)/SR
    y=np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*2.0*t)*np.exp(-t/.25)+.18*np.sin(2*np.pi*f*3.01*t)*np.exp(-t/.12)
    return amp*y*env(n,.003,d)
def pluck(f,dur=.5,d=.18,amp=1.0):
    n=int(dur*SR);t=np.arange(n)/SR;y=np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*2*f*t)*np.exp(-t/.06);return amp*y*env(n,.002,d)
def brass(f,dur=.5,amp=1.0,att=.03):
    n=int(dur*SR);t=np.arange(n)/SR;y=sum((1/k)*np.sin(2*np.pi*f*k*t)*np.exp(-t*k*.6) for k in range(1,9))
    e=np.minimum(1,t/att)*np.exp(-np.maximum(0,t-dur*.55)/(dur*.25));return amp*y*e
def tri(f,dur=.3,d=.12,amp=1.0):
    n=int(dur*SR);t=np.arange(n)/SR;y=2/np.pi*np.arcsin(np.sin(2*np.pi*f*t));return amp*y*env(n,.004,d)
def mix(parts,total):
    out=np.zeros(int(total*SR))
    for at,y in parts:
        i=int(at*SR);j=min(len(out),i+len(y));out[i:j]+=y[:j-i]
    return out
def verb(y,mixv=.25):
    out=y.copy()
    for dl,g in [(.031,.5),(.047,.4),(.071,.32),(.113,.25),(.163,.18)]:
        k=int(dl*SR);out[k:]+=g*mixv*y[:-k]
    return out
def save(name,y,peak=.8):
    y=y/np.max(np.abs(y))*peak;f=f'{name}.wav'
    with wave.open(f,'w') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype(np.int16).tobytes())
    subprocess.run(['afconvert','-f','m4af','-d','aac','-b','128000',f,f'{name}.m4a'],check=True)
N=lambda m:440*2**((m-69)/12)
# 1 Chime: a bright bell arpeggio up to a held top note
save('cel_chime',verb(mix([(i*.085,bell(N(m),1.6,.55 if i<4 else .9,1 if i<4 else 1.2)) for i,m in enumerate([72,76,79,84,88])],2.2)))
# 2 Fanfare: a short brass call, then the full chord
fan=[(0,brass(N(67),.16)),(.14,brass(N(72),.16)),(.28,brass(N(76),.16)),(.42,brass(N(79),.9,1.1)),(.42,brass(N(72),.9,.7)),(.42,brass(N(76),.9,.7)),(.5,bell(N(91),1.0,.4,.25))]
save('cel_fanfare',verb(mix(fan,1.7),.2))
# 3 Sparkle: a quick shimmering run up the scale, a soft pop and a bell on top
run=[60,64,67,69,72,76,79,81,84,88,91,93]
sp=[(i*.045,pluck(N(m),.5,.16,.55+i*.03)) for i,m in enumerate(run)]+[(.56,bell(N(96),1.3,.6,.7)),(.56,bell(N(84),1.3,.6,.5))]
save('cel_sparkle',verb(mix(sp,2.0),.35))
# correct: two quick rising bell notes
save('ans_correct',verb(mix([(0,bell(N(88),.5,.18,.9)),(.09,bell(N(95),.7,.3,1))],.85),.2),.7)
# wrong: a soft, low two-note "uh-oh", never harsh
save('ans_wrong',mix([(0,tri(N(57),.22,.09)),(.14,tri(N(53),.34,.14))],.55),.55)
print('ok')
