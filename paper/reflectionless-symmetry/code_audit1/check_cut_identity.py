# Curated by Paata Ivanisvili
# Test for Lemma 3.3 and Theorem 1.1 of paper/reflectionless-symmetry (paper audit 1).
# d = 3: sphere kernels in closed form; lambda-equilibria of N spheres; cut identity; limit N -> infinity
import numpy as np
from scipy.optimize import minimize, root
def U(r,t,s): return ((r+t)**(3-s)-abs(r-t)**(3-s))/(2*r*t*(3-s))
def dU(r,t,s): # d/dr U
    a=((r+t)**(2-s)-np.sign(r-t)*abs(r-t)**(2-s))/(2*r*t); return a-U(r,t,s)/r
def P(r,t,s): return -r*dU(r,t,s)/(s-1)
def solve(w,s,lam=1.0):
    n=len(w); w=np.array(w,float)
    def res(z):
        r=np.exp(z); f=np.zeros(n)
        for i in range(n):
            f[i]=w[i]*w[i]*0.5*(2*r[i])**(1-s)*2/(3-s)  # self: P(r,r)=U(r,r)/2, pair i=i gives w^2 U/2
            for j in range(n):
                if j!=i: f[i]+=w[i]*w[j]*P(r[i],r[j],s)
            f[i]-=lam*w[i]*r[i]**2
        return f/w
    z=np.log((np.cumsum(w)/lam)**(1/(s+1)))
    # damped Newton with ordering
    for it in range(400):
        f=res(z); J=np.zeros((n,n)); h=1e-7
        for k in range(n):
            zz=z.copy(); zz[k]+=h; J[:,k]=(res(zz)-f)/h
        dz=np.linalg.solve(J,-f); a=1.0
        while a>1e-8 and (np.any(np.diff(z+a*dz)<=0) or np.linalg.norm(res(z+a*dz))>np.linalg.norm(f)*(1-1e-4*a)): a/=2
        z=z+a*dz
        if np.linalg.norm(dz)<1e-12: break
    return np.exp(z),np.abs(res(z)).max()
for s in (2.2,2.5,2.8):
    rng=np.random.default_rng(1)
    w=np.exp(rng.normal(size=12)*0.8)
    r,err=solve(w,s)
    out=[]
    for k in range(1,12):
        E=0.5*sum(w[i]*w[j]*(U(r[i],r[j],s) if i!=j else (2*r[i])**(1-s)*2/(3-s)) for i in range(k) for j in range(k))
        Pi=sum(w[i]*w[j]*abs(P(r[i],r[j],s)) for i in range(k) for j in range(k,12))
        out.append(abs(Pi+sum(w[:k]*r[:k]**2)-E)/E)
    print('s',s,'residual',err,'cut identity, max rel error',max(out))
    # limit: first ratios for equal masses, N growing
    print('  ratios r1/r0, r2/r1, r5/r4 for equal masses:',[tuple(np.round([q[1]/q[0],q[2]/q[1],q[5]/q[4]],6)) for q in (solve(np.ones(N),s)[0] for N in (10,20,40,80))])
    # geometric masses: ratio of the radii
    q=2.0; w=q**np.arange(-12,13.0); r,err=solve(w,s); print('  geometric masses q=2: ratios of radii near the middle',np.round(r[8:15]/r[7:14],7))
