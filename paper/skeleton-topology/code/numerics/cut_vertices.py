"""Numerical evidence, not a proof (Section 10 of the paper): test of deg(m) - M(m) = number of loops at m
(Question 12.4 of the companion paper on neighbouring basins).  Uses the Monte Carlo pipeline of the companion paper on neighbouring basins (imported read-only from
paper/gef-basins/code/montecarlo).  M(m) = number of distinct zeros reached by the descending separatrices of the
saddles whose ascending separatrices end at m.
usage: cut_vertices.py SEED0 NSEEDS WORKERS"""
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
    msad = {}
    for q in range(len(S.sidx)):
        for r in (2, 3):
            if st[q, r] == 1:
                msad.setdefault(int(tg[q, r]), []).append(q)
    n, nbr, bad = 0, 0, []
    for m in np.where(np.abs(S.mx) < RW)[0]:
        qs = msad.get(int(m), [])
        if not qs or not all(np.all(st[q] == 1) for q in qs):
            continue
        deg = len(qs)
        M = len({int(tg[q, i]) for q in qs for i in (0, 1)})
        nb = sum(1 for q in set(qs) if tg[q, 2] == tg[q, 3])
        n += 1
        nbr += nb
        if deg - M != nb:
            bad.append((seed, int(m), complex(S.mx[m]), deg, M, nb))
    return n, nbr, bad


if __name__ == "__main__":
    seed0, nseeds, workers = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    N = NB = 0
    BAD = []
    with Pool(workers) as pool:
        for n, nb, bad in pool.imap_unordered(work, range(seed0, seed0 + nseeds)):
            N += n
            NB += nb
            BAD += bad
    print("seeds %d..%d: %d maxima tested, %d bridges at them" % (seed0, seed0 + nseeds - 1, N, NB))
    print("maxima with deg - M != #bridges:", len(BAD))
    for b in BAD:
        print("  seed %d max %d at %s: deg %d, M %d, bridges %d" % b)
