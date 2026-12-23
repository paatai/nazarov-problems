r"""Curated by Paata Ivanisvili.  Checks for constructor_A2.md, Part II (laguerre-gaps, N134); evidence only.
mubar = chi_E/beta, E = three arcs, random K and M: 0<=G<=1/beta, lambda_i' = 1-G_ii, the formula for cost^2 in Proposition 9,
and cost <= bound of Theorem 7 (path supremum by dynamic programming, eps = 1)."""
import numpy as np
rng=np.random.default_rng(3)
def mu_arcs(arcs,k):
    q=np.arange(1,k+1); s=0; L=0
    for c,h in arcs: s=s+np.exp(-1j*q*c)*np.sin(q*h)/(np.pi*q); L+=h/np.pi
    return s/L, L
def dhat(mu,M,k):
    d=np.zeros(k+1,complex); d[0]=1; q=np.arange(1,k+1)
    for m in range(1,k+1): d[m]=-2*M/m*np.sum(q[:m]*mu[:m]*d[m-1::-1][:m])
    return d
def cols(d,K):
    N=max(K)+1; X=np.zeros((N,len(K)),complex)
    for j,k in enumerate(K): X[:k+1,j]=np.conj(d[k::-1])
    return X
w=[0,0,0,0]; mn=9
for _ in range(12):
    n=int(rng.integers(1,5)); K=[0]+sorted(rng.choice(np.arange(1,15),n,replace=False).tolist()); k=max(K)
    arcs=[(rng.uniform(0,6.28),rng.uniform(.05,.25)) for _ in range(3)]; arcs=[(0.3+2*i+0.5*rng.random(),h) for i,(c,h) in enumerate(arcs)]
    mu,L=mu_arcs(arcs,k); M=rng.uniform(1,5); T=400; ts=np.linspace(0,M,T+1); Gs=[]; las=[]
    toe=np.array([[1.0 if i==j else (mu[i-j-1] if i>j else np.conj(mu[j-i-1])) for j in range(k+1)] for i in range(k+1)])  # <z^j,z^i>_{mubar} = mubar^(i-j)
    for t in ts:
        Q,R=np.linalg.qr(cols(dhat(mu,t,k),K)); G=Q.conj().T@toe@Q; Gs.append(np.real(np.diag(G))); las.append(np.log(np.abs(np.diag(R))))
        ev=np.linalg.eigvalsh(G); w[0]=max(w[0],ev[-1]*L); mn=min(mn,ev[0])
    Gs=np.array(Gs); las=np.array(las); h=ts[1]
    w[1]=max(w[1],np.max(np.abs((las[2:]-las[:-2])/(2*h)-(1-Gs[1:-1]))))
    X=cols(dhat(mu,M,k),K); A=X[:,1:]; c,*_=np.linalg.lstsq(A,-X[:,0],rcond=None); x=X[:,0]+A@c; cost2=1/np.vdot(x,x).real; Tp=A@c
    w[2]=max(w[2],abs(cost2-(1+abs(Tp[0])**2/np.sum(np.abs(Tp[1:])**2)))/cost2)
    V=np.zeros(n+1)
    for g in Gs[::-1]:
        for i in range(n,-1,-1): V[i]=max(V[i]+h*g[i], V[i+1] if i<n else -1)
    P=V[0]; eps=1.0; bound=(n+1)**.5*(1+2/eps)**n*np.exp((1+eps)*P-M); w[3]=max(w[3],cost2**.5/bound)
print('max eig(G)*beta (<=1):',w[0],'min eig:',mn,'| lambda\' = 1-G, max error',w[1],'| cost formula',w[2],'| cost/bound of Theorem 7 (<=1):',w[3])
