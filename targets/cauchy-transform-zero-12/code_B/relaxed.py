# Curated by Paata Ivanisvili
# As loewner_V.py, but with relaxed controls: at every time a probability measure on K points of the circle (softmax). This makes the search much more reliable.
import jax, jax.numpy as jnp, numpy as np
from scipy.optimize import minimize
jax.config.update("jax_enable_x64",True)
K=48; N=90; TT=8.0; KAP=jnp.exp(2j*jnp.pi*jnp.arange(K)/K)
DT=TT/N
def fields(z,w):
    q=1-KAP[:,None]*z[None,:]; kz=KAP[:,None]*z[None,:]
    a=-(1+kz)/q; b=-(1+2*kz-kz**2)/q**2; c=-4*KAP[:,None]/q**3
    return z*(w @ a), w @ b, w @ c
def cvec(X,p):
    W=jax.nn.softmax(X.reshape(N,K),axis=1).astype(complex)
    def step(s,w):
        def rhs(s):
            z,a,c=s; f,f1,f2=fields(z,w); return (f,f1*a,a*f2/2)
        def add(s,d,h): return tuple(q+h*r for q,r in zip(s,d))
        h=DT/2
        for _ in range(2):
            k1=rhs(s); k2=rhs(add(s,k1,h/2)); k3=rhs(add(s,k2,h/2)); k4=rhs(add(s,k3,h))
            s=tuple(q+h/6*(a+2*b+2*c+d) for q,a,b,c,d in zip(s,k1,k2,k3,k4))
        return s,None
    s,_=jax.lax.scan(step,(p,jnp.ones_like(p),jnp.zeros_like(p)),W); z,a,c=s
    return c-a/z
def opt(fun,x0s,maxiter=600):
    g=jax.jit(jax.value_and_grad(fun)); best=None
    for x0 in x0s:
        r=minimize(lambda x:[np.asarray(q,float) for q in g(x)],x0,jac=True,method='L-BFGS-B',options=dict(maxiter=maxiter,maxfun=2*maxiter,maxcor=30))
        if best is None or r.fun<best.fun: best=r
    return best
def rnd(rng,s=1.0):
    a=rng.uniform(0,2*np.pi)+np.cumsum(rng.normal(size=N))*0.1; ang=2*np.pi*np.arange(K)/K
    return (s*3*np.cos(ang[None,:]-a[:,None])).ravel()
def support(lam,p,n=3,seed=0,init=()):
    lam=jnp.array(lam); rng=np.random.default_rng(seed)
    b=opt(lambda x:-jnp.real(jnp.sum(lam*cvec(x,p))),list(init)+[rnd(rng) for _ in range(n)]); return -b.fun,np.asarray(cvec(b.x,p)),b.x
def dist(t,p,n=2,seed=1,init=()):
    t=jnp.array(t); rng=np.random.default_rng(seed)
    b=opt(lambda x:jnp.sum(jnp.abs(cvec(x,p)-t)**2),list(init)+[rnd(rng) for _ in range(n)],1500); return np.sqrt(b.fun),b.x
if __name__=='__main__':
    import time,sys
    for p in ([0.5,0.6],[0.5,-0.5],[0.5,0.5j]):
        P=jnp.array(p)+0j; t0=time.time(); S=[]; rng=np.random.default_rng(5)
        for i in range(14):
            l=rng.normal(size=4); l/=np.linalg.norm(l); lam=l[:2]+1j*l[2:]; S.append(support(lam,P,n=2,seed=i))
        W=(0,)
        for i in range(len(S)):
            for j in range(i):
                d,_=dist((S[i][1]+S[j][1])/2,P,n=0,init=[(S[i][2]+S[j][2])/2]); W=max(W,(d,j,i))
        print(p,'14 random support points; largest distance midpoint-V: %.2e (pair %d,%d)'%W,' time %.0fs'%(time.time()-t0)); sys.stdout.flush()
