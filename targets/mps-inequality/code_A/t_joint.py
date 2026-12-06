import numpy as np, time, sys
from core import *
N = int(sys.argv[1]); starts = int(sys.argv[2]); gmax=float(sys.argv[3]) if len(sys.argv)>3 else 3.0
best = (np.inf,None,None)
t0=time.time()
for s in range(starts):
    lam, a, R = optimize_joint(N, gmax=gmax, seed=s, eps=1e-3, maxiter=2000)
    # refine with smaller eps
    lam, a, R = optimize_joint(N, g0=np.diff(lam)-1, a0=a, gmax=gmax, seed=s, eps=1e-5, maxiter=2000)
    r_true = ratio(lam, a, M=int(16*lam[-1]+400))
    if r_true < best[0]:
        best = (r_true, lam, a)
    print(s, round(r_true,5), "gaps-1:", np.round(np.diff(lam)-1,3), flush=True)
r, lam, a = best
print("BEST", r, "time", time.time()-t0)
print("lam", np.round(lam,4))
print("|a|", np.round(np.abs(a)/np.abs(a).max(),3))
r2, a2 = best_coeffs(lam, b0=a)
print("polished inner SOCP ratio:", r2)
np.save(f"best_joint_N{N}.npy", np.concatenate([lam, a2.real, a2.imag]))
