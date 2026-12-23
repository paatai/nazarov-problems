"""
Curated by Paata Ivanisvili

Numerical checks for tau-Leja sequences.  K is replaced by a fine grid; all maxima over K are grid maxima.
Sets (capacity c, constants A, b of (H), diameter D):
  circle R    |z| = R:         g = log(|z|/R) <= d/R,                           c = R
  [-2,2]      dist(z,K) = d gives |z-2|+|z+2| <= 4+2d, so g(z) <= g(2+d) = 2 arcsinh(sqrt(d)/2) <= sqrt(d),   c = 1
  two arcs    [-2,-1] u [1,2] = q^{-1}([-1,1]), q = (2z^2-5)/3:  g = g_{[-1,1]}(q)/2,   c = sqrt(3)/2,  A numerical
  disc        |z| <= 1 (two-dimensional grid; for tau < 1 the points may lie inside the disc)
Sequences: greedy (tau = 1), random (uniform among the points with |w_m| >= tau ||w_m||), adversary (among these
points, the one farthest from a fixed target y: this tries to build a spike of log|w_m| at y).

Columns: rat = max_{n>=100} M_n/log n;  s31 = min_n (rhs(3.1) - M_n);  win = max over s, j >= 2 of
avg(M_s..M_{s+j-1}) - M_s - kappa_j  (Lemma 2: <= 0);  E1 = max_{n>=2} |u_n(z0)|/log^2 n at one point z0 off K;
E2 = max_{n>=2} |sum_{j<n} x_j - n int t dmu|/log^2 n;  an = max of a_n;  s41, sF1 = smallest slack in (4.1) and in F.1
over n = 2, 5, 20, 60, 150;  sD = min over these n and all k of  log n^{1/b} e^A ||w_n|| - log||w_{n,k}||  (Lemma 4);
low = min over these n of  a_n - [(1-1/n)(M_n - log(1/tau)) - 2 S_n/n]  (lower bound (4.2): >= 0 up to grid error).

Run:  OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_leja.py [N]
"""
import math
import sys

import numpy as np

rng = np.random.default_rng(162)


def g_interval(w):                                   # Green function of [-1,1]
    w = np.asarray(w, dtype=complex)
    s = np.sqrt(w - 1) * np.sqrt(w + 1)
    return np.log(np.abs(w + s))


def g_two(z):
    z = np.asarray(z, dtype=complex)
    return 0.5 * g_interval((2 * z * z - 5) / 3)


def sets():
    t = np.exp(2j * math.pi * np.arange(40000) / 40000)
    for R in (1.0, 3.0, 0.4):
        yield f"circle {R:g}", R * t, max(1.0, 1 / R), 1.0, R, 2 * R, 1.7 * R, math.log(1.7)
    x = 2 * np.cos(np.linspace(0, math.pi, 40001)) + 0j
    yield "[-2,2]", x, 1.0, 0.5, 1.0, 4.0, 3.0, float(g_interval(1.5))
    d = np.concatenate([np.logspace(-6, -2, 200), np.linspace(0.01, 1, 400)])
    w = (np.array([1.0, 1.25, 1.5, 1.75, 2.0])[:, None, None]
         + d[None, :, None] * np.exp(1j * np.linspace(0, math.pi, 181))[None, None, :]).ravel()
    w = w[(dist2(w) > 1e-7) & (dist2(w) <= 1)]
    A = float(np.max(g_two(w) / np.sqrt(dist2(w))))
    u = 1.5 + 0.5 * np.cos(np.linspace(0, math.pi, 20001))
    yield "two arcs", np.concatenate([-u, u]) + 0j, max(1.0, 1.02 * A), 0.5, math.sqrt(3) / 2, 4.0, 0.5j, float(g_two(0.5j))
    r = 1 - np.linspace(0, 1, 40) ** 3
    yield "disc", (r[:, None] * t[None, ::20]).ravel(), 1.0, 1.0, 1.0, 2.0, 1.5, math.log(1.5)


def dist2(z):
    x, y = np.abs(z.real), z.imag
    return np.hypot(np.maximum(np.maximum(1 - x, x - 2), 0), y)


