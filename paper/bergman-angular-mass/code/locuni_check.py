"""Independent re-check of the best locally univalent map stored in locuni_eps{E}.json:
sharp ratio on a finer grid, series truncation tail, boundary mass fractions, and the multiplicity #{f = f(z0)} in 0.999 D for
2000 points z0 uniform in 0.999 D (10x the samples of locuni_min.py), with the area and |f|-mass fractions of each multiplicity.
Usage: python3 locuni_check.py EPS_DEG [FILE.json]   (e.g. python3 locuni_check.py 45 locuni_eps45_deg4.json)
"""
import sys
import json
import numpy as np
from quad import disk_grid, sector_mass
from locuni_min import basis

eps_deg = float(sys.argv[1])
d = json.load(open(sys.argv[2] if len(sys.argv) > 2 else f"locuni_eps{int(eps_deg)}.json"))
b = np.array(d["best_b_re"]) + 1j * np.array(d["best_b_im"])
beta = d["best_beta"]
for nr, nt in [(192, 1024), (400, 4096)]:
    z, w = disk_grid(nr, nt)
    p, _, tail = basis(b, z)
    p = np.exp(1j * beta) * p
    s, t = sector_mass(p, w, np.radians(eps_deg))
    a = np.abs(p) * w
    print(f"grid {nr}x{nt}: ratio {s / t:.5f}  tail {tail:.1e}  "
          f"mass fraction |z|>0.9: {a[np.abs(z) > 0.9].sum() / t:.2f}, |z|>0.99: {a[np.abs(z) > 0.99].sum() / t:.2f}")
r, nc, ns = 0.999, 16384, 2000
fc = basis(b, r * np.exp(2j * np.pi * np.arange(nc) / nc))[0]
rng = np.random.default_rng(7)
mult, wts = [], []
for _ in range(ns):
    z0 = r * np.sqrt(rng.uniform()) * np.exp(2j * np.pi * rng.uniform())
    w0 = basis(b, np.array([z0]))[0][0]
    mult.append(int(round(np.angle(np.roll(fc - w0, -1) / (fc - w0)).sum() / (2 * np.pi))))
    wts.append(abs(w0))
mult, wts = np.array(mult), np.array(wts)
print(f"deg h = {len(b)}  sampled valence ({ns} samples): {mult.max()}")
for k in range(1, mult.max() + 1):
    print(f"  multiplicity {k}: area fraction {np.mean(mult == k):.3f}, mass fraction {wts[mult == k].sum() / wts.sum():.3f}")
print("|b_k| =", np.round(np.abs(b), 3), " beta =", round(beta, 4))
