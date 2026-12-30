# Curated by Paata Ivanisvili
# Direct attack on Theorem 1.2 / Corollary 1.3 for p=2: finite measures in the plane (n=2) and on the line (n=1),
# kernels: one Riesz transform, Beurling-Ahlfors, vector Riesz; hill climbing for norm / (A + T) with ALL grid-aligned cubes as tests.
import numpy as np, sys
from multiprocessing import Pool
def kern(name,D):
    r=np.sqrt((D**2).sum(-1)); r[r==0]=np.inf
    n=D.shape[-1]
    if name=='R1': return [D[...,0]/r**(n+1)]
    if name=='R': return [D[...,i]/r**(n+1) for i in range(n)]
    if name=='B': z=D[...,0]+1j*D[...,1]; z=np.where(np.isinf(r),1,z); return [np.where(np.isinf(r),0,1/z**2)]
    if name=='H': return [D[...,0]/r**2]
def setup(n,g,name):
    P=np.array(np.meshgrid(*[np.arange(g)]*n,indexing='ij')).reshape(n,-1).T.astype(float)
    D=P[:,None,:]-P[None,:,:]
    K=kern(name,D)
    cubes=[]
    for l in range(1,g+1):
        for c in np.ndindex(*[g-l+1]*n):
            M=np.all((P>=np.array(c))&(P<np.array(c)+l),axis=1); cubes.append((l,np.array(c)+(l-1)/2,M))
    M=np.array([c[2] for c in cubes]); L=np.array([c[0] for c in cubes],float); Cn=np.array([c[1] for c in cubes])
    dist=np.sqrt(((P[None,:,:]-Cn[:,None,:])**2).sum(-1))
    W=1/(L[:,None]+dist)**(2*n)
    return K,M,W
def val(s,w,S):
    K,M,W=S; ss=np.sqrt(s); sw=np.sqrt(w)
    nrm=np.linalg.norm(np.concatenate([sw[:,None]*k*ss[None,:] for k in K]),2)
    t1=0;t2=0
    a=sum(np.abs((M*s) @ k.T)**2 for k in K) @ w; b=(M @ s); t1=np.sqrt((a/np.maximum(b,1e-300)).max())
    a=sum(np.abs((M*w) @ k.conj())**2 for k in K) @ s; b=(M @ w); t2=np.sqrt((a/np.maximum(b,1e-300)).max())
    A=np.sqrt(((M @ s)*(((~M)*W) @ w)).max())+np.sqrt(((M @ w)*(((~M)*W) @ s)).max())
    return nrm/(A+t1+t2), nrm/(t1+t2)
def climb(a):
    n,g,name,seed,it,which=a; rng=np.random.default_rng(seed); S=setup(n,g,name); N=g**n
    x=[rng.normal(size=N)*rng.choice([1,4]),rng.normal(size=N)*rng.choice([1,4])]
    f=lambda x: val(np.exp(x[0]),np.exp(x[1]),S)[which]
    b=f(x); st=1.
    for k in range(it):
        y=[v+st*(rng.random(N)<rng.choice([.03,.2,1]))*rng.normal(size=N) for v in x]
        y=[np.clip(v,-40,40) for v in y]
        c=f(y)
        if c>b: b=c;x=y;st=min(st*1.3,6)
        else: st=max(st*.99,.02)
    return b
if __name__=='__main__':
    it=int(sys.argv[1])
    jobs=[(n,g,nm,s,it,wh) for (n,g,nm) in ((1,8,'H'),(1,16,'H'),(1,32,'H'),(2,3,'R1'),(2,5,'R1'),(2,7,'R1'),(2,3,'B'),(2,5,'B'),(2,7,'B')) for s in range(8) for wh in (0,1)]
    with Pool(8) as P: res=P.map(climb,jobs,chunksize=1)
    for key in dict.fromkeys(j[:3] for j in jobs):
        print(key,'max norm/(A2+T): %.3f'%max(r for r,j in zip(res,jobs) if j[:3]==key and j[5]==0),' max norm/T: %.3f'%max(r for r,j in zip(res,jobs) if j[:3]==key and j[5]==1),flush=True)
