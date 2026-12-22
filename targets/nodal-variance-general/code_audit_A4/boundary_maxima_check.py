"""Curated by Paata Ivanisvili.
Hostile test of Lemma 8.2 / Theorem 21 (evidence only), dimensions 2 and 3.
Smooth random functions on a grid box; vertices are added in the order of decreasing value (union-find, nearest neighbours).
T = number of merges of two different clusters which both already meet the boundary of the box (k clusters merged at one vertex count k-1);
MAX = number of local maxima of the restriction to the boundary.  The lemma says T <= MAX."""
import numpy as np, itertools
rng=np.random.default_rng(3)
def field(n,m,corr):
    g=rng.standard_normal((n+16,)*m); f=np.fft.fftn(g); k=np.meshgrid(*[np.fft.fftfreq(n+16)*2*np.pi]*m,indexing='ij')
    k2=sum(a*a for a in k); f*=np.exp(-k2*corr**2/4); x=np.fft.ifftn(f).real; return x[(slice(0,n),)*m]
def test(f):
    n=f.shape[0]; m=f.ndim; idx=np.arange(n**m).reshape(f.shape); v=f.ravel()
    co=np.array(np.unravel_index(np.arange(n**m),f.shape)).T; bd=((co==0)|(co==n-1)).any(1); st=[n**(m-1-i) for i in range(m)]
    par=np.arange(n**m); touch=bd.copy(); inn=np.zeros(n**m,bool)
    def find(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    T=0; MAX=0
    for p in np.argsort(-v):
        c=co[p]; roots=set(); bnb=False
        for i in range(m):
            for d in (-1,1):
                if 0<=c[i]+d<n:
                    q=p+d*st[i]
                    if inn[q]:
                        roots.add(find(q)); bnb|=bd[q]
        if bd[p] and not bnb: MAX+=1
        T+=max(0,sum(touch[r] for r in roots)-1)
        inn[p]=True
        t=touch[p] or any(touch[r] for r in roots)
        for r in roots: par[r]=p
        touch[p]=t
    return T,MAX
for m,sizes,reps in ((2,(20,40,80),40),(3,(10,16,24),12)):
    for n in sizes:
        r=[test(field(n,m,c)) for c in (1.5,2.5,4.0) for _ in range(reps)]
        a=np.array(r); print("m=%d side %d: samples %d, violations of T<=MAX: %d, mean T=%.2f, mean MAX=%.2f, max T/MAX=%.2f, mean T/side^(m-1)=%.4f"%(m,n,len(a),(a[:,0]>a[:,1]).sum(),a[:,0].mean(),a[:,1].mean(),(a[:,0]/a[:,1]).max(),a[:,0].mean()/n**(m-1)),flush=True)
