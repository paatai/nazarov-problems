# Curated by Paata Ivanisvili
"""The best configurations found by two_peaks.py, evaluated on a much finer grid.  Usage: two_peaks_fine.py n lambda g1 g2 L lR ratio [...]  (repeat groups of 7)."""
import sys, numpy as np, two_peaks as t
v = [float(q) for q in sys.argv[1:]]; tabs = {}
for k in range(0, len(v), 7):
    n, lam, g1, g2, L, lR, a = v[k:k + 7]; n = int(n); t.N0 = n; tb = tabs.setdefault(n, t.Tables(n)); out = []
    for two in (0.0, a):
        ph = [t.profile(tb.x, 1.0, g1*lam, g2*lam, -L, lR, .15), t.profile(tb.x, two, g1*lam, g2*lam, -L, lR, .15)]
        A, B = t.gain(tb, lam, ph, -L - 3.0, lR + 3.0, both=a != 1.0 or two == 0.0, nl=150, nt=26, nr=50, npsi=12); out.append(A/B/lam)
    print(f"n={n} lambda={lam}: growth {g1}, {g2} lambda, log-range {L}+{lR}, ratio of fluxes {a}: J/lambda = {out[1]:.3f} for two peaks, {out[0]:.3f} for one of them", flush=True)
