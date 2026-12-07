"""Numerical evidence, not a proof (Section 8.4 of the paper): bigon faces at vertices of degree 3.  A face of the
skeleton is a bigon iff its zero a has S(a) = 2.  Two bigon faces at a vertex of degree 3 form a theta
(Proposition 8.4).  Records, for degree-3 maxima, the number of bigon faces, the number of distinct far ends of
their three edges, and the fraction of bigons among all basins in the window.  Uses the Monte Carlo pipeline of the
companion paper on neighbouring basins (imported read-only from paper/gef-basins/code/montecarlo).
usage: theta_search.py SEED0 NSEEDS WORKERS"""
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["NUMBA_CACHE_DIR"] = os.path.join(tempfile.gettempdir(), "numba_cache_skeleton")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "gef-basins", "code", "montecarlo"))

import numpy as np
from multiprocessing import Pool

R, RINT, RW = 16.0, 15.5, 8.0


def work(seed):
    import pipeline as PL
    S = PL.compute_structure(seed, R, RINT)
    st, tg = S.st, S.tg
    msad, szero = {}, {}
    for q in range(len(S.sidx)):
        for r in (2, 3):
            if st[q, r] == 1:
                msad.setdefault(int(tg[q, r]), []).append(q)
        for r in (0, 1):
            if st[q, r] == 1:
                szero[int(tg[q, r])] = szero.get(int(tg[q, r]), 0) + 1
    hist = [0, 0, 0, 0]
    far, thetas = [], []
    for m in np.where(np.abs(S.mx) < RW)[0]:
        qs = msad.get(int(m), [])
        if len(qs) != 3 or not all(np.all(st[q] == 1) for q in qs):
            continue
        basins = {int(tg[q, i]) for q in qs for i in (0, 1)}
        nb2 = sum(1 for a in basins if szero.get(a, 0) == 2)
        hist[min(nb2, 3)] += 1
        ends = sorted(int(tg[q, 2]) if int(tg[q, 3]) == int(m) else int(tg[q, 3]) for q in qs)
        far.append(len(set(ends)))
        if nb2 >= 2:
            m2 = ends[0]
            q2 = msad.get(m2, [])
            M2 = len({int(tg[q, i]) for q in q2 for i in (0, 1)})
            nbr2 = sum(1 for q in set(q2) if tg[q, 2] == tg[q, 3])
            thetas.append((seed, int(m), complex(S.mx[m]), len(set(ends)), m2, complex(S.mx[m2]), len(q2), M2, nbr2))
    zin = [a for a in szero if abs(S.Z[a]) < RW]
    nbig = sum(1 for a in zin if szero[a] == 2)
    return hist, far, nbig, len(zin), thetas


if __name__ == "__main__":
    seed0, nseeds, workers = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    H = np.zeros(4, int)
    F = []
    NB = NZ = 0
    TH = []
    with Pool(workers) as pool:
        for h, far, nb, nz, th in pool.imap_unordered(work, range(seed0, seed0 + nseeds)):
            H += np.array(h)
            F += far
            NB += nb
            NZ += nz
            TH += th
    F = np.array(F)
    print("seeds %d..%d: %d degree-3 maxima" % (seed0, seed0 + nseeds - 1, H.sum()))
    print("number of bigon faces at a degree-3 maximum (0,1,2,3):", H.tolist())
    print("distinct far ends of the 3 edges (1,2,3):", [int((F == k).sum()) for k in (1, 2, 3)])
    print("bigon fraction among zeros counted: %.4f (%d of %d)" % (NB / max(NZ, 1), NB, NZ))
    print("thetas (degree-3 maxima with >= 2 bigon faces):", len(TH))
    for t in TH:
        print("  seed %d v=%d at %s, far ends %d; m=%d at %s: deg %d, M %d, bridges %d" % t)
