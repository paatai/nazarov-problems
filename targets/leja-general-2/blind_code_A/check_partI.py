# Curated by Paata Ivanisvili
# Sanity check of the inequalities of Part I (Lemmas 2-5) for a Leja sequence on a planar set.
# Small discs of radius eps are replaced by point charges (error O(eps/rho)).
import numpy as np
rng = np.random.default_rng(3)
def boundary_square(M):
    t=np.linspace(0,1,M,endpoint=False)
    return np.concatenate([t+0j,1+1j*t,1-t+1j,1j*(1-t)])
# K = boundary of a square, plus a Cantor-like set and a small arc
def cantor(level):
    I=[(0.0,1.0)]
    for _ in range(level):
        I=[J for (a,b) in I for J in ((a,a+(b-a)/4),(b-(b-a)/4,b))]
    return np.array([a for a,b in I]+[b for a,b in I])
Ks={'square':boundary_square(1500),
    'cantor cross':np.concatenate([cantor(9)-0.5,1j*(cantor(9)-0.5)]),
    'square+arc':np.concatenate([boundary_square(1000),2+0.3*np.exp(1j*np.linspace(0,2,800))])}
for name,K in Ks.items():
    K=K/np.max(np.abs(K[:,None]-K[None,:])) if len(K)<3000 else K/np.max(np.abs(K[::4,None]-K[None,::4]))
    n=96; x=[K[rng.integers(len(K))]]; logw=np.zeros(len(K)); logs=[logw.copy()]
    for j in range(n):
        with np.errstate(divide='ignore'):
            logw=logw+np.log(np.abs(K-x[-1]))
        logs.append(logw.copy()); x.append(K[np.argmax(logw)])
    x=np.array(x[:n+1]); sep=np.min(np.abs(x[:,None]-x[None,:])+10*np.eye(n+1)); rho=sep/3; eps=rho**2/n
    lam0=np.log(2*rho/eps)
    norm=[0.0]+[l.max() for l in logs[1:]]
    # T = sup over N<=n of log||w_N|| - log|w_N| at points at distance eps from the nodes
    T=0
    for N in range(1,n+1):
        W=np.array([np.sum(np.log(np.abs(p-x[:N]))) for p in x[N:]])
        V=np.array([np.sum(np.log(np.abs(x[i]-np.delete(x[:N],i))))+np.log(eps) for i in range(N)])
        T=max(T,norm[N]-min(V.min(),W.min() if len(W) else 1e9))
    Lxx=np.log(np.abs(x[:,None]-x[None,:])+eps*np.eye(n+1))
    def sweep(y,idx):
        # harmonic measure q of the discs idx seen from y, g(y,inf)
        k=len(idx); A=np.zeros((k+1,k+1)); A[:k,:k]=Lxx[np.ix_(idx,idx)]; A[:k,k]=1; A[k,:k]=1
        b=np.append(np.log(np.abs(y-x[idx])),1.0); s=np.linalg.solve(A,b); return s[:k],s[k]
    def green(z,y,idx,q,ginf): return np.sum(q*np.log(np.abs(z-x[idx])))-np.log(np.abs(z-y))+ginf
    N=n; worst4=-1e9; worst2=0; worst3=0; worst5b=0; worst5=0; rec=[]
    tests=[K[i]+rho*0.7*np.exp(2j*np.pi*rng.random()) for i in rng.integers(len(K),size=6)]
    tests+= [x[j]+1.01*eps for j in (0,3,20,50)]
    G={}
    for m in range(N):
        idx=np.arange(m+1,N+1)
        for i in range(m):
            pass
    for y in tests:
        if np.min(np.abs(y-x))<=eps: continue
        gam=np.zeros(N); 
        for m in range(N):
            idx=np.arange(m+1,N+1); q,gi=sweep(y,idx); gam[m]=green(x[m],y,idx,q,gi)
        lhs=norm[N]-np.sum(np.log(np.abs(y-x[:N]))); worst4=max(worst4,lhs-(np.sum(gam)+1))
        # Lemma 2 and 3 with J=[N/2,N), I=[0,N/2)
        J=np.arange(N//2,N); q,gi=sweep(y,J); worst2=max(worst2,gi*len(J)/(2*T+2))
        s3=sum(green(x[m],y,J,q,gi) for m in range(N//2)); worst3=max(worst3,s3/(4*T+4))
        # first moment inequality, block I=[N/4,N/2), J=[N/2,N)
        I=range(N//4,N//2); tot=0
        for m in I:
            idx=np.arange(m+1,N+1); q,gi=sweep(x[m]+0j,idx)
            am=sum(green(x[i],x[m],idx,q,gi) for i in range(N//4,m)); tot+=gam[m]*am
        worst5b=max(worst5b,tot/(8*lam0*(4*T+4)))
        Lam=np.log2(2*n); worst5=max(worst5,sum(gam[m] for m in I)/(40*np.sqrt(lam0*(4*T+4)*Lam)+8*lam0*Lam))
        rec.append(np.sum(gam))
    print('%-13s T=%.1f lam0=%.1f | Lemma4 lhs-rhs max %.2f | Lemma2 ratio %.3f | Lemma3 ratio %.3f | (3) ratio %.3f | Lemma5 ratio %.4f | sum gamma max %.1f'%(name,T,lam0,worst4,worst2,worst3,worst5b,worst5,max(rec)))
