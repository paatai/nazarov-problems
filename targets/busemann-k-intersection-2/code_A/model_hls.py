# Curated by Paata Ivanisvili
# HLS on S^d (zonal, all degrees): convexity in the exponent lambda in (0,d) of the log of the quadratic form
# iint phi^{2d-lambda} phi^{2d-lambda} |x-y|^{-lambda} relative to phi=1, and of the bilinear form with two functions.
import numpy as np, sys, time
from scipy.special import roots_jacobi, gammaln
# zonal functions on S^d, all degrees, weight (1-t^2)^{(d-2)/2}
def setup(d,M=260,J=130):
    a=(d-2)/2
    x,w=roots_jacobi(M,a,a); w=w/w.sum()
    P=np.zeros((J+1,M));P[0]=1.0
    prev=np.zeros(M);cur=np.ones(M);b=0.0
    for j in range(J):
        nxt=x*cur-b*prev
        nxt-=P[:j+1].T@(P[:j+1]@(w*nxt)); nxt-=P[:j+1].T@(P[:j+1]@(w*nxt))
        nb=np.sqrt((w*nxt*nxt).sum()); nxt/=nb
        prev,cur,b=cur,nxt,nb;P[j+1]=cur
    return x,w,P
def gam(J,d,lam):
    l=np.arange(J+1)
    return np.exp(gammaln(l+lam/2)-gammaln(lam/2)-gammaln(l+d-lam/2)+gammaln(d-lam/2))
rng=np.random.default_rng(3)
for d in [1,2,3,4,6]:
    x,w,P=setup(d);J=P.shape[0]-1;Pw=P*w
    lams=np.linspace(0.03*d,0.97*d,25);h=lams[1]-lams[0]
    mb=[];mq=[]
    for tr in range(150):
        fs=[]
        for b in range(2):
            while True:
                m=rng.integers(2,12);dec=rng.uniform(0.5,2)
                a=rng.normal(size=m)*(1+np.arange(m))**(-dec)
                g=P[1:m+1].T@a;g=g/np.abs(g).max()*rng.uniform(0.05,1.5)/max(1,d/3)
                c=np.abs(Pw@np.exp(2*d*g))
                if c[-8:].max()/c.max()<1e-11: break
            fs.append(g)
        for pair,out in [((fs[0],fs[1]),mb),((fs[0],fs[0]),mq)]:
            be=np.array([(w*(P.T@(gam(J,d,lam)*(Pw@np.exp((2*d-lam)*pair[0]))))*np.exp((2*d-lam)*pair[1])).sum() for lam in lams])
            if (be>0).all(): out.append((np.diff(np.log(be),2)/h**2).min())
    print(d,"bilinear min %.2e (%d)"%(min(mb),len(mb)),"quadratic min %.2e (%d)"%(min(mq),len(mq)),flush=True)
