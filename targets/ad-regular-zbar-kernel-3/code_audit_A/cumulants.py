"""Curated by Paata Ivanisvili

Audit checks for Section 4 (evidence only). Atoms = cells of generation n of self-similar sets of dimension 1 (natural cubes, all sums inside the set).
 1. lambda_Q^(m), chi_Q^(m), m = 1,...,5, for all cells Q: growth with n of the maxima (Lemma 4.2), and the exact martingale identity E_{i-1}exp(...) = 1.
 2. The recursive bounds of Lemma 4.3: A_m against 1 + sum (A_m' A_m'')^(1/2), B_m against 1 + sum (B_m' A_m'')^(1/2), for m = 2,...,5.
 3. Lemma 4.1: sum over (m+1)-sets of prod m_P |f[S]| for m = 1, 2, 3, a function f with logarithmic growth at the cell boundaries, several n.
 4. Spread of chi_Q^(m) over cells of one generation: the all-order law fails visibly on these uniformly non-flat sets.
"""
import numpy as np
from itertools import combinations
M = 5


def cells(pattern, n):
    """pattern: list of (ratio, centre, angle); returns atoms (centres, masses) and, for every generation, the index of the ancestor"""
    z = np.zeros(1, complex); s = np.ones(1); a = np.zeros(1)
    for _ in range(n):
        z = (z[:, None] + s[:, None] * np.exp(1j * a[:, None]) * np.array([p[1] for p in pattern])).ravel()
        s = (s[:, None] * np.array([p[0] for p in pattern])).ravel(); a = (a[:, None] + np.array([p[2] for p in pattern])).ravel()
    return z, s


def log_products(z, m):
    """series log e_P(t) = sum (-1)^(r-1) t^r sum_P' (m k)^r / r; k^r = c^r + j r c^(r-1) K;   returns parts (without j, with j), shape (N, M+1)"""
    N = len(z); L, X = np.zeros((N, M + 1), complex), np.zeros((N, M + 1), complex)
    for lo in range(0, N, 256):
        w = z[lo:lo + 256, None] - z[None, :]; i = np.arange(w.shape[0]); w[i, lo + i] = 1
        v = 1 / w; v[i, lo + i] = 0; c = m * v; K = np.conj(w) * v * c; p = np.ones_like(c)
        for r in range(1, M + 1):
            X[lo:lo + 256, r] = (-1) ** (r - 1) * np.sum(p * K, 1); p = p * c; L[lo:lo + 256, r] = (-1) ** (r - 1) * np.sum(p, 1) / r
    return L, X


def mul(a, b):
    c = np.zeros_like(a)
    for i in range(M + 1):
        c[:, i:] += a[:, i:i + 1] * b[:, :M + 1 - i]
    return c


def exp(a):
    e = np.zeros_like(a); e[:, 0] = 1
    for n in range(1, M + 1): e[:, n] = sum(k * a[:, k] * e[:, n - k] for k in range(1, n + 1)) / n
    return e


def log(e):
    a = np.zeros_like(e)
    for n in range(1, M + 1): a[:, n] = e[:, n] - sum(k * a[:, k] * e[:, n - k] for k in range(1, n)) / n
    return a


def inv(e):
    return exp(-log(e))


SETS = {
    "4-corner": [(1 / 4, x + 1j * y, 0) for x in (-.375, .375) for y in (-.375, .375)],
    "3-corner, turned by 0.7": [(1 / 3, 0.36 * np.exp(2j * np.pi * k / 3), 0.7) for k in range(3)],
    "balanced 7-piece": [(1 / 5, 0, 0)] + [(2 / 15, 0.4 * np.exp(1j * np.pi * k / 3), 0) for k in range(6)],
}

