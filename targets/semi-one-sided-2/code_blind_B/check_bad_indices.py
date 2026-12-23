"""
Curated by Paata Ivanisvili

Tests for the proof of Theorem R.

Part 1 (exact integer arithmetic).  F is a union of cells [c/M,(c+1)/M), so all measures |F n (F - a/d)|, d | M,
are integers divided by M.  For heads K with (G) and many sets F the script computes
    d_j = gcd(k_{j+1},...,k_n),   A_j = |E_{d_j} 1_F|_2^2,
the bad indices (no a with dist(a k_j/d_j, Z) >= 1/5 and |F n (F - a/d_j)| >= f^2/4) and verifies
    f^2 <= A_{n-1} <= ... <= A_0 <= f,   A_{j-1} >= (3/2) A_j for bad j,   (3/2)^b <= 1/f.

Part 2 (extremal problem, double precision).  For |F| = 1/2 the largest possible |c_j| and |h^(N)| over polynomials of
degree <= D are computed by duality (as in code_blind_A/check_extremal.py) and compared with the bounds in the proof:
|c_j| <= gamma_0 rho^{kappa_j} for good j, kappa_j = largest admissible |F n (F - a/d_j)|, and
|h^(N)| <= sqrt2 S_1^{1/2} with S_1 built from these bounds.

Run:  OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_bad_indices.py
"""
import math
from fractions import Fraction
from functools import reduce

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar

rng = np.random.default_rng(20261222)
GAMMA0 = math.sqrt(2) / math.sin(math.pi / 5)


def chain(K):
    """d_0,...,d_{n-1} for the increasing list K."""
    return [reduce(math.gcd, K[j:]) for j in range(len(K))]


def cond_G(K):
    d = chain(K)
    return all(K[j - 1] % d[j] != 0 for j in range(1, len(K)))


def autocorrelation(cells):
    """integer vector r[s] = #{c : cells[c] = cells[c+s] = 1}."""
    M = cells.size
    ft = np.fft.rfft(cells.astype(float))
    return np.rint(np.fft.irfft(np.abs(ft) ** 2, n=M)).astype(np.int64)


