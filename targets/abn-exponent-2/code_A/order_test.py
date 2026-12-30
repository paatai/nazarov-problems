# Curated by Paata Ivanisvili
# N = 2: is theta_1 >= theta_2 on the whole line if |Sigma_1| >= |Sigma_2| ?  And is A monotone in the position of the gap?
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys
from conv_test import build, delta
from theta_test import canon
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
R=1.8; rec=[]
for tr in range(120):
    M=int(rng.integers(1,5))
    sl=rng.random(M)+.1; sl=sl/sl.sum()*2*R; sg=rng.exponential(.4,size=M-1)*R+.02
    s1=rng.uniform(.5,1.); g=rng.exponential(.3)*R+.02
    S=build(sl,sg); Sig=build(np.array([s1,1-s1])*R,[g])
    x=np.linspace(S[0][0]-1.5*R,S[-1][1]+1.5*R,900)
    th,L=canon(S,Sig,x)
    dd=(th[0]-th[1]); k=np.argmin(dd)
    rec.append((dd[k],round(th[0][k],2),round(th[1][k],2),round(th[0].max(),2),round(th[1].max(),2),round(s1,2),round(g/R,2),np.round(sl/R,2).tolist(),np.round(sg/R,2).tolist()))
rec.sort(key=lambda r:r[0])
for r in rec[:8]: print(r)
print("--- gap position p = |Sigma_1|/|Sigma|: L")
for sl,sg,g in [([1.4,.6],[.2],.1),([1.0,1.0],[.3],.1),([.8,.7,.5],[.2,.4],.15),([2.0],[],.1)]:
    for R in [1.8,2.1]:
        S=build(np.array(sl)*R,np.array(sg)*R)
        print(sl,sg,g,"r",R,[round(-np.log(delta(S,build(np.array([p,1-p])*R,[g*R]))),2) for p in [.5,.55,.6,.65,.7,.75,.8,.85,.9,.95,.99]])
