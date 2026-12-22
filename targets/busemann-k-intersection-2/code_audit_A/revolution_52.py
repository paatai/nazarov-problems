"""Audit check of Theorems A and B and Corollary A3 for bodies of revolution (independent of the author's code).
Even zonal functions of t=cos(angle to the axis); Gegenbauer expansion in degree 2j, j<=J; multipliers:
 T_k/T_k1:      m_j=(-1)^j G(j+k/2)G((n-k)/2)/(G(j+(n-k)/2)G(k/2));
 |x.y|^beta:    ratio of Funk-Hecke eigenvalues  G(j-beta/2)G((n+beta)/2)/(G(-beta/2)G(j+(n+beta)/2)) (-1)^j ... computed here by quadrature instead.
Quantities (sigma-means): f=rho^{n-k}, l=(mean|Lambda f|^{n/k})^{k/n}, g=mean over directions of (mean f^2|x.y|^beta/its value for 1)^{-n/beta}.
Theorem A <=> l^{2k... }: A = l^2 * g^{beta/n} <= 1.   Conjecture <=> C = l/||f||_{n/(n-k)} <= 1.   A3 <=> l<=||f||_2."""
import numpy as np, sys
from scipy.special import gammaln, gammasgn, eval_gegenbauer, roots_gegenbauer
rng=np.random.default_rng(20261222)
class Rev:
    def __init__(s,n,k,J=60,Q=400):
        s.n,s.k,s.beta=n,k,n-2*k; a=(n-2)/2; s.t,w=roots_gegenbauer(Q,a); s.w=w/w.sum()
        s.Y=np.array([eval_gegenbauer(2*j,a,s.t) for j in range(J)]); s.Y/=np.sqrt((s.Y**2*s.w).sum(1))[:,None]
        j=np.arange(J); lg=lambda x:gammaln(x)
        s.m=(-1.)**j*np.exp(lg(j+k/2)+lg((n-k)/2)-lg(j+(n-k)/2)-lg(k/2))
        s.r=(-1.)**j*np.exp(lg(j+.5)+lg((n-1)/2)-lg(j+(n-1)/2)-lg(.5))           # spherical Radon transform
        # eigenvalues of |x.y|^beta: known closed form, sign (-1)^{j+1} for 0<beta<2, j>=1; checked below against quadrature
        b=s.beta; s.c=np.exp(lg(abs(j-b/2)+0.) if False else 0*j)
        s.c=np.array([np.prod([(i-b/2)/(i+(n+b)/2) for i in range(jj)]) for jj in j])*(-1.)**j
        x,wx=np.polynomial.legendre.leggauss(4000); th=(x+1)*np.pi/4; tt=np.cos(th); ww=np.sin(th)**(n-2)*wx   # t in (0,1)
        P=np.array([eval_gegenbauer(2*jj,a,tt)/eval_gegenbauer(2*jj,a,1.) for jj in range(8)]); q=(P*tt**b*ww).sum(1); s.cerr=abs(q/q[0]-s.c[:8]).max()
    def coef(s,f): return (s.Y*s.w*f).sum(1)
    def ap(s,mult,f): return (s.coef(f)*mult)@s.Y
    def mean(s,f): return (s.w*f).sum()
    def quant(s,rho=None,f=None):
        n,k,b=s.n,s.k,s.beta
        if f is None: f=rho**(n-k)
        L=s.ap(s.m,f); l=s.mean(abs(L)**(n/k))**(k/n)
        G=s.ap(s.c,f*f); g=s.mean(G**(-n/b))**(b/n)
        out=dict(A=l*l*g,A3=l/np.sqrt(s.mean(f*f)),C=l/s.mean(abs(f)**(n/(n-k)))**((n-k)/n),neg=(L<0).any() and (L>0).any())
        if rho is not None and abs(b-1)<1e-12 and not out['neg']:
            Lr=L**(1/k)                                      # radial function of I_kK up to a constant
            I=s.ap(s.r,Lr**(n-1)); out['B']=s.mean(abs(I)**n)**(1/n)/s.mean(rho**n)**(2*(n-k)/n)     # normalized: 1 for balls
        return out
def bodies(s,N):
    t=s.t; out=[]
    for i in range(N):
        a=rng.choice([.2,.6,1.2]); J=rng.integers(1,7); c=rng.normal(size=J)*a/np.arange(1,J+1)
        out.append(np.exp(sum(cc*np.cos(2*(j+1)*np.arccos(t)) for j,cc in enumerate(c))))
    return out
if __name__=='__main__':
    print("ellipsoids of revolution (all ratios with equality must be 1), then random bodies: maxima")
    for n,k in[(5,2),(7,3),(5,1.8),(5,2.3),(3,1),(3,.75),(6,2.5)]:
        s=Rev(n,k); e=max(abs(s.quant(rho=((s.t/a)**2+1-s.t**2)**-.5)['A']-1) for a in(.6,.8,1.3,1.7))
        R=[s.quant(rho=r) for r in bodies(s,400)]
        B=[q['B'] for q in R if 'B' in q]
        print(f"(n,k)=({n},{k}) beta={s.beta:3.1f} eig.err {s.cerr:7.1e} | ellipsoids |A-1|<={e:7.1e} | max A-1={max(q['A'] for q in R)-1:9.2e}  max A3-1={max(q['A3'] for q in R)-1:9.2e}  max C-1={max(q['C'] for q in R)-1:9.2e}  max B-1={max(B)-1 if B else float('nan'):9.2e} (I_kK exists: {len(B)}), sign changes: {sum(q['neg'] for q in R)} of 400",flush=True)
