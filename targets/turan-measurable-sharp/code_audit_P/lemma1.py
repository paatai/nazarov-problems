# Curated by Paata Ivanisvili
# hostile audit of N129 Theorem P: attack on Lemma 1 (all cases, also the borders hL=2, |alpha-c| near pi/h, x near a zero, x outside of the maximum)
import numpy as np
rng=np.random.default_rng(1)
def worst(L,h,al,be,x,n=2001):
    t=np.linspace(0,L,n); S=np.abs(np.sin(h*(t-al)/2)); B2=np.sinh(h*be/2)**2; Sx=abs(np.sin(h*(x-al)/2))
    if Sx**2+B2<1e-300: return None
    R=np.sqrt((S**2+B2)/(Sx**2+B2))
    # best z' in [0,L]: need R >= |t-z'|/L for all t  <=> max(t-L R) <= z' <= min(t+L R), z' in [0,L]
    lo=max(0,np.max(t-L*R)); hi=min(L,np.min(t+L*R)); first=hi-lo; second=R.min()-np.cos(1.0)
    return max(first/L,second)
mn=9; arg=None
for k in range(300000):
    L=1.0; h=2*rng.choice([1.0,1-1e-6,rng.random(),rng.random()**4+1e-9]); c=.5
    mode=rng.integers(4)
    if mode==0: al=c+rng.uniform(-np.pi/h,np.pi/h)
    elif mode==1: al=c+np.sign(rng.random()-.5)*(np.pi/h-rng.random()**3*L)
    elif mode==2: al=rng.uniform(-.2,1.2)
    else: al=rng.choice([0,1.0])+rng.normal()*1e-3
    be=rng.choice([0,0,10**rng.uniform(-8,2)/h]); x=rng.choice([0,1,rng.random()])
    if k%3==0: x=min(max(al+rng.normal()*10**rng.uniform(-6,0),0),1)
    v=worst(L,h,al,be,x,401)
    if v is not None and v<mn: mn=v; arg=(h,al,be,x)
print('min over 300000 cases of max(slack of alternative 1, slack of alternative 2) =',mn,arg)
