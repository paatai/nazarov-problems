# Curated by Paata Ivanisvili
# Tests of Lemma G and of (4.1), piece by piece, for constructor_A3.md (N121).  No proof uses this file.
# The point x of Case 1 is found by exact enumeration of the faces of conv P (critical points of the form B on aff P_J).
# J_v(K) and J_v(K cap C_j) are computed exactly for polytopes K: decomposition into simplices with apex 0; the pieces are given by half-spaces.
import numpy as np, itertools, sys, time
from math import factorial
from scipy.spatial import ConvexHull, HalfspaceIntersection
from scipy.optimize import linprog, brentq
from scipy.integrate import quad
def const(d):
    n=d-1; f=lambda h: quad(lambda a: np.cos(a)**(d-2)*(np.cos(a)-h),0,np.arccos(h),epsabs=1e-15,epsrel=1e-13)[0]*n*d-h**d
    h=brentq(f,1-0.95/d,1-1e-9,xtol=1e-15); S=np.sqrt(1-h*h); return h,d*h/(d+1),d*(1-h),(1/n-h**n*(1-S)/d)/(1-h)
def bil(kap,v): return np.eye(len(v))-kap*np.outer(v,v)
def lemmaG(P,v,kap):
    M=bil(kap,v); m=len(P); G=P@M@P.T
    for k in range(1,min(m,len(v)+1)+1):
        for J in itertools.combinations(range(m),k):
            J=list(J); A=np.block([[G[np.ix_(J,J)],-np.ones((k,1))],[np.ones((1,k)),np.zeros((1,1))]])
            if abs(np.linalg.det(A))<1e-12: continue
            lam=np.linalg.solve(A,np.r_[np.zeros(k),1])[:k]
            if lam.min()<=1e-10: continue
            x=lam@P[J]; b=x@M@x
            if b<-1e-9 and x@v<0 and (P@M@x>=b-1e-9).all(): return 1,J,lam,[P[j]-x for j in J]
    r=linprog(np.zeros(m),A_eq=np.vstack([P.T,np.ones(m)]),b_eq=np.r_[np.zeros(len(v)),1],bounds=[(0,None)]*m,method='highs')
    if r.status!=0: return None                      # 0 is not in conv P
    J=[j for j in range(m) if r.x[j]>1e-10 and P[j]@M@P[j]>1e-9]; return 2,J,r.x[J],[P[j] for j in J]
def properties(P,v,h,eps,kap,rng,case,J,lam,A):
    d=len(v); M=bil(kap,v); nn=[a@M@a for a in A]; N=[a/np.sqrt(q) for a,q in zip(A,nn)]; Q=P[J]; B=np.array(N)@M@Q.T
    assert min(nn)>0                                                                                           # (a)
    assert min([np.linalg.norm(N[i]-N[j]) for i in range(len(J)) for j in range(i)] or [1])>1e-9                 # (a)
    assert (B<=np.diag(B)[None,:]+1e-7).all() and np.diag(B).min()>0 and abs(lam@(np.array(A)@M@Q.T)).max()<1e-6   # (b)
    t=rng.uniform(h,1,400); W=rng.normal(size=(400,d)); W-=np.outer(W@v,v); W/=np.linalg.norm(W,axis=1)[:,None]; U=np.outer(t,v)+np.sqrt(1-t*t)[:,None]*W
    U[:200]=np.outer(np.full(200,h),v)+np.sqrt(1-h*h)*W[:200]
    BA=U@M@np.array(A).T; BP=U@M@Q.T; assert (BA@lam).min()>-1e-7 and (BP[BA>=1e-9]).min(initial=1)>-1e-7            # (c)
    assert (Q@v).min()>-eps and (Q@v).max()<1/np.sqrt(kap)                                                       # (d)
    c=(U@M@np.array(N).T).argmax(1); assert BP[np.arange(400),c].min()>-1e-7                                     # (4.2)
    c=(-Q@M@np.array(N).T).argmax(1); assert all(c[i]!=i for i in range(len(J)))                                # -p_j is not in C_j
    return N,M
def moments(X,v):
    d=X.shape[1]; H=ConvexHull(X); V=X[H.simplices]; det=np.abs(np.linalg.det(V))/factorial(d); return det.sum(),(det*(V@v).sum(1)/(d+1)).sum(),H
