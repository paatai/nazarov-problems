# Curated by Paata Ivanisvili
# canonical functional for one progression with step g=2pi/P (|I|=1): max over t in E of int -log|sin(pi(a-t)/P)| dw_E(a) minus log(4/|E|), over random E and E=[0,1]
import numpy as np
from CR import canon
def val(E,P):
    t,w=canon(E,120); w=w/w.sum(); d=sum(q-p for p,q in E); best=-9
    pts=np.concatenate([np.linspace(p,q,13) for p,q in E])+1e-7
    for s in pts: best=max(best,(w*-np.log(np.abs(np.sin(np.pi*(t-s)/P))+1e-300)).sum())
    return best-np.log(4/d)
rng=np.random.default_rng(0)
for P in (2.5,2.0,1.8,1.6,1.4,1.2,1.0,.9,.7,.5,.34,.25):
    r=[(val([(0.,1.)],P),'full')]
    for it in range(300):
        k=int(rng.integers(1,5)); x=np.sort(rng.random(2*k)); 
        if rng.random()<.4: # sets adapted to the period
            w=rng.random()*.5*P; c=np.arange(0,1+1e-9,P); E=[(max(0,a-w*rng.random()),min(1,a+w*rng.random())) for a in c]
        else: E=[(x[2*i],x[2*i+1]) for i in range(k)]
        E=[(p,q) for p,q in E if q-p>1e-3]; 
        if not E or any(E[i][1]>=E[i+1][0]-1e-6 for i in range(len(E)-1)): continue
        r.append((val(E,P),round(sum(q-p for p,q in E),2)))
    r.sort(key=lambda z:-z[0]); print("P=%.2f step=%.2f"%(P,2*np.pi/P)," largest value - log(4/|E|):",[(round(a,4),b) for a,b in r[:3]],flush=True)
