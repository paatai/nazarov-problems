# Curated by Paata Ivanisvili
# Issue 1 of the report: phi = 2 eps cos(2 pi x) has unboundedly many eigenvalues >= eps on L^2_{A_n}, p = 3/4.
# phi = 2*eps*cos(2 pi x): |phi|<=1, coefficients <= eps; number of eigenvalues >= eps of the compression to L^2_{A_n}
import numpy as np
rng=np.random.default_rng(1)
p=.75; eps=.1
for n in (10**2,10**3,10**4,10**5,10**6):
    A=np.sort(rng.choice(n,int(n**p),replace=False)); d=np.diff(A)==1
    # components (runs) with at least two elements: each has an eigenvalue >= eps (path graph: 2cos(pi/(k+1))>=1)
    runs=int(np.sum(d&~np.r_[False,d[:-1]]))
    print(n,len(A),'eigenvalues >= eps: at least',runs)
