# Curated by Paata Ivanisvili
# Checks for the audit of n213_N_audit_version.md and n213_N2_audit_version.md. Evidence only.
import numpy as np, itertools
from scipy.optimize import minimize
rng=np.random.default_rng(4)
# (1) key constant: sup E cos(r y)|psi|^2/||psi||_{L^s}^2, deg psi<=D, psi with 3 components; D_c=(s/2)r^2/4
x,w=np.polynomial.hermite_e.hermegauss(180); w=w/w.sum()
def herm(D,a=1.0):   # Hermite polynomials of x/a, orthonormal for the variance a^2
    y=x/a; H=np.zeros((D+1,len(x))); H[0]=1; H[1]=y
    for k in range(1,D): H[k+1]=(y*H[k]-np.sqrt(k)*H[k-1])/np.sqrt(k+1)
    return H
# s=2: largest eigenvalue. s=4: sup = ||W*||_2, W* = projection of U onto the sums of squares of degree <= 2D in L^2(gamma)
# (least squares min ||U-|P|^2||_2 over vector valued P; sup^2 = ||U||^2-min^2).
def sup2(D,r,sign): H=herm(D); return np.linalg.eigvalsh((H*(w*sign*np.cos(r*x))) @ H.T)[-1]
def sup4(D,r,sign,K=6,tries=3):
    H=herm(D,2**.5); U=sign*np.cos(r*x); best=0     # natural basis for L^4(gamma): weight e^{-x^2/4}
    def f(c):
        P=c.reshape(K,D+1) @ H; e=(P**2).sum(0)-U; return .5*(w*e*e).sum(),(2*(P*(w*e)) @ H.T).ravel()
    for _ in range(tries):
        c=.3*rng.normal(size=K*(D+1))/np.sqrt(D+1)
        o=minimize(f,c,jac=True,method='L-BFGS-B',options={'maxiter':6000,'maxfun':20000,'ftol':1e-15,'gtol':1e-11})
        P=o.x.reshape(K,D+1) @ H; W=(P**2).sum(0); best=max(best,(w*U*W).sum()/np.sqrt((w*W*W).sum()))
    return best
r=60**.5
print('(1) s = 2, D_c = 15:',[(D,round(float(max(sup2(D,r,1),sup2(D,r,-1))),4)) for D in (6,8,10,12,15,20,30)])
print('(1) s = 4, D_c = 30:',[(D,round(float(max(sup4(D,r,1),sup4(D,r,-1))),4)) for D in (10,15,20,24,30,36,44)])
# (2) Theorem N1: (2.1), (2.2) for random real tail functions
def cube(n): return np.array(list(itertools.product([1,-1],repeat=n)))
wq=[9,9]
for tr in range(300):
    n=int(rng.integers(3,8)); X=cube(n); S=list(itertools.chain.from_iterable(itertools.combinations(range(n),k) for k in range(n+1)))
    Wm=np.array([np.prod(X[:,list(T)],axis=1) if T else np.ones(2**n) for T in S]).T; deg=np.array([len(T) for T in S]); D=int(rng.integers(1,n+1)); s=rng.uniform(.05,.95); rr=2/(1+s)
    c=np.where(deg>=D,rng.standard_t(2,size=len(S)),0); F=Wm @ c
    if np.mean(np.maximum(F,0)**rr)<np.mean(np.maximum(-F,0)**rr): F=-F; c=-c
    R=np.where(F>=0,np.abs(F)**(rr/2),.5*np.abs(F)**(rr/2)); nr=np.mean(np.abs(F)**rr); Rs=R**s
    B=(Rs[:,None]*Wm[:,deg<=D-1]); q,_=np.linalg.qr(B); dist2=np.mean((R-q @ (q.T @ R))**2); cs=4**(-1-s)*(1-2**(s-1))**2
    LF=Wm @ (c*deg); E=np.mean(R*(Wm @ (deg*(Wm.T @ R)/2**n))); bound=rr**2/(4*(rr-1))*nr**((rr-1)/rr)*np.mean(np.abs(LF)**rr)**(1/rr)
    wq[0]=min(wq[0],dist2/(cs*nr)); wq[1]=min(wq[1],bound/E)
print('(2) 300 random tail functions: min dist^2/(c_s||F||_r^r) =',round(wq[0],3),'(>=1), min energy bound/energy =',round(wq[1],3),'(>=1)')
