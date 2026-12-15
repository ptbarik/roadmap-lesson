import numpy as np
exec(open('synth.py').read().split("N=lambda")[0])
N=lambda m:440*2**((m-69)/12)
def sweep(f0,f1,dur,amp=1,d=None):
    n=int(dur*SR);t=np.arange(n)/SR;f=f0*(f1/f0)**(t/dur);ph=2*np.pi*np.cumsum(f)/SR
    return amp*np.sin(ph)*env(n,.002,d or dur/3)
def nz(dur,amp,lp=.2,d=.05):
    n=int(dur*SR);x=np.random.randn(n);y=np.zeros(n);a=0
    for i in range(n):a+=lp*(x[i]-a);y[i]=a
    return amp*y/np.max(np.abs(y))*env(n,.001,d)
def bp_sweep(dur,f0,f1,amp=1):
    n=int(dur*SR);x=np.random.randn(n);t=np.arange(n)/SR;f=f0*(f1/f0)**(t/dur);y=np.zeros(n);a=b=0
    for i in range(n):
        w=2*np.pi*f[i]/SR;a+=w*(x[i]-a-b*.3);b+=w*a;y[i]=b
    e=np.sin(np.pi*np.clip(t/dur,0,1))**1.5;return amp*y/np.max(np.abs(y))*e
# arrow: a quick air zip, then a wooden thunk with a little ring, then a sparkle
arrow=mix([(0,bp_sweep(.42,2400,900,.5)),(.47,sweep(240,90,.18,1,.06)),(.47,nz(.08,.7,.35,.03)),(.49,bell(N(84),.5,.18,.25)),(.62,bell(N(96),.6,.25,.35)),(.68,bell(N(100),.6,.25,.25))],1.4)
save('arrow_hit',verb(arrow,.2),.85)
# stamp: a soft thump and a bright two-note ding (a part completes)
st=mix([(0,sweep(180,70,.16,1,.06)),(0,nz(.05,.5,.3,.02)),(.05,bell(N(88),.8,.3,.9)),(.13,bell(N(95),1.0,.45,1))],1.3)
save('stamp',verb(st,.25),.85)
# unlock: a small click + rising shimmer
ul=mix([(0,nz(.02,.6,.5,.008)),(.03,sweep(600,1400,.12,.5,.05))]+[(.06+i*.04,bell(N(m),.4,.12,.4)) for i,m in enumerate([84,88,91,96])],.8)
save('unlock',verb(ul,.25),.7)
print('ok')
