"""Curated by Paata Ivanisvili.
Illustration (evidence only): largest average of u_k^2 over windows of n sites, over all times, for several forcings and data."""
import numpy as np
rng=np.random.default_rng(7)
N=1500; T=500.0; dt=0.02; ns=[2**j for j in range(0,10)]
def rhs(u,f):
    d=np.empty_like(u); d[0]=f-u[0]*u[1]; d[1:-1]=u[:-2]**2-u[1:-1]*u[2:]; d[-1]=u[-2]**2-u[-1]*u[-1]
    return d
def run(fun,u):
    best=np.zeros(len(ns)); steps=int(T/dt)
    for s in range(steps):
        f=fun(s*dt,u); k1=rhs(u,f); k2=rhs(u+.5*dt*k1,f); k3=rhs(u+.5*dt*k2,f); k4=rhs(u+dt*k3,f)
        u=u+dt/6*(k1+2*k2+2*k3+k4)
        if s%10==0:
            c=np.concatenate([[0],np.cumsum(u[:1100]**2)])
            for j,n in enumerate(ns): best[j]=max(best[j],((c[n:]-c[:-n])/n).max())
    return best
sw=rng.random(4000)<.5
cases={"f=1, data 0":(lambda t,u:1.0,np.zeros(N)),
 "f=1, data random 0/1":(lambda t,u:1.0,(rng.random(N)<.5)*1.0),
 "random switching, data random 0/1":(lambda t,u:float(sw[int(t/2)]),(rng.random(N)<.5)*1.0),
 "blocks 1/0 of 40, period-60 forcing":(lambda t,u:float(int(t/30)%2==0),((np.arange(N)//40)%2==0)*1.0),
 "feedback f=1{u_0<u_1}":(lambda t,u:float(u[0]<u[1]+.2),(rng.random(N)<.8)*1.0)}
print("Curated by Paata Ivanisvili\nn =                                   "+" ".join("%6d"%n for n in ns))
for name,(fun,u0) in cases.items():
    b=run(fun,u0); print("%-36s"%name+" ".join("%6.3f"%x for x in b),flush=True)
