# Curated by Paata Ivanisvili
# Numerical experiment (evidence only) for the open part of item (b): an exact relation without
# doubled resonance. Phi: x/3, x/7+6/7; Psi: y/3, y/8+7/8, natural weights. The only exact relations
# are (1/3)^k = (1/3)^k, so (D) fails (Proposition C). Question: does lambda=1 (where the offset
# returns to resonance along the word 1^k on both sides) show a drop compared with generic lambda?
# (For a system with (D) see code_A/experiment_theorem3.py.)
import numpy as np, math, sys
from scipy.optimize import brentq
def atoms(maps, delta):
    x, lam, w = np.zeros(1), np.ones(1), np.ones(1); X, W = [], []
    while x.size:
        nx = np.concatenate([x + lam * t for l, t, p in maps]); nl = np.concatenate([lam * l for l, t, p in maps])
        nw = np.concatenate([w * p for l, t, p in maps]); d = nl <= delta
        X.append(nx[d]); W.append(nw[d]); x, lam, w = nx[~d], nl[~d], nw[~d]
    return np.concatenate(X), np.concatenate(W)
def C(m1, m2, lamb, delta, radii):
    X, W = atoms(m1, delta); Y, V = atoms(m2, delta)
    z = (X[:, None] + lamb * Y[None, :]).ravel(); w = (W[:, None] * V[None, :]).ravel()
    o = np.argsort(z, kind="stable"); z = z[o]; w = w[o]; cum = np.concatenate([[0.0], np.cumsum(w)])
    out = []
    for r in radii:
        out.append(float(np.dot(w, cum[np.searchsorted(z, z + r * (1 + 1e-9), "right")] - cum[np.searchsorted(z, z - r * (1 + 1e-9), "left")])))
    return z.size, out
s = brentq(lambda t: 3.0 ** -t + 7.0 ** -t - 1, .1, .9); sp = brentq(lambda t: 3.0 ** -t + 8.0 ** -t - 1, .1, .9)
Phi = [(1/3, 0, 3 ** -s), (1/7, 6/7, 7 ** -s)]; Psi = [(1/3, 0, 3 ** -sp), (1/8, 7/8, 8 ** -sp)]
K = int(sys.argv[1]) if len(sys.argv) > 1 else 12
radii = [3.0 ** -k for k in range(1, K)]
for name, m1, m2, full in (("single-letter resonance (D fails)", Phi, Psi, s + sp),):
    print(f"--- {name}: identity value {full:.4f}", flush=True)
    for lamb in (1.0, 1 / 3, 0.7613, 0.8911, math.sqrt(2) / 2):
        n, c = C(m1, m2, lamb, 3.0 ** (-K - 1), radii)
        sl = [math.log(c[i] / c[i + 4]) / (4 * math.log(3)) for i in range(len(c) - 4)]
        print(f" lambda={lamb:.4f} ({n} sums): slopes over 3^4: " + " ".join(f"{x:.3f}" for x in sl), flush=True)
