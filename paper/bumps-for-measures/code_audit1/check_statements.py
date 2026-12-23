# Curated by Paata Ivanisvili
"""Numerical sanity checks for the paper "Bump conditions for arbitrary measures in the
two-weight problem". They are not part of any proof.

1. Proposition 7.3: for given mu and a sparse family S (n = 1) the largest value of the left side of (7.3)
   over all measures nu with M_1 <= 1 on S is found with a greedy algorithm. We print the largest quotient
   (left side)/(H_psi mu(R)) for several mu, S and depths.
2. Proposition 7.1(b): the function psi~ and the inequality b^r a psi~(b) <= M^r.
3. Lemma 2.1 (lattices) and Lemma 2.2 (splitting) on random intervals and random families.
4. Theorem 1.4(d) and (6.3); the Cantor pair in Section 8.1.
5. Lemma 2.5 for p = 2: norm of the sparse form against the testing constants for random data.
6. The extension of Proposition 7.2 to all exponents (optional_1_all_exponents.diff): both testing
   constants for pairs with sup_Q a_Q theta(max(<mu>_Q, <nu>_Q)) = 1, where theta(t) = (1 + log^+ t)^(1.5);
   and the point mass for theta(t) = 1 + log^+ t, for which the condition holds but the sum diverges.
"""
import numpy as np
from math import log, floor, log2

rng = np.random.default_rng(19)
EPS = 0.5


def psi(t, eps=EPS):
    return (1 + abs(log(t))) ** (1 + eps)


H = sum(1 / psi(2.0 ** k) for k in range(-900, 901))
H_tail = 2 * (log(2) ** (-1 - EPS)) * (900 ** (-EPS)) / EPS
H += H_tail


def sparse_family(depth, rule, mu):
    """Top-down sparse family of dyadic subintervals (g, j) of [0,1); the chosen subintervals of Q cover <= |Q|/2."""
    S, stack = [], [(0, 0)]
    while stack:
        g, j = stack.pop()
        S.append((g, j))
        d = int(rng.integers(1, 4))
        if g + d > depth:
            continue
        kids = [(g + d, (j << d) + i) for i in range(1 << d)]
        m = 1 << (d - 1)
        if rule == 'random':
            kids = [kids[i] for i in rng.permutation(1 << d)[: rng.integers(1, m + 1)]]
        elif rule == 'heavy':
            kids = sorted(kids, key=lambda q: -mass(mu, depth, q))[:m]
        elif rule == 'light':
            kids = sorted(kids, key=lambda q: mass(mu, depth, q))[:m]
        stack.extend(kids)
    return S


def mass(mu, depth, q):
    g, j = q
    w = 1 << (depth - g)
    return mu[j * w:(j + 1) * w].sum()


def cascade(depth, a):
    mu = np.ones(1)
    for _ in range(depth):
        s = np.where(rng.random(mu.size) < .5, a, -a)
        mu = np.stack([mu * (1 + s) / 2, mu * (1 - s) / 2], 1).ravel()
    return mu


def heavy_tail(depth, q):
    mu = rng.random(1 << depth) ** (-q)
    return mu / mu.sum()


def extremal(mu, depth, S, p):
    """max of int (sum_{Q in S} <mu>_Q 1_Q)^p dnu subject to <mu>_Q^{p-1} <nu>_Q psi(<mu>_Q) <= 1 on S."""
    S = [q for q in S if mass(mu, depth, q) > 0]
    idx = {q: i for i, q in enumerate(S)}
    av = np.array([mass(mu, depth, q) * 2.0 ** q[0] for q in S])
    parent, val = {}, np.zeros(len(S))
    for q in sorted(S):
        g, j = q
        par = None
        while g > 0:
            g, j = g - 1, j >> 1
            if (g, j) in idx:
                par = idx[(g, j)]
                break
        parent[idx[q]] = par
        val[idx[q]] = av[idx[q]] + (val[par] if par is not None else 0)
    cap = np.array([2.0 ** (-q[0]) / (av[i] ** (p - 1) * psi(av[i])) for i, q in enumerate(S)])
    # The constraints nu(Q) <= cap_Q form a laminar family, so the greedy algorithm is exact:
    # nu(E_Q) is chosen as large as possible in the order of decreasing coefficients.
    left, total = cap.copy(), 0.0
    for i in np.argsort(-val, kind='stable'):
        chain, k = [], i
        while k is not None:
            chain.append(k)
            k = parent[k]
        x = max(0.0, min(left[k] for k in chain))
        for k in chain:
            left[k] -= x
        total += val[i] ** p * x
    return total / (H * mass(mu, depth, (0, 0)))