def analyse(K, cells):
    """(A_j as Fractions, list of bad j, dict of the best admissible measure for every j)."""
    M = cells.size
    r = autocorrelation(cells)
    d = chain(K)
    f = Fraction(int(cells.sum()), M)
    A = [Fraction(int(r[(np.arange(dj) * (M // dj))].sum()), M * dj) for dj in d]
    bad, kappa = [], {}
    for j in range(1, len(K)):
        dj = d[j]
        a = np.arange(dj)
        res = (a * K[j - 1]) % dj
        ok = 5 * np.minimum(res, dj - res) >= dj
        best = Fraction(int(r[a[ok] * (M // dj)].max()), M)
        kappa[j] = best
        if best < f * f / 4:
            bad.append(j)
    return f, A, bad, kappa


def verify(K, cells):
    f, A, bad, kappa = analyse(K, cells)
    assert f * f <= A[-1] and A[0] <= f
    assert all(A[j - 1] >= A[j] for j in range(1, len(A)))
    assert all(2 * A[j - 1] >= 3 * A[j] for j in bad), "Lemma C fails"
    assert Fraction(3, 2) ** len(bad) <= 1 / f, "count fails"
    return f, bad


def random_head(maxq=7, nmax=7):
    """random head with (G): build the divisor chain d_{n-1} > ... and choose k_j with gcd(k_j,d_j) = d_{j-1}."""
    while True:
        n = int(rng.integers(2, nmax + 1))
        qs = [int(q) for q in rng.integers(2, maxq + 1, size=n - 1)]
        d = [1]
        for q in qs:
            d.append(d[-1] * q)
        if d[-1] > 5000:
            continue
        ks = []
        for j in range(1, n):
            p = int(rng.integers(1, qs[j - 1]))
            while math.gcd(p, qs[j - 1]) != 1:
                p = int(rng.integers(1, qs[j - 1]))
            ks.append(d[j - 1] * p)
        K = ks + [d[-1]]
        # increasing order is needed: add multiples of d_j to k_j
        for j in range(1, n):
            while K[j] <= K[j - 1]:
                K[j] += d[j + 1] if j + 1 < n else d[-1]
        if cond_G(K) and K == sorted(set(K)):
            return K


def structured_set(K, M, f):
    """sets with many cancellations: digits of x in the mixed radix system of the chain."""
    d = chain(K)
    c = np.arange(M)
    score = np.zeros(M)
    for j in range(1, len(K)):
        q = d[j] // d[j - 1]
        digit = (c * d[j] // M) % q
        if rng.random() < 0.8:
            weight = rng.random() * 3.0 ** (-rng.integers(0, len(K)))
            table = rng.permutation(q) if rng.random() < 0.5 else np.arange(q)
            score += weight * table[digit]
    score += rng.random() * 0.3 * rng.random(M)
    order = np.argsort(score, kind="stable")
    cells = np.zeros(M, dtype=np.int64)
    cells[order[: max(1, int(math.ceil(f * M)))]] = 1
    return cells


def part1():
    print("Part 1: Lemma C in exact arithmetic")
    stat, tot, half = {}, 0, 0
    worst = 0.0
    for _ in range(6000):
        K = random_head()
        dn = chain(K)[-1]
        M = dn * int(rng.choice([2, 4, 6]))
        if M > 20000:
            continue
        f0 = float(rng.choice([0.5, 0.5, 0.5, 0.4, 0.3, 0.25, 0.2, 0.125, 0.1, 0.05]))
        kind = rng.random()
        if kind < 0.7:
            cells = structured_set(K, M, f0)
        elif kind < 0.85:
            cells = np.zeros(M, dtype=np.int64)
            cells[: max(1, math.ceil(f0 * M))] = 1
        else:
            cells = (rng.random(M) < f0).astype(np.int64)
            if cells.sum() == 0:
                continue
        f, bad = verify(K, cells)
        tot += 1
        if f >= Fraction(1, 2):
            half += 1
            stat[len(bad)] = stat.get(len(bad), 0) + 1
            assert len(bad) <= 1
        if f < 1:
            worst = max(worst, len(bad) * math.log(1.5) / math.log(1 / float(f)))
    print(f"   {tot} pairs (K,F) tested, no violation; {half} of them with |F| >= 1/2: number of bad indices -> count {stat};")
    print(f"   largest b log(3/2)/log(1/|F|) = {worst:.3f} (must be <= 1)")
    print("   F = [0,2^-m), K = {1,2,4,...,2^9}: bad indices")
    K = [2 ** i for i in range(10)]
    for m in range(1, 7):
        M = 2048
        cells = np.zeros(M, dtype=np.int64)
        cells[: M >> m] = 1
        f, bad = verify(K, cells)
        print(f"      m = {m}: {bad}   allowed number {int(math.log(1/float(f))/math.log(1.5)+1e-12)}")


def extremal(K, N, cells, rho, D, target):
    M = cells.size
    idx = np.array(sorted([N - k for k in K]) + list(range(N, D + 1)))
    pos = int(np.where(idx == target)[0][0])
    ks = np.arange(-(D + 1), D + 2)
    ft = np.fft.fft(cells.astype(float))
    coef = ft[ks % M] / M * np.sinc(ks / M) * np.exp(-1j * np.pi * ks / M)
    A = coef[(idx[:, None] - idx[None, :]) + D + 1]
    w, U = eigh((A + A.conj().T) / 2)
    w = np.clip(w, 0, None)
    u2 = np.abs(U[pos]) ** 2

    def val(s):
        mu = 1 / (1 + math.exp(-s))
        return float(np.sum(u2 / (mu + (1 - mu) * w / rho ** 2)))

    grid = np.linspace(-40, 40, 161)
    v = [val(s) for s in grid]
    i = int(np.argmin(v))
    r = minimize_scalar(val, bounds=(grid[max(i - 1, 0)], grid[min(i + 1, 160)]), method="bounded")
    return math.sqrt(min(r.fun, 1.0))


def part2():
    print("Part 2: extremal coefficients for |F| = 1/2 (degree <= N + 160)")
    M = 1024
    c = np.arange(M)
    sets = {
        "[0,1/2)": (c < M // 2),
        "first half of each 1/2-period": ((2 * c) % M < M // 2),
        "first half of each 1/4-period": ((4 * c) % M < M // 2),
        "random cells": None,
    }
    r = np.zeros(M, dtype=bool)
    r[rng.permutation(M)[: M // 2]] = True
    sets["random cells"] = r
    for K, N in (([1, 2, 4, 8], 8), ([1, 2, 4, 8], 11), ([2, 4, 12, 24], 24), ([3, 6, 12], 13)):
        for name, s in sets.items():
            cells = s.astype(np.int64)
            f, A, bad, kappa = analyse_lcm(K, cells)
            assert len(bad) <= 1
            for rho in (1e-3, 1e-5):
                n = len(K)
                cmax = [extremal(K, N, cells, rho, N + 160, N - k) for k in K]
                bounds = [min(1.0, GAMMA0 * rho ** float(kappa[j])) for j in range(1, n)] + [math.sqrt(2) * rho ** 0.5]
                q1 = max(cmax[j - 1] / bounds[j - 1] for j in range(1, n + 1) if j not in bad)
                S0 = min(1.0, rho + math.sqrt(sum(bounds[j - 1] ** 2 for j in range(1, n + 1) if j not in bad)))
                q2 = max([cmax[j - 1] / (math.sqrt(2) * math.sqrt(S0)) for j in bad], default=0.0)
                V = extremal(K, N, cells, rho, N + 160, N)
                S1 = min(1.0, S0 + (math.sqrt(2 * S0) if bad else 0.0))
                print(f"   K={str(K):15s} N={N:2d} F={name:30s} rho={rho:.0e} bad={str(bad):4s} max good |c_j|/bound={q1:.3f}"
                      f"  bad |c_j|/bound={q2:.3f}  |h(N)|={V:.2e}  bound sqrt2 S1^(1/2)={math.sqrt(2*S1):.2e}"
                      f"  log|h(N)|/log rho={math.log(V)/math.log(rho):.3f}")
                assert q1 <= 1 + 1e-6 and q2 <= 1 + 1e-6 and V <= math.sqrt(2 * S1) * (1 + 1e-6)


def analyse_lcm(K, cells):
    """refine the grid so that every d_j divides M."""
    M = cells.size
    L = math.lcm(M, *chain(K))
    return analyse(K, np.repeat(cells, L // M))


if __name__ == "__main__":
    part1()
    part2()
