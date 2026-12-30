# Curated by Paata Ivanisvili
# Paper audit 1: inequality (4.2) in Gauss space (n = 1, 2) and its analogue on small cubes, random d-tails and hill climbing, q = 1.5, 3, 5 (p = 3, 6, 10).
# Quotient = E g^{q-1} P_T|grad f|^2 / (d (1-e^{-2T})^{1/l} E g^q) with the best l >= 1; (4.2) says: >= 1/(1+2(1+l)Lambda).
import numpy as np, math
from numpy.polynomial import hermite_e as He
rng=np.random.default_rng(7)
Tset=(.003,.01,.03,.1,.3,1.,2.)
def climb(val,dim,steps,starts):
    best=9e9
    for s in range(starts):
        c=rng.normal(size=dim); c/=np.linalg.norm(c); v=val(c); h=.7
        for k in range(steps):
            e=c+h*rng.normal(size=dim)/math.sqrt(dim); e/=np.linalg.norm(e); w=val(e)
            if w<v: c,v=e,w; h=min(1.,h*1.3)
            else: h=max(1e-3,h*.97)
        best=min(best,v)
    return best
# Gauss space, n = 1: degrees d..D
M=70; X,W=He.hermegauss(M); W=W/W.sum()
def gauss1(d,D,q,T):
    e=math.exp(-T); sg=math.sqrt(1-e*e); Y=e*X[:,None]+sg*X[None,:]
    k=np.arange(d,D+1); V=np.array([He.hermeval(Y,[0]*j+[1])/math.sqrt(math.factorial(j)) for j in k]); dV=np.array([j*He.hermeval(Y,[0]*(j-1)+[1])/math.sqrt(math.factorial(j)) for j in k])
    def val(c):
        f=np.tensordot(c,V,1); df=np.tensordot(c,dV,1); g=(f*f) @ W; return (g**(q-1)*((df*df) @ W)) @ W/(d*(g**q) @ W)
    return climb(val,len(k),400,3)
def cube(n,d,q,T):
    m=1<<n; H=np.array([[1.]])
    for _ in range(n): H=np.block([[H,H],[H,-H]])
    lev=np.array([bin(i).count('1') for i in range(m)]); idx=np.where(lev>=d)[0]; B=H[:,idx]; PT=(H*np.exp(-T*lev)) @ H/m
    fl=[np.array([x^(1<<i) for x in range(m)]) for i in range(n)]
    def val(c):
        f=B @ c; G=sum((f-f[j])**2 for j in fl)/4; g=PT @ (f*f); return (g**(q-1)*(PT @ G)).mean()/(d*(g**q).mean())
    return climb(val,len(idx),700,3)
print('quotient without the factor (1-e^{-2T})^{1/l}; T =',Tset)
for q in (1.5,3.,5.):
    for d,D in ((1,8),(3,10),(6,14)): print('Gauss n=1 q=%.1f d=%d:'%(q,d),' '.join('%.3f'%gauss1(d,D,q,T) for T in Tset),flush=True)
for q in (1.5,3.,5.):
    for n,d in ((5,1),(5,2),(5,3),(6,2)): print('cube n=%d q=%.1f d=%d:'%(n,q,d),' '.join('%.3f'%cube(n,d,q,T) for T in Tset),flush=True)