def part1():
    print('1. Proposition 7.3: largest quotient; H_psi = %.3f, eps = %.1f' % (H, EPS))
    for p in (1.5, 2.0, 3.0):
        for depth in (6, 9, 12, 15):
            best = 0
            for rule in ('random', 'heavy', 'light'):
                for mk in (lambda: cascade(depth, .3), lambda: cascade(depth, .8), lambda: heavy_tail(depth, .9),
                           lambda: 1e3 * cascade(depth, .8), lambda: 1e-3 * cascade(depth, .95)):
                    for _ in range(3):
                        mu = mk()
                        S = sparse_family(depth, rule, mu)
                        best = max(best, extremal(mu, depth, S, p))
            print('   p = %.1f  depth %2d  quotient <= %.3f' % (p, depth, best))


def part2():
    worst, bad = 0, 0
    for _ in range(200000):
        p = 1 + rng.random()
        r = 1 / (p - 1)
        if r > 60:
            continue
        M1 = 10 ** rng.uniform(-2, 2)
        M = max(M1, 1)
        a = 10 ** rng.uniform(-8, 8)
        b = M1 / psi(a) / a ** (p - 1) * 10 ** rng.uniform(-3, 0)
        if b > M:
            t = r * (log(M) - log(b))
            lp = (1 + EPS) * log(1 + abs(t))
        elif b >= 1:
            lp = 0
        else:
            t = -r / 2 * log(b)
            lp = min((1 + EPS) * log(1 + abs(t)), t)
        d = r * log(b) + log(a) + lp - r * log(M)
        worst = max(worst, d) if worst else d
        bad += d > 1e-9
    print('2. Proposition 7.1(b): log of b^r a psi~(b)/M^r at most %.2e; violations: %d' % (worst, bad))


def part3():
    ok = True
    for _ in range(200000):
        h = 2.0 ** rng.uniform(-8, 8)
        a = rng.uniform(-1e3, 1e3)
        k = floor(-log2(3 * h))
        s = 2.0 ** (-k)
        if not (3 * h <= s < 6 * h):
            k, s = k - 1, 2 * s
        found = False
        for sh in (0.0, (-1.0) ** k / 3):
            j = floor(a / s - sh)
            found |= a + h <= s * (j + 1 + sh) + 1e-9 * s
        ok &= found and 3 * h <= s * (1 + 1e-12) and s < 6 * h * (1 + 1e-12)
    print('3. Lemma 2.1: every random interval lies in an interval of one of the two lattices:', ok)
    worst = 0
    for t in range(60):
        depth, keep = 12, (.6, .75, .9, .97)[t % 4]
        gen = [np.ones(1, bool)]
        for g in range(depth):
            kids = np.repeat(gen[-1], 2) & (rng.random(2 << g) < keep)
            if g % 2 == 0:
                kids = np.repeat(gen[-1], 2)
            gen.append(kids)
        sizes = [2.0 ** -g for g in range(depth + 1)]
        inside = [None] * (depth + 1)
        inside[depth] = gen[depth] * sizes[depth]
        for g in range(depth - 1, -1, -1):
            inside[g] = gen[g] * sizes[g] + inside[g + 1].reshape(-1, 2).sum(1)
        Lam = max((inside[g][gen[g]] / sizes[g]).max() for g in range(depth + 1) if gen[g].any())
        m = int(np.ceil(2 * Lam))
        for g in range(depth + 1):
            for h in range(g + m, depth + 1, m):
                part = (gen[h] * sizes[h]).reshape(1 << g, -1).sum(1)[gen[g]] / sizes[g]
                worst = max(worst, part.max() if part.size else 0)
                break
    print('   Lemma 2.2 (trees in which every ancestor belongs to the family): largest covered part %.4f (<= 0.5)' % worst)


def part4():
    n = 1
    for name, eta, e in (('eta_k = 1/k, eps = 0', lambda k: 1 / k, 0), ('eta_k = 1/k^2, eps = 1', lambda k: k ** -2, 1)):
        K = 0
        for k in range(1, 400):
            tail = sum(4.0 ** (-(j - k) * n) * eta(j) for j in range(k, k + 40))
            for u in np.geomspace(1.0000001, 2 ** min(k, 60), 60):
                la, lb = (k * n * log(2) - n * log(u)), (log(tail) - k * n * log(2) - n * log(u))
                K = max(K, np.exp(la + lb) * (1 + abs(la) + abs(lb)) ** (1 + e))
        print('4. mu = delta_0, %s: supremum over cubes with k < 400: %.3f' % (name, K))
    k = 7
    s = sum(2 ** j * (2 / 9) ** (k + j) for j in range(200))
    print('   Cantor pair: sigma(I)/(2/9)^k = %.6f, <omega>_I<sigma>_I = %.6f (9/5 = 1.8)' % (s / (2 / 9) ** k, 2.0 ** -k * s * 9.0 ** k))


