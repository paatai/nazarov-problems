"""Curated by Paata Ivanisvili.

Sanity checks for blind_reconstruction_A.md (evidence only, never used as proof).
Run:  OMP_NUM_THREADS=2 nice -n 10 python3 checks.py
"""
import itertools
import math

import numpy as np
from scipy.special import j0

rng = np.random.default_rng(12345)
TWO_PI = 2 * np.pi


def L(t):
    return np.log1p(1.0 / np.maximum(t, 1e-300))


def check_bessel():
    """(1.1): c_0 = min(1, inf (|J_0(r)|^{-4}-1)/r^2) > 0."""
    r = np.concatenate([np.linspace(1e-2, 60, 600001), np.linspace(60, 5000, 2000001)])
    q = (np.abs(j0(r)) ** -4 - 1) / r ** 2
    k = np.argmin(q)
    print(f"[1.1] inf q(r) on (0,5000] = {q[k]:.4f} at r = {r[k]:.3f}; limit value pi^2/4 = {np.pi**2/4:.4f}")


def check_steinhaus():
    """Lemma 1: sup_t P(|S|<=t)/t^{1/2} for several coefficient vectors."""
    n = 400000
    for name, b in [
        ("one term", [1.0]),
        ("two equal terms", [1, 1]),
        ("three equal terms", [1, 1, 1]),
        ("(1, .5, .25, ...)", [2.0 ** -k for k in range(12)]),
        ("30 equal terms", [1.0] * 30),
    ]:
        b = np.array(b, float)
        b /= np.linalg.norm(b)
        S = np.zeros(n, complex)
        for bj in b:
            S += bj * np.exp(1j * TWO_PI * rng.random(n))
        a = np.sort(np.abs(S))
        ratio = np.max((np.arange(1, n + 1) / n) / np.sqrt(a))
        print(f"[Lemma 1] {name:20s} sup_t P(|S|<=t)/sqrt(t) ~ {ratio:.3f}")


def poly_values(coef, freqs, x):
    out = np.zeros(x.shape, complex)
    for c, k in zip(coef, freqs):
        out += c * np.exp(1j * ((k * x) % TWO_PI))
    return out


def random_unit(n):
    v = rng.normal(size=n) + 1j * rng.normal(size=n)
    return v / np.linalg.norm(v)


def vanish_vector(freqs):
    """Coefficients of the function with spectrum freqs vanishing to order len-1 at 0."""
    k = np.array(freqs, float)
    k = (k - k.mean()) / max(1.0, np.max(np.abs(k - k.mean())))
    V = np.vander(k, len(k), increasing=True).T[:-1]
    v = np.linalg.svd(V)[2][-1].conj()
    return v / np.linalg.norm(v)


def check_one_step():
    """Lemma 4: log-integrals of f(x)+e^{imx}g(nx) against the independent model."""
    A, F = [0, 1, 2, 3], [0, 1, 3]
    npts = 2 ** 21
    x = (np.arange(npts) + 0.5) / npts * TWO_PI
    X, W, Z = (TWO_PI * rng.random(npts) for _ in range(3))
    trials = [(random_unit(len(A) + len(F))) for _ in range(6)]
    trials.append(np.concatenate([vanish_vector(A), vanish_vector(F)]) / math.sqrt(2))
    for s in (0.5, 1.0, 2.0, 4.0):
        for (n, m) in ((5, 31), (41, 1801), (201, 90001)):
            worst = 0.0
            for v in trials:
                a, b = v[: len(A)], v[len(A):]
                u = poly_values(a, A, x) + np.exp(1j * ((m * x) % TWO_PI)) * poly_values(b, F, (n * x) % TWO_PI)
                U = poly_values(a, A, X) + np.exp(1j * W) * poly_values(b, F, Z)
                worst = max(worst, np.mean(L(np.abs(u)) ** s) / np.mean(L(np.abs(U)) ** s))
            print(f"[Lemma 4] s={s:3.1f} (n,m)=({n},{m}): max ratio glued/model over trials = {worst:.4f}")


def check_model():
    """Lemma 2: E L(|X|)^s for J equal blocks with highly vanishing g_j, compared with one block."""
    n = 300000
    F = list(range(6))
    g = vanish_vector(F)
    for s in (0.5, 1.0, 2.0, 4.0):
        one = np.mean(L(np.abs(poly_values(g, F, TWO_PI * rng.random(n)))) ** s)
        res = []
        for J in (2, 4, 16, 64):
            S = np.zeros(n, complex)
            for _ in range(J):
                S += np.exp(1j * TWO_PI * rng.random(n)) * poly_values(g, F, TWO_PI * rng.random(n)) / math.sqrt(J)
            res.append(np.mean(L(np.abs(S)) ** s))
        print(f"[Lemma 2] s={s:3.1f}: one block {one:.4f}; J=2,4,16,64 equal blocks: " + ", ".join(f"{t:.4f}" for t in res))


