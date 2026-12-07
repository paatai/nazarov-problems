"""Numerical evidence, not a proof (Section 7.5 of the paper): degrees of the vertices of the skeleton that carry a
loop, on GEF samples computed with the Monte Carlo pipeline of the companion paper on neighbouring basins (imported
read-only from paper/gef-basins/code/montecarlo).  By Theorem 1.4(d), a loop at a vertex of degree 3 forces an
isthmus, i.e. a loop saddle.  Also counts loop saddles (tg[q,0] == tg[q,1]).
usage: bridge_degrees.py SEED0 NSEEDS WORKERS"""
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
    degs_all, degs_bridge, loops = [], [], 0
    for q in range(len(S.sidx)):
        if np.all(st[q] == 1) and tg[q, 0] == tg[q, 1] and abs(S.sad[S.sidx[q]]) < RW:
            loops += 1
    for m in np.where(np.abs(S.mx) < RW)[0]:
        qs = msad.get(int(m), [])
        if not all(np.all(st[q] == 1) for q in qs):
            continue
        deg = len(qs)
        degs_all.append(deg)
        nb = sum(1 for q in set(qs) if tg[q, 2] == tg[q, 3])
        if nb:
            degs_bridge.append(deg)
    return dict(degs_all=degs_all, degs_bridge=degs_bridge, loops=loops)


if __name__ == "__main__":
    seed0, nseeds, workers = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    res = []
    with Pool(workers) as pool:
        for r in pool.imap_unordered(work, range(seed0, seed0 + nseeds)):
            res.append(r)
    da = np.concatenate([r["degs_all"] for r in res]); db = np.concatenate([r["degs_bridge"] for r in res])
    ha = {int(k): int(v) for k, v in zip(*np.unique(da, return_counts=True))}
    hb = {int(k): int(v) for k, v in zip(*np.unique(db, return_counts=True))}
    print("seeds %d..%d: %d maxima, %d bridge vertices" % (seed0, seed0 + nseeds - 1, da.size, db.size))
    print("degree histogram, all maxima:", ha)
    print("degree histogram, bridge vertices:", hb)
    print("bridge vertices of degree 3:", hb.get(3, 0), "(prediction: 0 unless a loop saddle is present)")
    print("loop saddles in the window:", sum(r["loops"] for r in res))
    print("P(deg=3) among all maxima: %.4f; expected deg-3 bridge vertices if independent: %.1f"
          % (ha.get(3, 0) / da.size, db.size * ha.get(3, 0) / da.size))