def part5():
    worst = 0
    depth = 7
    N = 1 << depth
    for t in range(200):
        mu = cascade(depth, rng.uniform(.1, .95)) * 10 ** rng.uniform(-2, 2)
        nu = cascade(depth, rng.uniform(.1, .95)) if t % 2 else heavy_tail(depth, .8)
        S = sparse_family(depth, ('random', 'heavy', 'light')[t % 3], mu)
        A = np.zeros((N, N))
        for (g, j) in S:
            w = 1 << (depth - g)
            A[j * w:(j + 1) * w, j * w:(j + 1) * w] += 2.0 ** g
        norm = np.linalg.norm(np.sqrt(nu)[:, None] * A * np.sqrt(mu)[None, :], 2)
        B = 0
        for (g, j) in S:
            w = 1 << (depth - g)
            sl = slice(j * w, (j + 1) * w)
            f = np.zeros(N)
            h = np.zeros(N)
            for (g2, j2) in S:
                if g2 >= g and j2 >> (g2 - g) == j:
                    w2 = 1 << (depth - g2)
                    s2 = slice(j2 * w2, (j2 + 1) * w2)
                    f[s2] += mu[s2].sum() * 2.0 ** g2
                    h[s2] += nu[s2].sum() * 2.0 ** g2
            B = max(B, ((f ** 2 * nu).sum() / mu[sl].sum()) ** .5, ((h ** 2 * mu).sum() / nu[sl].sum()) ** .5)
        worst = max(worst, norm / B)
    print('5. Lemma 2.5, p = 2: norm / max(B_1, B_2) at most %.3f in 200 random examples' % worst)


def averages(mu):
    out = [mu * mu.size]
    while out[-1].size > 1:
        out.append(out[-1].reshape(-1, 2).mean(1))
    return out[::-1]


def testing(av_mu, mu_nu, depth, S, p):
    """sup over R in S of int (sum_{Q in S, Q in R} <mu>_Q 1_Q)^p dnu / mu(R); mu_nu = (mu, nu) on the cells."""
    mu, nu = mu_nu
    best = 0
    for (g, j) in S:
        w = 1 << (depth - g)
        sl = slice(j * w, (j + 1) * w)
        if mu[sl].sum() <= 0:
            continue
        f = np.zeros(w)
        for (g2, j2) in S:
            if g2 >= g and j2 >> (g2 - g) == j:
                w2 = 1 << (depth - g2)
                o = j2 * w2 - j * w
                f[o:o + w2] += av_mu[g2][j2]
        best = max(best, (f ** p * nu[sl]).sum() / mu[sl].sum())
    return best


def part6():
    for p in (1.25, 1.5, 1.8):
        q = p / (p - 1)
        for depth in (5, 7, 9, 11):
            t1 = t2 = 0
            for t in range(24):
                mu = cascade(depth, rng.uniform(.2, .9)) * 10 ** rng.uniform(-3, 3)
                N = mu.size
                nu = [(mu * N) ** (1 - p) / N, cascade(depth, rng.uniform(.2, .9)), heavy_tail(depth, .8)][t % 3]
                amu, anu = averages(mu), averages(nu)

                def M(c):
                    return max((x ** (p - 1) * c * y * (1 + np.log(np.maximum(1, np.maximum(x, c * y)))) ** 1.5).max()
                               for x, y in zip(amu, anu))
                lo, hi = -80.0, 80.0
                for _ in range(80):
                    mid = (lo + hi) / 2
                    lo, hi = (mid, hi) if M(np.exp(mid)) <= 1 else (lo, mid)
                c = np.exp(lo)
                nu, anu = c * nu, [c * y for y in anu]
                S = sparse_family(depth, 'heavy' if t % 2 else 'light', mu)
                t1 = max(t1, testing(amu, (mu, nu), depth, S, p))
                t2 = max(t2, testing(anu, (nu, mu), depth, S, q) ** (p - 1))
            print('6. p = %.2f  depth %2d  testing constants (p-th powers) <= %.3f, %.3f' % (p, depth, t1, t2))
    p = 1.5
    for K in (10, 100, 1000):
        eta = [1 / (1 + k * log(2)) for k in range(1, K + 1)]
        # p-th powers of the norm of f -> f(0)|x|^{-1} on the atoms, and the supremum over intervals [0, 2^{-k}u)
        best = 0
        for k in range(1, K + 1):
            nuQ = sum(2.0 ** (-(j - k) * p) * eta[j - 1] for j in range(k, min(K, k + 60) + 1))
            for u in np.geomspace(1 + 1e-9, 64, 60):
                best = max(best, nuQ * u ** (-p) * (1 + max(0, k * log(2) - log(u))))
        print('   point mass, p = 1.5, theta = 1 + log^+: %4d atoms, condition %.3f, norm^p = %.3f' % (K, best, sum(eta)))


part1()
part2()
part3()
part4()
part5()
part6()
