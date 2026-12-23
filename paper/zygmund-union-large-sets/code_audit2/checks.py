"""Curated by Paata Ivanisvili

Sanity checks for paper audit 2 (evidence only; no statement of the paper depends on them).
 1. Lemma 7.1: exact integers, random chains and vectors.
 2. Lemma 7.3: the translation y(theta), the distances |N_j y - (N_j/N_{p_a}) theta_a|_Z <= Q_0^{-g}, and the L^2 distance of f(x+y) and F_x.
 3. Lemma 5.1: distances at most 1/(2(rho-1)) for all j, including the first J positions.
 4. Theorem 7 (one-sided): P(|f| <= eps) for structured polynomials with d = 2, D = 1, several n; the values must stay bounded in n. Limits for n -> infinity:
    first family 2u/e, second 1 - exp(-sqrt(2) u), third and fourth 1 - exp(-u^2) approximately; the second family approaches its limit slowly.
 5. Lemma 7.2: ||f||_4 / ||f|| for random and for structured f in P_d, N_j = 4^(j-1), D = 1, d = 2; the maximum must stay bounded (limit 15^(1/4) = 1.968 for all coefficients 1).
 6. Theorem 5 at the smallest admissible ratio: distribution of small values for several n; the values must stay bounded in n (same limits).
"""
import random
from fractions import Fraction as Fr
import numpy as np

rng = random.Random(3)
nrg = np.random.default_rng(4)
dist = lambda q: min(q - q.__floor__(), 1 - (q - q.__floor__()))


def chain(D, n):
    N = [rng.randint(1, 3)]
    while len(N) < n: N.append(N[-1] * (2 * D + 2 + rng.choice((0, 0, 1, 5))))
    return N


def part1():
    bad = 0
    for _ in range(20000):
        D = rng.randint(1, 4); N = chain(D, rng.randint(2, 9))
        a = [rng.choice((0, 0, rng.randint(-2 * D, 2 * D))) for _ in N]
        nz = [j for j, v in enumerate(a) if v]
        if not nz: continue
        s = sum(x * y for x, y in zip(a, N))
        bad += abs(s) * (2 * D + 1) < N[nz[-1]]
        if nz[0] + 1 < len(N): bad += s % N[nz[0] + 1] == 0
    print(f"1. Lemma 7.1: {bad} violations in 20000 random cases")


def part2():
    worst, worst2 = Fr(0), 0.0
    for _ in range(300):
        D, d, g = rng.randint(1, 3), rng.randint(1, 3), rng.randint(1, 3); n = 14; N = chain(D, n); Q0 = 2 * D + 2
        starts = [0] + sorted(rng.sample(range(g + 1, n), 2)); starts = [p for i, p in enumerate(starts) if i == 0 or p - starts[i - 1] > g]
        allowed = [j for j in range(n) if not any(p - g <= j < p for p in starts[1:])]
        th = [Fr(rng.randrange(10 ** 6), 10 ** 6) for _ in starts]
        y = Fr(0)
        for p, t in zip(starts, th):
            r = N[p] * y - t; k = (r + Fr(1, 2)).__floor__(); dl = (k - r) / N[p]             # N_p (y+dl) - t = k
            assert abs(dl) <= Fr(1, 2 * N[p]); y += dl
        block = lambda j: max(i for i, p in enumerate(starts) if p <= j)
        for j in allowed:
            a = block(j); worst = max(worst, dist(N[j] * y - Fr(N[j], N[starts[a]]) * th[a]) * Q0 ** g)
        ks = [{j: rng.choice([v for v in range(-D, D + 1) if v]) for j in rng.sample(allowed, min(d, len(allowed)))} for _ in range(30)]
        c = nrg.normal(size=30) + 1j * nrg.normal(size=30); c /= np.linalg.norm(c)
        ph = [float(sum(v * (N[j] * y - Fr(N[j], N[starts[block(j)]]) * th[block(j)]) for j, v in k.items()) % 1) for k in ks]
        worst2 = max(worst2, np.sqrt(np.sum(abs(c) ** 2 * abs(np.exp(2j * np.pi * np.array(ph)) - 1) ** 2)) / (2 * np.pi * d * D * Q0 ** (-g)))
    print(f"2. Lemma 7.3: largest distance / Q_0^(-g) = {float(worst):.3f}, largest L^2 distance / (2 pi d D Q_0^(-g)) = {worst2:.3f} (both must be <= 1)")


def part3():
    worst = Fr(0)
    for _ in range(500):
        rho = rng.randint(2, 6); J = rng.randint(0, 3); n = J + rng.randint(1, 6)
        N = sorted(rng.sample(range(1, 40), J)) if J else []
        while len(N) < n: N.append((N[-1] * rho if N else 0) + rng.randint(1, 5) if N else rng.randint(1, 5))
        y = Fr(0); th = {}
        for j in range(J, n):
            th[j] = Fr(rng.randrange(10 ** 6), 10 ** 6); r = N[j] * y - th[j]; y += ((r + Fr(1, 2)).__floor__() - r) / N[j]
        for j in range(n): worst = max(worst, dist(N[j] * y - th.get(j, 0)) * 2 * (rho - 1))
    print(f"3. Lemma 5.1: largest distance * 2(rho-1) = {float(worst):.3f} (must be <= 1)")


