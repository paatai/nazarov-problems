# Curated by Paata Ivanisvili
# Theorem 6 in dimension one: ||P_t f||_p >= exp(-p t I_p(f)) ||f||_p ; maximise R = log(||f||/||P_t f||)/(t I_p) over real and complex polynomials of degree <= m; Gauss-Hermite quadrature.
# Also N_tau(K) >= || e^{(tau/2)N} K ||_r for random complex polynomials.
import numpy as np, math
from numpy.polynomial.hermite_e import hermegauss, HermiteE
from scipy.optimize import minimize
x,w=hermegauss(160);w=w/w.sum()
def basis(m):return np.array([HermiteE.basis(k)(x)/math.sqrt(math.factorial(k)) for k in range(m+1)])
def R(p,m,t,cplx,tr=12,seed=0):
    B=basis(m);k=np.arange(m+1.);e=np.exp(-t*k);rng=np.random.default_rng(seed);best=0
    def F(c):
        c=c[:m+1]+1j*c[m+1:] if cplx else c
        f=c @ B;h=(c*e) @ B;g=(c*k) @ B;E=(w*abs(f)**p).sum();H=(w*abs(h)**p).sum();I=(w*abs(f)**(p-2)*(np.conj(f)*g).real).sum()/E
        return -(np.log(E/H)/p)/(t*I) if I>1e-9 else 0.
    for s in range(tr):
        c=rng.normal(size=(2 if cplx else 1)*(m+1));o=minimize(F,c,method='L-BFGS-B',options=dict(maxiter=400));best=max(best,-o.fun)
    return best
for p in (3.,4.,6.):
    print(f"p={p}: max R (bound {p}):",{(m,t,'c' if c else 'r'):round(R(p,m,t,c),3) for m in (4,10) for t in (.1,1.,4.) for c in (0,1)},flush=True)
y,v=hermegauss(60);v=v/v.sum();Y,E=np.meshgrid(y,y,indexing='ij');V=np.outer(v,v);rng=np.random.default_rng(3);mn=9
for q in range(300):
    m=rng.integers(1,8);c=(rng.normal(size=m+1)+1j*rng.normal(size=m+1))/np.array([math.sqrt(math.factorial(k)) for k in range(m+1)]);tau=rng.uniform(.02,1.);r=rng.uniform(1.05,1.95);A=(np.exp(2*tau)+1)/2;b=(np.exp(2*tau)-1)/2
    Kz=HermiteE(c)(np.sqrt(A)*Y+1j*np.sqrt(b)*E);N=(V*abs(Kz)**r).sum();K2=HermiteE(c*np.exp(tau/2*np.arange(m+1)))(y);mn=min(mn,N/(v*abs(K2)**r).sum())
print("min of N_tau(K)^r/||e^{tau N/2}K||_r^r over 300 random complex polynomials:",mn)
