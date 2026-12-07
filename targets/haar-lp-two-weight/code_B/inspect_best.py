"""Inspect a saved search extremizer: locate the interval R maximizing the (LT) ratio and print, for the leaves
carrying most of the (LT) mass, the chain of (X_I, Y_I, Lambda_I = X_I Y_I, q_I^2) from R down.
Usage: python3 inspect_best.py file.npy p n"""
import sys
import numpy as np
from search import build
from conds import averages, jumps, all_consts, normalized

f, p, n = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
x = np.load(f)
v, w = build(x, n)
X, Y = averages(v), averages(w)
dY = jumps(Y)
c = normalized(all_consts(v, w, p), p)
print({k: round(float(val), 3) for k, val in c.items()})
B1 = max(np.max(X[l] * Y[l] ** (p - 1)) for l in range(n + 1))
rp = p / (p - 2)
N = 2 ** n
best = (0, None)
T = np.zeros(N)
for l in range(n - 1, -1, -1):
    T = T + np.repeat(dY[l] ** 2 * X[l] / Y[l], 2 ** (n - l))
    vals = (T ** rp * w).reshape(2 ** l, -1).sum(axis=1) / N
    ratio = vals / (X[l] * 2.0 ** -l)
    i = int(np.argmax(ratio))
    if ratio[i] > best[0]:
        best = (ratio[i], (l, i), T.copy())
val, (l0, i0), T0 = best
print(f"LT ratio (unnormalized) {val:.3f} at level {l0} index {i0}; B1={B1:.3e}")
lo, hi = i0 * 2 ** (n - l0), (i0 + 1) * 2 ** (n - l0)
contrib = (T0[lo:hi] ** rp * w[lo:hi]) / N / (X[l0][i0] * 2.0 ** -l0)
order = np.argsort(-contrib)
print("top leaves share of LT:", np.round(np.cumsum(contrib[order[:8]]) / contrib.sum(), 3))
for leaf in order[:3]:
    xl = lo + leaf
    print(f"leaf {xl}: contrib {contrib[leaf]:.3f}")
    for l in range(l0, n + 1):
        j = xl >> (n - l)
        lam = X[l][j] * Y[l][j]
        q2 = (dY[l][j] / Y[l][j]) ** 2 if l < n else 0
        eta = X[l][j] * Y[l][j] ** (p - 1) / B1
        print(f"   l={l:2d} X={X[l][j]:.3e} Y={Y[l][j]:.3e} Lam={lam / B1 ** (1 / (p - 2)):.3e} eta/B1={eta:.3f} q2={q2:.3f}")
