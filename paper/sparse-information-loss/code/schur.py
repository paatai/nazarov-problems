# Curated by Paata Ivanisvili
# Numerical check of Lemmas 5.2 and 5.3 (n=1). Evidence only.
# Lemma 5.2 (Schur bounds), n=1: sup_x int theta_j(x,y)dy / kappa and sup_y int theta_j dx, omega(t)=d t^d
import numpy as np
def cells(cubes,N,r):
    out=[]; nxt=[]
    for (p,l) in cubes:
        q=p+l/2
        for i in range(1,N):
            s=2.0**(-r-i)*l
            for e in (0,1):
                st=q-2.0**-i*l if e else q+2.0**-(i+1)*l
                b=st+s*np.arange(2**(r-1)); out.append(np.stack([b+s/2,np.full(len(b),s)],1)); nxt+=[(z+s/4,s/4) for z in b]
    return np.concatenate(out),nxt
rng=np.random.default_rng(0)
print("  N  r  j   d   kappa   sup_x int theta_j dy / kappa   max number of near cells   near cells for x in F_j")
for N,r,jm in ((4,4,2),(5,5,1),(8,8,1),(4,6,1),(16,4,1),(40,4,1),(6,4,2)):
    cub=[(0.0,1.0)]
    for j in range(jm):
        P,nx=cells(cub,N,r); c,l=P[:,0],P[:,1]
        X=[c+l*(t-.5) for t in (.01,.3,.49,.6,.99)]
        for (p,L) in cub[:200]:
            q=p+L/2; X.append(np.array([q,q+2.0**-N*L*.9,q-2.0**-N*L*.99,p-1e-3*L,p+L*1.001])); X.append(q+L*2.0**(-rng.uniform(-3,N+2,40))*rng.choice([-1,1],40))
        X=np.concatenate(X); X=X if len(X)<6000 else rng.choice(X,6000,replace=False)
        FX=np.array([p+L/2-2.0**(-N-1)*L*t for (p,L) in cub[:300] for t in (.01,.5,.99)])
        D=np.abs(X[:,None]-c[None]); near=(D<l[None]).sum(1).max(); nF=(np.abs(FX[:,None]-c[None])<l[None]).sum(1).max()
        for d in (1.0,.5,.2,.05):
            w=lambda t: d*np.minimum(2*t,.5)**d
            with np.errstate(divide='ignore'): S=np.where(D>=l[None],w(l[None]/D)/D*l[None],0).sum(1).max()
            kap=1+N*d*2.0**((3-r)*d); print(" %2d %2d  %d  %.2f  %6.2f      %8.3f                       %d                      %d"%(N,r,j,d,kap,S/kap,near,nF))
        cub=nx
