# Curated by Paata Ivanisvili
# T3: Lemma 3 on the set K = {n<=s<=n+1/2, 1<=kappa<=2, s+kappa/2<=n+1}: sign of xi*Im k_l (l<=80) and the quotient
#     xi*Im k_0 / min{xi^2/(a^2+xi^2), xi^{s'-d-1}} (sharper than xi^{-d}); double precision with mpmath repair near cancellation.
import numpy as np
from scipy.special import loggamma as lg
def theta(l,xi,d,s,k):
    a=1-k/2; sg=s+k/2; e=1j*xi/2
    L=lg((l+sg)/2+e)+lg((l-a)/2-e+0j)-lg((l+d-sg)/2-e)-lg((l+d+a)/2+e)
    return L
def run(n,d,smax=.5,lmax=80):
    xi=np.exp(np.linspace(np.log(1e-5),np.log(300),420)); worst=np.inf; sign=np.inf; arg=None
    for ds in np.concatenate([[0,1e-4,1e-3,1e-2],np.linspace(.03,smax,8)]):
        s=n+ds
        for t in (0,1e-4,1e-3,1e-2,.1,.3,.6,1):       # kappa from the largest value 2(n+1-s) (or 2) down to 1
            kt=min(2,2*(n+1-s)); k=kt-(kt-1)*t
            if k<1: continue
            a=1-k/2; sp=s+k
            for l in range(0,lmax+1,1 if lmax<=20 else 1):
                L=theta(l,xi,d,s,k); v=np.sin(L.imag)              # sign of Im k_l
                sign=min(sign,(v/np.minimum(xi,1/xi)).min())
                if l==0:
                    val=xi*np.exp(L.real)*v; q=(val/np.minimum(xi**2/(a*a+xi**2),xi**(sp-d-1))).min()
                    if q<worst: worst=q; arg=(round(s,4),round(k,4),float(xi[np.argmin(val/np.minimum(xi**2/(a*a+xi**2),xi**(sp-d-1)))]))
    return worst,sign,arg
if __name__=="__main__":
    print("pairs with the hypothesis of Theorem Z: (n,d), min quotient in (iii), min sin(arg k_l)/min(xi,1/xi) over l<=80")
    for n,d in ((2,4),(2,5),(2,8),(2,12),(2,30),(3,5),(3,6),(3,11),(4,6),(4,7),(4,9),(5,8),(5,10),(5,11),(6,11),(7,11),(9,11),(9,12),(10,12),(27,30),(28,30)):
        w,sg,ar=run(n,d,lmax=80); print((n,d),f"{w:.4g}",f"{sg:.4g}",ar)
    print("extra pairs of R1, s-n <= smax small")
    for n,d,sm in ((3,12,.05),(3,20,.02),(3,40,.005),(4,12,.05),(4,15,.02),(5,12,.02),(7,12,.02),(8,12,.05),(11,15,.02)):
        w,sg,ar=run(n,d,smax=sm,lmax=80); print((n,d,sm),f"{w:.4g}",f"{sg:.4g}",ar)
    print("not good, for comparison: ",(6,12),run(6,12,smax=.02,lmax=3)[:2],(4,16),run(4,16,smax=.02,lmax=3)[:2])
