# Curated by Paata Ivanisvili
# P4 Theorem 2: the chain with killing and the closed chain with an extra state of mass Pi; smallest k_p over f in T (levels >= 3), p = 4; also the binary tree of Remark (a)
import numpy as np, sys
from scipy.optimize import minimize
rng=np.random.default_rng(2)
def minq(N,pi,U,p,starts):         # minimize E f_p N f/E|f|^p over the span of the columns of U (orthonormal in L2(pi)); variable h=f pi^{1/p}
    B=U*pi[:,None]**(1/p); Q,_=np.linalg.qr(B); A=pi[:,None]**(1/p)*N/pi[None,:]**(1/p); AQ=A @ Q
    def fg(c):
        h=Q @ c; m=abs(h).max(); h=h/m; g=AQ @ c/m; a=abs(h)**(p-2); u=a*h; D=(abs(h)**p).sum(); q=(u*g).sum()/D; G=(p-1)*(a*g)+A.T @ u-q*p*u; return q,(Q.T @ G)/D/m
    best=9e9
    for s in starts:
        r=minimize(fg,Q.T @ s,jac=True,method="L-BFGS-B",options=dict(maxiter=4000,maxfun=8000,maxcor=30,ftol=1e-14)); 
        if r.fun<best: best=r.fun; hb=Q @ r.x
    return best,hb/pi**(1/p)
def closed(b,M,R,Pi):
    y=np.arange(1,R+1); h=np.exp(b*np.minimum(y,M)/2); al=np.exp(b/2)+np.exp(-b/2); n=R+1; W=np.zeros((n,n)); 
    for i in range(R-1): W[i,i+1]=W[i+1,i]=h[i]*h[i+1]
    hh=np.concatenate([[0],h,[0]]); k=al-(hh[:-2]+hh[2:])/h; assert k.min()>-1e-9; W[:R,R]=W[R,:R]=np.maximum(k,0)*h*h; pi=np.concatenate([h*h,[Pi]]); return W,pi,k
def spec(W,pi):
    S=np.diag(W.sum(1)/pi)-W/np.sqrt(np.outer(pi,pi)); lam,V=np.linalg.eigh(S); return lam,V/np.sqrt(pi)[:,None],(np.diag(W.sum(1))-W)/pi[:,None]
if __name__=="__main__":
    p=4.0
    for b in (1.0,.5,.3):
        for M in (30,60,120):
            R=2*M; W,pi,k=closed(b,M,R,np.exp(b*M)*1e6); lam,U,N=spec(W,pi); T=lam>=3-1e-6; y=np.arange(1,R+2)
            st=[np.append(np.sin(np.pi*np.arange(1,R+1)/L)*(np.arange(1,R+1)<=L),0) for L in (6,10,16,25)]; q,f=minq(N,pi,U[:,T],p,st); print("b",b,"M",M,"smallest eigenvalue in T %.3f"%lam[T].min(),"min E f_pNf/E|f|^p = %.4f"%q,"| 3b^2 =",round(3*b*b,3),"trivial tree bound (al-2cosh a) = %.4f"%(np.exp(b/2)+np.exp(-b/2)-2*np.cosh(b/4)),flush=True)
