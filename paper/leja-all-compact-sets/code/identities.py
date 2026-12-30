# Curated by Paata Ivanisvili
# Paper leja-all-compact-sets: numerical test of the exact formulas and of some inequalities (evidence only; the proofs do not use it).
# For tau-Leja sequences of finite point sets with many points: balayage by linear algebra, eps = delta^2/100, lambda = log(10/delta).
# Tested: Lemma 2.2 (signs), (2.5), Lemma 2.3 (a), (b), (c), (3.2), (3.3), Lemma 3.2, (3.6), (3.7), Lemma 4.2 (exact expectation).
import numpy as np
rng=np.random.default_rng(7)
def leja(Z,N,tau):
    idx=[int(rng.integers(len(Z)))]; lw=np.zeros(len(Z)); M=[0.]
    with np.errstate(divide='ignore'):
        for t in range(1,N+1):
            lw=lw+np.log(np.abs(Z-Z[idx[-1]])); m=lw.max(); M.append(m); ok=np.where(lw>=m+np.log(tau)-1e-13)[0]
            idx.append(int(rng.choice(ok)) if tau<1 else int(np.argmax(lw)))
    return Z[np.array(idx)],np.array(M)
def kernel(x,eps):
    k=np.log(1/(np.abs(x[:,None]-x[None,:])+np.eye(len(x)))); np.fill_diagonal(k,np.log(1/eps)); return k
def balayage(k,n):
    Pi=np.zeros((n+1,n+1)); c=np.zeros(n+1); lam=np.zeros(n+1)
    for s in range(n):
        S=np.arange(s+1,n+1); A=np.ones((len(S)+1,)*2); A[:-1,:-1]=k[np.ix_(S,S)]; A[-1,-1]=0
        v=np.linalg.solve(A,np.append(k[s,S],1.)); Pi[s,S]=v[:-1]; c[s]=-v[-1]; lam[s]=k[s,s]+c[s]-Pi[s,S] @ k[S,s]
    return Pi,c,lam
def test(name,Z,N,tau):
    x,M=leja(Z,N,tau); ell=np.log(1/tau); delta=(np.abs(x[:,None]-x[None,:])+9*np.eye(N+1)).min(); eps=delta**2/100; L=np.log(10/delta); K=kernel(x,eps)
    h=np.array([[M[t]+K[:t,i].sum() for i in range(N+1)] for t in range(N+1)]); H,j0,n0=max((h[t,l],l,t) for t in range(1,N+1) for l in range(t))
    later=[h[t,i] for t in range(N+1) for i in range(t,N+1)]; assert min(later)>-1e-9 and max(later)<=H+1e-9 and max(h[t,t] for t in range(N+1))<=ell+1e-9
    err=0.; r=[0.]*4
    for j,n in [(j0,n0)]+[(int(a),N) for a in rng.integers(0,N,2)]:
        k=K[:n+1,:n+1]; Pi,c,lam=balayage(k,n); assert Pi.min()>-1e-9 and c.min()>-1e-9 and lam[:n].min()>=L and lam[:n].max()<=4*L
        P=np.zeros((n+1,n+1))
        for l in range(n+1):
            q=np.zeros(n+1); q[l]=1
            for t in range(l,n+1): P[l,t]=q[t]; q=q+q[t]*Pi[t]
        p=P[j]; nu=np.zeros((n+1,n+1)); nu[j,j]=1
        for t in range(j,n): nu[t+1]=nu[t]+p[t]*Pi[t]; nu[t+1,t]-=p[t]
        for t in range(1,n): err=max(err,np.abs(k[:t,t]+c[t]-Pi[t] @ k[:,:t]-lam[t]*P[:t,t]).max())
        J=np.arange(j,n); q2=2*np.log(abs(x[j]-x[n])/eps); err=max(err,abs((p[J]**2*lam[J]).sum()-q2),abs((p[J]*c[J]).sum()-q2/2)); V=p[J].sum(); r[0]=max(r[0],V/(2*np.sqrt(n-j)))
        err=max(err,abs(h[n,n]+sum(p[t]*(lam[t]-(n-t)*c[t]+h[t,t]-Pi[t] @ h[t,:n+1]) for t in J)-h[n,j]))
        G=((n-J)*p[J]*c[J]).sum(); r[1]=max(r[1],h[n,j]/(ell+(4*L+ell)*V-G)); Y=1+(H+ell*V+G)/L
        for _ in range(4):
            a,b=sorted(int(u) for u in rng.integers(j,n+1,2))
            if a==b: continue
            T=range(a,b); s=sum(p[t]*(lam[t]*P[l,t]) for t in T for l in range(a,t)); s1=sum((t-a)*p[t]*c[t] for t in T)
            err=max(err,abs(nu[b] @ h[a,:n+1]-(nu[a] @ h[a,:n+1]+sum(p[t]*(Pi[t] @ h[t,:n+1]-h[t,t]) for t in T)+s-s1))); r[2]=max(r[2],s/(H+ell*p[a:b].sum()+s1))
        kap=1+int(np.log2(N)); bl={t:int(np.log2(n-t)) for t in J}
        for k2 in range(kap):
            for k1 in range(k2,kap):
                T=[t for t in J if k2<=bl[t]<=k1]; r[3]=max(r[3],sum(p[t]*P[l,t] for t in T for l in T if l<t and p[l]>0)/(2.**(k1-k2+1)*Y))
    print(f"{name:18s} tau={tau} N={N:3d} log(1/delta)={np.log(1/delta):5.2f} H={H:6.2f}: largest error of the identities {err:.0e}; left/right: Lemma 2.3(c) {r[0]:.2f}, (3.6) {r[1]:.2f}, (3.7) {r[2]:.2f}, Lemma 4.2 {r[3]:.2f}",flush=True)
def cantor(r,g):
    z=np.array([0.]); s=1.
    for _ in range(g): z=np.concatenate([z,z+(1-r)*s]); s*=r
    return z
a,b=cantor(1/3,6),cantor(.05,5)
sets=[('circle',np.exp(2j*np.pi*np.arange(4001)/4001)/2),('segment',np.linspace(0,1,4001)+0j),('Cantor dust 1/3',(a[:,None]+1j*a[None,:]).ravel()/2**.5),('Cantor dust 1/20',(b[:,None]+1j*b[None,:]).ravel()/2**.5),
      ('random points',(rng.random(3000)+1j*rng.random(3000))/2**.5),('accumulating',np.concatenate([2.**-np.arange(1,45)*np.exp(1j*np.arange(1,45)),np.linspace(0,1,2000)*.3+.5j]))]
for name,Z in sets:
    for tau in (1.,.3):
        for N in (2,3,12,48): test(name,Z,N,tau)
