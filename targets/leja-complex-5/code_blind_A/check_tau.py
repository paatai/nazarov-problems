"""Floating-point sanity check for blind_reconstruction_A.md, (3.1)-(3.4) with tau<1 (not used in the proofs).
Random tau-Leja sequences on the boundary of a square: x_j is a random grid point with |w_j(x_j)| >= tau ||w_j||, chosen adversarially close to the threshold.
q_j is the mass of x_j in the harmonic measure of W_{j-1}. Check: h_n(z0) <= sum_j p_j + log(1/tau) sum_{j>=1} q_j, and q_j <= G_j(x_j)."""
import numpy as np
from check_inequalities import square, kriging, K, DEL
def tau_leja(Z,n,i0,tau,rng):
    L=np.zeros(len(Z)); idx=[i0]
    for m in range(1,n+1):
        with np.errstate(divide='ignore'): L=L+np.log(abs(Z-Z[idx[-1]]))
        if m==n: idx.append(int(np.argmax(L))); break
        ok=np.flatnonzero(L>=L.max()+np.log(tau)); low=ok[np.argsort(L[ok])[:max(1,len(ok)//10)]]; idx.append(int(rng.choice(low)))
    return Z[idx]
Z=square(4000)
for tau in (.5,.1,.01):
    for seed in (0,1):
        rng=np.random.default_rng(seed); n=150; X=tau_leja(Z,n,int(rng.integers(len(Z))),tau,rng); zeta,x=X[n],X[:n]
        for l in (0,70,n-2):
            z0=x[l]+3*DEL; lw=lambda z: np.log(abs(z-x)).sum(); lhs=lw(zeta)-lw(z0); sp=sq=0.; ok=True
            for j in range(n-1,-1,-1):
                Y=np.concatenate([[zeta],x[j+1:]]); m,c=kriging(Y,z0); p=K(np.array([z0]),x[j:j+1])[0,0]-(m*K(Y,x[j:j+1])[:,0]).sum(); q=kriging(np.concatenate([Y,x[j:j+1]]),z0)[0][-1]; sp+=p; sq+=q*(j>=1); ok&=q<=p+c+1e-12
            rhs=sp-np.log(tau)*sq; print(f"tau={tau:4.2f} seed {seed} node {l:3d}: h_n(z0)={lhs:7.3f}  sum p_j={sp:7.3f}  sum q_j={sq:6.3f}  bound={rhs:7.3f}  holds: {lhs<=rhs+1e-5}  q_j<=G_j: {ok}")