def piece(H,N,j,M,v,d):
    E=np.vstack([H.equations]+[np.r_[M@(N[i]-N[j])/np.linalg.norm(M@(N[i]-N[j])),0][None,:] for i in range(len(N)) if i!=j]); nr=np.linalg.norm(E[:,:-1],axis=1)
    r=linprog(np.r_[np.zeros(d),-1],A_ub=np.c_[E[:,:-1],nr],b_ub=-E[:,-1],bounds=[(None,None)]*d+[(0,None)],method='highs')
    if r.status!=0 or r.x[-1]<1e-8: return None
    I=HalfspaceIntersection(E,r.x[:-1]).intersections; return moments(I[np.isfinite(I).all(1)],v)[:2]
def body(P,v,eps,rng,mode):
    d=len(v); k=rng.integers(1,30)
    if mode==0: C=v+rng.uniform(0.02,1.2)*rng.normal(size=(k,d))*rng.choice([1,0.3],size=(1,d))
    else:                                            # thin body near the half-plane through p and v
        p=P[rng.integers(len(P))]; a=rng.uniform(-1,1,k); q=v-(v@p)*p; q/=np.linalg.norm(q); C=np.outer(np.cos(a),q)+np.outer(np.sin(a),p)+rng.uniform(0,.1)*rng.normal(size=(k,d))
    C/=np.linalg.norm(C,axis=1)[:,None]; return C[C@v>-eps*.9]
def contact(d,rng,kap,degenerate):
    if degenerate:                                   # x0 on the boundary of the cone, p_* = -x0/|x0| belongs to P, the other points lie in B(x0,.)=0
        v=np.eye(d)[-1]; x0=np.sqrt(kap-1)*np.eye(d)[0]-v; ps=-x0/np.linalg.norm(x0); nr=bil(kap,v)@x0; nr/=np.linalg.norm(nr); k=rng.integers(1,d+1)
        Y=rng.normal(size=(k,d)); Y-=np.outer(Y@nr,nr); Y/=np.linalg.norm(Y,axis=1)[:,None]; q=-(ps*rng.uniform(.05,1)+rng.dirichlet(np.ones(k))@Y*rng.uniform(0,1)); return v,np.vstack([ps,Y,q/np.linalg.norm(q)])
    v=rng.normal(size=d); v/=np.linalg.norm(v); k=rng.integers(2,d+3); P=rng.normal(size=(k,d)); P-=np.outer(P@v,v)*rng.choice([.3,.6,1,0]); P/=np.linalg.norm(P,axis=1)[:,None]
    if rng.random()<.7:                              # few contact points: the last one closes the configuration
        q=-(rng.dirichlet(np.ones(k-1))@P[:-1]) if k>2 else -P[0]
        if np.linalg.norm(q)>1e-6: P[-1]=q/np.linalg.norm(q)
    return v,P
def run(d,sets,bodies,seed,degenerate):
    rng=np.random.default_rng(seed); h,g,eps,kap=const(d); w=t=-9; pcs=nb=0; cnt={1:0,2:0}; num={}; e=0; done=0; t0=time.time()
    while done<sets:
        v,P=contact(d,rng,kap,degenerate)
        if (P@v).min()<=-eps: continue
        r=lemmaG(P,v,kap)
        if r is None: continue
        N,M=properties(P,v,h,eps,kap,rng,*r); done+=1; cnt[r[0]]+=1; num[len(N)]=num.get(len(N),0)+1
        for b in range(bodies):
            C=body(P,v,eps,rng,b%2)
            if len(C)==0: continue
            try:
                vol,mom,H=moments(np.vstack([P,C]),v)
                if vol<1e-7: continue
                ps=[piece(H,N,j,M,v,d) for j in range(len(N))]
            except Exception: continue
            ps=[p for p in ps if p is not None]; er=abs(sum(p[0] for p in ps)/vol-1)
            if er>1e-5: continue
            e=max(e,er); nb+=1; t=max(t,mom/vol-g); pcs+=len(ps); w=max([w]+[p[1]/p[0]-g for p in ps if p[0]>1e-6*vol])
    print('d %d%s: %d contact sets (Case 1: %d, Case 2: %d; number of pieces %s): (a)-(d), (4.2), -p_j not in C_j hold; %d bodies, %d pieces: largest <g,v>-gamma %.5f, largest height of the centroid of a piece minus gamma %.5f; volumes add up, error %.0e; %.0f s'
      %(d,' degenerate, p_* in P' if degenerate else '',done,cnt[1],cnt[2],dict(sorted(num.items())),nb,pcs,t,w,e,time.time()-t0),flush=True)
if __name__=='__main__':
    run(3,1500,4,1,False); run(3,400,2,2,True); run(4,600,2,3,False); run(4,200,2,4,True); run(5,150,1,5,False); run(5,60,1,6,True)
