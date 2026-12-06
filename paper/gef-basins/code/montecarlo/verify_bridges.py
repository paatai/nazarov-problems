"""Per-maximum check of the identity deg(m) - M(m) = #(bridge saddles at m) (a bridge = saddle whose two ascending
separatrices end at the same maximum), and of the face-walk structure, on GEF samples.  Also records the bridge
components (pendant zeros vs larger enclosed trees).  Usage: python3 verify_bridges.py SEED0 NSEEDS WORKERS"""
import os
import sys

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_gefms")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import json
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
    zdeg = np.zeros(len(S.Z), int)
    for q in range(len(S.sidx)):
        for r in (0, 1):
            if st[q, r] == 1:
                zdeg[tg[q, r]] += 1
    n_max = n_ok = n_bad = 0
    n_bridge = n_bridge_pendant = 0
    hist = {}
    for m in np.where(np.abs(S.mx) < RW)[0]:
        qs = msad.get(int(m), [])
        if not all(np.all(st[q] == 1) for q in qs):
            continue
        deg = len(qs)
        M = len(set(int(tg[q, 0]) for q in qs) | set(int(tg[q, 1]) for q in qs))
        nb = sum(1 for q in set(qs) if tg[q, 2] == tg[q, 3]) 
        n_max += 1
        n_ok += int(deg - M == nb)
        n_bad += int(deg - M != nb)
        hist[nb] = hist.get(nb, 0) + 1
        for q in set(qs):
            if tg[q, 2] == tg[q, 3]:
                n_bridge += 1
                a, b = int(tg[q, 0]), int(tg[q, 1])
                n_bridge_pendant += int(zdeg[a] == 1 or zdeg[b] == 1)
    return dict(seed=seed, n_max=n_max, n_ok=n_ok, n_bad=n_bad, n_bridge=n_bridge, n_bridge_pendant=n_bridge_pendant,
                hist=hist)


if __name__ == "__main__":
    seed0, nseeds, workers = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    work(seed0 + 10 ** 7)
    res = []
    with Pool(workers) as pool:
        for r in pool.imap_unordered(work, range(seed0, seed0 + nseeds)):
            res.append(r)
    tot = {k: sum(r[k] for r in res) for k in ("n_max", "n_ok", "n_bad", "n_bridge", "n_bridge_pendant")}
    h = {}
    for r in res:
        for k, v in r["hist"].items():
            h[int(k)] = h.get(int(k), 0) + v
    tot["hist_bridges_per_max"] = dict(sorted(h.items()))
    tot["seed0"], tot["nseeds"], tot["window"] = seed0, nseeds, RW
    print(tot)
    os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results"), exist_ok=True)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "bridges_check.json"), "w") as fh:
        json.dump(tot, fh, indent=1)
