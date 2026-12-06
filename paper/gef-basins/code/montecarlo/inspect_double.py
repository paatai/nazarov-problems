"""Detailed check of a double edge / loop candidate found by run_mc.py v2.
Usage: python3 inspect_double.py SEED ax ay bx by [R]"""
import os
import sys

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_gefms")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import json
import numpy as np
import gefms as G
import pipeline as PL

seed = int(sys.argv[1])
a0, b0 = complex(float(sys.argv[2]), float(sys.argv[3])), complex(float(sys.argv[4]), float(sys.argv[5]))
Rs = [float(sys.argv[6])] if len(sys.argv) > 6 else [19.0, 24.0]
report = dict(seed=seed, runs=[])
for R in Rs:
    for (eps, atol, hmax) in ((1e-6, 1e-10, 0.05), (1e-8, 1e-13, 0.01)):
        S = PL.compute_structure(seed, R, R - 0.5, eps=eps, atol=atol, hmax=hmax, tracer="c")
        ia = int(np.argmin(np.abs(S.Z - a0)))
        ib = int(np.argmin(np.abs(S.Z - b0)))
        rows = [q for q in range(len(S.sidx)) if S.st[q, 0] == 1 and S.st[q, 1] == 1 and
                {int(S.tg[q, 0]), int(S.tg[q, 1])} == {ia, ib}]
        rec = dict(R=R, eps=eps, atol=atol, hmax=hmax, a=[S.Z[ia].real, S.Z[ia].imag], b=[S.Z[ib].real, S.Z[ib].imag],
                   zcap=[float(S.zcap[ia]), float(S.zcap[ib])], n_saddles_joining=len(rows), saddles=[])
        for q in rows:
            s = S.sad[S.sidx[q]]
            rec["saddles"].append(dict(s=[s.real, s.imag], D=float(S.Ds[S.sidx[q]]), status=S.st[q].tolist(),
                                       maxima=[[S.mx[k].real, S.mx[k].imag, float(S.Dm[k])] if k >= 0 else None
                                               for k in S.tg[q, 2:]],
                                       min_dist_other_saddle=[float(x) for x in S.md[q]],
                                       lengths=[float(x) for x in S.ln[q]]))
        ms = set()
        for sd in rec["saddles"]:
            for mm in sd["maxima"]:
                if mm is not None:
                    ms.add(int(np.argmin(np.abs(S.mx - complex(mm[0], mm[1])))))
        faces = {}
        for m in ms:
            qs = [q for q in range(len(S.sidx)) if m in (S.tg[q, 2], S.tg[q, 3])]
            faces[f"{S.mx[m].real:.5f},{S.mx[m].imag:.5f}"] = dict(
                D_m=float(S.Dm[m]), deg=len(qs),
                edges=[[[round(S.Z[S.tg[q, 0]].real, 4), round(S.Z[S.tg[q, 0]].imag, 4)],
                        [round(S.Z[S.tg[q, 1]].real, 4), round(S.Z[S.tg[q, 1]].imag, 4)],
                        [round(S.sad[S.sidx[q]].real, 4), round(S.sad[S.sidx[q]].imag, 4)]] for q in qs])
        rec["faces"] = faces
        near = np.abs(np.concatenate([S.sad, S.mx]) - 0.5 * (a0 + b0)) < 2.5
        Dall = np.concatenate([S.Ds, S.Dm])[near]
        rec["min_absD_nearby"] = float(np.min(np.abs(Dall))) if len(Dall) else None
        rec["cells_mismatch_final"] = S.n_cell_mismatch_crit_final
        report["runs"].append(rec)
        print(json.dumps(rec, indent=1, default=float)[:4000])
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(here, "results"), exist_ok=True)
with open(os.path.join(here, "results", f"double_{seed}.json"), "w") as fh:
    json.dump(report, fh, indent=1, default=float)
