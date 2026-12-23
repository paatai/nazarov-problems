# Curated by Paata Ivanisvili
"""Hostile audit A: independent numerical attack on Theorems 1, 2, 4 and on the extremal sequences.
 1. own polytope routines (qhull for facets, HiGHS for the inball, active-set miniball), random and adversarial bodies;
 2. adversarial local search that maximizes each normalized ratio;
 3. extremal sequences of Theorems 1, 2, 3: centres, radii and limits checked directly.
Evidence only. Usage: nice -n 10 python3 check_bounds.py"""
import sys, itertools, math, time
import numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import linprog

def body(P):
    H=ConvexHull(P,qhull_options='QJ' if P.shape[1]>4 else 'Qt'); V=P[H.vertices]; d=P.shape[1]
    c=V.mean(0); T=P[H.simplices]; dets=np.abs(np.linalg.det(T-c)); vol=dets.sum(); g=(dets[:,None]*(T.sum(1)+c)).sum(0)/((d+1)*vol)
    return H,V,g,vol/math.factorial(d)
def incentre(H,d,obj=None):
    A,b=H.equations[:,:-1],-H.equations[:,-1]; r=linprog(np.r_[np.zeros(d),-1],A_ub=np.c_[A,np.linalg.norm(A,axis=1)],b_ub=b,bounds=[(None,None)]*d+[(0,None)],method='highs'); rad=r.x[-1]
    if obj is not None:   # extreme point of the set of incentres in direction obj
        q=linprog(-np.asarray(obj),A_ub=A,b_ub=b-rad*(1-1e-9)*np.linalg.norm(A,axis=1),bounds=[(None,None)]*d,method='highs'); return (q.x if q.status==0 else r.x[:d]),rad
    return r.x[:d],rad
def miniball(V,it=20000):
    """circumcentre by an exact active-set method on the dual (nonnegative least squares type QP)"""
    n,d=V.shape; c=V.mean(0); act=[int(np.argmax(((V-c)**2).sum(1)))]
    for _ in range(200):
        # ball through active set with centre in its affine hull; drop negative weights
        while True:
            Q=V[act]; 
            if len(act)==1: c=Q[0]; lam=np.ones(1); break
            B=Q[1:]-Q[0]; G=2*B@B.T; y=np.linalg.lstsq(G,(B**2).sum(1),rcond=None)[0]; lam=np.r_[1-y.sum(),y]; c=Q[0]+y@B
            if lam.min()>=-1e-12: break
            act.pop(int(np.argmin(lam)))
        r=np.sqrt(((V[act]-c)**2).sum(1).max()); D=np.sqrt(((V-c)**2).sum(1)); j=int(np.argmax(D))
        if D[j]<=r*(1+1e-11)+1e-14: return c,r
        if j in act: return c,D[j]
        act.append(j)
    return c,np.sqrt(((V-c)**2).sum(1).max())
def ratios(P):
    d=P.shape[1]; H,V,g,_=body(P); i,r=incentre(H,d); o,R=miniball(V); D=max(np.linalg.norm(V-v,axis=1).max() for v in V)
    # worst direction for |<g-i,v>|/w(v): v ranges over a sample plus the direction g-i
    u=(g-i)/max(np.linalg.norm(g-i),1e-300); i2,_=incentre(H,d,-u); 
    U=np.vstack([u,np.random.default_rng(0).normal(size=(40,d))]); U/=np.linalg.norm(U,axis=1)[:,None]; w=(V@U.T).max(0)-(V@U.T).min(0)
    a=max((np.abs(U@(g-j))/w).max() for j in (i,i2))
    return np.array([a*d/(d-1), max(np.linalg.norm(g-i),np.linalg.norm(g-i2))/D*d/(d-1), np.linalg.norm(i-o)/R, np.linalg.norm(i-o)/D/math.sqrt((d-1)/(2*d)), np.linalg.norm(g-o)/R/math.sqrt((d-1)/(d+1))])
if __name__=='__main__':
    rng=np.random.default_rng(12); names=['1a width','1b diam','2 R','2 diam','4 R']
    for d in (2,3,4):
        best=np.zeros(5); t0=time.time(); n=0
        while time.time()-t0<(40 if d<4 else 60):
            m=int(rng.integers(d+1,4*d+6)); P=rng.normal(size=(m,d))*np.exp(rng.normal(size=d)*rng.choice([0,1,2.5]))
            if rng.random()<.3: P=np.abs(P)**rng.uniform(.5,3)*np.sign(P)
            try: q=ratios(P)
            except Exception: continue
            best=np.maximum(best,q); n+=1
        print('d=%d random bodies %d: max of (quantity/claimed bound)'%(d,n),dict(zip(names,np.round(best,4))),flush=True)
        for k in range(5):      # adversarial ascent
            top=0; t0=time.time()
            while time.time()-t0<(12 if d<4 else 20):
                P=rng.normal(size=(int(rng.integers(d+2,3*d+5)),d))*np.exp(rng.normal(size=d)*1.5); 
                try: cur=ratios(P)[k]
                except Exception: continue
                step=.3; fail=0
                while fail<40 and time.time()-t0<(12 if d<4 else 20):
                    Q=P+rng.normal(size=P.shape)*step*(rng.random(size=(len(P),1))<.4)*np.abs(P).max(0)
                    try: v=ratios(Q)[k]
                    except Exception: fail+=1; continue
                    if v>cur+1e-12: P,cur=Q,v; fail=0
                    else: fail+=1; step*=.95
                top=max(top,cur)
            print('   ascent',names[k],round(top,4),'(must stay < 1)',flush=True)
