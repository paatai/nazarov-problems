# Curated by Paata Ivanisvili
# B4 with s=1: family Phi = {1_{||Dx||<=m/2} : D<=n}; minimise int phi|f|^2/||f||^2 over f in L^2_A with |f^(a)|^2 <= ||f||^2/Lev.
import numpy as np, sys, time
def lin(g,kap):
    a=np.abs(g); a[a==0]=1e-300; ph=g/a
    lo,hi=0.,1.
    def nrm(mu): return np.sum(np.minimum(kap,mu*a)**2)
    hi=kap/np.sort(a)[max(0,len(a)-int(np.ceil(1/kap**2))-1)]*1.0001+1e-300
    while nrm(hi)<1 and hi<1e300: hi*=2
    for _ in range(80):
        mid=(lo+hi)/2
        if nrm(mid)<1: lo=mid
        else: hi=mid
    return ph*np.minimum(kap,hi*a)
def mini(M,kap,rng,starts=6):
    N=len(M); T=np.eye(N)-M; best=1.
    w,V=np.linalg.eigh(M)
    for st in range(starts):
        c=V[:,st] if st<starts-1 else rng.normal(size=N)+0j
        c=lin(c+1e-9,kap); val=9.
        for it in range(200):
            g=T @ c; c=lin(g,kap); new=1-np.real(np.vdot(c,T @ c))/np.sum(np.abs(c)**2)
            if val-new<1e-7: break
            val=new
        best=min(best,new)
    return best
p=float(sys.argv[1]); m=float(sys.argv[2]); n=int(sys.argv[3]); nD=int(sys.argv[4]); rng=np.random.default_rng(int(sys.argv[5]))
N=int(np.floor(n**p)); A=np.sort(rng.choice(np.arange(1,n+1),N,replace=False)); d=A[:,None]-A[None,:]
# rank D by number of pairs of A with difference in {D,2D}
cnt=np.bincount(np.abs(d[np.triu_indices(N,1)]),minlength=2*n+2); score=cnt[1:n+1]+cnt[np.minimum(2*np.arange(1,n+1),2*n+1)]
Ds=np.argsort(-score)[:nD]+1
levs=[1,4,8,16,32,64]
res={L:1. for L in levs}
t=time.time()
for D in Ds:
    q=d//D; ok=(d%D==0); M=np.where(ok,np.sinc(m*q)*m,0.)   # hat of 1_{||Dx||<=m/2} at kD is sin(pi m k)/(pi k)
    w=np.linalg.eigvalsh(M)[0]; res[1]=min(res[1],w)
    for L in levs[1:]:
        if L<=N: res[L]=min(res[L],mini(M.astype(complex),L**-0.5,rng))
print(f"p={p} m={m} n={n} #A={N} worst over {nD} dilations D: "+"  ".join(f"Lev={L}: {res[L]:.3e}" for L in levs)+f"  ({time.time()-t:.0f}s)",flush=True)
