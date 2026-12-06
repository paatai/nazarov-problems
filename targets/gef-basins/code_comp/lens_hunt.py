"""Targeted search for double edges / loop saddles in GEF samples: only saddles within DIST of a near-degenerate
maximum (det Hess < DMAX) are traced.  Usage: python3 lens_hunt.py SEED0 NSEEDS WORKERS TAG [R Rc DMAX DIST]"""
import os
import sys

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_gefms")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import json
import time
import numpy as np
from multiprocessing import Pool

PAR = dict(R=14.0, Rc=12.0, DMAX=0.1, DIST=0.6)


def work(seed):
    import gefms as G
    import pipeline as PL
    R, Rc, DMAX, DIST = PAR["R"], PAR["Rc"], PAR["DMAX"], PAR["DIST"]
    S = PL.compute_structure(seed, R, R - 0.5, trace_radius=0.0, check_cells=False)
    young = np.where((np.abs(S.mx) < Rc) & (S.Dm < DMAX))[0]
    rows = sorted({int(i) for m in young for i in np.where(np.abs(S.sad - S.mx[m]) < DIST)[0]})
    rec = dict(seed=seed, n_young=len(young), n_traced=len(rows), n_sad_Rc=int(np.sum(np.abs(S.sad) < Rc)),
               n_max_Rc=int(np.sum(np.abs(S.mx) < Rc)), found=[])
    if not rows:
        return rec
    sidx = np.array(rows, np.int64)
    zh, mh, sh = S.zh, S.mh, S.sh
    st, tg, ln, md, fp, adir = G.trace_all_c(S.sad, sidx, S.B, S.L, R + 0.5, S.Z, S.zcap, zh[0], zh[1], zh[2],
                                             S.mx, S.mcap, mh[0], mh[1], mh[2], sh[0], sh[1], sh[2],
                                             1e-6, 1e-10, 0.05, 40.0, 400000)
    ok = np.all(st == 1, axis=1)
    rec["n_resolved"] = int(ok.sum())
    pairs = {}
    for q in np.where(ok)[0]:
        a, b = int(tg[q, 0]), int(tg[q, 1])
        key = (min(a, b), max(a, b))
        pairs.setdefault(key, []).append(q)

    def c2(p):
        return [round(float(p.real), 10), round(float(p.imag), 10)]

    for key, qs in pairs.items():
        if key[0] == key[1] or len(qs) > 1:
            ms = sorted({int(tg[q, r]) for q in qs for r in (2, 3)})
            rec["found"].append(dict(kind="loop" if key[0] == key[1] else "double", zeros=[c2(S.Z[key[0]]), c2(S.Z[key[1]])],
                                     saddles=[dict(s=c2(S.sad[sidx[q]]), D=float(S.Ds[sidx[q]]),
                                                   maxima=[int(tg[q, 2]), int(tg[q, 3])],
                                                   min_dist_other_saddle=[float(x) for x in md[q]]) for q in qs],
                                     maxima={str(m): dict(m=c2(S.mx[m]), D=float(S.Dm[m])) for m in ms}))
    return rec


def init(p):
    PAR.update(p)


if __name__ == "__main__":
    seed0, nseeds, workers, tag = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    if len(sys.argv) > 5:
        PAR.update(R=float(sys.argv[5]), Rc=float(sys.argv[6]), DMAX=float(sys.argv[7]), DIST=float(sys.argv[8]))
    init(PAR)
    work(seed0 + 10 ** 7)
    t0 = time.time()
    res = []

    def save():
        tot = dict(params=PAR, seed0=seed0, nseeds_done=len(res), seeds_done=sorted(r["seed"] for r in res),
                   n_young=sum(r["n_young"] for r in res), n_traced=sum(r["n_traced"] for r in res),
                   n_resolved=sum(r.get("n_resolved", 0) for r in res), n_sad_Rc=sum(r["n_sad_Rc"] for r in res),
                   n_max_Rc=sum(r["n_max_Rc"] for r in res),
                   found=[dict(f, seed=r["seed"]) for r in res for f in r["found"]], time_s=time.time() - t0)
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", f"lens_hunt_{tag}.json"),
                  "w") as fh:
            json.dump(tot, fh)
        return tot

    with Pool(workers, initializer=init, initargs=(PAR,)) as pool:
        for i, r in enumerate(pool.imap_unordered(work, range(seed0, seed0 + nseeds), chunksize=4)):
            res.append(r)
            for f in r["found"]:
                print("FOUND", r["seed"], f["kind"], f["zeros"], [(s["s"], round(s["D"], 4)) for s in f["saddles"]],
                      flush=True)
            if (i + 1) % 500 == 0:
                print(f"{i+1}/{nseeds} {time.time()-t0:.0f}s young {sum(x['n_young'] for x in res)} "
                      f"found {sum(len(x['found']) for x in res)}", flush=True)
            if (i + 1) % 1000 == 0:
                save()
    tot = save()
    print({k: v for k, v in tot.items() if k not in ("found", "seeds_done")}, "found:", len(tot["found"]))
    print("DONE", flush=True)
