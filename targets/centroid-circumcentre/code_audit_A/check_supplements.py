# Curated by Paata Ivanisvili
"""Hostile audit A: tests for the auditor's supplements.
 S1: |<g-o,v>| < ((d-1)/d) w_K(v) for all K, v (adversarial search over bodies and directions), and the sequence of trapezoids;
 S2: mean width >= 2 gamma_d R (d = 2: perimeter >= 4R), tested on polygons and on polytopes in R^3 (edge formula);
 S3: directional width for the pair (incentre, circumcentre): constant 1 for d >= 3 (explicit sequence), search in the plane.
Evidence only. Usage: nice -n 10 python3 check_supplements.py"""
import math, time, numpy as np
from scipy.spatial import ConvexHull
from check_bounds import body, incentre, miniball
rng=np.random.default_rng(9)
def best_dir(a,V):
    """max over unit v of <a,v>/w_K(v): 1/min{w_K(v): <a,v>=1}; for polytopes solve the LP min w s.t. |<x-y,v>|<=w, <a,v>=1"""
    from scipy.optimize import linprog
    d=V.shape[1]; # w_K(v)=min p+q with <x,v><=p, -<x,v><=q
    A=np.vstack([np.c_[V,-np.ones(len(V)),np.zeros(len(V))],np.c_[-V,np.zeros(len(V)),-np.ones(len(V))]]); r=linprog(np.r_[np.zeros(d),1,1],A_ub=A,b_ub=np.zeros(len(A)),A_eq=[np.r_[a,0,0]],b_eq=[1],bounds=[(None,None)]*(d+2),method='highs')
    return 1/r.fun if r.status==0 and r.fun>0 else 0
def ratio(P,pair):
    d=P.shape[1]; H,V,g,_=body(P); o,R=miniball(V); a=(g-o) if pair=='go' else incentre(H,d)[0]-o
    return best_dir(a,V) if np.linalg.norm(a)>1e-9 else 0
def ascend(d,pair,T):
    top=0; t0=time.time(); n=0
    while time.time()-t0<T:
        k=int(rng.integers(d+2,3*d+6)); P=rng.normal(size=(k,d))*np.exp(rng.normal(size=d)*rng.choice([.3,1,2]))
        if rng.random()<.5: P[0]=np.r_[1,np.zeros(d-1)]; P[1]=-P[0]; P[2:]*=.5/np.linalg.norm(P[2:],axis=1).max(); P[2:,-1]=np.abs(P[2:,-1])*rng.choice([.1,.5,1.]); 
        try: cur=ratio(P,pair)
        except Exception: continue
        st=.3; f=0
        while f<50 and time.time()-t0<T:
            Q=P+rng.normal(size=P.shape)*st*(rng.random(size=(k,1))<.4)*np.abs(P).max(0)
            try: v=ratio(Q,pair)
            except Exception: f+=1; continue
            n+=1
            if v>cur: P,cur=Q,v; f=0
            else: f+=1; st*=.95
        top=max(top,cur)
    return top,n
for d in (2,3,4):
    t,n=ascend(d,'go',60); print('S1 d=%d: best <g-o,v>/w = %.5f, claimed bound (d-1)/d = %.5f, evaluations %d'%(d,t,(d-1)/d,n),'' if t<(d-1)/d+1e-9 else 'VIOLATION',flush=True)
from mpmath import quad, mpf, sqrt
for d in (2,3,4,10):
    out=[]
    for H in (mpf('.5'),mpf('.1'),mpf('.01')):
        s=sqrt(1-H*H); L=lambda y:2*(1-(1-s)*y/H); out.append(float(quad(lambda y:y**(d-1)*L(y),[0,H])/quad(lambda y:y**(d-2)*L(y),[0,H])/H))
    print('S1 sharpness d=%d: trapezoid heights H=.5,.1,.01 give'%d,[round(x,5) for x in out],'->',round((d-1)/d,5))
m=9
for _ in range(4000):
    P=rng.normal(size=(int(rng.integers(3,12)),2))*np.exp(rng.normal(size=2)*rng.choice([.3,1.5])); H=ConvexHull(P); _,R=miniball(P[H.vertices]); m=min(m,H.area/(4*R))
print('S2 d=2: min perimeter/(4R) =',round(m,5),'(must be >= 1)')
m=9
for _ in range(1500):   # mean width in R^3 = (1/(4 pi)) sum over edges of length*(exterior angle)
    P=rng.normal(size=(int(rng.integers(4,12)),3))*np.exp(rng.normal(size=3)*rng.choice([.3,1.5])); H=ConvexHull(P); tot=0
    for i,s in enumerate(H.simplices):
        for k in range(3):
            j=H.neighbors[i][k]
            if j>i: e=[s[q] for q in range(3) if q!=k]; tot+=np.linalg.norm(P[e[0]]-P[e[1]])*math.acos(max(-1,min(1,H.equations[i][:3]@H.equations[j][:3])))
    _,R=miniball(P[H.vertices]); m=min(m,tot/(4*math.pi)/(2*.5*R))
print('S2 d=3: min meanwidth/(2 gamma_3 R) =',round(m,5),'(gamma_3=1/2; must be >= 1)')
t,n=ascend(2,'io',90); print('S3 plane: best <i-o,v>/w =',round(t,5),'evaluations',n,flush=True)
for eps in (.2,.05,.01): print('S3 d>=3, eps=%.2f: <i-o,e2>/w = %.4f'%(eps,(1-eps)/(1-eps+eps**2)))
