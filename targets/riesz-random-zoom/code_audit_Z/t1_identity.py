# Curated by Paata Ivanisvili
# T1: identity (2.1) for random point masses, sums over triples of distinct points; no reflectionless property, so the first brace stays.
import numpy as np
rng=np.random.default_rng(5)
def W(x):
    r=np.linalg.norm(x,axis=-1); return np.clip(2-r,0,1)**2*(3-2*np.clip(2-r,0,1))
for d,s,kap in ((4,2.05,1.8),(5,3.1,1.6),(6,2.2,1.55),(4,2.3,1.3)):
    N=14; X=rng.normal(size=(N,d))*2.6/d**.5; m=rng.random(N); w=W(X); sp=s+kap; a=1-kap/2
    K=lambda v,t: v*np.linalg.norm(v)**(-t-1)
    tot=first=0.; P=np.zeros(N); L=np.zeros(N); rhs=0.
    for x in range(N):
        for y in range(N):
            for z in range(N):
                if len({x,y,z})<3: continue
                p,q,r=(np.linalg.norm(X[i]-X[j]) for i,j in ((x,y),(x,z),(y,z)))
                b1=.5*(K(X[y]-X[x],s) @ K(X[y]-X[z],sp)+K(X[z]-X[x],s) @ K(X[z]-X[y],sp))
                b2=a/(2*(sp-1))*((r**(1-sp)-q**(1-sp))*p**(-s-1)+(r**(1-sp)-p**(1-sp))*q**(-s-1))
                c=m[x]*m[y]*m[z]*w[y]*w[z]
                tot+=c*(b1+b2); first+=c*b1
                rhs+=a/(sp-1)*m[x]*m[y]*m[z]*w[z]*r**(1-sp)*(w[y]-w[x])*p**(-s-1)
    print(f"d={d} s={s} kappa={kap}: sum Q = {tot:.10f}, first brace + right side = {first+rhs:.10f}, difference {tot-first-rhs:.1e}")
