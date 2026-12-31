# Curated by Paata Ivanisvili
# Theorem 1.2: N = -d^2+x d on [0,R], Neumann, p = 4, D = 1: minimum of I_4(f)/(D R^2) over sums of eigenfunctions with eigenvalue >= D R^2 (finite volumes in s = R(R-x), step h)
import numpy as np, sys
from scipy.optimize import minimize
from scipy.linalg import eigh_tridiagonal
def run(R,D,p=4,h=.1,starts=24,seed=0):
    M=int(round(R*R/h)); h=R*R/M; s=(np.arange(M)+.5)*h; v=lambda t: t-t*t/(2*R*R)
    pi=np.exp(v(s)); w=np.exp(v(np.arange(1,M)*h))/h**2      # rates w/pi
    dg=np.zeros(M); dg[:-1]+=w; dg[1:]+=w; dg/=pi; od=-w/np.sqrt(pi[:-1]*pi[1:])
    nu,V=eigh_tridiagonal(dg,od); J=int((nu<D).sum())
    # f = pi^{-1/p} F ; constraints: sum pi^{1/2-1/p} V_j F = 0 for low j
    A=(V[:,:J]*(pi**(.5-1/p))[:,None]).T; A/=np.linalg.norm(A,axis=1)[:,None]
    q,_=np.linalg.qr(A.T,mode='complete'); Q=q[:,J:]
    a=pi**(1/p); rng=np.random.default_rng(seed)
    def fg(c):
        F=Q @ c; f=F/a; df=np.diff(f); g=np.zeros(M); g[:-1]-=w*df; g[1:]+=w*df        # g = pi N f
        f3=np.sign(f)*abs(f)**(p-1); E=(f3*g).sum(); Dn=(abs(F)**p).sum()
        df3=np.diff(f3); g3=np.zeros(M); g3[:-1]-=w*df3; g3[1:]+=w*df3
        G=((p-1)*abs(f)**(p-2)*g+g3)/a
        return E/Dn,Q.T @ (G/Dn-E/Dn**2*p*np.sign(F)*abs(F)**(p-1))
    best=9
    for k in range(starts):
        c0,wd=rng.uniform(0,R*R/2),rng.uniform(1,R*R/3); F=np.exp(-((s-c0)/wd)**2)*(1 if k%2 else np.cos(rng.uniform(0,1.5)*s)); c=Q.T @ F; c/=np.linalg.norm(Q @ c,p)
        r=minimize(fg,c,jac=True,method='L-BFGS-B',options=dict(maxiter=4000,maxfun=9000,ftol=1e-12,gtol=1e-9)); best=min(best,r.fun)
    return best/D,J,nu[1]
for D in (1.,3.):
    for R in (3,5,7,9,11): print('D=%g R=%2d: min I_4/d = %.4f  (low modes %d, first eigenvalue of T %.4f)'%((D,R)+run(R,D))); sys.stdout.flush()
print('limit for R -> infinity, D = 1: at most (1/p)(1-1/p) = 0.1875; for D = 3: 0.0625')
