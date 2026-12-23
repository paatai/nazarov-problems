# Curated by Paata Ivanisvili
# One bounded sequence a for all five conditions: blocks [0,1), [1,2), [2,3) and v=w=1, a=1 elsewhere; five pairs (v,w), each violating one condition only.
# Brute force on [0,4), truncated at depth D inside each unit interval, all dyadic test intervals in [0,4), three forms of the testing conditions.
import numpy as np
from exE import consts, show, spine, haar_levels
def run(D):
    k=np.arange(D+1.0); w1,_=spine(1/(k+1),1/(k+1),D); v2,_=spine(np.exp(-np.sqrt(k)),1/(k+1),D); N=2**D
    v0=np.empty(N)
    for j in range(D): v0[N>>(j+1):N>>j]=(j+1)/2
    v0[0]=(D+2)/2; one=np.ones(N)
    E=D+2                                               # levels: 0 = [0,4), 2 = unit intervals
    base=[np.ones(2**l) for l in range(E+1)]; Lw1,Lv2=haar_levels(w1),haar_levels(v2)
    for l in range(D+1):
        n=2**l; base[l+2][n:2*n]=Lw1[l]**-0.5; b=(Lw1[l]*Lv2[l])**-0.5
        if l<D: b[0]*=(l+1)**-0.5
        base[l+2][2*n:3*n]=b
    a=lambda l,i,V,W: base[l]; J=lambda A,B,C,X: np.concatenate([A,B,C,X])
    print('D=%d, sup a = %.4f, min a = %.4f'%(D,max(x.max() for x in base),min(x.min() for x in base)))
    show('(1) fails: v=w on [0,1)',consts(J(v0,one,one,one),J(v0,one,one,one),a,E))
    show('(2w) fails: v=1, w=w1 on [1,2)',consts(J(one,one,one,one),J(one,w1,one,one),a,E))
    show('(2v) fails: roles exchanged',consts(J(one,w1,one,one),J(one,one,one,one),a,E))
    show('(Sw) fails: v2, w1 on [2,3)',consts(J(one,one,v2,one),J(one,one,w1,one),a,E))
    show('(Sv) fails: roles exchanged',consts(J(one,one,w1,one),J(one,one,v2,one),a,E))
for D in (4,7,10): run(D)
