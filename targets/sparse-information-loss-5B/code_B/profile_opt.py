# Curated by Paata Ivanisvili
# heuristic numerics: minimize S = max_x[F[f]-kappa(f^2-1)]/E(f-1)^2 over f=exp(theta)/mean, kappa=exp(c); is S<=0 possible?
import numpy as np, sys
from scipy.optimize import minimize
import profile_search as ps
from profile_search import field, field_grad, N, rng
def obj(v,beta,m1):
    th=v[:-1]; kap=np.exp(v[-1]); e=np.exp(th-th.max()); mean=e.mean(); f=e/mean
    F=field(f)
    if m1:   # linear problem m=1: F=Hf, right side kappa(f-1)
        F=0.5*(field(1+1e-6*(f-1))-0)/1e-6; H=F-kap*(f-1)
    else: H=F-kap*(f**2-1)
    H2=-F-kap*(f**2+1) if not m1 else -F-kap*(f+1)
    allH=np.concatenate([H,H2]); mx=allH.max(); p=np.exp(beta*(allH-mx)); Z=p.sum(); p/=Z
    val=mx+np.log(Z)/beta
    q=p[:N]-p[N:]
    if m1: gf=field_grad(np.ones(N),q)*0.5-kap*(p[:N]+p[N:])*1.0; dk=-(p[:N] @ (f-1))-(p[N:] @ (f+1))
    else: gf=field_grad(f,q)-2*kap*(p[:N]+p[N:])*f; dk=-(p[:N] @ (f**2-1))-(p[N:] @ (f**2+1))
    var=((f-1)**2).mean()+1e-3; S=val/var
    gf=gf/var-val/var**2*2*(f-1)/N
    # chain: f_j=e_j/mean(e): df_j/dth_k = f_j delta - f_j f_k/N
    gth=f*gf-(gf @ f)*f/N
    return S,np.concatenate([gth,[dk*kap/var]])
best=None
m1=len(sys.argv)>3 and sys.argv[3]=='m1'
for trial in range(int(sys.argv[4]) if len(sys.argv)>4 else 6):
    x=np.arange(N)/N
    th=np.zeros(N)
    for j in range(1,6): th+=rng.normal()*np.cos(2*np.pi*(j*x+rng.random()))/j
    th*=rng.choice([0.5,1,2]); v=np.concatenate([th,[np.log(rng.choice([0.3,1,3]))]])
    for beta in [3,10,30,100,300]:
        r=minimize(obj,v,args=(beta,m1),jac=True,method='L-BFGS-B',options=dict(maxiter=150)); v=r.x
    th=v[:-1]; f=np.exp(th-th.max()); f/=f.mean(); kap=np.exp(v[-1]); F=field(f)
    if m1: F=0.5*field(1+1e-6*(f-1))/1e-6; viol=(F-kap*(f-1)).max()
    else: viol=(F-kap*(f**2-1)).max()
    print('trial',trial,'S',round(r.fun,4),'viol',round(viol,5),'kappa',round(kap,4),'var',round(((f-1)**2).mean(),4),'minf',round(f.min(),4),'maxf',round(f.max(),3),'Elogf',round(np.log(f).mean(),4),flush=True)
    if best is None or r.fun<best[0]: best=(r.fun,f,kap)
np.save('/tmp/profile_best_%d.npy'%N,np.concatenate([best[1],[best[2]]]))
