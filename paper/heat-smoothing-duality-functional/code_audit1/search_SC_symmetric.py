# Curated by Paata Ivanisvili
# search for a counterexample to (1.5) among symmetric functions f(x)=g(k), k = number of minus signs, f in T_d
import numpy as np, sys
from math import comb
from scipy.optimize import minimize
def kraw(n):
    K=np.zeros((n+1,n+1))
    for j in range(n+1):
        for k in range(n+1): K[j,k]=sum((-1)**i*comb(k,i)*comb(n-k,j-i) for i in range(j+1))
    return K
def run(n,d,p,starts,rng):
    al=1-2/p; w=np.array([comb(n,k)/2**n for k in range(n+1)]); K=kraw(n)/np.sqrt([[comb(n,j)] for j in range(n+1)])
    B=K[d:]; e=np.array([w[k]*(n-k)/2 for k in range(n)])
    def Q(a):
        f=a @ B; s=np.sign(f); r=np.abs(f)**(p/2); R=s*r
        D=np.diff(R); A=np.diff(r); num=(e*(D*D+al*A*A)).sum(); den=(w*r*r).sum()
        gR=np.zeros(n+1); gR[1:]+=2*e*D; gR[:-1]-=2*e*D; gA=np.zeros(n+1); gA[1:]+=2*al*e*A; gA[:-1]-=2*al*e*A
        q=num/den; g=(gR+gA*s-2*q*w*R)/den*(p/2)*np.abs(f)**(p/2-1); return q/d, (B @ g)/d
    best=(9,None)
    for _ in range(starts):
        a=rng.normal(size=n+1-d)*np.exp(-rng.uniform(0,1.5)*np.arange(n+1-d))
        r=minimize(Q,a,jac=True,method="L-BFGS-B",options=dict(maxiter=3000))
        if r.fun<best[0]: best=(r.fun,r.x/np.linalg.norm(r.x))
    return best
rng=np.random.default_rng(1)
for p in (3,4,6,10):
    for n,d in ((6,2),(10,2),(10,5),(20,2),(20,5),(20,10),(40,3),(40,10),(40,20)):
        q,x=run(n,d,p,40,rng); print("p=%g n=%d d=%d min quotient/d = %.6f  leading coefficients %s"%(p,n,d,q,np.round(x[:5],3)),flush=True)
