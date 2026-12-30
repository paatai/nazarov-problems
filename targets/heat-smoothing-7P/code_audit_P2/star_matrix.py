# Curated by Paata Ivanisvili
# Matrix valued (star), p = 4: minimize [n E tr|f|^4 - sum_j E tr|E_j f|^4] / (d E tr|f|^4) over f: {-1,1}^n -> M_L with levels >= d (complex matrices)
import numpy as np, itertools
from scipy.optimize import minimize
rng=np.random.default_rng(2)
def test(n,d,L,trials):
    N=2**n; W=np.array([[(-1)**bin(x&s).count("1") for s in range(N)] for x in range(N)],float); idx=[s for s in range(N) if bin(s).count("1")>=d]; B=W[:,idx]; m=len(idx)
    Es=[(np.eye(N)+np.eye(N)[[x^(1<<j) for x in range(N)]])/2 for j in range(n)]
    def fg(z):
        C=(z[:m*L*L]+1j*z[m*L*L:]).reshape(m,L,L); f=np.einsum('xs,sab->xab',B,C)
        def q(f): 
            G=np.einsum('xba,xbc->xac',f.conj(),f); val=np.einsum('xab,xba->',G,G).real/N; grad=4*np.einsum('xab,xbc->xac',f,G)/N; return val,grad     # d/df-bar scaled: gradient for real inner product
        v0,g0=q(f); v=n*v0; g=n*g0
        for E in Es:
            fe=np.einsum('xy,yab->xab',E,f); v1,g1=q(fe); v-=v1; g-=np.einsum('xy,yab->xab',E,g1)
        r=v/v0; gr=(g-r*g0)/v0; gC=np.einsum('xs,xab->sab',B,gr); return r,np.concatenate([gC.real.ravel(),gC.imag.ravel()])
    best=9
    for t in range(trials):
        z=rng.normal(size=2*m*L*L)*np.exp(rng.normal(size=2*m*L*L)*rng.choice([0,1])); r=minimize(fg,z,jac=True,method="L-BFGS-B",options=dict(maxiter=1500)); best=min(best,r.fun)
    return best/d
for n,d,L,tr in ((3,1,2,10),(3,2,2,10),(4,2,2,10),(4,3,3,8),(5,2,2,6),(5,3,2,6),(5,4,2,5),(6,3,2,3),(6,2,2,3)):
    print(n,d,L,"min (star)/d =",round(test(n,d,L,tr),8),flush=True)
