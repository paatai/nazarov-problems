# Curated by Paata Ivanisvili
# test of the version of the one-factor lemma that is used in the paper: delta(t)=dist(t,Z), Z = x0+dZ, r0=delta(t0)>0, I=[0,L], L<=d, chi=c(x) for a point x of Z in I, otherwise chi=L-t0:
# (a) min(1,delta(t)/r0) >= |c(t)-chi|/L ; (b) for L=d: min(1,delta/r0) >= min(1,2|c(t)-chi|/d) ; (c) |f(t)| >= |f(t0)| min(1,delta(t)/delta(t0)) for f=a+b e^{iht}
import numpy as np
rng=np.random.default_rng(77); m=[9,9,9]
for k in range(200000):
    L=1.0; d=rng.choice([1.0,1+10**rng.uniform(-9,0),1+rng.random(),10**rng.uniform(0,2)]); x0=rng.random()*d if rng.random()<.8 else rng.choice([0,1,1e-9]); t0=rng.choice([0,1,rng.random()])
    dl=lambda t: np.abs((t-x0+d/2)%d-d/2); r0=dl(t0)
    if r0<1e-9: continue
    t=np.concatenate([np.linspace(0,1,101),[t0+1e-9,t0-1e-9]]); t=t[(t>=0)&(t<=1)&(t!=t0)]; c=np.where(t>t0,t-t0,t-t0+L)
    xs=[x for x in x0+d*np.arange(-3,4) if 0<=x<=1]; chi=(xs[0]-t0 if xs[0]>t0 else xs[0]-t0+L) if xs else L-t0
    q=np.minimum(1,dl(t)/r0); m[0]=min(m[0],(q-np.abs(c-chi)/L).min())
    if d==1.0 and xs: m[1]=min(m[1],(q-np.minimum(1,2*np.abs(c-chi)/d)).min())
    if k%4==0:
        r=abs(rng.normal()); h=2*np.pi/d; f=lambda t: np.abs(np.exp(1j*h*t)-r*np.exp(1j*h*x0)); s=rng.random(50)*5*d; m[2]=min(m[2],(f(s)-f(t0)*np.minimum(1,dl(s)/r0)).min())
print('min slack (a),(b),(c):',m)
