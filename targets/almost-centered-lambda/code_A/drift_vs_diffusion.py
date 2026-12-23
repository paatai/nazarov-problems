# Curated by Paata Ivanisvili
# Evidence only (N029, fixed lambda). f = indicator of the unit cube in R^n, K = [-sqrt3,sqrt3]^n (isotropic), u = heat extension, b = sqrt(tau) grad u.
# J = int int |b|^{p-1} [A_s u(x + lambda s b/|b|) - u(x)] dx dtau/tau with s = eps sqrt(tau); D = int int |b|^p dx dtau/tau.
# Claim to test: J >= (lambda eps - C_p eps^2) D with C_p independent of n. Monte Carlo in x with density prop. to prod U(x_i)^p.
import numpy as np
from math import erf, sqrt
rng=np.random.default_rng(0)
Phi=np.vectorize(lambda t:0.5*(1+erf(t/sqrt(2))))
def run(n,p,lam,eps,S=1200):
    J=D=0.0
    for kap in np.exp(np.linspace(np.log(0.02),np.log(30),26)):
        r=kap/n; h=r/200; lo=-8*r; grid=np.linspace(lo,0.5,int((0.5-lo)/h)+1) if (0.5-lo)/h<400000 else None
        if grid is None: grid=np.concatenate([np.linspace(-8*r,8*r,3201),np.linspace(8*r,0.5,2000)[1:]])
        U=Phi(grid/r)-Phi((grid-1)/r); dU=(np.exp(-(grid/r)**2/2)-np.exp(-((grid-1)/r)**2/2))/sqrt(2*np.pi)/r
        F=np.concatenate([[0],np.cumsum((U[1:]+U[:-1])/2*np.diff(grid))])   # primitive on the left half
        tot=F[-1]
        def prim(y): return np.where(y<=0.5,np.interp(y,grid,F),2*tot-np.interp(1-y,grid,F))
        s=eps*r; a=sqrt(3)*s
        AU=lambda y:(prim(y+a)-prim(y-a))/(2*a)
        w=U**p; cdf=np.concatenate([[0],np.cumsum((w[1:]+w[:-1])/2*np.diff(grid))]); Zp=2*cdf[-1]
        x=np.interp(rng.uniform(0,cdf[-1],(S,n)),cdf,grid)          # left half by symmetry
        Ux=np.interp(x,grid,U); q=np.interp(x,grid,dU)/Ux; nq=np.linalg.norm(q,axis=1)
        L=r*nq; ok=L>1e-12; th=np.where(ok[:,None],q/np.maximum(nq,1e-300)[:,None],0)
        lg=np.log(np.maximum(AU(x+lam*s*th),1e-300)/Ux).sum(1)
        mass=np.exp(n*np.log(Zp))                                    # int prod U^p dx (relative to |Q|=1)
        J+=mass*np.mean(L**(p-1)*(np.exp(lg)-1)); D+=mass*np.mean(L**p)
    return J,D
for p in (4,8):
    for lam in (1.0,0.5):
        for eps in (0.1,):
            print("p",p,"lambda",lam,"eps",eps,"J/(lambda eps D):",[round(float(J/(lam*eps*D)),3) for J,D in (run(n,p,lam,eps) for n in (1,5,30,200))],flush=True)
