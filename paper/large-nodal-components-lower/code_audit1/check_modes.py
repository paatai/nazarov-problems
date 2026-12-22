# Curated by Paata Ivanisvili
# Paper audit 1, evidence for Lemma 2.2 of "Lower bounds for large nodal components". Own program, written from the statements.
# (1) mu_k(R) = share of the L^2 mass of the order-k harmonics of degree n in the disc of radius R: claim mu_k(R) <= 3R, and mu_k(R) >= R/16 if 20(k+1)/N <= R <= 1.
# (2) tail of the addition theorem: claim 2 sum_{k>m} (n-k)!/(n+k)! P_n^k(cos th)^2 <= exp(-2m) if th <= 2 rho, 15 n rho <= m.
import numpy as np
from scipy.special import gammaln
def Pbar(n,th):
    """normalized associated Legendre functions u_k(th), k=0..n, int_0^pi u_k^2 sin = 1; stable recurrence in the degree for each order"""
    c,s=np.cos(th),np.sin(th); U=np.zeros((n+1,len(th))); ls=np.log(np.maximum(s,1e-300))
    for k in range(n+1):
        logk=0.5*(np.log(2*k+1)-np.log(2)+gammaln(2*k+1))-k*np.log(2)-gammaln(k+1)+k*ls     # log of u_k for degree k
        a=np.zeros_like(th); b=np.ones_like(th); e=logk.copy()                                # scaled recurrence
        for l in range(k+1,n+1):
            A=np.sqrt((4*l*l-1)/((l-k)*(l+k))); B=np.sqrt(((l-1)**2-k*k)/(4*(l-1)**2-1)) if l>k+1 else 0.
            a,b=b,A*(c*b-B*a); m=np.maximum(np.abs(a),np.abs(b)); big=m>1e100; a[big]/=m[big]; b[big]/=m[big]; e[big]+=np.log(m[big])
        U[k]=b*np.exp(np.clip(e,-700,700))
    return U
print("(1) n, max mu_k(R)/R over all k and R in (0,pi]; min mu_k(R)/R over 20(k+1)/N<=R<=1")
for n in (1,2,3,5,10,20,40,80,160,240):
    M=4000; th=(np.arange(M)+.5)*np.pi/M; U=Pbar(n,th); mu=np.cumsum(U**2*np.sin(th),axis=1)*np.pi/M; R=(np.arange(M)+1)*np.pi/M; N=n+.5
    assert abs(mu[:,-1]-1).max()<2e-3
    lo=[(mu[k]/R)[(R>=20*(k+1)/N)&(R<=1)].min() for k in range(n+1) if 20*(k+1)/N<=1]
    print("%4d  %.3f  %s"%(n,(mu/R)[:,20:].max(),"%.3f"%min(lo) if lo else "(range empty)"),flush=True)
print("(2) n, rho, m, log(tail)/m (claim: at most -2)")
for n in (50,200,800):
    for rho in (1/n,2/n,.02,.05):
        m=int(np.ceil(15*n*rho))
        if rho<1/n or m>=n: continue
        k=np.arange(m+1,n+1); t=2*rho
        lt=2*k*np.log(t)+gammaln(n+k+1)-gammaln(n-k+1)-2*k*np.log(2)-2*gammaln(k+1); print("%4d %.4f %4d  %.2f"%(n,rho,m,(np.log(2)+lt.max()+np.log(np.exp(lt-lt.max()).sum()))/m))
