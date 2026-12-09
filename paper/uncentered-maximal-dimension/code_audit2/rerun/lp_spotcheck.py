"""Audit 2: spot-check a few (FPL) LP/MILP instances with the stored functions (copied read-only from code/).
Scaled-down Trotter sets (32,6),(32,12),(48,16) and two rerun_fpl cases; prints LP excess and whether the MILP returned a
partition (solver output, floating point)."""
import json, time
import numpy as np
import fpl_lp_nd as F
import fpl_lp_2d as F2

def two_holes(L, g):
    U = np.ones((L, L), bool); r = L // 2; c0 = (L - g - 2) // 2
    U[r, c0] = False; U[r, c0 + g + 1] = False
    return U

for (L, g) in [(32, 6), (32, 12), (48, 16)]:
    t0 = time.time(); r = F.tau(two_holes(L, g), integral=True, tl=90)
    r.update({"name": f"sq{L}_two_holes_gap{g}", "sec": round(time.time() - t0, 1)}); print(json.dumps(r), flush=True)
N = 24; y, x = np.mgrid[0:N, 0:N]
r = F2.tau(F2.disc(N, 10.5), integral=True); r["name"] = "2d24:disc_R10.5"; r["rel_excess"] = r["tau_lp"] / r["area"] - 1
print(json.dumps(r), flush=True)
t0 = time.time(); r = F.tau(F.ball(10, 4.6, 3, hole=2.2), integral=True); r["name"] = "3d10:shell_4.6_2.2"; r["sec"] = round(time.time()-t0, 2)
print(json.dumps(r), flush=True)
