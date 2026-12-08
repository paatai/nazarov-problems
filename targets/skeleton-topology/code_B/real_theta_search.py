"""Numerical search (evidence only): theta blobs in the REAL Gaussian entire function f = sum xi_k z^k/sqrt(k!),
xi_k iid real N(0,1).  Uses the Monte Carlo pipeline of paper/gef-basins (read-only import); only the coefficient
sampler is replaced.  For every local maximum v in |z| < RW of degree 3 whose three saddles are fully traced, count the
faces at v that are bigons (zeros a with S(a) = 2) and record the thetas (>= 2 bigon faces).
usage: real_theta_search.py SEED0 NSEEDS WORKERS [R=12] [RW=7]"""
import os
import sys
import tempfile

os.environ["NUMBA_CACHE_DIR"] = os.path.join(tempfile.gettempdir(), "numba_cache_skeleton")
for v in ("OMP_NUM_THREADS", "NUMBA_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
sys.dont_write_bytecode = True
sys.path.insert(0, "/workspace/paper/gef-basins/code/montecarlo")

import numpy as np
from multiprocessing import Pool

R = float(sys.argv[4]) if len(sys.argv) > 4 else 12.0
RW = float(sys.argv[5]) if len(sys.argv) > 5 else 7.0


def work(seed):
    import gefms as G
    import pipeline as PL

    def sx(sd, K):
        rng = np.random.default_rng(sd)
        return rng.standard_normal(K) + 0j

    G.sample_xi = sx
    S = PL.compute_structure(seed, R, R - 0.5)
    st, tg = S.st, S.tg
    msad, szero = {}, {}
    for q in range(len(S.sidx)):
        for r in (2, 3):
            if st[q, r] == 1:
                msad.setdefault(int(tg[q, r]), []).append(q)
        for r in (0, 1):
            if st[q, r] == 1:
                szero[int(tg[q, r])] = szero.get(int(tg[q, r]), 0) + 1
    hist_real = [0, 0, 0, 0]
    hist_off = [0, 0, 0, 0]
    thetas = []
    for m in np.where(np.abs(S.mx) < RW)[0]:
        qs = msad.get(int(m), [])
        if len(qs) != 3 or not all(np.all(st[q] == 1) for q in qs):
            continue
        basins = {int(tg[q, i]) for q in qs for i in (0, 1)}
        nb2 = sum(1 for a in basins if szero.get(a, 0) == 2)
        isreal = abs(S.mx[m].imag) < 1e-8
        (hist_real if isreal else hist_off)[min(nb2, 3)] += 1
        if nb2 >= 2:
            ends = sorted(int(tg[q, 2]) if int(tg[q, 3]) == int(m) else int(tg[q, 3]) for q in qs)
            m2 = ends[0]
            q2 = msad.get(m2, [])
            M2 = len({int(tg[q, i]) for q in q2 for i in (0, 1)})
            nbr2 = sum(1 for q in set(q2) if tg[q, 2] == tg[q, 3])
            bz = sorted(a for a in basins if szero.get(a, 0) == 2)
            other = [a for a in basins if szero.get(a, 0) != 2]
            thetas.append((seed, int(m), complex(S.mx[m]), len(set(ends)), m2, complex(S.mx[m2]), len(q2), M2, nbr2,
                           [complex(S.Z[a]) for a in bz], [(complex(S.Z[a]), szero.get(a, 0)) for a in other]))
    nbad = int(np.sum(st != 1))
    return hist_real, hist_off, thetas, nbad


if __name__ == "__main__":
    seed0, nseeds, workers = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    HR = np.zeros(4, int)
    HO = np.zeros(4, int)
    TH = []
    NBAD = 0
    with Pool(workers) as pool:
        for hr, ho, th, nbad in pool.imap_unordered(work, range(seed0, seed0 + nseeds)):
            HR += np.array(hr)
            HO += np.array(ho)
            TH += th
            NBAD += nbad
    print("real GEF, seeds %d..%d, R=%.1f, window |z|<%.1f" % (seed0, seed0 + nseeds - 1, R, RW))
    print("degree-3 maxima ON the real axis: %d; bigon faces (0,1,2,3): %s" % (HR.sum(), HR.tolist()))
    print("degree-3 maxima OFF the real axis: %d; bigon faces (0,1,2,3): %s" % (HO.sum(), HO.tolist()))
    print("separatrix tracings with status != 1:", NBAD)
    print("thetas (degree-3 maxima with >= 2 bigon faces):", len(TH))
    for t in TH:
        print("  seed %d v=%d at %s, far ends %d; m=%d at %s: deg %d, M %d, loops %d; bigon zeros %s; third face %s" % t)