if __name__ == "__main__":
    for name, pat in SETS.items():
        q = len(pat)
        for n in ({4: (3, 4, 5, 6), 3: (4, 5, 6, 7), 7: (2, 3, 4)}[q]):
            z, m = cells(pat, n)
            L, X = log_products(z, m); e0 = exp(L); e1 = mul(e0, X)
            lam, chi, A, B, err = [], [], np.zeros(M + 1), np.zeros(M + 1), 0
            for g in range(n + 1):
                mu = m.reshape(q ** g, -1).sum(1)
                E0 = (m[:, None] * e0).reshape(q ** g, -1, M + 1).sum(1) / mu[:, None]; E1 = (m[:, None] * e1).reshape(q ** g, -1, M + 1).sum(1) / mu[:, None]
                l, x = log(E0), mul(inv(E0), E1); x[:, 0] = 0
                if g:
                    pl, px = np.repeat(lam[-1], q, 0), np.repeat(chi[-1], q, 0)
                    w = mu / mu.sum(); A += w @ abs(l - pl) ** 2; B += w @ abs(x - px) ** 2
                    ex = exp(l - pl); r = (mu[:, None] * ex).reshape(-1, q, M + 1).sum(1) / mu.reshape(-1, q).sum(1)[:, None]; r[:, 0] -= 1; err = max(err, abs(r).max())
                lam.append(l); chi.append(x)
            mx = lambda a: " ".join("%6.2f" % max(abs(b[:, k]).max() for b in a) for k in range(1, M + 1))
            print(f"{name:24s} n={n} N={len(z):5d}  max|lambda^(m)|: {mx(lam)}   max|chi^(m)|: {mx(chi)}   martingale error {err:.0e}")
        rA = [A[k] / (1 + sum((A[i] * A[l]) ** .5 for i in range(1, k) for l in range(1, k) if i + l <= k)) for k in range(2, M + 1)]
        rB = [B[k] / (1 + sum((B[i] * A[l]) ** .5 for i in range(1, k) for l in range(1, k) if i + l <= k)) for k in range(2, M + 1)]
        print("      V(R) = %.2f, sigma^2(R) = %.2f; quotients for A_2..A_5: %s; for B_2..B_5: %s" % (A[1], B[1], " ".join("%.2f" % v for v in rA), " ".join("%.2f" % v for v in rB)))
        g = min(2, n - 1); x = chi[g]
        print("      spread of chi^(m) over the cells of generation %d (max distance from the mean), m = 1..5: %s" % (g, " ".join("%.3f" % abs(x[:, k] - x[:, k].mean()).max() for k in range(1, M + 1))))
    # Lemma 4.1 for Q = lower left cell of the 4-corner set, f = the field w^ext of the rest
    print("Lemma 4.1 (f = field of the other three cells, |f| <= C l):")
    for n in (3, 4):
        z, m = cells(SETS["4-corner"], n); q = len(z) // 4; zi, mi = z[:q], m[:q]
        w = zi[:, None] - z[None, q:]
        f0, f1 = (m[q:] / w).sum(1), (m[q:] * np.conj(w) / w ** 2).sum(1); f0, f1 = f0 - f0.mean(), f1 - f1.mean()
        k0 = zi[:, None] - zi[None, :]; np.fill_diagonal(k0, 1); c, K = 1 / k0, np.conj(k0) / k0 ** 2
        out = []
        for size in (2, 3, 4):
            if size == 4 and q > 16: out.append("-"); continue
            tot = 0
            for S in combinations(range(q), size):
                a0 = a1 = 0
                for p in S:
                    p0, p1 = f0[p], f1[p]
                    for r in S:
                        if r != p: p0, p1 = p0 * c[p, r], p1 * c[p, r] + p0 * K[p, r]
                    a0 += p0; a1 += p1
                tot += np.prod(mi[list(S)]) * (abs(a0) + abs(a1))
            out.append("%.3f" % (tot / mi.sum()))
        print(f"   {q} atoms: sum/mu(Q) for m = 1, 2, 3: {out}")
