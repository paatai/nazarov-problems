# Curated by Paata Ivanisvili
# Theorem 9 with the explicit beta = 1/2+mu (s1-s2)(s4-s3)/((s1+s2)(s3+s4)): optimal c over a, gamma for several mu
import warnings; warnings.filterwarnings("ignore")
import numpy as np, time
from mp89 import Vars,orb,sh,q,add,blocks,solve,mineig
def cube(Sv,mu):
    V=Vars(Sv,gamma=True); be=lambda s:.5+mu*(s[0]-s[1])*(s[3]-s[2])/((s[0]+s[1])*(s[2]+s[3])); pairs=[(x,y) for x in Sv for y in Sv]; bl=[]
    for t in range(0,2*max(Sv)+1):
        P=[p for p in pairs if abs(p[0]-p[1])<=t<=sum(p) and (sum(p)-t)%2==0]
        if not P: continue
        def f3(p,r):
            s=q(p,r); S=sum(s); d={}; add(d,V.anti('a',s),1.0); d[0]=-1.0; return S/2+be(sh(s))*t+be(s)*(.5*t-.5*S+(2*(p[0]-p[1])*(r[0]-r[1])/4/t if t else 0)),d
        def f2(p,r): s=q(p,r); return 2*be(s)-1.0,dict(V.anti('g',s))
        bl+=blocks(P,f3); P2=[p for p in P if sum(p)>=t+2]
        if P2: bl+=blocks(P2,f2)
    y,info=solve(V.m,bl,eps=1e-12); return y[0],mineig(bl,y)
for S in ([1,2,3,4,5],[2,3,4,5],[1,2,3,4,5,6]):
    print(S,[(mu,round(cube(S,mu)[0]/min(S),7)) for mu in (.5,.7,.75,.8,.9)],flush=True)
