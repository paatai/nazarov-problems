# Curated by Paata Ivanisvili
"""Theorem 1.4(2), constant C_0^2*gamma/2: the count over levels in its proof. Evidence only; no proof uses it."""
import numpy as np
rng=np.random.default_rng(3)
def lower(N,g,m,J):       # sum over levels with the largest allowed number of missing indices
    return sum(np.log((J+1)/(N**(1-g*(1-i/m))+1)) for i in range(1,m))/m/np.log(N)
for g in (1.,.5,.2):
    print("gamma=%.1f:"%g,["N=1e%d m=%d: %.4f (limit gamma(m-1)/(2m)=%.4f)"%(e,m,lower(10.**e,g,m,10.**e),g*(m-1)/(2*m)) for e,m in ((12,5),(60,20),(200,50))])
bad=0                     # sum_j ln(n_j+1)/j >= (ln N/m) sum_i sum_{n_j>=N^{i/m}} 1/j  and  inner sum >= ln((J+1)/(B+1))
for t in range(3000):
    N=10**rng.uniform(1,6); J=int(rng.integers(1,400)); m=int(rng.integers(2,12)); n=np.floor(N**rng.uniform(0,1.1,J)).clip(1); j=np.arange(1,J+1)
    L=(np.log(n+1)/j).sum(); R=0
    for i in range(1,m):
        ok=n>=N**(i/m); S=(1/j[ok]).sum(); R+=S; B=(~ok).sum(); bad+=S<np.log((J+1)/(B+1))-1e-12
    bad+=L<np.log(N)/m*R-1e-9
print("violations of the two elementary inequalities in 3000 random cases:",bad)
