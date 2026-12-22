# Curated by Paata Ivanisvili
"""Local ascent for the conjecture itself, (n,k)=(5,2) and (7,3), on O(a)xO(b)-invariant star bodies (a+b=n; a=1 is the zonal case).
Each H_{2j} contains one invariant harmonic: a Jacobi polynomial in s=cos(2 phi), weight (1-s)^{b/2-1}(1+s)^{a/2-1}.
Maximize a=int|Lambda_k rho^{n-k}|^{n/k} dsigma under int rho^n dsigma=1 (signed functional: no positivity of U required).
Also report the largest value of the Theorem A product a^{2k} b^beta along the ascent."""
import numpy as np, time
from scipy.special import eval_jacobi, roots_jacobi, gammaln
def setup(n,a,b,k,J=40,Q=300):
    al,be=b/2-1,a/2-1; s,w=roots_jacobi(Q,al,be); w=w/w.sum()
    P=np.array([eval_jacobi(j,al,be,s)/np.exp(gammaln(j+al+1)-gammaln(j+1)-gammaln(al+1)) for j in range(J)]); N=(P**2*w).sum(1)
    mk=np.ones(J)
    for j in range(1,J): mk[j]=-mk[j-1]*(2*(j-1)+k)/(2*(j-1)+n-k)
    beta=n-2*k
    # Funk-Hecke multipliers of |t|^beta (relative): e_j = prod_{i<j} (2i-beta)/(2i+n+beta) ... sign fixed by quadrature in zonal variable
    from scipy.special import eval_gegenbauer
    lam=(n-2)/2; t,wt=roots_jacobi(400,(n-3)/2,(n-3)/2); wt=wt/wt.sum()
    e=np.array([(eval_gegenbauer(2*j,lam,t)/eval_gegenbauer(2*j,lam,1.0)*np.abs(t)**beta*wt).sum() for j in range(J)]); e=e/e[0]
    A=(P*w/N[:,None]); Mk=(mk[:,None]*A).T@P; Me=(e[:,None]*A).T@P
    return P,w,Mk,Me,beta
def val(c,P,w,Mk,Me,n,k,beta,full=False):
    r=np.exp(np.clip(c@P[1:len(c)+1],-6,6)); r/=((r**n)@w)**(1/n)
    U=(r**(n-k))@Mk; a=(np.abs(U)**(n/k))@w
    if not full: return a
    g=np.maximum((r**(n+beta))@Me,1e-300); b=(g**(-n/beta))@w
    return a,a**(2*k)*b**beta,U.min()
def main():
    rng=np.random.default_rng(7); t0=time.time()
    for n,k,splits in ((5,2,((1,4),(2,3))),(7,3,((1,6),(2,5),(3,4)))):
        for a,b in splits:
            S=setup(n,a,b,k); bestA=0;bestT=0;pos=0
            for start in range(6):
                J0=10; c=rng.normal(size=J0)*rng.uniform(.3,1.5)/np.arange(1,J0+1)**.6; v=val(c,*S[:4],n,k,S[4]); sig=.3
                for it in range(2500):
                    c2=c+rng.normal(size=J0)*sig*rng.random(J0)**2; v2=val(c2,*S[:4],n,k,S[4])
                    if v2>v: c,v=c2,v2; sig=min(.5,sig*1.1)
                    else: sig=max(1e-3,sig*.99)
                va,vt,um=val(c,*S[:4],n,k,S[4],True); bestA=max(bestA,va); bestT=max(bestT,vt); pos+=um>0
            print('n=%d k=%d O(%d)xO(%d): best a after ascent=%.6f (6 starts), best Theorem A product=%.6f, final U>0 in %d  [%.0fs]'%(n,k,a,b,bestA,bestT,pos,time.time()-t0),flush=True)
main()
