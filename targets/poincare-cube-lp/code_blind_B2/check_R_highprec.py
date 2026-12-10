"""High-precision recheck of Lemma 1.1(b): R_p(y,h) <= 2^delta |h|^p.

The double-precision check in check_lemmas.py reported ratios up to ~292; this script recomputes the worst double-precision
cases with mpmath (80 digits) to see whether they are cancellation artifacts, and also scans a structured grid.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 80
rng = np.random.default_rng(0)


def R_mp(y, h, p):
    y, h, p = mp.mpf(y), mp.mpf(h), mp.mpf(p)
    F = mp.sign(y) * abs(y) ** (p - 1)
    return abs(y + h) ** p - abs(y) ** p - p * F * h


worst_float = []
for p in [1.5, 1.6, 1.75, 1.9, 1.99, 1.9999]:
    d = 2 - p
    y = rng.standard_cauchy(200000) * rng.choice([0.01, 1, 100], 200000)
    h = rng.standard_cauchy(200000) * rng.choice([0.01, 1, 100], 200000)
    F = np.sign(y) * np.abs(y) ** (p - 1)
    R = np.abs(y + h) ** p - np.abs(y) ** p - p * F * h
    ratio = R / (2 ** d * np.abs(h) ** p)
    idx = np.argsort(-ratio)[:20]
    for i in idx:
        worst_float.append((p, y[i], h[i], ratio[i]))

mx = 0
for p, y, h, rf in worst_float:
    d = 2 - mp.mpf(p)
    r = R_mp(y, h, p) / (2 ** d * abs(mp.mpf(h)) ** p)
    mx = max(mx, float(r))
print("worst double-precision ratio:", max(w[3] for w in worst_float))
print("same points recomputed with 80 digits, max ratio:", mx)

mx2 = 0
arg = None
for p in [1.5, 1.7, 1.9, 1.99, 1.9999]:
    d = 2 - mp.mpf(p)
    for y in np.concatenate([-np.logspace(-6, 6, 61), np.logspace(-6, 6, 61), [0.0]]):
        for h in np.concatenate([-np.logspace(-6, 6, 61), np.logspace(-6, 6, 61)]):
            r = float(R_mp(y, h, p) / (2 ** d * abs(mp.mpf(h)) ** p))
            if r > mx2:
                mx2, arg = r, (p, y, h)
print("structured grid (80 digits): max ratio =", mx2, "at (p,y,h) =", arg)
print("expected supremum: p 2^{1-p} / 2^{2-p} = p/2 at y = -h/2 (value < 1)")
