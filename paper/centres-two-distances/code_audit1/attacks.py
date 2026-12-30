# Curated by Paata Ivanisvili
# Paper audit 1 of centres-two-distances: small random attacks (evidence only).
import numpy as np, itertools
from scipy.spatial import ConvexHull
rng=np.random.default_rng(1)
# (a) Lemma 2.5: one set I with 1/|v_I| <= S_d and max(l_I,1-l_I)/|v_I| <= T_d
def ST(d): return ((4*d)**.5,(d+1)**.5) if d%2 else (2*(d+1)/(d+2)**.5,(d+3)**.5)
worst=0
for d in range(2,8):
    S,T=ST(d); w=0
    for t in range(400):
        n=rng.integers(2,d+2)
        if t%4==0: X=np.linalg.svd(np.eye(n)-1/n)[0][:,:n-1]; U=X/np.linalg.norm(X,axis=1)[:,None]; l=np.ones(n)/n        # regular simplex
        else:
            U=rng.normal(size=(n,n-1)); U/=np.linalg.norm(U,axis=1)[:,None]; l=np.linalg.svd(U.T)[2][-1]; U=U*np.sign(l)[:,None]; l=abs(l)/abs(l).sum()
            if np.linalg.norm(l @ U)>1e-9: continue
        best=9e9
        for k in range(1,n):
            for I in itertools.combinations(range(n),k):
                I=list(I); v=np.linalg.norm(l[I] @ U[I])
                if v>1e-12: best=min(best,max(1/v/S,max(l[I].sum(),1-l[I].sum())/v/T))
        w=max(w,best)
    print('Lemma 2.5, d=%d: largest min over I of max(ratio S, ratio T) = %.6f'%(d,w))
# (b) formula (3.2): b is the m-weighted mean of the b_u ; (c) Lemma 3.1 ; (d) upper bound of Theorem 2
def hull(P): H=ConvexHull(P); tri=P[H.simplices]; N=H.equations[:,:3]; A=.5*np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1); return tri,N,A
eb=0; mn=9; mx=0
for t in range(60):
    P=rng.normal(size=(rng.integers(5,14),3))*np.array([1,1,rng.choice([1,.2,.02])]); tri,N,A=hull(P); cen=tri.mean(1); b=(A[:,None]*cen).sum(0)/A.sum()
    u=rng.normal(size=(200000,3)); u/=np.linalg.norm(u,axis=1)[:,None]; W=abs(u @ N.T)*A                                  # int f |<nu,u>| dS for f=x : sum over facets
    bb=(W @ cen).sum(0)/W.sum(); eb=max(eb,np.linalg.norm(bb-b)/np.ptp(P,axis=0).max())
    lam=rng.random((3,len(P))); lam/=lam.sum(1)[:,None]; p=lam @ P; g=rng.normal(size=(3,3)); s0=-(P @ g.T).min(0)+rng.random(3)*.1                     # c_j = <g_j,x>+s_j >= 0 on K
    tot=0
    for j in range(3):
        cj=cen @ g[j]+s0[j]; gt=g[j]-(N @ g[j])[:,None]*N; tot+=(A*(2*cj+(gt*(cen-p[j])).sum(1))).sum()
    mn=min(mn,tot/A.sum())
print('formula (3.2), d=3: largest relative error (Monte Carlo) %.4f ; Lemma 3.1: smallest mean of div Y %.4f (>=0)'%(eb,mn))
# (e) the pointwise inequality (5.6) without the error terms (h=0, a_*=0, t>=0)
t=np.linspace(0,60,600001); G=np.where(t<=.25,4,np.where(t<=11,1/np.maximum(t,1e-9),np.maximum(22-t,0)/121)); m=9
for k in np.linspace(1/6,2,200): m=min(m,(G*(t+1)+k*t-1-2*k**.5).min())
print('(5.6) with h=0: smallest left side minus right side %.2e'%m)
