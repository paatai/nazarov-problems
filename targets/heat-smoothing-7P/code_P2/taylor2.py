# Curated by Paata Ivanisvili
# Local problem at s = 1 as in taylor.py, but with ALL u in (0,infinity) (necessary for real-analytic a, beta: a positive analytic kernel stays positive under analytic continuation).
import time, numpy as np, sys
from taylor import solve
for m, nu in ((2, 24), (3, 24), (4, 20), (5, 20)):
    th = np.pi*(np.arange(nu)+.5)/nu; t01 = (1-np.cos(th))/2; U = 2*t01/(1-t01)
    t = time.time(); r = solve(m, U=U, eps=1e-14, prec=300, it=400); print(f'm={m} nu={nu} u in ({U[0]:.4f},{U[-1]:.0f}): c_loc_all_u = {r[0][0]:.8f} viol {r[1]:.0e} {r[2].get("phasevalue")} {time.time()-t:.1f}s', flush=True)
