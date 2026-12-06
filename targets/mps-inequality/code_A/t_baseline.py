import numpy as np, time
from core import *
for N in [4, 8, 16, 32]:
    lam = np.arange(N, dtype=float)
    t0=time.time()
    r, a = best_coeffs(lam, M=None, b0=np.ones(N))
    r2, a2 = best_coeffs(lam, M=None, b0=np.exp(2j*np.pi*np.random.rand(N)))
    print(N, "int consecutive: best ratio", round(r,5), round(r2,5), "time", round(time.time()-t0,2))
    print("   |a| profile:", np.round(np.abs(a)/np.abs(a).max(),3)[:12])
    # Dirichlet kernel ratio
    print("   Dirichlet ratio:", ratio(lam, np.ones(N)))
