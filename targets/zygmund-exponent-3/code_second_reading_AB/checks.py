"""Curated by Paata Ivanisvili

Numerical checks for second_reading_AB.md (nothing here is part of a proof).
 1. Counting step (2) in the proof of Proposition A, exact integers: smallest proportion of good steps l in [N/2,N], over random and
    extreme points x in holes, for parameters that satisfy the hypotheses with c0 = 2^-13, and for relaxed ones.
 2. log C(E,Lambda) for periodic sets with many levels: smallest eigenvalue of (hat 1_E(l-l')) for a Sidon set, L up to 60 levels.
 3. Section 2.1 of the reading: tail of the Gram eigenvalues against (n+1)^2 kappa^2 s for random families.
 4. Proposition B: D_eta F for an arc F and eta close to 1; the inclusion [x,x+r/2] in D_eta F; the gain claim for random arc-sets.
"""
import math
import random
from itertools import combinations
import numpy as np
from mpmath import mp, mpf, matrix, eigsy, expjpi, log


def part1():
    rng = random.Random(1)
    c1 = 1 / 64
    for n, Q, b, note in ((8, 2 ** 16, 1, "hypotheses hold"), (8, 2 ** 16, 2, "hypotheses hold"), (12, 98317, 2, "Q prime, hypotheses hold"),
                          (8, 2 ** 16, 3, "hypotheses hold"), (32, 2 ** 18, 2, "hypotheses hold"), (64, 2 ** 14, 2, "Q too small: relaxed"),
                          (64, 2 ** 12, 2, "Q much too small: relaxed")):
        N = int(c1 * Q ** b // n)
        if N < 4:
            print(f"   n={n} Q={Q} b={b}: N = {N} too small"); continue
        rmax = max(1, int(Q * 2 ** -13 / n))
        r = [rng.randint(1, rmax) for _ in range(b)]                  # level p+1 is index 0 (coarsest), unit lambda
        place = [rng.randrange(0, Q - r[j]) for j in range(b)]
        def inhole(pos):
            """pos: integer array in units of lambda; True if in a hole of one of the b levels"""
            out = np.zeros(pos.shape, bool)
            for j in range(b):
                cell = Q ** (b - 1 - j)                              # length of a d_{j+1}-cell in units of lambda
                idx = (pos // cell) % Q
                out |= (idx >= place[j]) & (idx < place[j] + r[j])
            return out
        lo = (N + 1) // 2                                            # all l if there are at most 40000, else a random sample
        ls = np.arange(lo, N + 1) if N - lo < 40000 else np.array([rng.randint(lo, N) for _ in range(40000)], dtype=np.int64)
        worst = 1.0
        for trial in range(60):
            j = rng.randrange(b)
            x = 0
            for i in range(b):                                       # digits of x: hole digit at level j, edges are tried often
                dig = rng.choice((place[i] - 1, place[i] + r[i], rng.randrange(Q))) % Q if i != j else rng.choice((place[i], place[i] + r[i] - 1))
                x = x * Q + dig
            good = np.ones(len(ls), bool)
            for m in list(range(1, n + 1)) + list(range(-n, 0)):
                good &= ~inhole(x + 10 * Q ** b + m * ls)
            worst = min(worst, float(good.mean()))
        print(f"   n={n:3d} Q={Q:6d} b={b} N={N}: smallest proportion of good l = {worst:.3f}   ({note})")


def sidon(p):
    return sorted(2 * p * k + (k * k) % p for k in range(p))


def part2():
    mp.dps = 60
    lam = sidon(7)
    diffs = sorted(set(a - b for a in lam for b in lam))
    for M, invd1, Q, r in ((8, 16, 40, 1), (8, 16, 80, 2)):
        d1 = mpf(1) / invd1
        rows = []
        for L in (0, 1, 2, 5, 10, 20, 40, 60):
            rng = random.Random(4)
            place = [rng.randrange(0, Q - r + 1) for _ in range(L)]
            hat = {}
            for m in diffs:
                d = d1 / mpf(Q) ** L                                 # d_{L+1}
                phi = d if m == 0 else (1 - expjpi(-2 * m * d)) / (2j * mp.pi * m)
                for j in range(L - 1, -1, -1):
                    d = d1 / mpf(Q) ** (j + 1)                       # d_{j+2}: cells inside a d_{j+1}-cell
                    z = expjpi(-2 * m * d)
                    full = Q if m == 0 or z == 1 else (1 - z ** Q) / (1 - z)
                    phi = phi * (full - sum(z ** i for i in range(place[j], place[j] + r)))
                z = expjpi(-2 * m * d1)
                hat[m] = phi * sum(z ** k for k in range(M))
            A = matrix(2 * len(lam))                                 # real symmetric form of the Hermitian matrix
            for i, a in enumerate(lam):
                for k, b in enumerate(lam):
                    h = mp.mpc(hat[a - b]); q = len(lam)
                    A[i, k] = h.real; A[i + q, k + q] = h.real; A[i, k + q] = h.imag; A[i + q, k] = -h.imag
            ev = min(eigsy(A, eigvals_only=True))
            rows.append((L, float(hat[0].real), float(-log(ev))))
        print(f"   |I|={M}/{invd1}, Q={Q}, r={r}, Sidon set of 7 elements: (L, mu, log C) = " + "  ".join(f"({L},{mu:.3f},{c:.2f})" for L, mu, c in rows))


def part3():
    rng = np.random.default_rng(2)
    worst = 0.0
    for _ in range(200):
        n, s = int(rng.integers(1, 4)), int(rng.integers(5, 10))
        V = rng.normal(size=(12, n)) @ rng.normal(size=(n, s)) + 10 ** rng.uniform(-3, 0.5) * rng.normal(size=(12, s))
        kap2 = max(np.linalg.eigvalsh(V[:, J].T @ V[:, J])[0] for J in combinations(range(s), n + 1))
        tail = np.sum(np.sort(np.linalg.eigvalsh(V.T @ V))[:s - n])
        worst = max(worst, tail / ((n + 1) ** 2 * kap2 * s))
    print(f"   tail / ((n+1)^2 kappa^2 s): largest value {worst:.3f} (must be <= 1)")


def in_D(x, F, eta, S):
    """F: list of (a,b) in [0,1); test the scales S; F is extended periodically"""
    per = [(a + k, b + k) for k in (-1, 0, 1) for a, b in F]
    miss = lambda p, q: (q - p) - sum(max(0.0, min(b, q) - max(a, p)) for a, b in per)
    return any(miss(x - s, x) <= eta * s + 1e-12 and miss(x, x + s) <= eta * s + 1e-12 for s in S)


def part4():
    S = np.linspace(0.001, 0.5, 500)
    for ell, eta in ((0.4, 0.3), (0.4, 0.49), (0.4, 0.55), (0.4, 0.7), (0.4, 0.9)):
        xs = np.linspace(ell + 0.002, 0.998, 300)
        ex = [x for x in xs if in_D(x, [(0.0, ell)], eta, S)]
        print(f"   F = [0,{ell}], eta = {eta}: points of D_eta F outside F: " + (f"[{min(ex):.3f}, {max(ex):.3f}]" if ex else "none"))
    rng = random.Random(5)
    bad = checked = bad2 = 0
    least = 9.0
    for _ in range(300):
        eta = rng.uniform(0.05, 0.95)
        k = rng.randint(2, 9)
        c = sorted(rng.random() for _ in range(2 * k))
        F = [(c[2 * i], c[2 * i + 1]) for i in range(k)]
        for _ in range(20):
            a, b = rng.choice(F); x = a + rng.random() * (b - a)
            r = exact_r(x, F, eta)
            for _ in range(5):
                t = rng.random() * r / 2
                checked += 1
                bad += not in_D(x + t, F, eta, [t])
            if r < 0.5:                                              # step (3): some arc of length r/16 gains, or everything is covered
                hole = missing(x, x + r, F)
                bad2 += abs(hole - eta / 2 * r) > 1e-12
                q = gain(x, r, F) / (min(eta / 2, 1 / 32) * r)
                if q < 1.03:                                     # one cell of the grid is 2 % of the bound: refine
                    q = gain(x, r, F, 160000) / (min(eta / 2, 1 / 32) * r)
                least = min(least, q)
    print(f"   inclusion [x,x+r/2] in D_eta F, r(x) computed exactly: {checked} points checked, {bad} failures")
    print(f"   |[x,x+r] minus F| = (eta/2) r: {bad2} failures; |(U cap [x,x+r]) minus F| / (min(eta/2,1/32) r): smallest value {least:.5f} (must be >= 1 up to 2e-4)")


def missing(p, q, F):
    return (q - p) - sum(max(0.0, min(b + k, q) - max(a + k, p)) for k in (-1, 0, 1) for a, b in F)


def exact_r(x, F, eta):
    """largest r <= 1/2 with |[x,x+t] minus F| <= (eta/2) t for 0 < t <= r; the condition can fail for the first time only inside a gap"""
    per = sorted((a + k, b + k) for k in (0, 1) for a, b in F)
    pos = [iv for iv in per if iv[1] > x]
    miss, end = 0.0, pos[0][1]
    for (a, b) in pos[1:]:
        t = (end - x - miss) / (1 - eta / 2)                         # solution of miss + (t - (end-x)) = (eta/2) t
        if x + t <= a:
            return min(t, 0.5)
        miss += a - end; end = b
        if end - x > 0.5:
            return 0.5
    return 0.5


def gain(x, r, F, n=1600):
    """|(U cap [x,x+r]) minus F|, U = union of the arcs of length r/16 in [x,x+r] with at least half of their measure in F"""
    h = r / n
    mid = x + (np.arange(n) + 0.5) * h
    inF = np.zeros(n, bool)
    for k in (0, 1):
        for a, b in F:
            inF |= (mid >= a + k) & (mid < b + k)
    w = n // 16
    c = np.concatenate([[0], np.cumsum(inF)])
    U = np.zeros(n + 1)
    hit = np.nonzero(c[w:] - c[:-w] >= w / 2)[0]
    np.add.at(U, hit, 1); np.add.at(U, hit + w, -1)
    return float(np.sum((np.cumsum(U)[:n] > 0) & ~inF)) * h


if __name__ == "__main__":
    print("1. counting step of Proposition A"); part1()
    print("2. periodic sets with many levels"); part2()
    print("3. Gram tail"); part3()
    print("4. Proposition B"); part4()
