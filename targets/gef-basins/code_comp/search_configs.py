"""Search for explicit entire functions g (polynomials with prescribed zeros) whose potential
U = log|g| - |z|^2/2 has a loop saddle or a double edge (two saddles joining the same pair of finite zeros).
Configurations: triangular lattice of density 1/pi in |z| < R0, zeros removed in |z| < r_hole, plus inserted
zeros.  Any robust configuration found is (by the GEF support theorem) seen by the GEF with positive probability."""
import os
import sys

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_gefms")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import json
import math
import numpy as np
import pipeline as PL

A_TRI = math.sqrt(2 * math.pi / math.sqrt(3))     # spacing of the triangular lattice of density 1/pi


def lattice(R0, rot=0.0, shift=0j, sigma=0.0, rng=None):
    n = int(R0 / A_TRI) + 3
    pts = []
    w = A_TRI * complex(0.5, math.sqrt(3) / 2)
    for i in range(-2 * n, 2 * n + 1):
        for j in range(-2 * n, 2 * n + 1):
            p = i * A_TRI + j * w
            if abs(p) < R0 + 2 * A_TRI:
                pts.append(p)
    pts = (np.array(pts) + shift) * np.exp(1j * rot)
    if sigma > 0:
        pts = pts + sigma * (rng.standard_normal(len(pts)) + 1j * rng.standard_normal(len(pts))) / math.sqrt(2)
    return pts[np.abs(pts) < R0]


def analyze(zs, R=7.0, Rint=6.5, Rloc=4.0):
    S = PL.compute_structure(0, R, Rint, model="zeros", zeros_in=zs, tracer="c")
    ok = np.all(S.st == 1, axis=1)
    tg = S.tg
    sad_tr = S.sad[S.sidx]
    res = dict(n_sad=int(len(S.sidx)), n_ok=int(ok.sum()), loops=[], doubles=[])
    pairs = {}
    for q in np.where(ok)[0]:
        a, b = int(tg[q, 0]), int(tg[q, 1])
        if a == b:
            res["loops"].append(int(q))
        else:
            pairs.setdefault((min(a, b), max(a, b)), []).append(int(q))
    for k, qs in pairs.items():
        if len(qs) > 1:
            res["doubles"].append([k[0], k[1], qs])
    # keep only structures near the centre (well inside the computed region)
    res["loops"] = [q for q in res["loops"] if abs(sad_tr[q]) < Rloc]
    res["doubles"] = [d for d in res["doubles"] if min(abs(sad_tr[q]) for q in d[2]) < Rloc]
    return S, res


if __name__ == "__main__":
    out = []
    found = []
    for r_hole in (2.0, 2.5, 3.0, 3.5):
        for d in (1.2, 1.5, 1.8, 2.1, 2.4, 2.7):
            if d > r_hole - 0.3:
                continue
            for rot in (0.0, math.pi / 6):
                L = lattice(14.0, rot=rot)
                L = L[np.abs(L) > r_hole]
                zs = np.concatenate([L, [d, -d]])
                S, res = analyze(zs)
                rec = dict(r_hole=r_hole, d=d, rot=rot, n_loops=len(res["loops"]), n_doubles=len(res["doubles"]),
                           n_max_center=int(np.sum(np.abs(S.mx) < 1.0)))
                print(rec, flush=True)
                out.append(rec)
                if res["loops"] or res["doubles"]:
                    found.append(dict(rec, loops=res["loops"], doubles=res["doubles"]))
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "search_hole_dipole.json"), "w") as fh:
        json.dump(dict(scan=out, found=found), fh, indent=1)
