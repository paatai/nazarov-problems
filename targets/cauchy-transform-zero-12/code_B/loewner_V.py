# Curated by Paata Ivanisvili
# X = unit disc, ends p_0 = 0 (sent to infinity), p_1, ..., p_m. c_j(f) = f''(p_j)/(2f'(p_j)) for f univalent with f(p_0) = oo.
# Loewner: phi_t' = -phi(1+k phi)/(1-k phi), |k(t)| = 1;  c_j = lim [c_j(phi_T) - phi_T'(p_j)/phi_T(p_j)].
import jax, jax.numpy as jnp, numpy as np
from scipy.optimize import minimize
jax.config.update("jax_enable_x64",True)
N=240; T=9.0
tg=np.concatenate([[0],np.cumsum(np.ones(N))])*T/N; DT=jnp.array(np.diff(tg))
def v(z,k): return -z*(1+k*z)/(1-k*z)
def v1(z,k): return -(1+2*k*z-(k*z)**2)/(1-k*z)**2
def v2(z,k): return -4*k/(1-k*z)**3
def flow(th,p):
    k=jnp.exp(1j*th)
    def rhs(s,k):
        z,a,c=s; return (v(z,k),v1(z,k)*a,a*v2(z,k)/2)
    def step(s,x):
        k,h=x
        def add(s,d,h): return tuple(q+h*w for q,w in zip(s,d))
        def rk(s,h):
            k1=rhs(s,k); k2=rhs(add(s,k1,h/2),k); k3=rhs(add(s,k2,h/2),k); k4=rhs(add(s,k3,h),k)
            return tuple(q+h/6*(a+2*b+2*c+d) for q,a,b,c,d in zip(s,k1,k2,k3,k4))
        for _ in range(4): s=rk(s,h/4)
        return s,None
    s,_=jax.lax.scan(step,(p,jnp.ones_like(p),jnp.zeros_like(p)),(k,DT)); z,a,c=s
    return c-a/z, a, z
@ jax.jit
def cvec(th,p): return flow(th,p)[0]
def support(lam,p,starts=6,seed=0):
    lam=jnp.array(lam); g=jax.jit(jax.value_and_grad(lambda th:-jnp.real(jnp.sum(lam*cvec(th,p))))); best=None; rng=np.random.default_rng(seed)
    for i in range(starts):
        th0=rng.uniform(0,2*np.pi)+0.5*np.cumsum(rng.normal(size=N))*np.sqrt(T/N)*(i>0)
        r=minimize(lambda x:[np.asarray(q,float) for q in g(x)],np.full(N,1.0)*th0,jac=True,method='L-BFGS-B',options=dict(maxiter=800,maxfun=1200))
        if best is None or r.fun<best.fun: best=r
    return -best.fun,np.asarray(cvec(best.x,p)),best.x
def dist(target,p,starts=6,seed=1,init=()):
    target=jnp.array(target); g=jax.jit(jax.value_and_grad(lambda th:jnp.sum(jnp.abs(cvec(th,p)-target)**2))); best=None; rng=np.random.default_rng(seed)
    st=list(init)+[np.full(N,rng.uniform(0,2*np.pi))+0.5*np.cumsum(rng.normal(size=N))*np.sqrt(T/N) for _ in range(starts)]
    for th0 in st:
        r=minimize(lambda x:[np.asarray(q,float) for q in g(x)],th0,jac=True,method='L-BFGS-B',options=dict(maxiter=1500,maxfun=2500))
        if best is None or r.fun<best.fun: best=r
    return np.sqrt(best.fun),np.asarray(cvec(best.x,p)),best.x
if __name__=='__main__':
    p=jnp.array([0.5+0j])
    pts=[support([np.exp(-1j*t)],p,starts=3)[1][0] for t in np.linspace(0,2*np.pi,9)[:-1]]
    pts=np.array(pts); A=np.c_[2*pts.real,2*pts.imag,np.ones(len(pts))]; s,res,_,_=np.linalg.lstsq(A,abs(pts)**2,rcond=None)
    print('m = 1, p = 0.5: support points lie on a circle: centre %.5f%+.5fi, radius %.5f, residual %s'%(s[0],s[1],np.sqrt(s[2]+s[0]**2+s[1]**2),res))
    print(np.round(pts,5))
