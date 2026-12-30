# Curated by Paata Ivanisvili
# Mean number L_n of sign changes of T(cos t f + sin t f'), n even, on an antipodally symmetric triangulation.
# Checks the numbers quoted after Theorem 1.4 and L_n = (2 pi)^{1/2} p(0), p = density of the level l* of the sign change.
import os
os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np, sys, math
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def icosphere(k):
    p=(1+5**.5)/2
    V=[(-1,p,0),(1,p,0),(-1,-p,0),(1,-p,0),(0,-1,p),(0,1,p),(0,-1,-p),(0,1,-p),(p,0,-1),(p,0,1),(-p,0,-1),(-p,0,1)]
    F=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    V=[tuple(np.array(v)/np.linalg.norm(v)) for v in V]
    for _ in range(k):
        mid={}; G=[]
        def m(a,b):
            key=(min(a,b),max(a,b))
            if key not in mid:
                w=np.array(V[a])+np.array(V[b]); V.append(tuple(w/np.linalg.norm(w))); mid[key]=len(V)-1
            return mid[key]
        for a,b,c in F:
            x,y,z=m(a,b),m(b,c),m(c,a); G+=[(a,x,z),(b,y,x),(c,z,y),(x,y,z)]
        F=G
    return np.array(V),np.array(F)
def basis(n,X):
    ct=X[:,2]; st=np.sqrt(np.maximum(0,1-ct**2)); ph=np.arctan2(X[:,1],X[:,0]); B=[]
    for m in range(n+1):
        q=np.ones_like(ct)
        for j in range(1,m+1): q=q*st*math.sqrt((2*j-1)/(2*j))     # normalized P_m^m
        a,b=np.zeros_like(ct),q
        for l in range(m+1,n+1):
            c=((2*l-1)*ct*b-math.sqrt((l-1)**2-m*m)*a)/math.sqrt(l*l-m*m); a,b=b,c
        if m==0: B.append(b)
        else: B+= [math.sqrt(2)*b*np.cos(m*ph),math.sqrt(2)*b*np.sin(m*ph)]
    return np.array(B)
def main(n,k,K,S,seed):
    X,F=icosphere(k); B=basis(n,X); nv=len(X)
    assert abs((B**2).sum(0)-1).max()<1e-9
    anti=np.empty(nv,int); key={tuple(np.round(x,7)+0.0):i for i,x in enumerate(X)}
    for i,x in enumerate(X): anti[i]=key[tuple(np.round(-x,7)+0.0)]
    E=np.unique(np.sort(np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1),axis=0); I,J=E.T
    def T(g):
        s=g>0; keep=s[I]==s[J]
        _,lab=connected_components(coo_matrix((np.ones(keep.sum(),dtype=np.int8),(I[keep],J[keep])),shape=(nv,nv)),directed=False)
        w=np.nonzero(lab==lab[anti])[0]
        assert len(w)>0 and len(set(s[w]))==1        # exactly one sign has a non-contractible loop
        return 1 if s[w[0]] else -1
    rng=np.random.default_rng(seed); ch=[]; lev=[]
    ts=np.linspace(0,np.pi,K+1)
    for _ in range(S):
        f=rng.standard_normal(2*n+1) @ B; g=rng.standard_normal(2*n+1) @ B
        v=[T(np.cos(t)*f+np.sin(t)*g) for t in ts]; assert v[-1]==-v[0]
        ch.append(sum(a!=b for a,b in zip(v,v[1:])))
        for h in (f,g):
            lo,hi=-6.,6.
            for _ in range(24):
                mid=(lo+hi)/2
                if T(h-mid)>0: lo=mid
                else: hi=mid
            lev.append((lo+hi)/2)
    ch=np.array(ch); lev=np.array(lev); sd=lev.std()
    dens=[(d,np.mean(abs(lev)<d)/(2*d)) for d in (0.25*sd,0.5*sd)]
    print(f'n={n} vertices={nv} steps={K} samples={S}: L_n = {ch.mean():.2f} +- {ch.std()/S**.5:.2f};  sd(l*) = {sd:.3f};  (2 pi)^.5 p(0) = '+', '.join(f'{(2*np.pi)**.5*p:.2f}' for d,p in dens),flush=True)
main(*[int(a) for a in sys.argv[1:6]])
