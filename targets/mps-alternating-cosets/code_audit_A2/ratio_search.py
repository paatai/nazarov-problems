"""Curated by Paata Ivanisvili
Audit A2, check 3: the inequality itself.  rho = int_I |f| / sum |a_j|/j.  For fixed phases u_j the minimum of int |f| subject to Re sum conj(u_j) a_j/j = 1 is a
convex problem (solved by reweighted least squares); then the phases are updated.  Every value is an upper bound of the infimum, recomputed on a finer grid."""
from common import *
import sys
def nodes(n):
    x, w = np.polynomial.legendre.leggauss(8); h = 1 / n; c = (np.arange(n) + .5) * h - .5; return (c[:, None] + x * h / 2).ravel(), np.tile(w * h / 2, n)
def rho(lam, a, n): t, w = nodes(n); return (w @ np.abs(np.exp(2j * np.pi * np.outer(t, lam)) @ a)) / (np.abs(a) / np.arange(1, len(a) + 1)).sum()
def search(lam, starts, it=60, outer=6):
    N = len(lam); span = lam[-1] - lam[0]; n = int(1.2 * span / 8 * 2) + 24; t, w = nodes(n); E = np.exp(2j * np.pi * np.outer(t, lam - lam[N // 2])); best = 9; ba = None; r = np.arange(1, N + 1)
    for a in starts:
        a = a.astype(complex); last = 9
        for o in range(outer):
            u = np.where(np.abs(a) > 1e-13, a / np.maximum(np.abs(a), 1e-13), 1); v = u / r
            for i in range(it):
                f = np.abs(E @ a); eps = max(1e-10, 10 ** (-1.5 - 7 * i / it)) * f.max(); W = w / np.sqrt(f ** 2 + eps ** 2); M = (E.conj().T * W) @ E; s = np.linalg.solve(M + 1e-13 * np.trace(M) / N * np.eye(N), v); a = s / (v.conj() @ s)
            q = (w @ np.abs(E @ a)) / (np.abs(a) / r).sum()
            if q > last * (1 - 1e-4): break
            last = q
        if q < best: best, ba = q, a
    return best, ba, rho(lam, ba, 2 * n + 7)
def starts(lam, L, rnd):
    N = len(lam); r = np.arange(1, N + 1); res = np.mod(lam, 1); jump = np.r_[0, np.abs(np.diff(res)) > 1e-6]; run = np.cumsum(jump); S = [np.ones(N), 1 / np.sqrt(r) * np.exp(2j * np.pi * rnd.random(N)), np.exp(2j * np.pi * rnd.random(N))]
    p = np.where(jump)[0]
    if len(p):
        d = np.min(np.abs(np.arange(N)[:, None] - p[None, :] + .5), axis=1); alt = np.exp(1j * np.pi * lam)                        # Ingham's profile |x|^(-1/2) with the phase of the end point t = 1/2
        S += [d ** -.5 * alt * (1j) ** run, d ** -.5 * alt * (-1.0) ** run, d ** -.5 * (-1.0) ** run]
    return S
if __name__ == "__main__":
    rnd = np.random.default_rng(3); thetas = (0.0, .25, .4, .45, .49, .5)
    print("smallest rho found; columns theta =", thetas)
    for N in (16, 32, 64, 128, 256):
        for L in sorted({4, max(4, N // 16), N // 4, N // 2}):
            row = []
            for th in thetas:
                lam = alternating(th, L, N) if th else np.arange(1, N + 1.0); b, a, fine = search(lam, starts(lam, L, rnd), it=40 if N > 100 else 60, outer=5); row.append("%.4f" % fine)
            print("N=%3d L=%3d  " % (N, L), "  ".join(row), flush=True)
