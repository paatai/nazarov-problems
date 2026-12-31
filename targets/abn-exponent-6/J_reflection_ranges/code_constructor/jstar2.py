# Curated by Paata Ivanisvili
# best bound of Theorem J*: every x in K is bounded by the scheme at x_1=x or by a scheme (x_1,A,A') whose statement contains x (x>=max(x_1,A-x_1) or x<=-x_1-A'), and mirror images. numerical
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np
from jstar import weights
from jq import Ev,uK
X1=np.round(np.arange(0,.49,.03),4)
def schemes(R0,L0,NR,NL,na=5):
    """all (x1,A,A1,cost) for x1>=0"""
    out=[]; m=max([b for _,_,b in list(R0)+list(L0)],default=0.); nr=max([q for p,q in NR],default=0.); nl=max([q for p,q in NL],default=0.); s1=min([p for p,q,*_ in list(R0)+list(NR)],default=9.)
    for x1 in X1:
        a=.5+x1; a1=.5-x1; sm=min(s1,2*x1)
        for s0 in ((0.,sm) if sm>1e-9 else (0.,)):
            S=min(1.,2*a1+s0); lo=max(S-a1,nr,1e-9); hi=min(a,S-nl)
            if hi<lo-1e-9: continue
            As=np.unique(np.concatenate([np.linspace(lo,max(hi,lo),na),[v for v in (2*x1,) if lo<=v<=hi]]))
            for A in As:
                A1=S-A; R,L=weights(R0,L0,A,A1,S,s0); c=Ev(R+[(p,q,m) for p,q in NR],x1,1)+Ev(L+[(p,q,m) for p,q in NL],x1,-1); out.append((x1,A,A1,c))
    return out
def bound(u,R0,L0,NR=(),NL=(),na=5):
    g=np.concatenate([-X1[:0:-1],X1]); v=np.full(len(g),9.)
    for sg,sc in ((1,schemes(R0,L0,NR,NL,na)),(-1,schemes(L0,R0,NL,NR,na))):
        for x1,A,A1,c in sc:
            val=u(sg*x1)+c; h=sg*g; cov=(np.abs(h-x1)<1e-9)|(h>=max(x1,A-x1)-1e-9)|(h<=-x1-A1+1e-9); v=np.where(cov,np.minimum(v,val),v)
    if not L0 and not NL: v=np.where(g<-1e-9,-9,v)      # Corollary 4
    if not R0 and not NR: v=np.where(g>1e-9,-9,v)
    return v.max(),g,v
if __name__=='__main__':
    for S in ([(.3574,.7835,1.)],):
        for H in (1.5,):
            print(bound(uK,[(p,q,b*H/2) for p,q,b in S],[])[0]*2)