def check_cubes():
    """C4(b): int L(|f|/||f||)^s / b^s for f = prod(1+e^{i d_j x}), b = log||f||_2."""
    print(f"[C4b] rho = {1 + (np.pi**2/12)/(math.log(2)**2/4):.5f} (< 8)")
    npts = 2 ** 20
    x = (np.arange(npts) + 0.5) / npts * TWO_PI
    worst = {s: (9e9, None) for s in (0.1, 0.5, 1.0, 2.0)}
    fam = [[1] * k for k in (1, 2, 3, 6, 12, 24)]
    fam += [[2 ** j for j in range(k)] for k in (2, 4, 8)]
    fam += [[3 ** j for j in range(k)] for k in (2, 4, 6)]
    fam += [[1, -1] * k for k in (1, 3, 6)] + [[1, 2] * k for k in (1, 3, 6)]
    fam += [list(rng.integers(1, 50, size=k)) for k in (3, 6, 12) for _ in range(5)]
    for d in fam:
        logf = np.zeros(npts)
        for dj in d:
            logf += np.log(np.abs(2 * np.cos(dj * x / 2)) + 1e-300)
        b = 0.5 * np.log(np.mean(np.exp(2 * logf)))
        assert b >= 0.5 * len(d) * math.log(2) - 1e-9
        T = np.logaddexp(0.0, b - logf)
        for s in worst:
            v = np.mean(T ** s) / b ** s
            if v < worst[s][0]:
                worst[s] = (v, d)
    for s, (v, d) in worst.items():
        print(f"[C4b] s={s}: min over family of int L^s / b^s = {v:.4f} (needed >= 1/8) at d={list(map(int, d))}")


def check_ap():
    """C4(a): K_p lower bound from the function vanishing at 0, G = {0..nu} inside a progression of length M."""
    npts = 2 ** 20
    x = (np.arange(npts) + 0.5) / npts * TWO_PI - np.pi
    for M, nu in ((10, 9), (40, 9), (40, 20)):
        G = np.linspace(0, M - 1, nu + 1).round().astype(int)
        f = np.abs(poly_values(vanish_vector(G), G, x))
        for s in (0.5, 1.0, 2.0):
            K = np.mean(L(f) ** s)
            low = 2 * nu ** (s + 1) / (np.pi * math.e ** 2 * M)
            print(f"[C4a] M={M} nu={nu} s={s}: int L^s = {K:.3f} >= {low:.3f}: {K >= low}")


def check_counts():
    """C6: exact counts in small dimension."""
    for r in (1, 2, 3):
        pts = list(itertools.product((0, 1), repeat=r))
        cnt = sum(1 for a in pts for b in pts for c in pts
                  if tuple(np.add(a, b) - np.array(c)) in set(pts))
        fixed = {sum(1 for c in pts if tuple(np.array(v) + b - np.array(c)) in set(pts))
                 for v in pts for b in [np.array(p) for p in pts]}
        per_point = {sum(1 for b in pts for c in pts if tuple(np.array(v) + np.array(b) - np.array(c)) in set(pts))
                     for v in pts}
        print(f"[C6] r={r}: additive quadruples {cnt} = 6^r = {6**r}; with one entry fixed {per_point} = 3^r = {3**r}; two fixed max {max(fixed)} <= {2**r}")
        dirs = list(itertools.product((-1, 0, 1), repeat=r))
        for k in (1, 2, 3):
            if len(dirs) ** k * len(pts) > 3e5:
                continue
            num = 0
            ptset = set(pts)
            for a in pts:
                for ds in itertools.product(dirs, repeat=k):
                    ok = True
                    for e in itertools.product((0, 1), repeat=k):
                        q = tuple(a[c] + sum(e[i] * ds[i][c] for i in range(k)) for c in range(r))
                        if q not in ptset:
                            ok = False
                            break
                    num += ok
            print(f"[C6]   k={k}: parametrized cubes (zero d_i allowed) {num} = (2k+2)^r = {(2*k+2)**r}")


def check_energy():
    """C6: energy of random subsets against the claimed lower bound."""
    print(f"[C6] log_4(8/3) = {math.log(8/3)/math.log(4):.5f}")
    for alpha in (0.75, 0.85, 0.95):
        for r in (8, 12, 14):
            if r == 14 and alpha > 0.8:
                continue
            dens = 2 ** (-(1 - alpha) * r)
            ratios, sizes = [], []
            for _ in range(20 if r <= 12 else 4):
                ind = (rng.random(2 ** r) < dens).reshape((2,) * r).astype(float)
                size = ind.sum()
                if size == 0:
                    continue
                F = np.fft.fftn(ind, s=(3,) * r) if r <= 12 else None
                if F is None:
                    # energy = sum over differences of (#representations)^2 = sum over sums; use 3^r grid only for r<=12
                    pts = np.flatnonzero(ind.ravel())
                    if len(pts) > 6000:
                        break
                    # base-3 codes make sums injective
                    digits = ((pts[:, None] >> np.arange(r)) & 1)
                    code = digits @ (3 ** np.arange(r))
                    sums = (code[:, None] + code[None, :]).ravel()
                    _, c = np.unique(sums, return_counts=True)
                    en = float((c.astype(float) ** 2).sum())
                else:
                    conv = np.rint(np.fft.ifftn(F * F).real)
                    en = float((conv ** 2).sum())
                ratios.append(en / size ** 2)
                sizes.append(size)
            if ratios:
                bound = (3 * 4 ** alpha / 8) ** r / 16
                print(f"[C6] alpha={alpha} r={r}: |F| ~ {np.mean(sizes):.0f}, energy/|F|^2 in [{min(ratios):.2f},{max(ratios):.2f}], bound (1/16)(3*4^a/8)^r = {bound:.3f}")


if __name__ == "__main__":
    check_bessel()
    check_steinhaus()
    check_one_step()
    check_model()
    check_cubes()
    check_ap()
    check_counts()
    check_energy()
