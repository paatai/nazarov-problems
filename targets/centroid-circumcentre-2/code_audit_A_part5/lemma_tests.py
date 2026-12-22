# Curated by Paata Ivanisvili
# Tests of Lemmas 7-10 of constructor_A_part5.md (N121), d=2,3, with exact values of V = (mean width)/gamma_d.  No proof uses this file.
import numpy as np
from math import factorial
from scipy.spatial import ConvexHull
rng=np.random.default_rng(8)
def V(X):            # exact: V is the first intrinsic volume. d=2: half of the perimeter; d=3: sum over the edges of length*(exterior angle)/(2 pi); a segment has V = length
    d=X.shape[1]; c=X-X.mean(0); U,sv,Vt=np.linalg.svd(c,full_matrices=False); k=int((sv>1e-9*sv[0]).sum()); Y=c@Vt[:k].T
    if k==1: return np.ptp(Y[:,0])
    H=ConvexHull(Y)
    if k==2: return H.area/2
    E={}
    for f_,e in zip(H.simplices,H.equations):
        for i in range(3): E.setdefault(tuple(sorted(np.delete(f_,i))),[]).append(e[:3])
    return sum(np.linalg.norm(Y[i]-Y[j])*np.arccos(np.clip(n1@n2,-1,1)) for (i,j),(n1,n2) in E.items())/(2*np.pi)
f=lambda e,x: np.sqrt(np.maximum(2*(1-e)*x+e*e,0))-x-e
m={'7':9,'8i':9,'8ii':9,'9':9,'10':9,'10s':9,'thm':9}; cnt={k:0 for k in m}
for t in range(40000):
    d=rng.integers(2,4); k=rng.integers(2,d+3); P=rng.normal(size=(k,d))*np.r_[1,10**-rng.uniform(0,1.5,size=d-1)]; P/=np.linalg.norm(P,axis=1)[:,None]; l=rng.dirichlet(np.ones(k-1)) if k>2 else np.ones(1); q=-(l@P[:-1]); r=np.linalg.norm(q)
    if r<1e-6: continue
    P[-1]=q/r; l=np.r_[l,r]; l/=l.sum(); N=(l[:,None]*P).T@P; ev,E=np.linalg.eigh(N); e=1-ev[-1]; p=E[:,-1]; VQ=V(P); m['7']=min(m['7'],VQ-2); cnt['7']+=1
    if e>=.12: m['8i']=min(m['8i'],VQ-2.112); cnt['8i']+=1
    if e<=.25: m['8ii']=min(m['8ii'],VQ-2-.5*min(f(e,e/(1+e)),f(e,1))); cnt['8ii']+=1
    # a body with these contact points; needles with a thick end give |g| close to (d-1)/(d+1)
    ax=P[rng.integers(k)]; C=ax*rng.uniform(.8,1)+10**-rng.uniform(.3,2)*rng.normal(size=(rng.integers(d,12),d)); C/=np.maximum(np.linalg.norm(C,axis=1),1)[:,None]; X=np.vstack([P,C])
    try: H=ConvexHull(X)
    except Exception: continue
    c0=X.mean(0); det=np.abs(np.linalg.det(X[H.simplices]-c0)); g=(det[:,None]*(X[H.simplices].sum(1)+c0)/(d+1)).sum(0)/det.sum(); n=np.linalg.norm(g)
    if n<1e-3 or det.sum()<1e-10: continue
    v=g/n; G=(d+1)*n/(d-1); s=abs(p@v); a=1-e; p=p*np.sign(p@v+1e-300); Sg=np.linalg.norm(a*p-G*v)+np.linalg.norm(a*p+G*v); m['9']=min(m['9'],V(X)-(a*(1+1/d)+(d-1)/(2*d)*Sg)); cnt['9']+=1
    ss=(d+1-(d-1)*G*G)/(2*G); m['10']=min(m['10'],(P@v).min()+ss); cnt['10']+=1
    if d==3: m['thm']=min(m['thm'],V(X)-2*G); cnt['thm']+=1
    if G>1: y=G-1; m['10s']=min(m['10s'],np.sqrt(max(1-s,0))-(np.sqrt((d-1)*y)-np.sqrt(max(e,0)))); cnt['10s']+=1
print('smallest differences (left side minus lower bound), must be >= 0 up to rounding errors:'); print({k:(float('%.2e'%v),cnt[k]) for k,v in m.items()})