def leja(z, kind, tau, N, y=None, c=1.0):
    logw = np.zeros(z.size)
    idx = [int(rng.integers(z.size))]
    M = [0.0]
    for m in range(1, N + 1):
        with np.errstate(divide="ignore"):
            logw = logw + np.log(np.abs(z - z[idx[-1]]))
        top = logw.max()
        M.append(top - m * math.log(c))
        ok = np.flatnonzero(logw >= top + math.log(tau) - 1e-12)
        if kind == "greedy":
            k = int(np.argmax(logw))
        elif kind == "random":
            k = int(rng.choice(ok))
        else:
            k = int(ok[np.argmax(np.abs(z[ok] - y))])
        idx.append(k)
    return np.array(idx), np.array(M), logw


def window_defect(M, kap, jmax=400):
    cs = np.concatenate([[0.0], np.cumsum(M)])
    return max(float(np.max((cs[j:] - cs[:-j]) / j - M[: cs.size - j])) - kap[j - 1] for j in range(2, jmax + 1))


def lagrange(z, x, n):
    pts = x[:n]
    with np.errstate(divide="ignore", invalid="ignore"):
        L = np.log(np.abs(z[:, None] - pts[None, :]))
        total = L.sum(axis=1)
        dp = np.log(np.abs(pts[:, None] - pts[None, :]) + np.eye(n)).sum(axis=1)      # log|w_n'(x_k)|
        lw = total[:, None] - L                                                        # log|w_{n,k}| on the grid
    lw = np.where(np.isfinite(lw), lw, np.where(L == -np.inf, dp[None, :], -np.inf))
    lL = lw - dp[None, :]
    return (float(np.mean(np.maximum(lL.max(axis=0), 0.0))), float(np.exp(lL).sum(axis=1).max()),
            float(lw.max()) - float(total.max()))


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    for name, z, A, b, c, D, z0, g0 in sets():
        y = z[np.argmin(np.abs(z - (c if "circle" in name else 1.0)))]
        lc = math.log(c)
        for kind, tau in (("greedy", 1.0), ("random", 0.3), ("random", 0.05), ("adversary", 0.3), ("adversary", 0.05)):
            idx, M, _ = leja(z, kind, tau, N, y, c)
            x = z[idx]
            ns = np.arange(1, N + 1)
            kap = 0.5 * abs(lc) + A / 2 + math.log(1 / tau) + np.log(np.arange(1, N + 2)) / (2 * b)
            s31 = float(np.min(kap[1:] + np.cumsum(kap[1:] / ns) - M[1:]))
            l2 = np.log(ns[1:]) ** 2
            u = np.abs(np.cumsum(np.log(np.abs(z0 - x[:N]))) - ns * (g0 + lc))
            s = np.abs(np.cumsum(x[:N]))                                       # int t dmu = 0 for all these sets
            an, s41, sF1, sD, low = 0.0, np.inf, np.inf, np.inf, np.inf
            for n in (2, 5, 20, 60, 150):
                a, lam, q = lagrange(np.append(z[::8], x[n]), x, n)
                low = min(low, a - (1 - 1 / n) * (M[n] - math.log(1 / tau)) + 2 * M[:n].sum() / n)
                an = max(an, a)
                s41 = min(s41, M[n] - 2 * M[1:n].sum() / n + lc + A + math.log(n) / b + 2 * math.log(1 / tau) - a)
                sF1 = min(sF1, math.log(1 + lam) + math.log(D) + A + math.log(n) / b - M[n])
                sD = min(sD, A + math.log(n) / b - q)
            print(f"{name:10s} {kind:9s} tau={tau:4.2f} | rat={np.max(M[100:] / np.log(ns[99:])):5.2f} s31={s31:5.2f} "
                  f"win={window_defect(M, kap):6.2f} E1={np.max(u[1:] / l2):5.2f} E2={np.max(s[1:] / l2):5.2f} | "
                  f"an={an:5.2f} s41={s41:5.2f} sF1={sF1:5.2f} sD={sD:5.2f} low={low:5.2f}", flush=True)


if __name__ == "__main__":
    main()
