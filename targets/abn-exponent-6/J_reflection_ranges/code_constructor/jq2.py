# Curated by Paata Ivanisvili
# J++: near mirrors only. K=[-1/2,1/2]; far pieces (p,q,beta) right R0 and left L0; near part within 1/2-|x1| free. cost at x1; bound(u,R0,L0)
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np
from jq import Ev,uK
import jq
def weights(x1,R0,L0):
    h=.5-abs(x1)
    f=lambda A,B:[(p,q,b) for p,q,b in A]+[(0.,q-2*h,b) for p,q,b in A]+[(max(p-1,0.),q-h,b) for p,q,b in B]+[(0.,q-3*h,b) for p,q,b in B]
    return f(R0,L0),f(L0,R0)
def cost(x1,R0,L0,NR=(),NL=()):
    # NR,NL: near pieces (p,q); exits through them cost at most the largest weight
    R,L=weights(x1,R0,L0); m=max([b for _,_,b in list(R0)+list(L0)],default=0.)
    return Ev(R+[(p,q,m) for p,q in NR],x1,1)+Ev(L+[(p,q,m) for p,q in NL],x1,-1)
XS=np.linspace(-1/6,1/6,13)
def bound(u,R0,L0,NR=(),NL=()):
    c=[cost(x,R0,L0,NR,NL) for x in XS]; v=max(u(x)+z for x,z in zip(XS,c)); return v,v,c   # points |x|>1/6 are carried to +-1/6
def brute(R0,L0,x1,NR,NL,grid=400,span=6.):
    """check the mirror conditions on a grid"""
    h=.5-abs(x1); R,L=weights(x1,R0,L0); w=lambda W,s: max([b for a,c,b in W if a<=s<=c],default=0.)
    phi=lambda z: 9e9 if abs(z)<=.5 or any(.5+a<=z<=.5+c for a,c in NR) or any(-.5-c<=z<=-.5-a for a,c in NL) else (w(R,z-.5) if z>0 else w(L,-.5-z))
    bad=0; cnt=0; rng=np.random.default_rng(0)
    for _ in range(grid):
        v=rng.uniform(h,1.); s=rng.uniform(-1.,span)
        c=v/2; z=c+max(s,1e-6) if s>0 else None
        if z is None: continue
        cnt+=1
        if phi(2*c-z)<phi(z)-1e-12: bad+=1
        if phi(z*-1+v*0)<0: bad+=1
        c=-v/2; z=c-s; cnt+=1
        if phi(2*c-z)<phi(z)-1e-12: bad+=1
    return bad,cnt
if __name__=='__main__':
    for p in (.5,.6,.8,1.,1.2,1.35,1.5,1.6,1.75,2.,2.5,3.,5.): print('%.2f J+ %.3f J++ %.3f both sides %.3f %.3f'%(p,jq.cost(0.,[(p-1e-6,p,1.)],[]),cost(0.,[(p-1e-6,p,1.)],[]),jq.cost(0.,[(p-1e-6,p,1.)],[(p-1e-6,p,1.)]),cost(0.,[(p-1e-6,p,1.)],[(p-1e-6,p,1.)])))
    rng=np.random.default_rng(1); B=C=0
    for t in range(300):
        x1=rng.uniform(-1/6,1/6); mk=lambda n,lo,hi:[tuple(sorted(rng.uniform(lo,hi,2)))+(rng.uniform(0,1),) for _ in range(n)]
        R0=mk(rng.integers(0,4),1/3,4.); L0=mk(rng.integers(0,4),1/3,4.); NR=[z[:2] for z in mk(rng.integers(0,3),0,1/3)]; NL=[z[:2] for z in mk(rng.integers(0,3),0,1/3)]
        b,c=brute(R0,L0,x1,NR,NL); B+=b; C+=c
    print('mirror conditions violated',B,'of',C)
