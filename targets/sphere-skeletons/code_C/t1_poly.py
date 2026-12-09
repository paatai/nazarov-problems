"""Numerical: how often do chords / 1-vertex / 2-vertex polygons give a barrier (Lemma C1) on samples of Omega."""
import sys
import numpy as np
from clib import sample_omega, named_crit
from poly import best_poly

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
n = int(sys.argv[2]) if len(sys.argv) > 2 else 30
cnt = np.zeros(3, int)
for wc, rho, w0, fr in sample_omega(rng, n):
    d = named_crit(wc, rho)
    m1, v1, (mc, th, r) = best_poly(wc, rho, m=1)
    m2, v2, _ = best_poly(wc, rho, m=2)
    cnt += [mc > 0, max(mc, m1) > 0, max(mc, m1, m2) > 0]
    print(f"w0={w0:.3f} |w0|={abs(w0):.2f} arg={np.degrees(np.angle(w0)):5.1f} frac={fr:.3f}  chord={mc:+.4f} poly1={m1:+.4f} poly2={m2:+.4f}", flush=True)
print("chord / <=1 vertex / <=2 vertices successes:", cnt, "of", n)
