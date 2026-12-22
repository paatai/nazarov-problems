# Curated by Paata Ivanisvili
"""Test of Theorem K of blind_reconstruction_A5.md (floating point, evidence only).
Measures: digit sets in R^d.  In scale block A the digits of a coordinates are free, in block B those of b coordinates (a < s < b), block length L; the fraction of
B-scales is (s-a)/(b-a), so that the density nu(B(x,t))/t^s stays bounded between constants depending on L.  Equal point masses, total mass 1.
All integrals over t from the finest scale (truncated inequality W_rho <= C(int S^2 + Lambda^2 nu)), in x by random sampling.
Printed: W = int int alpha^2 dt/t dnu, S = int int |R_t|^2 dt/t dnu, Lambda = sup alpha, ratio W/(S+Lambda^2)."""
import numpy as np
rng = np.random.default_rng(3)


def phi(u):
    """smooth non-increasing cutoff: 1 on [0,1), 0 on [2,oo)"""
    v = np.clip(u - 1, 2e-3, 1 - 2e-3); return np.where(u < 1, 1., np.where(u >= 2, 0., 1 / (1 + np.exp(1 / (1 - v) - 1 / v))))


def digit_set(free, d):
    """free[j] = number of free coordinates at scale 2^-(j+1)"""
    P = np.zeros((1, d))
    for j, f in enumerate(free):
        for c in range(f): Q = P.copy(); Q[:, c] += 2. ** -(j + 1); P = np.concatenate([P, Q])
    return P


def blocks(s, a, b, L, n):
    """a/b pattern of length n: switch to b when the accumulated deficit exceeds L scales, back to a when it is used up"""
    out = []; bal = 0.; mode = a
    for _ in range(n):
        out.append(mode); bal += mode - s
        if mode == a and bal <= -L * (s - a): mode = b
        elif mode == b and bal >= 0: mode = a
    return out


def test(s, d, free, nx=250):
    P = digit_set(free, d); n = len(free); w = 1. / len(P); X = P[rng.choice(len(P), min(nx, len(P)), replace=False)]; h = np.log(2) / 4
    ts = 2. ** np.arange(-n + 1, 4.01, .25); al = np.zeros((len(ts), len(X))); R2 = al.copy()
    for i, x in enumerate(X):
        D = x - P; r = np.sqrt((D ** 2).sum(1))
        for k, t in enumerate(ts):
            f = phi(r / t); al[k, i] = w * f.sum() / t ** s; R2[k, i] = ((w * (f[:, None] * D).sum(0) / t ** (s + 1)) ** 2).sum()
    W = (al ** 2).sum(0).mean() * h; S = R2.sum(0).mean() * h; return len(P), W, S, al.max(), W / (S + al.max() ** 2), W / S


if __name__ == '__main__':
    for s, d, a, b, n in ((.5, 1, 0, 1, 26), (.3, 1, 0, 1, 40), (.8, 1, 0, 1, 17), (1.5, 2, 1, 2, 9), (.5, 2, 0, 1, 26), (1.2, 2, 1, 2, 11)):
        for L in (1, 2, 3, 5, 8):
            free = blocks(s, a, b, L, n)
            if sum(free) > 15: free = free[:next(i for i in range(len(free)) if sum(free[:i + 1]) > 15)]
            N, W, S, La, q, q2 = test(s, d, free); print("s=%.1f d=%d L=%d scales %d points %6d   W=%8.3f  S=%8.3f  Lambda=%.3f   W/(S+Lambda^2)=%.3f  W/S=%.2f" % (s, d, L, len(free), N, W, S, La, q, q2), flush=True)
    for name, s, d, free in (("segment", .5, 2, [1] * 13), ("segment", 1.5, 2, [1] * 13), ("square", 1.5, 2, [2] * 7), ("point cluster", .5, 1, [0] * 12 + [1] * 10)):
        N, W, S, La, q, q2 = test(s, d, free); print("%-14s s=%.1f d=%d points %6d   W=%8.3f  S=%8.3f  Lambda=%.3f   W/(S+Lambda^2)=%.3f  W/S=%.2f" % (name, s, d, N, W, S, La, q, q2), flush=True)
