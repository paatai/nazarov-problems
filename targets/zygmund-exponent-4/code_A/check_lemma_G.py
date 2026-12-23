# Curated by Paata Ivanisvili
import numpy as np, itertools
rng=np.random.default_rng(1)
C0=64*np.e/np.pi
worst=0
for trial in range(400):
    n=rng.integers(1,6); N=rng.integers(1,5)
    a=rng.normal(size=n+1)+1j*rng.normal(size=n+1); a/=np.linalg.norm(a)
    span=rng.integers(N,N+3*n+3)
    G=np.sort(rng.choice(span,size=N,replace=False))
    lo=G.min()-2*n-2; hi=G.max()+2*n+3
    idx=np.arange(lo,hi); P=len(idx); pos={v:i for i,v in enumerate(idx)}
    Gs=set(G.tolist())
    W=sorted({l for l in range(lo,hi) if any((l+k) in Gs for k in range(n+1))})
    dG=sorted({l for g in G for l in range(g-n,g+n+1) if l not in Gs})
    # quadratic forms in u (vector over idx)
    A=np.zeros((P,P),complex)
    for l in W:
        row=np.zeros(P,complex)
        for k in range(n+1): row[pos[l+k]]+=a[k]
        A+=np.outer(row.conj(),row)
    for l in dG: A[pos[l],pos[l]]+=(n+1)
    B=np.zeros((P,P))
    for g in G: B[pos[g],pos[g]]=1
    # restrict to variables in G U dG (others irrelevant)
    S=sorted(set(G.tolist())|set(dG)); ii=[pos[s] for s in S]
    A2=A[np.ix_(ii,ii)]; B2=B[np.ix_(ii,ii)]
    w=np.linalg.eigvalsh(A2); assert w.min()>1e-12
    L=np.linalg.cholesky(A2); Li=np.linalg.inv(L)
    M=Li@B2@Li.conj().T
    lam=np.linalg.eigvalsh((M+M.conj().T)/2).max()   # sup sum_G|u|^2 / RHS
    bound=(C0*(n+1))**(2*N-1)
    worst=max(worst,lam/bound)
    if lam>bound: print("VIOLATION",n,N,G,lam,bound)
print("max ratio constant/bound:",worst)
