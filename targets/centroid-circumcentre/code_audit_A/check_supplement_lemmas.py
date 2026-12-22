# Curated by Paata Ivanisvili
"""Hostile audit A: direct tests of the two lemmas behind the auditor's supplements, of the repair of the claim on Lead 6,
and an independent evaluation of Xi_3(0.59). Evidence only (the proofs are in the report).
 T1 (plane): for every incentre i, inradius r, circumcentre o, unit v:  <i-o,v> - r <= h_K(-v) + <o,v>  (Lemma S3).
 T2 (d = 2,3,4): with contact points p_j, weights lambda_j, M = sum lambda_j p_j p_j^T, o = 0, R = 1:
      d<g,v> <= (d-1)h_K(v) + <Mg,v>   and   <Mg,v> <= 2|g|ab/(a+b),  a = h_K(-v), b = h_K(v).
 T3: sup_h |g(L_h)| < c_d, limits h->0 and h->1, d = 3,...,30.
Usage: nice -n 10 python3 check_supplement_lemmas.py"""
import math, numpy as np
from scipy.optimize import nnls
from mpmath import mp, mpf, quad, sqrt, findroot, gamma
from check_bounds import body, incentre, miniball
mp.dps=25; rng=np.random.default_rng(77)
def sample(d):
    k=int(rng.integers(d+2,3*d+7)); P=rng.normal(size=(k,d))*np.exp(rng.normal(size=d)*rng.choice([.3,1,2]))
    if rng.random()<.5:
        P[0]=np.r_[1,np.zeros(d-1)]; P[1]=-P[0]; P[2:]*=rng.uniform(.2,.98)/np.linalg.norm(P[2:],axis=1).max(); P[2:,-1]=np.abs(P[2:,-1])*rng.choice([.02,.2,1.])
    return P
w=-9; n=0
for _ in range(4000):
    try: H,V,g,_v=body(sample(2)); i,r=incentre(H,2); o,R=miniball(V)
    except Exception: continue
    for t in np.r_[rng.uniform(0,2*math.pi,20),math.pi/2,-math.pi/2]:
        v=np.array([math.cos(t),math.sin(t)]); w=max(w,((i-o)@v-r-((o-V)@v).max())/R); n+=1
print('T1 plane: max of (<i-o,v> - r - a)/R =',f'{w:.2e}','tests',n,'(must be <= 0 up to rounding)',flush=True)
for d in (2,3,4):
    e1=e2=-9; n=0
    for _ in range(2500):
        try: H,V,g,_v=body(sample(d)); o,R=miniball(V)
        except Exception: continue
        X=(V-o)/R; G=(g-o)/R; c=X[np.linalg.norm(X,axis=1)>1-1e-9]
        lam,res=nnls(np.vstack([c.T,np.ones(len(c))]),np.r_[np.zeros(d),1])
        if res>1e-8: continue
        M=(c.T*lam)@c
        for _k in range(12):
            v=rng.normal(size=d); v=v/np.linalg.norm(v)
            if _k==0 and np.linalg.norm(G)>1e-9: v=G/np.linalg.norm(G)
            if _k==1: v=np.eye(d)[-1]
            b=(X@v).max(); a=(-X@v).max(); e1=max(e1,d*(G@v)-(d-1)*b-(M@G)@v); e2=max(e2,(M@G)@v-2*np.linalg.norm(G)*a*b/(a+b)); n+=1
    print('T2 d=%d: max(d<g,v>-(d-1)b-<Mg,v>) = %.2e, max(<Mg,v>-2|g|ab/(a+b)) = %.2e, tests %d'%(d,e1,e2,n),flush=True)
def Xi(d,g):
    h=(d+1)*g/mpf(d); return quad(lambda t:(t-g)*t**(d-2)*sqrt(1-t*t),[h,(1+h)/2,1])-h**d/((d-1)*d*(d+1))
def cd(d):
    lo,hi=(mpf(d)-mpf('.9'))/(d+1),mpf(d)/(d+1)
    for _ in range(60):
        m=(lo+hi)/2; lo,hi=(m,hi) if Xi(d,m)>0 else (lo,m)
    return lo
print('Xi_3(0.59) =',mp.nstr(Xi(3,mpf('.59')),8),' c_3 =',mp.nstr(cd(3),10))
kap=lambda n:mp.pi**(mpf(n)/2)/gamma(mpf(n)/2+1)
def gL(d,h):
    r=sqrt(1-h*h); A=lambda s:kap(d-1)*(s*r)**(d-1)+2*(1-s)*kap(d-2)*(s*r)**(d-2); B=lambda t:kap(d-1)*(1-t*t)**(mpf(d-1)/2)
    return (quad(lambda s:h*h*s*A(s),[0,1])+quad(lambda t:t*B(t),[h,1]))/(quad(lambda s:h*A(s),[0,1])+quad(B,[h,1]))
for d in (3,4,5,6,8,10,15,20,30):
    c=cd(d); hs=[mpf(k)/60 for k in range(1,60)]+[1-mpf(10)**(-k) for k in (2,3,4,6)]; v=[gL(d,h) for h in hs]
    print('T3 d=%d: max_h |g(L_h)| = %s < c_d = %s; h->0: %s (half ball), h=1-1e-6: %s, limit (d-1)/(d+1) = %s'%(d,mp.nstr(max(v),7),mp.nstr(c,7),mp.nstr(v[0],6),mp.nstr(v[-1],6),mp.nstr(mpf(d-1)/(d+1),6)),'OK' if max(v)<c else 'VIOLATION',flush=True)
