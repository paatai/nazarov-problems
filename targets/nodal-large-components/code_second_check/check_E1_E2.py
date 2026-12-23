# Independent tests (not proofs) for Theorem E of audit_lead_variance.md.
# t_{kl} = <E_l^y,E_k^x> on the sphere (degree n, angle theta), computed from exp(-i theta J_y); D = nu sin(theta).
import numpy as np, itertools
def tmat(n):
    m=np.arange(-n,n+1); jp=np.sqrt(n*(n+1)-m[:-1]*(m[:-1]+1.)); J=np.zeros((2*n+1,2*n+1),complex)
    J[np.arange(1,2*n+1),np.arange(2*n)]=-.5j*jp; J=J+J.conj().T; ev,Q=np.linalg.eigh(J)
    return lambda th: (Q*np.exp(-1j*th*ev))@Q.conj().T
print('E1: sup |t_kl|^2 D over D>=16K, |k|,|l|<=K;  (E1): sup tau D/K, sup kappa^2 D/K^2 over all D>=1')
for n in (100,300,600):
    f=tmat(n); nu=np.sqrt(n*(n+1)); a=b=c=0; rec=0
    for th in np.concatenate([np.geomspace(1.5/n,.3,40),np.linspace(.3,np.pi/2,25)]):
        T=f(th).real; D=nu*np.sin(th)
        for K in (1,2,4,8,16,32):
            if K>=n: continue
            S=T[n-K:n+K+1,n-K:n+K+1]; tau=max((S**2).sum(0).max(),(S**2).sum(1).max()); kap2=np.linalg.norm(S,2)**2
            b=max(b,tau*D/K if K<D else 0); c=max(c,kap2*D/K**2 if K*K<D else 0)
            if D>=16*K: a=max(a,(S**2).max()*D)
    print(f'  n={n}: {a:.3f}   {b:.3f}   {c:.3f}')
print('E2: max over symmetric isotropic Phi of |<T^{(x)q} Phi,Phi>| / (kappa^{q-2} tau |Phi|^2)')
n=120; f=tmat(n); nu=np.sqrt(n*(n+1))
for q,K in ((2,4),(3,3),(4,1),(4,2),(4,3),(5,2)):
    idx=[c for c in itertools.combinations_with_replacement(range(-K,K+1),q) if sum(c)==0]; worst=0
    basis=[]
    for c in idx: p=sorted(set(itertools.permutations(c))); basis.append((p,1/np.sqrt(len(p))))
    for th in np.geomspace(2/n,np.pi/2,30):
        T=f(th).real[n-K:n+K+1,n-K:n+K+1]; tau=max((T**2).sum(0).max(),(T**2).sum(1).max()); kap=np.linalg.norm(T,2); G=np.zeros((len(idx),)*2)
        for i,(p,w) in enumerate(basis):
            for j,(r,v) in enumerate(basis): G[i,j]=w*v*len(p)*sum(np.prod([T[p[0][s]+K,x[s]+K] for s in range(q)]) for x in r)
        worst=max(worst,np.linalg.norm(G,2)/(kap**(q-2)*tau))
    print(f'  q={q} K={K} (dimension {len(idx)}): {worst:.3f}')
