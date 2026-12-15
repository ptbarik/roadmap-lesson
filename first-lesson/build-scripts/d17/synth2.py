import numpy as np, wave, subprocess
exec(open('synth.py').read().split("N=lambda")[0])
N=lambda m:440*2**((m-69)/12)
def marimba(f,dur=.45,d=.16,amp=1):
    n=int(dur*SR);t=np.arange(n)/SR
    y=np.sin(2*np.pi*f*t)+.25*np.sin(2*np.pi*f*4*t)*np.exp(-t/.03)+.12*np.sin(2*np.pi*f*10*t)*np.exp(-t/.01)
    return amp*y*env(n,.002,d)
def sweep(f0,f1,dur,amp=1,d=None):
    n=int(dur*SR);t=np.arange(n)/SR;f=f0*(f1/f0)**(t/dur);ph=2*np.pi*np.cumsum(f)/SR
    return amp*np.sin(ph)*env(n,.002,d or dur/3)
def sq(f,dur,amp=1,d=.1):
    n=int(dur*SR);t=np.arange(n)/SR;y=sum(np.sin(2*np.pi*f*k*t)/k for k in (1,3,5,7));return amp*y*env(n,.004,d)
def lp(y,a=.25):
    out=np.zeros_like(y);acc=0
    for i,v in enumerate(y):acc+=a*(v-acc);out[i]=acc
    return out
# correct
save('ok_bright',verb(mix([(0,marimba(N(84),.4,.14)),(.075,marimba(N(88),.4,.14)),(.15,marimba(N(91),.6,.26,1.1))],.8),.2),.9)
save('ok_pop',verb(mix([(0,sweep(500,1400,.07,1,.05)),(.06,bell(N(93),.6,.22,.8)),(.06,bell(N(88),.6,.22,.5))],.75),.2),.9)
save('ok_sparkle',verb(mix([(i*.04,bell(N(m),.5,.16,.6+i*.1)) for i,m in enumerate([86,91,95,98])]+[(.16,bell(N(103),.8,.35,.5))],1.0),.3),.85)
# wrong
save('no_buzz',mix([(0,lp(sq(N(50),.13,1,.08),.18)),(.15,lp(sq(N(50),.2,1,.12),.18))],.42),.85)
save('no_thud',mix([(0,sweep(220,80,.25,1,.09)),(0,lp(np.random.randn(int(.04*SR))*np.exp(-np.arange(int(.04*SR))/SR/.008)*.4,.1))],.32),.9)
save('no_down',verb(mix([(0,marimba(N(64),.35,.13)),(.13,marimba(N(60),.5,.2))],.7),.15),.85)
print('ok')
