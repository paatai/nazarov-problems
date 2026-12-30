# Curated by Paata Ivanisvili
# Cross-check of the multiprecision solutions: build a, beta, gamma as functions and test the hypotheses of Theorem 9 with separate code; then test the conclusion on random and optimized f
import numpy as np, itertools, warnings; warnings.filterwarnings("ignore")
import mp89
from scipy.optimize import minimize
rng=np.random.default_rng(1)
for Sv in ([4,5,6,7,8],[8,10,12,14]):
    c,info,V,y=mp89.cube(Sv)
    beta=lambda *s:y[V.idx[('b',mp89.orb(s))]]
    def anti(t,s):
        o,o1=mp89.orb(s),mp89.orb(mp89.sh(s)); return 0.0 if o==o1 else (y[V.idx[(t,min(o,o1))]]*(1 if o<o1 else -1))
    a=lambda *s:sum(s)/2-c+anti('a',s); g=lambda *s:anti('g',s); sh=mp89.sh
    e0=max(abs(a(*s)+a(*sh(s))-sum(s)+2*c)+abs(g(*s)+g(*sh(s)))+abs(beta(*s)-beta(*sh(sh(s)))) for s in itertools.product(Sv,repeat=4)); worst=[9,9,9]
    for t in range(0,2*max(Sv)+1):
        P=[(x,z) for x in Sv for z in Sv if abs(x-z)<=t<=x+z and (x+z-t)%2==0]
        if not P: continue
        K1=np.array([[beta(p[0],p[1],r[1],r[0]) for r in P] for p in P]); 
        K3=np.array([[a(p[0],p[1],r[1],r[0])+(beta(p[1],r[1],r[0],p[0])+.5*beta(p[0],p[1],r[1],r[0]))*t-.5*beta(p[0],p[1],r[1],r[0])*(sum(p)+sum(r))+(2*beta(p[0],p[1],r[1],r[0])*(p[0]-p[1])*(r[0]-r[1])/4/t if t else 0) for r in P] for p in P])
        if t: worst[0]=min(worst[0],np.linalg.eigvalsh(K1)[0])
        worst[2]=min(worst[2],np.linalg.eigvalsh(K3)[0]); P2=[p for p in P if sum(p)>=t+2]
        if P2: K2=np.array([[2*beta(p[0],p[1],r[1],r[0])+g(p[0],p[1],r[1],r[0])-1 for r in P2] for p in P2]); worst[1]=min(worst[1],np.linalg.eigvalsh(K2)[0])
    print(Sv,"c/d",c/min(Sv),"symmetry defects",e0,"min eigenvalues (A1),(A2),(A3):",worst)
