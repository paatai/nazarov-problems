# Curated by Paata Ivanisvili
# Prop. 1.9(a): with the ranking centred at n^ the active scales satisfy n <= C D^-2 log(5+|log2(d_k/D)|), D>=2w_k
import numpy as np
rng=np.random.default_rng(7); best=0; tot=0
for rep in range(60):
    N=400000
    r=rng.integers(2,40,N); d=2.0**-r; K=8*10**rng.uniform(0,4,N); w=d/K; x=.5+d
    em=rng.integers(2,110,N); m=2.0**em
    # y with b_m(a;y) != 0
    y=x+(w+0.5/np.sqrt(m))*rng.uniform(-1,1,N); ok=(y>0)&(y<1)&(m*y*(1-y)>=1)
    n=2.0**np.floor(em-rng.exponential(6,N)); ok&=(n>=1)&(n*y*(1-y)>=1)
    dy=np.abs(y-.5); X=np.minimum(m,1/np.maximum(dy,1e-150)**2); nh=2.0**np.ceil(np.log2(X))
    q=np.log2(n/nh); pi=np.where(n>nh,2*q,1-2*q)
    win=np.sqrt(np.log(4+pi)/n); ty=np.arcsin(np.sqrt(np.clip(y,0,1)))
    t=ty+win*np.where(rng.random(N)<.5,1,-1)*np.where(rng.random(N)<.7,1,rng.random(N)); ok&=(t>0)&(t<np.pi/2)
    p=np.sin(t)**2; D=np.abs(p-x); ok&=D>=2*w
    val=n*D**2/np.log(5+np.abs(np.log2(d/np.maximum(D,1e-300))))
    v=val[ok]; tot+=ok.sum(); best=max(best,v.max())
print("tested",tot,"max of n D^2/log(5+|log2(d/D)|):",round(best,3))
# the ranking is one-to-one into {1,2,...}
for nh in range(0,12):
    pis=[2*(e-nh) if e>nh else 1+2*(nh-e) for e in range(0,60)]
    assert len(set(pis))==60 and min(pis)==1
print("rankings one-to-one: ok")
