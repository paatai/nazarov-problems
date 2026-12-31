# Curated by Paata Ivanisvili
# J*: near mirrors with different ranges on the two sides. K=[-1/2,1/2]; far pieces (p,q,beta) right R0, left L0; near parts NR,NL: lists (p,q). numerical
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np
from jq import Ev,uK
import jq2
def weights(R0,L0,A,A1,S,s0):
    # Theorem J*: right r(s)=max{b_R(s), b_L[s+A1,max(s,s0)+1], B_R(s+S), B_L(s+S+A1)};  left l(u)=max{b_L(u), b_R[u+A,u+1+s0], B_L(u+S), B_R(u+S+A)}
    R=[(p,q,w) for p,q,w in R0]+[(0.,q-S,w) for p,q,w in R0]+[((0. if p<=s0+1 else p-1),q-A1,w) for p,q,w in L0]+[(0.,q-S-A1,w) for p,q,w in L0]
    L=[(p,q,w) for p,q,w in L0]+[(0.,q-S,w) for p,q,w in L0]+[(max(p-1-s0,0.),q-A,w) for p,q,w in R0]+[(0.,q-S-A,w) for p,q,w in R0]
    return R,L
def cost(x1,R0,L0,NR=(),NL=(),na=5,full=False):
    if x1<0:
        c=cost(-x1,L0,R0,NL,NR,na,full); return c
    a=.5+x1; a1=.5-x1; s1=min([p for p,q,*_ in list(R0)+list(NR)],default=9.); s1=min(s1,2*x1); best=9.
    for s0 in ((0.,s1) if s1>1e-9 else (0.,)): best=min(best,cost0(x1,R0,L0,NR,NL,na,s0))
    return best
def cost0(x1,R0,L0,NR,NL,na,s0):
    a=.5+x1; a1=.5-x1; S=min(1.,2*a1+s0); nr=max([q for p,q in NR],default=0.); nl=max([q for p,q in NL],default=0.); m=max([b for _,_,b in list(R0)+list(L0)],default=0.)
    if m==0: return 0.
    lo=max(S-a1,nr,1e-9); hi=min(a,S-nl); best=9.
    if hi<lo-1e-9: return best
    hi=max(hi,lo)
    for A in np.linspace(lo,hi,na):
        A1=S-A; R,L=weights(R0,L0,A,A1,S,s0); c=Ev(R+[(p,q,m) for p,q in NR],x1,1)+Ev(L+[(p,q,m) for p,q in NL],x1,-1); best=min(best,c)
    return best
XS=np.linspace(-.48,.48,33)
def bound(u,R0,L0,NR=(),NL=(),na=5):
    # every x in K by its own scheme, or carried to +-1/6 by J++(b)
    c=np.array([min(cost(x,R0,L0,NR,NL,na),jq2.cost(x,R0,L0,NR,NL) if abs(x)<=1/6+1e-9 else 9.) for x in XS]); v=np.array([u(x) for x in XS])+c; e1=u(1/6)+jq2.cost(1/6,R0,L0,NR,NL); e2=u(-1/6)+jq2.cost(-1/6,R0,L0,NR,NL)
    v=np.where(XS>1/6,np.minimum(v,e1),np.where(XS<-1/6,np.minimum(v,e2),v)); return v.max(),v,c
def brute(x1,R0,L0,NR,NL,rng,grid=300,span=5.):
    a=.5+x1; a1=.5-x1; s0=min(min([p for p,q,*_ in list(R0)+list(NR)],default=9.),2*x1); S=min(1.,2*a1+s0); nr=max([q for p,q in NR],default=0.); nl=max([q for p,q in NL],default=0.)
    lo=max(S-a1,nr,1e-9); hi=min(a,S-nl)
    if hi<lo: return 0,0
    A=rng.uniform(lo,hi); A1=S-A; R,L=weights(R0,L0,A,A1,S,s0); w=lambda W,s: max([b for p,c,b in W if p<=s<=c],default=0.)
    phi=lambda z: 9e9 if abs(z)<=.5 or any(.5+p<=z<=.5+c for p,c in NR) or any(-.5-c<=z<=-.5-p for p,c in NL) else (w(R,z-.5) if z>0 else w(L,-.5-z))
    bad=cnt=0
    for _ in range(grid):
        v=rng.uniform(A,1+s0); c=v/2; z=c+rng.uniform(0,span); cnt+=1; bad+=phi(2*c-z)<phi(z)-1e-12
        v=rng.uniform(A1,1.); c=-v/2; z=c-rng.uniform(0,span); cnt+=1; bad+=phi(2*c-z)<phi(z)-1e-12
    for _ in range(50):      # steps
        s=rng.uniform(0,1+s0+a); cnt+=1
        if s<=a1+s0: v=a+s; ok=A-1e-9<=v<=1+s0+1e-9
        else:
            v=max(A,s-a); v1=a1+s-v; ok=(v<=1+s0+1e-9) and (A1-1e-9<=v1<=1+1e-9) and v-.5-s<-v1/2+1e-9 and abs(-v1-(v-.5-s)-x1)<1e-9
        bad+=not ok; u=rng.uniform(0,2-a); cnt+=1
        if u<=a: v1=a1+u; ok=A1-1e-9<=v1<=1+1e-9
        else:
            v1=max(A1,a+u-1-s0); v=a+u-v1; ok=(v1<=1+1e-9) and (A-1e-9<=v<=1+s0+1e-9) and .5+u-v1>v/2-1e-9 and abs(v-(-v1+.5+u)-x1)<1e-9
        bad+=not ok
    return bad,cnt
if __name__=='__main__':
    rng=np.random.default_rng(3); B=C=0
    for t in range(600):
        x1=rng.uniform(0,.49); mk=lambda n,lo,hi:[tuple(sorted(rng.uniform(lo,hi,2)))+(rng.uniform(0,1),) for _ in range(n)]
        s1=rng.choice([0.,rng.uniform(0,1.)]); R0=mk(rng.integers(0,4),max(s1,.2),4.); L0=mk(rng.integers(0,4),.2,4.); NR=[z[:2] for z in mk(rng.integers(0,3),s1,max(s1,.5))]; NL=[z[:2] for z in mk(rng.integers(0,3),0,.3)]
        b,c=brute(x1,R0,L0,NR,NL,rng); B+=b; C+=c
    print('conditions violated',B,'of',C)
    for (p,q) in ((.96,1.),(.6,1.06),(.6,.8),(1.16,1.2),(.7,1.3),(1.46,1.5),(1.96,2.)):
        print(p,q,' '.join('%.2f:%.3f'%(x,cost(x,[(p,q,1.)],[])) for x in (-.16,-.08,0.,.08,.16,.24,.32)))
