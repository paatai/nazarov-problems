# Curated by Paata Ivanisvili
# sanity test of coercivity on positive measures (d=infinity cluster model): c_ij=b_i.b_j, |b_i|<1
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(1)
def ratio(par,N,D,s,kap,signed=False,grad=False):
    t=par[:N]; B=par[N:N+N*D].reshape(N,D); w=par[N+N*D:]
    nb=np.sqrt((B**2).sum(1)); B=B*(np.tanh(nb)/np.maximum(nb,1e-12))[:,None]*0.999999
    m=w if signed else np.exp(w-w.max())
    c=B @ B.T; u=t[:,None]-t[None,:]; lam=(s-1)/2; h=kap/2
    D2=2*np.cosh(u)-2*c
    lP=-lam*np.log(D2); 
    # scale masses by self energy to avoid overflow: use m_i -> m_i/sqrt(P_ii)
    di=0.5*np.diag(lP)
    P=np.exp(lP-di[:,None]-di[None,:])
    q=P*(2*np.cosh((h-1)*u)-2*c*np.cosh(h*u))/D2
    return (m @ q @ m)/(m @ P @ m)
def run(s,kap,N,D,signed=False,tries=12):
    best=9
    for k in range(tries):
        x0=np.concatenate([rng.normal(0,rng.choice([0.05,0.2,0.6]),N),(rng.normal(0,1,(N,D))*rng.choice([0.2,0.5,1])/np.sqrt(D)).ravel(),rng.normal(0,.5,N)])
        r=minimize(ratio,x0,args=(N,D,s,kap,signed),method='L-BFGS-B',options=dict(maxiter=300))
        if r.fun<best: best=r.fun; bx=r.x
    return best,bx
for s in [7,9,15,25,41,81]:
    kap=(s+1)/2
    for (N,D) in [(2,2),(4,3),(8,4)]:
        a,_=run(s,kap,N,D); b,_=run(s,kap,N,D,signed=True)
        print("s",s,"kappa",kap,"N",N,"D",D,"min ratio positive %.4f"%a,"  signed %.4f"%b,"  bound 1-theta=%.3f"%(1-kap/(s-1)),flush=True)
