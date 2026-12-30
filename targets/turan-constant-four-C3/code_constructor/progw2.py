# Curated by Paata Ivanisvili
# finer version of progw.py near step 2pi/|I|: sup over t in E and adapted sets of int -log|sin(pi(a-t)/P)| dw_E - log(4/|E|)
import numpy as np
from CR import canon
def val(E,P,nq=1500):
    t,w=canon(E,nq); w=w/w.sum(); d=sum(q-p for p,q in E); best=-9
    for p,q in E:
        for s in np.concatenate([[p,q],np.linspace(p,q,9)[1:-1]]): 
            y=np.abs(np.sin(np.pi*(t-s)/P)); best=max(best,(w*-np.log(y+1e-300)).sum())
    return best-np.log(4/d)
rng=np.random.default_rng(1); print("E=[0,1],P=1:",val([(0.,1.)],1.))
for lo,hi in ((.95,1.),(.9,.95),(.85,.9),(.8,.85),(.7,.8),(.5,.7),(.2,.5)):
    b=(-9,)
    for it in range(500):
        P=rng.uniform(.3,1.4); d=rng.uniform(lo,hi); 
        # remove 1-d around the middle between zeros (random number of holes) for zeros at t0+jP
        t0=rng.uniform(0,P); c=[t0+(j+.5)*P for j in range(-4,6)]; c=[x for x in c if 0<x<1]
        if rng.random()<.3 or not c: c=list(rng.random(int(rng.integers(1,4))))
        c=sorted(c); wd=(1-d)/len(c); E=[];s=0.
        for x in c:
            a1=max(s,x-wd/2); 
            if a1>s+1e-3: E.append((s,a1))
            s=min(1.,x+wd/2)
        if 1-s>1e-3: E.append((s,1.))
        if not E or any(E[i][1]>=E[i+1][0]-1e-6 for i in range(len(E)-1)): continue
        v=val(E,P,400); b=max(b,(v,round(P,3),round(sum(q-p for p,q in E),3),len(E)))
    print("ratio in",(lo,hi),"largest value - log(4/|E|):",b,flush=True)
