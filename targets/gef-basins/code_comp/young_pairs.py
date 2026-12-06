"""Local structure around near-degenerate saddle/maximum pairs (|det Hess| small) in GEF samples.
Usage: python3 young_pairs.py SEED0 NSEEDS WORKERS DMAX"""
import os
import sys

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_gefms")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import json
import numpy as np
from multiprocessing import Pool

R, RINT, RW = 12.0, 11.5, 7.0
DMAX = 0.1


def work(seed):
    import pipeline as PL
    S = PL.compute_structure(seed, R, RINT, tracer="c")
    sad_tr = S.sad[S.sidx]
    ok = np.all(S.st == 1, axis=1)
    msad = {}
    for q in range(len(S.sidx)):
        for r in (2, 3):
            if S.st[q, r] == 1:
                msad.setdefault(int(S.tg[q, r]), []).append(q)
    out = []
    for q in np.where((np.abs(sad_tr) < RW) & (np.abs(S.Ds[S.sidx]) < DMAX))[0]:
        s = sad_tr[q]
        dm = np.abs(S.mx - s)
        m = int(np.argmin(dm))
        qs = msad.get(m, [])
        walk = []
        for qq in qs:
            walk.append([int(S.tg[qq, 0]), int(S.tg[qq, 1])])
        zeros_on_face = sorted(set(z for w in walk for z in w))
        out.append(dict(seed=seed, s=[float(s.real), float(s.imag)], D_s=float(S.Ds[S.sidx[q]]),
                        ok=bool(ok[q]), s_zeros=[int(S.tg[q, 0]), int(S.tg[q, 1])],
                        s_maxima=[int(S.tg[q, 2]), int(S.tg[q, 3])], nearest_max=m, dist=float(dm[m]),
                        D_m=float(S.Dm[m]), deg_m=len(qs), M_m=len(zeros_on_face),
                        s_to_nearest_max=bool(m in (int(S.tg[q, 2]), int(S.tg[q, 3]))),
                        face_edges=walk))
    return out


if __name__ == "__main__":
    seed0, nseeds, workers = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    DMAX = float(sys.argv[4])
    work(seed0 + 10 ** 7)
    res = []
    with Pool(workers) as pool:
        for r in pool.imap_unordered(work, range(seed0, seed0 + nseeds)):
            res.extend(r)
    res.sort(key=lambda d: abs(d["D_s"]))
    for d in res[:25]:
        print(f"seed {d['seed']} s=({d['s'][0]:.3f},{d['s'][1]:.3f}) D_s={d['D_s']:.4f} dist={d['dist']:.3f} "
              f"D_m={d['D_m']:.4f} s->max {d['s_maxima']} nearest {d['nearest_max']} (linked {d['s_to_nearest_max']}) "
              f"s zeros {d['s_zeros']} deg_m={d['deg_m']} M_m={d['M_m']} face={d['face_edges']}")
    print("n pairs", len(res), " linked:", sum(d["s_to_nearest_max"] for d in res),
          " deg_m distribution:", np.bincount([d["deg_m"] for d in res]).tolist())
    hist = np.bincount([d["deg_m"] for d in res], minlength=16).tolist()
    summary = dict(seed0=seed0, nseeds=nseeds, DMAX=DMAX, window=RW, n_pairs=len(res),
                   n_linked=int(sum(d["s_to_nearest_max"] for d in res)),
                   n_saddle_loop=int(sum(d["s_zeros"][0] == d["s_zeros"][1] for d in res)),
                   n_M_lt_deg=int(sum(d["M_m"] < d["deg_m"] for d in res)), deg_hist=hist,
                   closest=[{k: d[k] for k in ("seed", "s", "D_s", "dist", "D_m", "deg_m", "M_m")} for d in res[:10]])
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
    with open(os.path.join(outdir, "young_pairs.json"), "w") as fh:
        json.dump(summary, fh, indent=1)
