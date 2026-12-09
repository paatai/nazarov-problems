"""Auditor 2: Table 3 entries against the stored optimiser logs (running minimum over degrees <= n,
rounded up to 4 decimals).  Evidence-only data; this only checks the transcription and the rounding."""
import json
import math

D = "../code/"
files = {30: ["sector_min_eps30.json", "sector_min_eps30_hi.json"],
         45: ["sector_min_eps45.json", "sector_min_eps45_hi.json", "sector_min_eps45_hi2.json"],
         60: ["sector_min_eps60.json"], 90: ["sector_min_eps90.json"]}
table = {30: {2: .1398, 4: .1002, 8: .0698, 16: .0519, 24: .0457, 32: .0423, 64: .0366, 96: .0343},
         45: {2: .2186, 4: .1699, 8: .1299, 16: .1054, 24: .0964, 32: .0917, 64: .0828, 96: .0793, 128: .0774},
         60: {2: .3022, 4: .2523, 8: .2100, 16: .1843, 24: .1742, 32: .1690},
         90: {2: .4767, 4: .4421, 8: .4141, 16: .3914, 24: .3843}}
# re-evaluated value of the stored n=24 optimiser at 90 deg (a2_witness_convergence.txt; audit grids 0.38429)
reeval = {(90, 24): 0.3842859}
bad = 0
for e, fl in files.items():
    d = {}
    for fn in fl:
        for k, v in json.load(open(D + fn))["delta_n_upper"].items():
            d[int(k)] = min(v, d.get(int(k), 1.0))
    run, best = {}, 1.0
    for n in sorted(d):
        best = min(best, d[n])
        run[n] = best
    for n, entry in table[e].items():
        v = max(run[n], reeval.get((e, n), 0))
        up = math.ceil(v * 1e4 - 1e-9) / 1e4
        ok = abs(up - entry) < 1e-12
        bad += not ok
        print(f"eps={e:3d} n={n:4d}: running min {run[n]:.6f}  (used {v:.6f})  rounded up {up:.4f}  table {entry:.4f}  {'ok' if ok else 'MISMATCH'}")
print("mismatches:", bad)
