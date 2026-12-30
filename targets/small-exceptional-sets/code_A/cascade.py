# Curated by Paata Ivanisvili
"""Exploration (floating point, no proof): how does the best exponent depend on the structure of the frequencies?

Central version: f(t) = a_0 + sum a_k cos(w_k t) on [-1,1] (n = 2N+1 exponentials), X = -X in [-1,1] with density y.
For fixed X the quantity f(0)^2 / int_{[0,1] minus X} f^2 is maximal for a = Gram^{-1} 1.  X is then replaced by the
superlevel set of |f| of density y; the two steps are iterated from several starting sets.
Printed: log of the ratio |f(0)| / sup_{off X}|f| and the ratio in units of y*(n-1).
"""
import sys
import numpy as np

rng = np.random.default_rng(12345)


def gram(w, edges):
    """edges: array of [a,b] intervals (the good set E in [0,1])."""
    a, b = edges[:, 0], edges[:, 1]
    d = w[:, None] - w[None, :]
    s = w[:, None] + w[None, :]
    G = np.zeros_like(d)
    for u in (d, s):
        z = np.abs(u) < 1e-12
        uu = np.where(z, 1.0, u)
        val = np.zeros_like(u)
        for x, y in zip(a, b):
            val += 2 * np.cos(uu * (x + y) / 2) * np.sin(uu * (y - x) / 2) / uu
        val = np.where(z, np.sum(b - a), val)
        G += 0.5 * val
    return G


def intervals(mask, h):
    """good cells -> list of intervals"""
    m = np.concatenate([[False], mask, [False]]).astype(int)
    d = np.diff(m)
    st = np.where(d == 1)[0]
    en = np.where(d == -1)[0]
    return np.stack([st * h, en * h], axis=1)


def optimise(w, y, Ng, starts=6, iters=60):
    N = len(w)
    h = 1.0 / Ng
    t = (np.arange(Ng) + 0.5) * h
    C = np.cos(np.outer(t, w))
    k = max(1, int(round(y * Ng)))
    best = (-1, None, None)
    for s in range(starts):
        if s == 0:
            bad = np.zeros(Ng, bool); bad[:k] = True
        elif s == 1:   # comb with the smallest positive frequency
            per = 2 * np.pi / w[w > 0].min()
            ph = (t / per) % 1.0; ph = np.minimum(ph, 1 - ph)
            bad = np.zeros(Ng, bool); bad[np.argsort(ph)[:k]] = True
        elif s == 2:   # comb with a middle frequency
            per = 2 * np.pi / np.median(w[w > 0])
            ph = (t / per) % 1.0; ph = np.minimum(ph, 1 - ph)
            bad = np.zeros(Ng, bool); bad[np.argsort(ph)[:k]] = True
        else:
            c = rng.normal(size=N); c[0] += 2
            f = C @ np.abs(c)
            bad = np.zeros(Ng, bool); bad[np.argsort(-np.abs(f))[:k]] = True
        last = -1
        for it in range(iters):
            E = intervals(~bad, h)
            G = gram(w, E)
            try:
                a = np.linalg.solve(G, np.ones(N))
            except np.linalg.LinAlgError:
                break
            K = a.sum()
            f = C @ a
            newbad = np.zeros(Ng, bool)
            newbad[np.argsort(-np.abs(f))[:k]] = True
            supE = np.abs(f[~newbad]).max()
            val = np.log(abs(a.sum()) / supE)
            if val > best[0]:
                best = (val, a.copy(), newbad.copy())
            if abs(K - last) < 1e-9 * abs(K) and (newbad == bad).all():
                break
            last = K
            bad = newbad
    return best


def report(name, w, ys, Ng):
    w = np.array(sorted(w), float)
    n = 2 * (len(w) - 1) + 1
    out = []
    for y in ys:
        v, a, bad = optimise(w, y, Ng)
        ncomp = len(intervals(bad, 1.0 / Ng)) if bad is not None else 0
        out.append(f"y={y}: log ratio {v:7.3f}  /(y(n-1)) {v/(y*(n-1)):6.2f}  comps {ncomp}")
    print(f"{name:34s} n={n:3d} max w/pi={w.max()/np.pi:9.1f} | " + " | ".join(out), flush=True)


if __name__ == "__main__":
    pi = np.pi
    ys = [0.1, 0.05, 0.02]
    for N in (8, 16, 24):
        report(f"AP pi*k", [pi * k for k in range(N + 1)], ys, 4000)
    for N in (8, 16, 24):
        report(f"quadratic pi*k^2", [pi * k * k for k in range(N + 1)], ys, 12000)
    for m in (1, 2, 3, 4):
        for S in (3, 5, 7, 9):
            if m * S > 28:
                continue
            w = [0.0] + [pi * 2 ** j * (1 + i / m) for j in range(S) for i in range(m)]
            report(f"log-uniform ratio 2, m={m}, S={S}", w, ys, max(4000, 24 * 2 ** S))
    for m in (2, 4):
        for S in (2, 3, 4, 5):
            w = [0.0] + [pi * 4 ** j * (1 + 3 * i / m) for j in range(S) for i in range(m)]
            report(f"log-uniform ratio 4, m={m}, S={S}", w, ys, max(4000, 24 * 4 ** S))
