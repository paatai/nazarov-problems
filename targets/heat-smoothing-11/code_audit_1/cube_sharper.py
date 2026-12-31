# Curated by Paata Ivanisvili
# On the cube: maximum over real f of log(||f||_p/||P_t f||_p) / ( (p/4) log(1+(2(p-1)/p)(e^{2t}-1)) I_p(f) ), all f for n <= 5, symmetric f for larger n
import numpy as np
from math import lgamma
from scipy.optimize import minimize
rng=np.random.default_rng(0)
def full(n):
    W=np.ones((1,1))
    for _ in range(n): W=np.kron(W,[[1,1],[1,-1]])
    return W,np.full(2**n,2.**-n),np.array([bin(i).count('1') for i in range(2**n)],float)
def sym(n):
    k=np.arange(n+1); mu=np.exp(np.array([lgamma(n+1)-lgamma(i+1)-lgamma(n-i+1) for i in k])-n*np.log(2)); A=np.diag(np.full(n+1,n/2.)); 
    for i in range(n): A[i,i+1]=-(n-i)/2; A[i+1,i]=-(i+1)/2
    d=np.sqrt(mu); w,U=np.linalg.eigh((lambda B:(B+B.T)/2)(d[:,None]*A/d[None,:])); return (U/d[:,None]).T,mu,np.round(w)
def run(M,p,st):
    B,mu,l=M; m=len(l); best=(0,)
    for t in (.03,.3,1.,3.,10.):
        T=p/4*np.log(1+2*(p-1)/p*(np.exp(2*t)-1))
        def g(c):
            f=c @ B; h=(c*np.exp(-t*(l-0))) @ B; mf=np.abs(f).max(); mh=np.abs(h).max()+1e-300; f=f/mf; hh=h/mh; s=(mu*np.abs(f)**p).sum(); I=(mu*np.abs(f)**(p-2)*f*((c/mf*l) @ B)).sum()/s
            return -(np.log(s/(mu*np.abs(hh)**p).sum())/p+np.log(mf/mh))/(T*I+1e-9)
        for _ in range(st):
            lo=rng.integers(0,int(l.max())); hi=lo+rng.integers(1,9); c=rng.normal(size=m)*((l>=lo)&(l<=hi))+1e-9*rng.normal(size=m); o=minimize(g,c,method='L-BFGS-B',options=dict(maxiter=200)); best=max(best,(-o.fun,t))
    return best
for p in (3.,4.,6.):
    print("p=%g:"%p," ".join("n=%d %.3f"%(n,run(full(n),p,6)[0]) for n in (1,2,3,4,5)),"| symmetric:"," ".join("n=%d %.3f"%(n,run(sym(n),p,12)[0]) for n in (8,16,40)),flush=True)
