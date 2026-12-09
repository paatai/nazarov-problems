"""Sanity checks of clib (numerical): (1) critical points found by the degree-5 polynomial satisfy the paper's chord
criterion (c on the Klein segment (W(w), W(1/w^2))); (2) Theorem A positions on samples of Omega; (3) best straight
chords on samples of Omega (margin > 0 means a barrier chord exists)."""
import sys
import numpy as np
from clib import *

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
n = int(sys.argv[2]) if len(sys.argv) > 2 else 40
bad = 0
for wc, rho, w0, fr in sample_omega(rng, n):
    d = named_crit(wc, rho)
    c = uhs_to_klein(wc, rho)
    # (1) Klein-segment test for each critical point
    for z in d['all']:
        xi, eta = W(z), W(1 / z ** 2)
        lam = np.dot(c - xi, eta - xi) / np.dot(eta - xi, eta - xi)
        err = np.linalg.norm(c - (xi + lam * (eta - xi)))
        if err > 1e-8 or not (0 < lam < 1):
            bad += 1
    ok = all(d[k] is not None for k in ('m0', 'mp', 'sp', 's2', 's5')) and len(d['all']) == 5
    if not ok:
        bad += 1
    m, th, r = best_chord(wc, rho)
    print(f"m'={d['mp']:.3f} (w0={w0:.3f}) s'={d['sp']:.3f} s5={d['s5']:.3f} frac={fr:.2f} |wc|={abs(wc):.3f} rho={rho:.3f}"
          f"  best chord margin={m:+.4f} theta={np.degrees(th):.1f} r={r:.3f}", flush=True)
print("bad:", bad)