def part4():
    print("4. Theorem 7, d = 2, D = 1: P(|f| <= eps) at eps = 0.1, 0.03, 0.01")
    m = 400000
    for name in ("sum z_i zbar_j (all i != j)", "(sum a_i z_i)^2 without squares", "z_1 * sum z_j + 1 term", "random coefficients"):
        for n in (4, 16, 48):
            z = np.exp(2j * np.pi * nrg.random((m // (n // 4), n)))
            s = z.sum(1)
            if name.startswith("sum"): f = abs(s) ** 2 - n; nm = n * (n - 1)
            elif name.startswith("(sum"): f = s ** 2 - (z ** 2).sum(1); nm = 4 * n * (n - 1) / 2
            elif name.startswith("z_1"): f = z[:, 0] * z[:, 1:].sum(1) + 1; nm = n
            else:
                A = np.triu(nrg.normal(size=(n, n)) + 1j * nrg.normal(size=(n, n)), 1); f = np.einsum("ti,ij,tj->t", z, A, z.conj()); nm = (abs(A) ** 2).sum()
            f = abs(f) / np.sqrt(nm)
            print(f"   {name:34s} n={n:3d}: " + "  ".join("%.4f" % np.mean(f <= e) for e in (0.1, 0.03, 0.01)))


def part4b():
    n, m, u = 4000, 40000, (0.1, 0.03, 0.01); S = np.zeros(m, complex); T = np.zeros(m, complex)
    for _ in range(n): z = np.exp(2j * np.pi * nrg.random(m)); S += z; T += z * z
    f = abs(S ** 2 - T) / 2 / np.sqrt(n * (n - 1) / 2)
    print(f"   second family, n={n}: " + "  ".join("%.4f" % np.mean(f <= e) for e in u) + "; limit: " + "  ".join("%.4f" % (1 - np.exp(-2 ** .5 * e)) for e in u))


def part5():
    out = []
    for n in (4, 6, 8, 10, 14):
        N = [4 ** j for j in range(n)]; best = 0
        fr = {}
        for i in range(n):
            for a in (-1, 1):
                fr[a * N[i]] = 1
                for j in range(i):
                    for b in (-1, 1): fr[a * N[i] + b * N[j]] = 1
        fr = sorted(fr); L = len(fr)
        def norm4(c):
            r = {}
            for x, cx in zip(fr, c):
                for y, cy in zip(fr, c): r[x + y] = r.get(x + y, 0) + cx * cy
            return sum(abs(v) ** 2 for v in r.values()) ** 0.25 / np.linalg.norm(c)
        for c in [np.ones(L)] + [nrg.normal(size=L) for _ in range(5)] + [np.array([float(x > 0) for x in fr])]: best = max(best, norm4(c))
        out.append((n, L, round(float(best), 3)))
    print("5. Lemma 7.2, N_j = 4^(j-1), d = 2, D = 1: (n, number of frequencies, largest ||f||_4/||f||):", out)


def part6():
    """Theorem 5 at the smallest ratio: N_j = 4^(j-1), D = 1, d = 2. x = 0.x_1 x_2 ... in base 4, so N_j x mod 1 = 0.x_j x_(j+1) ..."""
    print("6. Theorem 5, N_j = 4^(j-1), D = 1, d = 2: mu(|f| <= u ||f||) at u = 0.1, 0.03, 0.01")
    for name in ("sum e((N_i - N_j)x), i != j", "sum e((N_i + N_j)x), i < j", "neighbours only: sum e((N_(i+1) - N_i)x)", "random coefficients"):
        for n in (4, 12, 36):
            m = 6000000 // (n + 26); dig = nrg.integers(0, 4, size=(m, n + 26)); t = np.zeros((m, n)); acc = np.zeros(m)
            for j in range(n + 25, -1, -1):
                acc = (acc + dig[:, j]) / 4
                if j < n: t[:, j] = acc
            z = np.exp(2j * np.pi * t); S = z.sum(1)
            if name.startswith("sum e((N_i -"): f = abs(S) ** 2 - n; nm = n * (n - 1)
            elif name.startswith("sum e((N_i +"): f = (S ** 2 - (z ** 2).sum(1)) / 2; nm = n * (n - 1) / 2
            elif name.startswith("neigh"): f = (z[:, 1:] * z[:, :-1].conj()).sum(1); nm = n - 1
            else:
                A = np.triu(nrg.normal(size=(n, n)) + 1j * nrg.normal(size=(n, n)), 1); f = np.einsum("ti,ij,tj->t", z, A, z.conj()); nm = (abs(A) ** 2).sum()
            f = abs(f) / np.sqrt(nm); print(f"   {name:42s} n={n:3d}: " + "  ".join("%.4f" % np.mean(f <= e) for e in (0.1, 0.03, 0.01)))


if __name__ == "__main__":
    part1(); part2(); part3(); part4(); part4b(); part5(); part6()
