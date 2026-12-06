"""Perturbed triangular lattices of density 1/pi (zeros z_j = lattice + sigma * complex Gaussian), polynomial
g = prod (z - z_j), U = log|g| - |z|^2/2.  Counts loop saddles / double edges among saddles whose four separatrices
are resolved, and records explicit examples.  Usage: python3 search_lattice.py SIGMA NSAMP SEED0 WORKERS TAG"""
import os
import sys

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_gefms")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import json
import math
import time
import numpy as np
from multiprocessing import Pool

R, RINT, R0, RW = 14.0, 13.5, 19.0, 6.0


def zeros_for(sigma, seed):
    import search_configs as SC
    rng = np.random.default_rng(seed)
    rot = 2 * math.pi * rng.random()
    shift = SC.A_TRI * complex(rng.random(), rng.random())
    return SC.lattice(R0 + 3, rot=rot, shift=shift, sigma=sigma, rng=rng)


def work(args):
    sigma, seed = args
    import pipeline as PL
    zs = zeros_for(sigma, seed)
    S = PL.compute_structure(seed, R, RINT, model="zeros", zeros_in=zs, tracer="c")
    out = PL.graph_stats2(S, RW, RW - 1.0)
    sad_tr = S.sad[S.sidx]
    ok = np.all(S.st == 1, axis=1)
    inner = ok & (np.abs(sad_tr) < R - 2.0)
    tg = S.tg
    loops = [int(q) for q in np.where(inner & (tg[:, 0] == tg[:, 1]))[0]]
    pairs = {}
    for q in np.where(inner)[0]:
        if tg[q, 0] != tg[q, 1]:
            pairs.setdefault((int(min(tg[q, 0], tg[q, 1])), int(max(tg[q, 0], tg[q, 1]))), []).append(int(q))
    doubles = [[k[0], k[1], v] for k, v in pairs.items() if len(v) > 1]

    def c2(p):
        return [round(float(p.real), 8), round(float(p.imag), 8)]

    ex = []
    for q in loops[:2]:
        ex.append(dict(kind="loop", seed=seed, sigma=sigma, saddle=c2(sad_tr[q]), D=float(S.Ds[S.sidx[q]]),
                       zero=c2(S.Z[tg[q, 0]]), maxima=[c2(S.mx[tg[q, 2]]), c2(S.mx[tg[q, 3]])],
                       min_dist_other_saddle=[float(x) for x in S.md[q]]))
    for a, b, qs in doubles[:2]:
        ex.append(dict(kind="double", seed=seed, sigma=sigma, zeros=[c2(S.Z[a]), c2(S.Z[b])],
                       saddles=[c2(sad_tr[q]) for q in qs], D=[float(S.Ds[S.sidx[q]]) for q in qs],
                       maxima=[[c2(S.mx[tg[q, 2]]), c2(S.mx[tg[q, 3]])] for q in qs],
                       min_dist_other_saddle=[[float(x) for x in S.md[q]] for q in qs]))
    return dict(sigma=sigma, seed=seed, n_inner=int(inner.sum()), n_loops=len(loops), n_doubles=len(doubles),
                nz=out["nz"], ns=out["ns"], nm=out["nm"], hS=out["hS"].tolist(), hdeg=out["hdeg"].tolist(),
                hM=out["hM"].tolist(), cyc_bad=out["cyc_bad_zero"] + out["cyc_bad_max"],
                M_gt_deg=out["n_M_gt_deg"], examples=ex)


if __name__ == "__main__":
    sigma = float(sys.argv[1])
    nsamp = int(sys.argv[2])
    seed0 = int(sys.argv[3])
    workers = int(sys.argv[4])
    tag = sys.argv[5]
    t0 = time.time()
    work((sigma, seed0 + 10 ** 7))
    res = []
    with Pool(workers) as pool:
        for r in pool.imap_unordered(work, [(sigma, seed0 + i) for i in range(nsamp)]):
            res.append(r)
    agg = dict(sigma=sigma, nsamp=len(res), n_inner=sum(r["n_inner"] for r in res),
               n_loops=sum(r["n_loops"] for r in res), n_doubles=sum(r["n_doubles"] for r in res),
               nz=sum(r["nz"] for r in res), ns=sum(r["ns"] for r in res), nm=sum(r["nm"] for r in res),
               hS=np.sum([r["hS"] for r in res], axis=0).tolist(), hdeg=np.sum([r["hdeg"] for r in res], axis=0).tolist(),
               hM=np.sum([r["hM"] for r in res], axis=0).tolist(), cyc_bad=sum(r["cyc_bad"] for r in res),
               M_gt_deg=sum(r["M_gt_deg"] for r in res),
               examples=[e for r in res for e in r["examples"]][:40], time_s=time.time() - t0)
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
    with open(os.path.join(outdir, f"lattice_{tag}.json"), "w") as fh:
        json.dump(agg, fh)
    hS = np.array(agg["hS"])
    hdeg = np.array(agg["hdeg"])
    print(f"sigma={sigma}: samples {agg['nsamp']}, resolved inner saddles {agg['n_inner']}, loops {agg['n_loops']}, "
          f"doubles {agg['n_doubles']}, E S={np.dot(np.arange(len(hS)), hS)/max(hS.sum(),1):.3f}, "
          f"P(S=1)={hS[1]/max(hS.sum(),1):.3f}, E deg={np.dot(np.arange(len(hdeg)), hdeg)/max(hdeg.sum(),1):.2f}, "
          f"min deg={np.nonzero(hdeg)[0].min() if hdeg.sum() else -1}, maxima/zeros={agg['nm']/max(agg['nz'],1):.3f}, "
          f"cyc_bad={agg['cyc_bad']}, M>deg={agg['M_gt_deg']}, time {agg['time_s']:.0f}s", flush=True)
