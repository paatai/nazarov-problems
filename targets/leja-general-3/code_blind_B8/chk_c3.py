# Curated by Paata Ivanisvili
# deterministic check of (c1)-(c3) (covered scales) on greedy sequences; K0 replaces K = A^2
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); K0=float(sys.argv[3])
K=np.zeros(1,complex)
for l in range(6): K=(K[:,None]+4.0**(-l)*np.array([0,1,1j,1+1j])[None,:]*(1+.2*rng.random())).ravel()
K=K/(np.abs(K-K.mean()).max()*2)
u=np.zeros(len(K)); idx=[rng.integers(len(K))]
for t in range(n):
    with np.errstate(divide='ignore'): u+=np.log(np.abs(K-K[idx[-1]]))
    idx.append(int(np.argmax(u)))
x=K[idx]; D=np.abs(x[:,None]-x[None,:]); dN=(D+9*np.eye(n+1)).min()
R=np.array([D[t,t+1:].min() if t<n else np.inf for t in range(n+1)])
r=2.0**-np.arange(0,int(np.floor(np.log2(1/dN)))+1)
chi=np.zeros((n+1,len(r)))
for b in range(n+1):
    for i,ri in enumerate(r):
        c=np.arange(b,n+1); c=c[R[c]>=ri]
        if len(c): chi[b,i]=np.clip(2-K0*D[b,c]/ri,0,1).max()
Lam=chi.sum(1); w2=-9; w3=-9; cnt=0
for b in range(n):
    for s in range(b+1,n+1):
        rho=D[b,s]; T=min(D[s,q] for q in range(b,n+1) if q!=s)   # singleton clusters
        if s<n and T>R[s]+1e-15: continue
        cnt+=1; big=r>=rho; mid=(r>=T)&(r<rho); sm=r<rho
        w2=max(w2,np.abs(chi[s]-chi[b])[big].sum()-(np.log2(K0)+3))
        w3=max(w3,(1-chi[s])[mid].sum()-(Lam[b]-Lam[s]+np.log2(K0)+3+(1-chi[b])[sm].sum()))
        assert np.all(chi[s][r<T]==1)
print("pairs",cnt,"scales",len(r),"(c2) max excess",round(w2,3),"(c3) max excess",round(w3,3))
