# Curated by Paata Ivanisvili
# c(L) for constant-drift chains, p = 4, C = 0: exactly L levels kept, quotient divided by the lowest kept level, minimum over q and M
import numpy as np, time
from chain import run
def lam(q,M,k): return q+1-2*q**.5*np.cos(k*np.pi/(M+1))
for L,Ms in ((7,(9,12,16,22,30)),(15,(20,26,34,44,60)),(29,(40,52,66,84,110)),(57,(84,110,140,175))):
    t=time.time(); best=(9,); res={}
    for M in Ms:
        for q in (3.,5.,8.,13.,20.,32.):
            k=M-L+1; D=(lam(q,M,k)+lam(q,M,k-1))/2; v,n=run(q,M,D,0.,starts=4); assert n==L; best=min(best,(v*D/lam(q,M,k),q,M)); res[(q,M)]=v*D/lam(q,M,k)
    print("L=%d: min quotient %.3f at q=%g, M=%d (text .660 .573 .491 for L=15 29 57); 1.08+.058(log L)^2 gives %.3f  [%.0f s]"%((L,)+best+(1/(1.08+.058*np.log(L)**2),time.time()-t)),flush=True)
# exact check of one minimiser: rational arithmetic is replaced by 200 digits; the kept function is projected again and the quotient recomputed from scratch
from mpmath import mp, mpf, sqrt, sin, cos, pi
from scipy.optimize import minimize
import chain
def verify(q,M,L):
    mp.dps=200; k0=M-L+1; Q=mpf(q); lv=[Q+1-2*sqrt(Q)*cos(k*pi/(M+1)) for k in range(k0,M+1)]
    e=[[Q**(-mpf(j)/2)*(sin((j+1)*k*pi/(M+1))-sin(j*k*pi/(M+1))/sqrt(Q)) for j in range(M+1)] for k in range(k0,M+1)]
    # basis scaled for the L^4 problem: h_j = q^{j/4} f_j; orthonormalise in h-coordinates
    B=[[a*Q**(mpf(j)/4) for j,a in enumerate(v)] for v in e]; O=[]; 
    for v in B:
        for _ in range(2):
            for u in O: t=mp.fdot(u,v); v=[a-t*b for a,b in zip(v,u)]
        n=sqrt(mp.fdot(v,v)); O.append([a/n for a in v])
    O=np.array([[float(a) for a in v] for v in O]); a=q**.25
    def g(c): h=c @ O; g1=h[1:]; b=h[:-1]*a; return ((g1**3-b**3)*(g1-b)).sum()/(h**4).sum()/float(lv[0])
    best=9
    for t in range(12): o=minimize(g,np.random.default_rng(t).normal(size=L),method='BFGS',options=dict(maxiter=3000)); best=min(best,o.fun)
    return best
print("verification with an explicit basis of the kept levels: L=15 q=13 M=34: %.3f"%verify(13.,34,15),flush=True)
rng=np.random.default_rng(0); x=rng.normal(size=10**6)*10.**rng.uniform(-3,3,10**6); y=np.where(rng.random(10**6)<.5,rng.normal(size=10**6)*10.**rng.uniform(-3,3,10**6),x*(1+10.**rng.uniform(-3,0,10**6)*rng.choice([1,-1],10**6))); p=rng.uniform(2,12,10**6)
A=(np.sign(x)*abs(x)**(p-1)-np.sign(y)*abs(y)**(p-1))*(x-y); B=(np.sign(x)*abs(x)**(p/2)-np.sign(y)*abs(y)**(p/2))**2
print("two-point inequality: max of (phi-phi)(x-y)/(psi-psi)^2 = %.6f (claimed <= 2); max of the inverse * 4(p-1)/p^2 = %.4f"%(np.nanmax(A/B),np.nanmax(B/A*4*(p-1)/p**2)))
