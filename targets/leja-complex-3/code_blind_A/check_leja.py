"""
Curated by Paata Ivanisvili

Numerical checks for tau-Leja sequences on the unit circle and on [-2,2] (capacity 1 in both cases).
K is replaced by a fine grid; all maxima over K are grid maxima.

Sequences: greedy (tau = 1), random (uniform among the points with |w_m| >= tau ||w_m||), and adversarial
(among these points, the one farthest from a fixed target y: this tries to build a spike of log|w_m| at y).

Reported:  max_n M_n/log n, max_n M_n/log^2 n;  the largest value of  avg_window(M) - M_s - a_j  (Lemma 2: must be <= 0,
up to grid error), where a_j uses constants A, b computed for K;  a_n and the bound (4.1);  |u_n(z0)|/log^2 n at a
point z0 outside K (E.1);  |sum x_j|/log^2 n (E.2, m = 1);  the inequality of F.1 for small n.

Run:  OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_leja.py [N]
"""
import math
import sys

import numpy as np

rng = np.random.default_rng(162)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 1500


def circle(G=60000):
    t = np.arange(G) * 2 * math.pi / G
    return np.exp(1j * t), 1.0, 1.0, 1.0, 2.0, 2.5 + 0j      # grid, A, b, capacity, diameter, z0 outside


def interval(G=60001):
    x = 2 * np.cos(np.linspace(0, math.pi, G))
    d = np.linspace(1e-6, 1, 20001)
    g = np.log((2 + d + np.sqrt((2 + d) ** 2 - 4)) / 2)
    A = float(np.max(g / np.sqrt(d))) * 1.001                # the end points are the worst points of [-2,2]
    return x + 0j, max(A, 1.0), 0.5, 1.0, 4.0, 3.0 + 0j


def leja(z, kind, tau, N, y=None):
    n = z.size
    logw = np.zeros(n)                                       # log|w_m| on the grid
    idx = [int(rng.integers(n))]
    M = [0.0]
    for m in range(1, N + 1):
        with np.errstate(divide="ignore"):
            logw = logw + np.log(np.abs(z - z[idx[-1]]))
        top = logw.max()
        M.append(top)                                        # M_m = log ||w_m||  (capacity 1)
        ok = np.flatnonzero(logw >= top + math.log(tau) - 1e-12)
        if kind == "greedy":
            k = int(np.argmax(logw))
        elif kind == "random":
            k = int(rng.choice(ok))
        else:
            k = int(ok[np.argmax(np.abs(z[ok] - y))])
        idx.append(k)
    return np.array(idx), np.array(M), logw


def window_defect(M, A, b, tau, c, jmax=400):
    """max over s, j of avg(M_s..M_{s+j-1}) - M_s - a_j."""
    cs = np.concatenate([[0.0], np.cumsum(M)])
    best = -np.inf
    for j in range(1, jmax + 1):
        aj = 0.5 * abs(math.log(c)) + A / 2 + math.log(1 / tau) + math.log(j) / (2 * b)
        avg = (cs[j:] - cs[:-j]) / j
        best = max(best, float(np.max(avg - M[: avg.size])) - aj)
    return best


def a_and_lebesgue(z, x, n):
    """a_n and Lambda_n from grid maxima."""
    pts = x[:n]
    diff = z[:, None] - pts[None, :]
    with np.errstate(divide="ignore"):
        L = np.log(np.abs(diff))
    total = L.sum(axis=1)
    dp = np.log(np.abs(pts[:, None] - pts[None, :]) + np.eye(n)).sum(axis=1)     # log|w_n'(x_k)|
    lw = total[:, None] - L                                                       # log|w_{n,k}| on the grid
    lw = np.where(np.isfinite(lw), lw, dp[None, :])
    lL = lw - dp[None, :]
    a = float(np.mean(np.maximum(lL.max(axis=0), 0.0)))
    lam = float(np.exp(lL).sum(axis=1).max())
    return a, lam, float(total.max())


def main():
    for name, setK in (("circle", circle), ("[-2,2]", interval)):
        z, A, b, c, D, z0 = setK()
        y = z[np.argmin(np.abs(z - (1.0 if name == "circle" else 0.3)))]
        g0 = math.log(abs(z0)) if name == "circle" else math.log((z0.real + math.sqrt(z0.real ** 2 - 4)) / 2)
        for kind, tau in (("greedy", 1.0), ("random", 0.3), ("random", 0.05), ("adversary", 0.3), ("adversary", 0.05)):
            idx, M, _ = leja(z, kind, tau, N, y)
            x = z[idx]
            ns = np.arange(2, N + 1)
            r1 = float(np.max(M[2:] / np.log(ns))); r2 = float(np.max(M[2:] / np.log(ns) ** 2))
            wd = window_defect(M, A, b, tau, c)
            u = np.abs(np.cumsum(np.log(np.abs(z0 - x)))[:-1] - np.arange(1, N + 1) * g0)
            s1 = np.abs(np.cumsum(x))[:-1]
            e1 = float(np.max(u[1:] / np.log(ns) ** 2)); e2 = float(np.max(s1[1:] / np.log(ns) ** 2))
            print(f"{name:7s} {kind:9s} tau={tau:4.2f}  max M_n/log n={r1:5.2f}  max M_n/log^2 n={r2:5.2f}  "
                  f"window defect={wd:6.3f}  E.1: {e1:.3f}  E.2: {e2:.3f}")
            out = []
            for n in (5, 20, 60, 150):
                a, lam, m = a_and_lebesgue(z[::6], x, n)
                rhs41 = m - 2 * M[1:n].sum() / n + math.log(c) + A + math.log(n) / b + 2 * math.log(1 / tau)
                f1 = math.log(1 + lam) + math.log(D) + A + math.log(n) / b - m
                out.append(f"n={n}: a_n={a:.2f} (4.1) slack={rhs41 - a:.2f} F.1 slack={f1:.2f}")
            print("          " + " | ".join(out), flush=True)


if __name__ == "__main__":
    main()
