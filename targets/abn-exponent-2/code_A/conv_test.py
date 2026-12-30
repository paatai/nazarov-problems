# Curated by Paata Ivanisvili
# Numerical test: is L(sigma) = log 1/delta(S, Sigma) convex in the lengths of the
# components of Sigma when the gaps are fixed?  delta = 1 - ||P_Sigma P_S||^2.
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from numpy.polynomial.legendre import leggauss

def nodes(intervals, dens=14, base=14):
    xs, ws = [], []
    for a, b in intervals:
        if b - a <= 0:
            continue
        n = int(base + dens * (b - a))
        t, w = leggauss(n)
        xs.append((a + b) / 2 + (b - a) / 2 * t)
        ws.append((b - a) / 2 * w)
    return np.concatenate(xs), np.concatenate(ws)

def build(lengths, gaps):
    out, p = [], 0.0
    for i, l in enumerate(lengths):
        out.append((p, p + l))
        p += l
        if i < len(gaps):
            p += gaps[i]
    return out

def delta(S, Sig):
    # work on the side with quadrature on both sets: A = [e^{2 pi i x xi}] sqrt(w) sqrt(w')
    x, w = nodes(S)
    y, v = nodes(Sig)
    x = x - x.mean(); y = y - y.mean()
    M = np.sqrt(w)[:, None] * np.exp(2j * np.pi * np.outer(x, y)) * np.sqrt(v)[None, :]
    G = np.eye(len(x)) - M @ M.conj().T
    ev = np.linalg.eigvalsh(G)
    return ev[0]

if __name__ == "__main__":
    import sys
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    # sanity: intervals
    for A in [2., 4., 6.]:
        d = delta([(0, A)], [(0, 1.)])
        print("interval area", A, "log1/d", -np.log(d), "pi A", np.pi * A)
    worst = 0
    for trial in range(300):
        M = rng.integers(1, 4); N = 2 + rng.integers(0, 2)
        sl = rng.random(M); sl = sl / sl.sum()
        sg = rng.exponential(0.3, size=M - 1)
        S = build(sl * 2.0, sg)
        g = rng.exponential(0.5, size=N - 1)
        c = rng.random(N); c = c / c.sum() * rng.uniform(1.0, 3.0)
        d = rng.normal(size=N); d = d / np.abs(d).sum()
        h = 0.45 * min(0.6, np.min(c / np.maximum(np.abs(d), 1e-9)))
        L = [-np.log(delta(S, build(c + s * h * d, g))) for s in (-1, 0, 1)]
        sec = (L[0] + L[2] - 2 * L[1]) / h ** 2
        ratio = L[1] / (np.pi * sl.sum() * 2.0 * c.sum())
        worst = min(worst, sec)
        if sec < 0.0 or trial < 5:
            print(trial, "S", np.round(S, 3).tolist(), "c", np.round(c, 3), "g", np.round(g, 3), "d", np.round(d, 2),
                  "L", np.round(L, 4), "2nd", round(sec, 4), "ratio", round(ratio, 3))
    print("worst second difference", worst)
