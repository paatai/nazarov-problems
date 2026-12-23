# Curated by Paata Ivanisvili
# Sanity check (n=3): for f = sum a_i/|x-x_i| (superharmonic), S(t) = t^3 |{f>t}| should be non-increasing in t.
# Collinear charges; the volume is computed by quadrature in cylindrical coordinates: |{f>t}| = pi * int R_t(z)^2 dz with R_t(z) = largest rho with f(rho,z)>t
# (f is decreasing in rho).
import numpy as np
rng=np.random.default_rng(1)
def V(t,a,z0,N=20001):
    L=sum(a)/t*1.0001; zs=np.linspace(min(z0)-L,max(z0)+L,N); zs=(zs[:-1]+zs[1:])/2; h=(max(z0)-min(z0)+2*L)/(N-1)
    f=lambda r2: sum(ai/np.sqrt(r2+(zs-zi)**2+1e-300) for ai,zi in zip(a,z0))
    lo=np.zeros_like(zs); hi=np.full_like(zs,(sum(a)/t)**2*1.01); ok=f(lo)>t
    for _ in range(60):
        mid=(lo+hi)/2; g=f(mid)>t; lo=np.where(g,mid,lo); hi=np.where(g,hi,mid)
    return np.pi*np.sum(np.where(ok,lo,0))*h
worst=9
for trial in range(12):
    k=rng.integers(2,7); a=list(10**rng.uniform(-1.5,0,k)); z0=list(rng.uniform(-1,1,k)); 
    if trial%3==0: z0=list(np.linspace(-1,1,k)); a=[1.0/k]*k
    ts=np.logspace(-1,2.0,61); S=np.array([t**3*V(t,a,z0) for t in ts]); d=np.diff(np.log(S))/np.diff(np.log(ts))
    worst=min(worst,-d.max())
    print("k",k,"S(t->0)/S(t->inf): %.3f, predicted (sum a)^3/sum a^3 = %.3f ; max of d log S/d log t = %.2e"%(S[0]/S[-1],sum(a)**3/sum(x**3 for x in a),d.max()),flush=True)
