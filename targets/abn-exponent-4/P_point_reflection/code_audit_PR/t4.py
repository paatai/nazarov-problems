# Curated by Paata Ivanisvili
# Theorem P with weight: S=K=[-1/2,1/2] (or K+N), weight l_{x1} of (2.1); true exponent A^l_{x1} against u_S(x1)+E l ; and the same with the weight on the far component only (not admissible)
import numpy as np
from multiprocessing import Pool
from expo2 import pointwise
from jplus import bound,expect
from ucheck import uvals
Sg={'int':[(-.5,.5)],'2g.1':[(-.55,-.05),(.05,.55)],'2g.6':[(-.8,-.3),(.3,.8)],'3 .8/.1 g.05':[(-.55,-.45),(-.4,.4),(.45,.55)]}
cases=[(x1,N,p,q,be) for x1 in (.0137,1/6-1e-6,-1/6+1e-6) for N in ([],[(.55,.7)]) for p,q in ((.5,.8),(1.,1.3)) for be in (.15,.45)]
def merge(P):
    P=sorted(P); o=[]
    for u,v,b in P:
        if o and abs(o[-1][1]-u)<1e-9 and abs(o[-1][2]-b)<1e-12: o[-1]=(o[-1][0],v,b)
        else: o.append((u,v,b))
    return o
def run(a):
    (x1,N,p,q,be),sn=a; u,E,P=bound(x1,N,[(p,q,be)],[]); S=sorted([(-.5,.5)]+N); ts=np.array((7,9,11,13,15),float); P=merge(P); r=[]
    only=[(.5+p,.5+q,be)]; Eo=expect(S,only,[x1])[0]
    for ell in (P,only):
        L=np.array([pointwise(S,ell,Sg[sn],t,[x1],Amax=.8)[0][0] for t in ts]); assert np.isfinite(L).all(); r.append(np.polyfit(2*np.pi*ts,L,1)[0])
    return sn,round(x1,3),len(N),p,be,r[0]/(u+E),r[1]/(u+Eo),r[0],u+E
if __name__=="__main__":
    with Pool(7) as pl: R=pl.map(run,[(c,s) for s in Sg for c in cases],chunksize=1)
    for s in Sg:
        q=[r for r in R if r[0]==s]; m=max(q,key=lambda r:r[5]); m2=max(q,key=lambda r:r[6]); print(f"{s:14s} admissible weight: max exponent/bound {m[5]:.3f} at x1={m[1]} N={m[2]} p={m[3]} beta={m[4]} ({m[7]:.3f}/{m[8]:.3f}) | weight on the component only: {m2[6]:.3f} at x1={m2[1]} N={m2[2]} p={m2[3]} beta={m2[4]}",flush=True)
