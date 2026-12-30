# Curated by Paata Ivanisvili
# Theorem 9 with free beta (double precision): does c = 1 persist for {1,...,7}, {1,...,8}, {1,...,9}? Solutions tested afterwards by eigenvalues
import warnings; warnings.filterwarnings("ignore")
import sdp89, numpy as np, time, itertools
from sdp89 import orb, sh
for S in ([1,2,3,4,5,6,7],[1,2,3,4,5,6,7,8],[2,3,4,5,6,7],[2,3,4,5,6,7,8]):
    t=time.time()
    try:
        c,keys,be,a0,g0=sdp89.cube(S,ret=True)
        b=lambda s:be[keys[orb(s)]]; an=lambda A,s:.5*(A[keys[orb(s)]]-A[keys[orb(sh(s))]]); w=[9,9,9]
        for T in range(0,2*max(S)+1):
            P=[(x,y) for x in S for y in S if abs(x-y)<=T<=x+y and (x+y-T)%2==0]
            if not P: continue
            q=lambda p,r:(p[0],p[1],r[1],r[0]); K1=np.array([[b(q(p,r)) for r in P] for p in P])
            K3=np.array([[sum(q(p,r))/2-c+an(a0,q(p,r))+(b(sh(q(p,r)))+.5*b(q(p,r)))*T-.5*b(q(p,r))*sum(q(p,r))+(b(q(p,r))*(p[0]-p[1])*(r[0]-r[1])/2/T if T else 0) for r in P] for p in P])
            if T: w[0]=min(w[0],np.linalg.eigvalsh((K1+K1.T)/2)[0])
            w[2]=min(w[2],np.linalg.eigvalsh((K3+K3.T)/2)[0]); P2=[p for p in P if sum(p)>=T+2]
            if P2: K2=np.array([[2*b(q(p,r))+2*an(g0,q(p,r))-1 for r in P2] for p in P2]); w[1]=min(w[1],np.linalg.eigvalsh((K2+K2.T)/2)[0])
        print("free beta",S,"c/d",round(float(c)/min(S),6),"min eigenvalues",["%.0e"%z for z in w],round(time.time()-t,1),"s",flush=True)
    except Exception as e: print(S,"failed",repr(e)[:100],flush=True)
