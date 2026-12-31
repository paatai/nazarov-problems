# Curated by Paata Ivanisvili
# Theorem J* with finite weights allowed inside (0,s_0) (monotone majorant of r there), all schemes; bound for every x in K. every near piece may be free (NR,NL) or a weight (R0,L0). numerical
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np
from jq import Ev,uK
X1=np.round(np.arange(0,.49,.04),4)
def weights(R0,L0,A,A1,S,s0):
    R=[(p,q,w) for p,q,w in R0]+[(0.,min(q,s0),w) for p,q,w in R0 if p<s0]+[(0.,q-S,w) for p,q,w in R0]+[((0. if p<=s0+1 else p-1),q-A1,w) for p,q,w in L0]+[(0.,q-S-A1,w) for p,q,w in L0]
    L=[(p,q,w) for p,q,w in L0]+[(0.,q-S,w) for p,q,w in L0]+[(max(p-1-s0,0.),q-A,w) for p,q,w in R0]+[(0.,q-S-A,w) for p,q,w in R0]
    return R,L
def schemes(R0,L0,NR,NL,na=4):
    out=[]; m=max([b for _,_,b in list(R0)+list(L0)],default=0.); nr=max([q for p,q in NR],default=0.); nl=max([q for p,q in NL],default=0.); sN=min([p for p,q in NR],default=9.)
    for x1 in X1:
        a=.5+x1; a1=.5-x1; sm=min(sN,2*x1); sw=min([p for p,q,_ in R0],default=9.)
        for s0 in sorted(set([0.,sm]+([sw] if sw<sm else []))):
            S=min(1.,2*a1+s0); lo=max(S-a1,nr,s0,1e-9); hi=min(a,S-nl)
            if hi<lo-1e-9: continue
            As=np.unique(np.concatenate([np.linspace(lo,max(hi,lo),na),[v for v in (2*x1,) if lo<=v<=hi]]))
            for A in As:
                A1=S-A; R,L=weights(R0,L0,A,A1,S,s0); c=Ev(R+[(p,q,m) for p,q in NR],x1,1)+Ev(L+[(p,q,m) for p,q in NL],x1,-1); out.append((x1,A,A1,c))
    return out
def bound(u,R0,L0,NR=(),NL=(),na=4):
    g=np.concatenate([-X1[:0:-1],X1]); v=np.full(len(g),9.)
    for sg,sc in ((1,schemes(R0,L0,NR,NL,na)),(-1,schemes(L0,R0,NL,NR,na))):
        for x1,A,A1,c in sc:
            val=u(sg*x1)+c; h=sg*g; cov=(np.abs(h-x1)<1e-9)|(h>=max(x1,A-x1)-1e-9)|(h<=-x1-A1+1e-9); v=np.where(cov,np.minimum(v,val),v)
    if not L0 and not NL: v=np.where(g<-1e-9,-9,v)
    if not R0 and not NR: v=np.where(g>1e-9,-9,v)
    return v.max(),g,v
