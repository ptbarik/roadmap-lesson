import numpy as np
exec(open('synth.py').read().split("N=lambda")[0])
N=lambda m:440*2**((m-69)/12)
def noise(dur,amp=1):
    n=int(dur*SR);return amp*np.random.randn(n)
def bp_sweep(dur,f0,f1,amp=1):
    n=int(dur*SR);x=np.random.randn(n);t=np.arange(n)/SR;f=f0*(f1/f0)**(t/dur);y=np.zeros(n);a=b=0
    for i in range(n):
        w=2*np.pi*f[i]/SR;a+=w*(x[i]-a-b*.3);b+=w*a;y[i]=b
    e=np.sin(np.pi*np.clip(t/dur,0,1))**1.5;return amp*y/np.max(np.abs(y))*e
def sweep(f0,f1,dur,amp=1,d=None):
    n=int(dur*SR);t=np.arange(n)/SR;f=f0*(f1/f0)**(t/dur);ph=2*np.pi*np.cumsum(f)/SR
    return amp*np.sin(ph)*env(n,.002,d or dur/3)
# badge unlock: shimmer rise into a bright chord
sh=[(i*.03,bell(N(m),.6,.2,.35+.04*i)) for i,m in enumerate([72,76,79,83,86,88,91,95])]
ch=[(.28,bell(N(m),1.6,.7,a)) for m,a in [(84,1),(88,.8),(91,.7),(96,.5)]]
save('badge_unlock',verb(mix(sh+ch+[(.0,bp_sweep(.4,800,5000,.25))],2.0),.35),.85)
# land: soft pop + small bell
save('badge_pop',verb(mix([(0,sweep(300,900,.06,1,.03)),(.03,bell(N(96),.4,.12,.6))],.5),.2),.8)
# whoosh
save('whoosh',bp_sweep(.38,600,3200,1),.5)
# progress tick: tiny bright blip
save('prog_tick',mix([(0,bell(N(100),.25,.06,1)),(0.035,bell(N(103),.25,.08,.7))],.3),.45)
# tile tap: woody click
save('tile_tap',mix([(0,sweep(900,600,.05,1,.02)),(0,noise(.01,.3))],.08),.55)
# score tick (count-up)
save('score_tick',mix([(0,bell(N(96),.06,.02,1))],.06),.35)
# gem: sentence done
save('gem',verb(mix([(0,bell(N(91),.5,.15,.8)),(.06,bell(N(98),.6,.25,1))],.8),.25),.75)
print('ok')
