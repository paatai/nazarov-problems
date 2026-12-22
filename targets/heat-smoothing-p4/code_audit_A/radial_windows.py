# Curated by Paata Ivanisvili.
# radial functions in R^m: min of R_p over levels [2a,2b] (p even), exact Gauss-Laguerre quadrature; m=1 means even functions of one variable
import sys
import numpy as np
from scipy.special import roots_genlaguerre
from scipy.optimize import minimize
from core1 import OneD
def lag(N,al,s):
    # orthonormal Laguerre polynomials for the Gamma(al+1) law
    L=np.zeros((N+1,len(s))); L[0]=1
    # Jacobi recurrence: orthonormal: s q_k = b_{k+1} q_{k+1}+a_k q_k + b_k q_{k-1}, a_k=2k+al+1, b_k=-sqrt(k(k+al))
    b=lambda k: -np.sqrt(k*(k+al))
    if N>0: L[1]=(s-(al+1))*L[0]/b(1)
    for k in range(1,N): L[k+1]=((s-(2*k+al+1))*L[k]-b(k)*L[k-1])/b(k+1)
    return L
def minR(p,a,b,m,starts=6,seed=0,t=None):
    al=m/2-1; k=p*b//2+1; s,w=roots_genlaguerre(k,al); w=w/w.sum(); V=lag(b,al,s)[a:]; lev=2*np.arange(a,b+1); sc=(w@np.abs(V.T)**p)**(1/p); VV=V/sc[:,None]
    rng=np.random.default_rng(seed); n=len(lev)
    def gen(c):
        f=c@VV; g=(c*lev)@VV; F=w@f**p; N=w@(f**(p-1)*g); r=N/F
        return r,(((p-1)*(VV@(w*f**(p-2)*g))+lev*(VV@(w*f**(p-1))))/F-r*p*(VV@(w*f**(p-1)))/F)
    S=np.exp(-t*(lev-lev[0])) if t is not None and np.isfinite(t) else (lev==lev[0])*1.
    def sem(c):
        f=c@VV; g=(c*S)@VV; F=w@f**p; G=w@g**p
        return -(np.log(G)-np.log(F))/p, -(S*(VV@(w*g**(p-1)))/G-(VV@(w*f**(p-1)))/F)
    bv=np.inf
    for q in range(starts):
        c=rng.standard_normal(n)*np.exp(-2*rng.random()*np.arange(n)/n)
        if q==0: c=np.eye(n)[0]+1e-3*rng.standard_normal(n)
        r=minimize(gen if t is None else sem,c,jac=True,method='L-BFGS-B',options=dict(maxiter=4000,ftol=1e-16,gtol=1e-11))
        if r.fun<bv: bv=r.fun; bc=r.x/sc
    return (bv if t is None else -bv),bc
if __name__=="__main__":
    p=int(sys.argv[1])
    for (a,b) in [(1,2),(1,3),(1,6),(2,3),(2,4),(2,5),(2,8),(3,4),(3,5),(3,6),(3,10),(4,5),(4,6),(4,8),(4,14),(6,7),(6,9),(6,12),(6,20)]:
        res=[(m,minR(p,a,b,m)[0]) for m in (1,2,3,4,6,10,20,100)]
        mm=min(res,key=lambda z:z[1])
        print("p=%d levels [%d,%d]: "%(p,2*a,2*b)+"  ".join("m=%d: %.5f"%z for z in res)+("   <== best m=%d"%mm[0] if mm[0]!=1 else ""),flush=True)
