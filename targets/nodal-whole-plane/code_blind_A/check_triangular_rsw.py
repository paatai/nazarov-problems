# Curated by Paata Ivanisvili
"""Monte Carlo illustration for Theorem G (8.2, 8.3): a sign-symmetric, finitely dependent colouring of the
triangular lattice without positive association, sigma_v = sign of (X_v - c * mean of X over the 6 neighbours + eps * X'_v),
X, X' independent Gaussian fields (negatively correlated neighbours, dependence range 2, finite energy because of X').
Printed: h(b/2,b) (must be >= 1/2 by 8.2), h(b,b), h(2b,b) for several b."""
import numpy as np
from scipy.ndimage import label

rng = np.random.default_rng(3)
STRUCT = np.array([[0, 1, 1], [1, 1, 1], [1, 1, 0]])          # neighbours of (n, m): (n, m+-1), (n+-1, m), (n+1, m-1), (n-1, m+1)


def field(rows, cols):
    X = rng.normal(size=(rows + 2, cols + 2)); c = X[1:-1, 1:-1]
    nb = X[1:-1, :-2] + X[1:-1, 2:] + X[:-2, 1:-1] + X[2:, 1:-1] + X[2:, :-2] + X[:-2, 2:]
    return c - 0.9 * nb / 6 + 0.3 * rng.normal(size=c.shape)


def h(a, b, trials):
    n = np.arange(b + 1)[:, None]; hits = 0
    m = np.arange(-(b // 2) - 1, int(np.ceil(a)) + 1)[None, :]
    re = m + n / 2; inside = (re >= 0) & (re <= a); left = inside & (re <= 0.5); right = inside & (re >= a - 0.5)
    for _ in range(trials):
        s = field(b + 1, m.size) > 0
        lab, _k = label(s & inside, structure=STRUCT)
        L = np.unique(lab[left]); R = np.unique(lab[right])
        hits += np.intersect1d(L[L > 0], R[R > 0]).size > 0
    return hits / trials


X = field(400, 400); s = np.sign(X)
print("correlation of neighbouring signs: %.3f %.3f %.3f" % ((s[:, 1:] * s[:, :-1]).mean(), (s[1:] * s[:-1]).mean(), (s[1:, :-1] * s[:-1, 1:]).mean()))
for b in (4, 8, 16, 32, 64):
    print("b=%3d  h(b/2,b)=%.3f  h(b,b)=%.3f  h(2b,b)=%.3f" % (b, h(b / 2, b, 2000), h(b, b, 2000), h(2 * b, b, 2000)))
