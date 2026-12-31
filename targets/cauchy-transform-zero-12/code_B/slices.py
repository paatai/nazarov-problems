# Curated by Paata Ivanisvili
# m = 2, X = disc, p_0 = 0 -> oo: is the slice {c_2 : c_1 fixed} a disc? Boundary points by maximizing Re(e^{-it}c_2) - R|c_1-c_1*|^2.
import sys
from loewner_V import *
def slice_pts(p,c1,nth=8,starts=3):
    p=jnp.array(p); out=[]
    for k in range(nth):
        t=2*np.pi*k/nth; best=None
        for s in range(starts):
            rng=np.random.default_rng(100*k+s); th=np.full(N,rng.uniform(0,2*np.pi))+0.4*np.cumsum(rng.normal(size=N))*np.sqrt(T/N)
            for R in (3.,30.,300.,3000.):
                g=jax.jit(jax.value_and_grad(lambda th:-jnp.real(jnp.exp(-1j*t)*cvec(th,p)[1])+R*jnp.abs(cvec(th,p)[0]-c1)**2))
                r=minimize(lambda x:[np.asarray(q,float) for q in g(x)],th,jac=True,method='L-BFGS-B',options=dict(maxiter=500,maxfun=700)); th=r.x
            c=np.asarray(cvec(th,p)); val=np.real(np.exp(-1j*t)*c[1])
            if abs(c[0]-c1)<2e-3 and (best is None or val>best[0]): best=(val,c)
        out.append(best)
    return out
def fit(z):
    A=np.c_[2*z.real,2*z.imag,np.ones(len(z))]; s,_,_,_=np.linalg.lstsq(A,abs(z)**2,rcond=None); r=np.sqrt(s[2]+s[0]**2+s[1]**2); c=s[0]+1j*s[1]; return c,r,(abs(z-c)/r)
if __name__=='__main__':
    cen=-1.97639; rad=0.69039
    for p2 in (-0.5+0j,0.6+0j):
        for kap in (0.0,0.6,0.6j):
            c1=cen+kap*rad; b=slice_pts([0.5+0j,p2],c1); z=np.array([q[1][1] for q in b if q is not None])
            if len(z)>=5:
                c,r,q=fit(z); print('p2',p2,'kappa_1',kap,': points',len(z),' centre',np.round(c,4),' radius %.4f'%r,' |z-c|/r in [%.4f,%.4f]'%(q.min(),q.max()))
            else: print('p2',p2,'kappa_1',kap,'only',len(z))
            sys.stdout.flush()
