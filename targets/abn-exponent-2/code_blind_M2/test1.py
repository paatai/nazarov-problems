# Curated by Paata Ivanisvili
# sup over Sigma (|Sigma|=w) of ||P_Sigma P_S||^2 for S = two intervals of length c=1 with centres at distance D>=1,
# by alternating maximization, compared with lambda(2w) (one interval of length 2, one interval of length w)
import numpy as np, sys
from scipy.special import spherical_jn
from scipy.linalg import eigh
rng=np.random.default_rng(0)
def lam_interval(x,n=60):
    # top eigenvalue for time-band product x: kernel sin(pi x (s-t)/... ) on [-1/2,1/2]
    t,wt=np.polynomial.legendre.leggauss(n); t=t/2; wt=wt/2
    K=x*np.sinc(x*(t[:,None]-t[None,:])); s=np.sqrt(wt)
    return eigh(s[:,None]*K*s[None,:],eigvals_only=True)[-1]
def basis(D,X,h,K):
    xi=np.arange(-X+h/2,X,h)
    P=[]
    for n in range(K):
        jn=np.sqrt(2*n+1)*np.sign(xi)**n*spherical_jn(n,np.pi*np.abs(xi))
        # F real: right interval coefficient (alpha+i beta): F = sqrt2 Re( (alpha-i beta)... )
        P.append(np.sqrt(2)*jn*np.cos(np.pi*D*xi+np.pi*n/2)); P.append(np.sqrt(2)*jn*np.sin(np.pi*D*xi+np.pi*n/2))
    return xi,np.array(P)
def optimize(D,w,X=None,h=0.004,K=14,trials=30,iters=200):
    if X is None: X=max(6,3*w)
    xi,P=basis(D,X,h,K); N=P.shape[0]; m=int(round(w/h)); best=0;bs=None
    for tr in range(trials):
        c=rng.normal(size=N)*np.exp(-0.3*np.repeat(np.arange(K),2)*rng.random()*3)
        if tr==0: c=np.zeros(N);c[0]=1
        if tr==1: c=np.zeros(N);c[1]=1
        old=0
        for it in range(iters):
            F=c @ P; idx=np.argpartition(-(F**2),m)[:m]
            M=P[:,idx] @ P[:,idx].T*h
            ev,V=eigh(M,subset_by_index=[N-1,N-1]); c=V[:,0]
            if ev[0]-old<1e-12: break
            old=ev[0]
        if ev[0]>best: best=ev[0];bs=np.sort(idx)
    comp=1+int((np.diff(bs)>1).sum())
    return best,comp,xi[bs[0]],xi[bs[-1]]
if __name__=="__main__":
    for w in (0.2,0.5,1.0,1.5,2.0,3.0):
        L=lam_interval(2*w)
        row=[]
        for D in (1.0,1.02,1.1,1.25,1.5,2.0,3.0,5.0):
            b,comp,l,r=optimize(D,w)
            row.append((D,round(L-b,6) if L-b>1e-5 else float('%.1e'%(L-b)),comp))
        print('w=%.1f lambda(2w)=%.6f  1-lambda=%.2e:'%(w,L,1-L),row,flush=True)
