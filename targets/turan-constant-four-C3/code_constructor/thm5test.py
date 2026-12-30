# Curated by Paata Ivanisvili
# numerical test of Theorem 5: sup of [log|p(0)| - mean_E log|p| - m log(1/delta)]/m for n=2,3,4, E = sublevel sets in [0,1]; claim <= log 9 = 2.197 (2e: 1.693)
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); N=4000; x=(np.arange(N)+.5)/N; t0=time.time(); best={}
def val(z,m):
    lam=np.concatenate([[0.],np.cumsum(np.abs(z[:m])+.02)]); w=z[m:2*m]+1j*z[2*m:3*m]*1.0
    # coefficients from prescribed (complex) zeros
    A=np.exp(1j*np.outer(w,lam)); u,s,vh=np.linalg.svd(A); c=vh[-1].conj()
    P=np.exp(1j*np.outer(x,lam)) @ c; Q=np.prod(x[:,None]-w[None,:],1); good=np.abs(Q)>1e-9
    lr=np.log(np.abs(P[good]/Q[good])+1e-300); lr=np.interp(x,x[good],lr)
    a=(x-.5/N)[:,None]-w[None,:]; b=(x+.5/N)[:,None]-w[None,:]; cl=((b*np.log(b+0j)-a*np.log(a+0j)).real-1/N)*N
    h=np.sort(lr+cl.sum(1)); A_=np.cumsum(h)/np.arange(1,N+1); d=np.arange(1,N+1)/N
    G=np.log(abs(c.sum())+1e-300)-A_+m*np.log(d); k=G[40:].argmax()+40; return G[k]/m,d[k],lam,w
while time.time()-t0<float(sys.argv[2]):
    m=int(rng.integers(1,4)); s=rng.choice([.3,1,2,4,8,15])
    z0=np.concatenate([rng.random(m)*2*s,rng.random(m)*1.2,rng.normal(size=m)*rng.choice([0,.05,.3])])
    r=minimize(lambda z:-val(z,m)[0],z0,method='Nelder-Mead',options=dict(maxiter=400*m)); v=val(r.x,m)
    if v[0]>best.get(m,(-9,))[0]: best[m]=v; print("m=%d value %.4f delta=%.3f s=%.2f"%(m,v[0],v[1],v[2][-1]/m),np.round(v[3],3),flush=True)
