"""Floating-point sanity check for blind_reconstruction_A.md (not used in the proofs).
Nodes x_0,...,x_{n-1}: Leja sequence (tau=1) on a fine grid of the boundary of a square; every node is a disc of radius DEL (far below the spacing).
For a start z0 near a node: harmonic measure from z0 on the discs of the nodes with index > j and of a maximum point of |w_n|, by the capacitance matrix.
Checks: (3.1), (3.3): log||w_n|| - log|w_n(z0)| <= sum_j p_j, p_j = G_j(x_j) - G_j(infinity) <= G_j(x_j)  (tau=1, DEL->0: no cost of changes);
        (3.2): sum_j G_j(x_j)^2 <= 3 Lam1 (gamma_{n-1}-gamma_{-1});   the identity for S_k in the proof of Lemma 3."""
import numpy as np, sys
DEL=1e-9
def square(M):
    t=(np.arange(M)+.5)/M*2-1; return np.concatenate([t-1j,1+1j*t,-t+1j,-1-1j*t])
def leja(Z,n,i0):
    L=np.zeros(len(Z)); idx=[i0]
    for m in range(1,n+1):
        with np.errstate(divide='ignore'): L=L+np.log(abs(Z-Z[idx[-1]]))
        idx.append(int(np.argmax(L)))
    return Z[idx]                                   # n+1 points; the last one is a maximum point of |w_n|
K=lambda a,b: -np.log(np.maximum(abs(a[:,None]-b[None,:]),DEL))
def kriging(Y,z0):                                  # law m on the discs around Y and c=G_W(z0,infinity)
    k=len(Y); A=np.zeros((k+1,k+1)); A[:k,:k]=K(Y,Y); A[:k,k]=-1; A[k,:k]=1; rhs=np.append(K(np.array([z0]),Y)[0],1.); s=np.linalg.solve(A,rhs); return s[:k],s[k]
def run(n,i0,l,seed):
    X=leja(square(4000),n,i0); zeta=X[n]; x=X[:n]; rng=np.random.default_rng(seed); z0=x[l]+3*DEL*np.exp(2j*np.pi*rng.random())*1.0
    lw=lambda z: np.log(abs(z-x)).sum(); lhs=lw(zeta)-lw(z0); sp=0.; sg=0.; s2=0.; mx=0.; gam=[]
    for j in range(n-1,-1,-1):
        Y=np.concatenate([[zeta],x[j+1:]]); m,c=kriging(Y,z0); p=K(np.array([z0]),x[j:j+1])[0,0]-(m*K(Y,x[j:j+1])[:,0]).sum(); G=p+c
        sp+=p; sg+=G; s2+=G*G; mx=max(mx,G); gam.append(-(m*K(Y,np.array([z0]))[:,0]).sum()+c)
        assert m.min()>-1e-9
    Y=np.concatenate([[zeta],x]); m,c=kriging(Y,z0); gam.append(-(m*K(Y,np.array([z0]))[:,0]).sum()+c)
    Lam1=2*np.log(4/DEL); print(f"n={n:4d} node l={l:4d}: h_n(z0)={lhs:7.3f} <= sum p_j={sp:8.3f} <= sum G_j={sg:8.3f}; sum G_j^2={s2:8.2f} <= 3 Lam1 (gamma drop)={3*Lam1*(gam[0]-gam[-1]):9.1f}; drop={gam[0]-gam[-1]:.2f}")
    assert lhs<=sp+1e-5 and sp<=sg+1e-9 and s2<=3*Lam1*(gam[0]-gam[-1])
    return x,zeta
def blocks(x,k,y):                                  # identity in the proof of Lemma 3 at the point y
    n=len(x); Jk=x[max(0,n-2**(k+1)+1):n-2**k+1]; Jm=x[n-2**k+1:n-2**(k-1)+1]; m,c=kriging(Jm,y); G=lambda t: K(np.array([y]),t[None])[0,0]-(m*K(Jm,t[None])[:,0]).sum()+c
    S=sum(G(t) for t in Jk); lw=lambda N,z: np.log(np.maximum(abs(z-N),DEL)).sum(); E=lambda N: (m*np.array([lw(N,t) for t in Jm])).sum()-lw(N,y)
    return S,E(Jk)-len(Jk)/len(Jm)*E(Jm)
if __name__=="__main__":
    for n,i0 in ((40,0),(100,1234),(200,0),(200,1999)):
        for l in (0,n//3,n-2): x,zeta=run(n,i0,l,1)
    for k in (2,4,6): print("identity in Lemma 3, k=%d: %.9f %.9f"%((k,)+blocks(x,k,.31-1j+1e-3j)))
