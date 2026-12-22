"""Sanity checks (not part of any proof) for Lemma 4 in the quantitative form
       P(E_1 n ... n E_k) >= prod P(E_i)^{C},   C = c_2/c_1,   E_i increasing,
   for Gaussian vectors with c_1 K0 <= K <= c_2 K0 and K0 entrywise nonnegative, and for its one-function core
       E log P(X in A | V) >= (1/p) log P(X in A),   X = sqrt(1-p) V + sqrt(p) W.
"""
import numpy as np
from scipy.stats import norm, multivariate_normal as mvn
from scipy.linalg import eigh
rng=np.random.default_rng(1)
x,w=np.polynomial.hermite_e.hermegauss(200); w=w/w.sum()
print("(a) core inequality, half lines and intervals: min of LHS-RHS (must be >=0)")
worst=np.inf; num=0
for p in (.02,.1,.3,.6,.9):
    for A in [(a,np.inf) for a in (-3,-1,0,1,2,4)]+[(a,a+l) for a in (-2,0,1,3) for l in (.05,.5,2)]:
        s=np.sqrt(p); m=np.sqrt(1-p)*x
        # stable log of P(m+s W in A)
        lo,hi=(A[0]-m)/s,(A[1]-m)/s
        flip=lo>0; l2=np.where(flip,-hi,lo); h2=np.where(flip,-lo,hi)
        lg=norm.logcdf(h2)+np.log1p(-np.exp(np.minimum(norm.logcdf(l2)-norm.logcdf(h2),-1e-300)))
        q=norm.sf(A[0])-norm.sf(A[1]); d=(w*lg).sum()-np.log(q)/p; worst=min(worst,d); num+=1
        if d<0: print("  VIOLATION",p,A,d)
print("   cases",num," worst",worst)
print("(b) finite-dimensional test of the full inequality, orthant-type and random increasing events")
def C_of(K,K0):
    ev=eigh(K,K0,eigvals_only=True); return ev[-1]/ev[0]
bad=0; tight=np.inf; neg=0; used=0
for trial in range(400):
    n=rng.integers(2,7); B=rng.uniform(0,.5,size=(n,n))*(rng.random((n,n))<.4); K0=np.eye(n)+(B+B.T)/2
    m0=np.linalg.eigvalsh(K0)[0]; K0=K0+max(0,.1-m0)*np.eye(n)      # nonnegative entries, positive definite
    # K = K0^{1/2} S K0^{1/2} with S having spectrum in [c1,c2]
    ew,U=np.linalg.eigh(K0); R=U@np.diag(np.sqrt(ew))@U.T; O=np.linalg.qr(rng.normal(size=(n,n)))[0]
    S=O@np.diag(rng.uniform(.15,1,n))@O.T; K=R@S@R; K=(K+K.T)/2; neg+=(K.min()<0)
    C=C_of(K,K0); X=rng.multivariate_normal(np.zeros(n),K,size=60000); sd=np.sqrt(np.diag(K))
    k=rng.integers(2,5); E=[]
    for _ in range(k):
        typ=rng.integers(3); T=rng.normal(size=n)*sd*.8
        if typ==0: J=rng.choice(n,rng.integers(1,n+1),replace=False); e=(X[:,J]>T[J]).all(1)
        elif typ==1: J=rng.choice(n,rng.integers(1,n+1),replace=False); e=(X[:,J]>T[J]+sd[J]).any(1)
        else: a=np.abs(rng.normal(size=n)); e=X@a>rng.normal()*np.sqrt(a@K@a)*.8
        E.append(e)
    pi=[e.mean() for e in E]
    if min(pi)<.01: continue                                        # too rare for this sample size
    used+=1
    joint=np.logical_and.reduce(E); pj=joint.mean(); bound=np.prod(np.array(pi))**C
    if pj+4*np.sqrt(max(pj,1/60000)/60000)<bound: bad+=1; print("  VIOLATION",pj,bound,C)
    if bound>1e-4: tight=min(tight,pj/bound)
print("   used",used,"of 400  violations (beyond 4 standard errors)",bad," smallest ratio joint/bound",tight," covariances with a negative entry:",neg,"of 400")
print("(c) two points with correlation -r, K0=I, C=(1+r)/(1-r):  P(X1>0,X2>0)=1/4-arcsin(r)/(2pi) against (1/4)^C")
for r in (.1,.5,.9,.99,.999): print("   r=%.3f  P=%.4e  bound=%.4e"%(r,.25-np.arcsin(r)/(2*np.pi),.25**((1+r)/(1-r))))
