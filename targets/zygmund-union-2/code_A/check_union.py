"""Curated by Paata Ivanisvili.
Checks (evidence only) for constructor_A.md of zygmund-union-2.
(1) Lemma 4.1: for random disjoint spectra (J = 2, 3) and random sets E' (unions of cells of a grid of size G), the quadratic form
    int_{E'} |f|^2 on the orthogonal complement of V is >= (J m' - J + 1 - J eta) ||f||^2; V built from the eigenvectors of Q_j.
(2) Proposition 3: H_j = sigma_j L^2_Gamma, Gamma in J Z: orthogonality, equidistribution identity |sigma_j g| = |g|, vanishing on [1/J,1)."""
import numpy as np
rng=np.random.default_rng(5); G=2**12
def chi_hat(cells,r):                                   # Fourier coefficient at integer r of the union of cells [k/G,(k+1)/G)
    k=np.nonzero(cells)[0]
    if r==0: return k.size/G
    return ((np.exp(-2j*np.pi*r*(k+1)/G)-np.exp(-2j*np.pi*r*k/G))/(-2j*np.pi*r)).sum()
worst=1e9
for trial in range(60):
    J=rng.integers(2,4); n=rng.integers(4,12)
    pool=rng.permutation(np.arange(-300,300))[:J*n]; Ls=[np.sort(pool[i*n:(i+1)*n]) for i in range(J)]
    m=rng.uniform(1-1/J+.03,.97); cells=np.zeros(G,bool); cells[rng.permutation(G)[:int(m*G)]]=True
    if trial%2: cells=np.roll(np.arange(G)<int(m*G),rng.integers(G))           # an arc
    mp=cells.mean(); eta=rng.uniform(.01,.2)
    Lam=np.concatenate(Ls); lab=np.concatenate([np.full(n,i) for i in range(J)])
    T=np.array([[chi_hat(cells,int(b-a)) for a in Lam] for b in Lam])           # <chi e_a, e_b> = chi_hat(b-a)
    V=[]
    for i in range(J):
        idx=np.nonzero(lab==i)[0]; Q=T[np.ix_(idx,idx)]-mp*np.eye(idx.size); w,U=np.linalg.eigh(Q)
        for k in range(idx.size):
            if abs(w[k])>eta: v=np.zeros(Lam.size,complex); v[idx]=U[:,k]; V.append(v)
    P=np.eye(Lam.size,dtype=complex)
    if V: B=np.linalg.qr(np.array(V).T)[0]; P=P-B@B.conj().T
    basis=np.linalg.svd(P)[0][:,:Lam.size-len(V)]
    low=np.linalg.eigvalsh(basis.conj().T@T@basis).min()
    R=max(1,max(np.unique([a-b for a in L for b in L if a!=b],return_counts=True)[1].max() for L in Ls))
    assert len(V)<=J*R*mp*(1-mp)/eta**2+1e-9
    worst=min(worst,low-(J*mp-J+1-J*eta))
print("Lemma 4.1: min over 60 trials of (lowest form value on V-perp) - (J m' - J + 1 - J eta) = %.4f (must be >= 0)"%worst)
for J in (2,3,4,5):
    N=J*2000; x=(np.arange(N)+.5)/N; Gam=J*np.array([1,3,8,20,45,111]); M=[]
    for j in range(1,J+1):
        s=np.exp(2j*np.pi*j*np.floor(J*x)/J); M.append(np.array([s*np.exp(2j*np.pi*g*x) for g in Gam]))
    A=np.vstack(M); Gr=A@A.conj().T/N; off=np.abs(Gr-np.eye(J*Gam.size)).max()
    c=rng.normal(size=Gam.size)+1j*rng.normal(size=Gam.size); f=sum(c@m for m in M)
    print("Prop 3, J=%d: max |Gram - I| = %.1e; max |f| on [1/J,1) = %.1e, on [0,1/J) = %.2f"%(J,off,np.abs(f[x>1/J]).max(),np.abs(f[x<1/J]).max()))
