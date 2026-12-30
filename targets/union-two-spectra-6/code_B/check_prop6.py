# Curated by Paata Ivanisvili
# Sanity check of Proposition 6: A a B_3-set, B = {a_j - k_l : j on line l of PG(2,q)} (a B_2-set with popular differences k_l).
# Maximise sum |w(k)|^2 over projections of rank N, then compare tr h_0^3 with R*max s_k + R*N^{-1/2} and check the case analysis term by term.
import numpy as np, itertools, sys
rng=np.random.default_rng(1)
def plane(q):
    pts=[(1,a,b) for a in range(q) for b in range(q)]+[(0,1,a) for a in range(q)]+[(0,0,1)]
    return len(pts),[[i for i,p in enumerate(pts) if sum(x*y for x,y in zip(p,l))%q==0] for l in pts]
def isB3(A):
    s=[sum(t) for t in itertools.combinations_with_replacement(A,3)]; return len(s)==len(set(s))
for q,Ns in ((2,(1,2,3,5)),(3,(1,3,6,10)),(5,(2,5,10,20,31))):
    n,lines=plane(q)
    while True:
        A=[int(x) for x in rng.integers(0,10**9,n)]
        if isB3(A): break
    K=[int(x) for x in rng.integers(-10**12,10**12,n)]
    B=sorted({A[j]-K[l] for l in range(n) for j in lines[l]}); B=[b for b in B if b not in A]
    D={}
    for x in B:
        for y in B:
            if x!=y: D[x-y]=D.get(x-y,0)+1
    R=max(D.values()); ia={a:i for i,a in enumerate(A)}; ib={b:i for i,b in enumerate(B)}
    keys={}
    for a in A:
        for b in B: keys.setdefault(a-b,[]).append((ia[a],ib[b]))
    for N in Ns:
        best=None
        for trial in range(6):
            w={k:rng.normal()+1j*rng.normal() for k in keys if len(keys[k])>1}
            for it in range(200):
                W=np.zeros((n,len(B)),complex)
                for k,v in w.items():
                    for i,j in keys[k]: W[i,j]=v
                M=np.block([[np.zeros((n,n)),W],[W.conj().T,np.zeros((len(B),)*2)]])
                e,U=np.linalg.eigh(M); U=U[:,-N:]; rho=U @ U.conj().T/N
                w={k:sum(rho[i,n+j] for i,j in keys[k]) for k in keys}
            eps=sum(abs(v)**2 for v in w.values())
            if best is None or eps>best[0]: best=(eps,rho,w)
        eps,rho,w=best; ra=np.real(np.diag(rho))[:n]; rb=np.real(np.diag(rho))[n:]
        s={k:sum(ra[i] for i,j in v) for k,v in keys.items()}; tau=max(s.values())
        G=np.where(rb>1e-12,rho[:n,n:]/np.sqrt(np.maximum(rb,1e-12)),0)
        h=np.zeros((len(B),)*2,complex)
        for k,v in keys.items():
            for i,j in v:
                for i2,j2 in v: h[j,j2]+=G[i,j]*np.conj(G[i2,j2])
        h0=h-np.diag(np.diag(h)); t=np.trace(h0 @ h0 @ h0).real
        print(f"q={q} N={N} R={R} |A|={n} |B|={len(B)}: eps={eps:.4f} tau=max s_k={tau:.4f} tr h0^3={t:.5f} <= R tau+R/sqrt N={R*tau+R/np.sqrt(N):.4f}; lower bound (eps-1/N)^3-R/N={(eps-1/N)**3-R/N:.4f}; HS^2 h0={np.sum(abs(h0)**2):.3f}<=R; HB={np.real(np.sqrt(rb) @ h @ np.sqrt(rb)):.4f}=eps")
