# Curated by Paata Ivanisvili
# Check of the merging lemma: lower the level; count merges of two DIFFERENT clusters of {f>u} in a square that both touch
# the boundary; compare with the number of local maxima of f on the boundary. Deterministic inequality on a grid (site percolation order).
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
rng=np.random.default_rng(7)
def field(n,kind):
    # periodic Gaussian field on a grid, spacing h
    h=0.35; k=2*np.pi*np.fft.fftfreq(n,h); kx,ky=np.meshgrid(k,k,indexing='ij'); r=np.hypot(kx,ky)
    if kind=='disc': s=(r<=1).astype(float)
    if kind=='ring': s=((r<=1)&(r>=0.97)).astype(float)
    if kind=='long': s=np.where((r>0)&(r<=1),np.maximum(r,1e-9)**(-1.5),0.0)   # K ~ |x|^{-1/2}
    if kind=='BF': s=np.exp(-r**2/2)
    w=np.fft.fft2(rng.standard_normal((n,n)))
    f=np.real(np.fft.ifft2(w*np.sqrt(s))); return f/f.std(),h
def run(f):
    n=f.shape[0]; order=np.argsort(-f,axis=None); par=-np.ones(n*n,dtype=int); bd=np.zeros(n*n,bool)
    def find(a):
        while par[a]!=a:
            par[a]=par[par[a]]; a=par[a]
        return a
    merges=0
    nb=[(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)]
    for idx in order:
        i,j=divmod(idx,n); par[idx]=idx; bd[idx]=(i in(0,n-1)) or (j in(0,n-1))
        roots=set()
        for a,b in nb:
            x,y=i+a,j+b
            if 0<=x<n and 0<=y<n and par[x*n+y]>=0: roots.add(find(x*n+y))
        t=sum(bd[r] for r in roots)
        if not bd[idx] and t>=2: merges+=t-1
        for r in roots:
            par[r]=idx; bd[idx]|=bd[r]
    b=np.concatenate([f[0,:-1],f[:-1,-1],f[-1,:0:-1],f[:0:-1,0]])
    mx=int(((b>np.roll(b,1))&(b>np.roll(b,-1))).sum())
    return merges,mx
for kind in ['disc','ring','long','BF']:
    for n in [60,120,240]:
        res=[]
        for _ in range({60:40,120:20,240:8}[n]):
            f,h=field(3*n,kind); res.append(run(f[:n,:n]))
        m=np.array(res,float); side=n*h
        print(kind,'side %.0f'%side,'interior merges of two boundary clusters: mean %.2f max %d'%(m[:,0].mean(),m[:,0].max()),'boundary maxima mean %.2f'%m[:,1].mean(),'violations',int((m[:,0]>m[:,1]).sum()),' merges/side^2 %.5f'%(m[:,0].mean()/side**2),flush=True)
