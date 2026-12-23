# Curated by Paata Ivanisvili
# Numerical attacks on the new lemmas of main.tex (evidence only, no part of a proof).
#   T1  Lemma 4.1   averaging with the threshold n_t >= max(2, e^{-t/2} K)
#   T2  (5.1)       density bound, case (B), covariance (1+|x|^2)^{-(m+1)/2}
#   T3  Step 1/4    density bound, case (A), general a, one ball and separated balls
#   T4  Lemma 5.2   exponential polynomials
#   T5  Lemma 2.3   operator norm of the weighted restriction, case (B)
#   T6  Lemma 4.3   all inequality chains of the proof on a grid of parameters
# Usage: nice -n 10 python3 checks.py
import math, random, itertools, sys
import numpy as np
import mpmath as mp

sys.setrecursionlimit(20000)
random.seed(1)
np.random.seed(1)


def t1():
    """Laminar families: the summed form of (H) used in (4.1) is
    sum_{y in c} G(y) >= (1+t) n^{1+1/m}/32 for every ball c of level t with n >= max(2, e^{-t/2}K).
    For a laminar family the least total is m(c) = max(b_c, sum over children m(c'))."""
    print("T1: min over trees of avgG / (K^{1/m} max(1, avg l))")

    def solve(tree_sizes, m):
        # tree given as nested lists: node = (level, [children]) , leaf = int multiplicity 1
        K = count(tree_sizes)
        tot, pairs = rec(tree_sizes, m, K)
        avgG = tot / K
        avgl = 2 * pairs / (K * (K - 1))
        return avgG / (K ** (1 / m) * max(1.0, avgl))

    def count(node):
        return 1 if node is None else node[2]

    def mk(t, ch):
        return (t, ch, sum(count(c) for c in ch))

    def rec(node, m, K):
        # node = (t, children): the points of node lie in one ball of radius rho_t but not of rho_{t+1}
        if node is None:
            return 0.0, 0.0
        t, ch, n = node
        low, pairs = 0.0, 0.0
        sizes = []
        for c in ch:
            a, p = rec(c, m, K)
            low += a
            pairs += p
            sizes.append(count(c))
        cross = (n * n - sum(s * s for s in sizes)) / 2
        pairs += cross * math.log(1 + 2.0 ** (t + 1)) if t < 900 else cross * (t + 1) * math.log(2)
        b = (1 + t) * n ** (1 + 1 / m) / 32 if n >= max(2, math.exp(-t / 2) * K) else 0.0
        return max(low, b), pairs

    def chain(K, m, s, tmax):
        # nested chain with the critical profile n_t/K = min(1, (s/(1+t))^{m/(m+1)})
        prof = [max(2, int(K * min(1.0, (s / (1 + t)) ** (m / (m + 1))))) for t in range(tmax)]
        node = mk(tmax, [None] * prof[-1])
        for t in range(tmax - 2, -1, -1):
            extra = prof[t] - count(node)
            if extra > 0:
                node = mk(t, [node] + [None] * extra)
        if count(node) < K:
            node = mk(0, [node] + [None] * (K - count(node)))
        return node

    def rnd(n, t):
        if n == 1:
            return None
        t2 = t + random.choice([0, 0, 1, 1, 2, 3, 7, 20])
        parts = []
        left = n
        while left > 0:
            p = min(left, max(1, int(left * random.random() ** random.choice([0.2, 1, 3]))))
            if p == n:
                p = n - 1
            parts.append(p)
            left -= p
        return mk(t2, [rnd(p, t2 + 1) for p in parts])

    for m in (2, 3, 6):
        worst = 1e9
        for K in (30, 300, 3000):
            for s in (1, 3, 10, 30):
                for tmax in (20, 200, 700):
                    worst = min(worst, solve(chain(K, m, s, tmax), m))
        w2 = min(solve(rnd(random.choice([2, 3, 5, 20, 100]), 0), m) for _ in range(4000))
        print(f"   m={m}: chains {worst:.4f}, random trees {w2:.4f}")
    # outside the hypothesis: m = 1 (the ratio must decay)
    print("   m=1 chains (must decay):", ["%.4f" % solve(chain(3000, 1, 10, tm), 1) for tm in (20, 200, 700)])


def t1b():
    # one nested chain with the critical profile, K = infinity: the ratio must converge for m >= 2 and decay for m = 1
    print("T1b: ratio for one critical chain against its depth 1e2, 1e3, 1e4, 1e5")
    for m in (1, 2, 3, 6):
        row = []
        for T in (10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5):
            best = 1e9
            for s in (1, 3, 10, 30, 100):
                eta = [min(1.0, (s / (1 + t)) ** (m / (m + 1))) for t in range(T)]
                G = max((1 + t) * e ** (1 + 1 / m) for t, e in enumerate(eta)) / 32
                best = min(best, G / max(1, sum(e * e for e in eta) * math.log(2)))
            row.append(round(best, 5))
        print("   m=%d" % m, row)


def hermite_cov(points, kern):
    """Covariance matrix of (F, grad F) at the points; kern(d) returns K, K_i, K_ij."""
    m = len(points[0])
    n = len(points)
    N = n * (m + 1)
    A = mp.matrix(N, N)
    for i in range(n):
        for j in range(n):
            d = [points[i][a] - points[j][a] for a in range(m)]
            k, g, h = kern(d)
            A[i * (m + 1), j * (m + 1)] = k
            for a in range(m):
                A[i * (m + 1) + 1 + a, j * (m + 1)] = g[a]
                A[i * (m + 1), j * (m + 1) + 1 + a] = -g[a]
                for b in range(m):
                    A[i * (m + 1) + 1 + a, j * (m + 1) + 1 + b] = -h[a][b]
    return A


def kern_cauchy(m):
    e = mp.mpf(m + 1) / 2

    def k(d):
        u = 1 + sum(x * x for x in d)
        K = u ** (-e)
        g = [-2 * e * x * u ** (-e - 1) for x in d]
        h = [[4 * e * (e + 1) * d[a] * d[b] * u ** (-e - 2) - (2 * e * u ** (-e - 1) if a == b else 0)
              for b in range(m)] for a in range(m)]
        return K, g, h
    return k


def kern_gauss(m, a):
    c = 1 / (4 * mp.mpf(a))

    def k(d):
        K = mp.exp(-c * sum(x * x for x in d))
        g = [-2 * c * x * K for x in d]
        h = [[(4 * c * c * d[i] * d[j] - (2 * c if i == j else 0)) * K for j in range(m)] for i in range(m)]
        return K, g, h
    return k


def logdet(A):
    L = mp.cholesky(A)
    return 2 * sum(mp.log(L[i, i]) for i in range(A.rows))


def configs(n, m, R):
    out = {}
    out["uniform"] = [[mp.mpf(random.uniform(-R, R)) for _ in range(m)] for _ in range(n)]
    out["line"] = [[mp.mpf(R) * (2 * mp.mpf(i) / max(1, n - 1) - 1)] + [mp.mpf(0)] * (m - 1) for i in range(n)]
    out["geometric"] = [[mp.mpf(R) * mp.mpf(3) ** (-i)] + [mp.mpf(0)] * (m - 1) for i in range(n)]
    out["cluster1e-4"] = [[mp.mpf(random.uniform(-1, 1)) * mp.mpf(10) ** (-4) for _ in range(m)] for _ in range(n)]
    out["pairs"] = [[mp.mpf(random.uniform(-R, R)) for _ in range(m)] for _ in range((n + 1) // 2)]
    out["pairs"] += [[x + mp.mpf(10) ** (-5) * random.uniform(0.5, 1) for x in p] for p in out["pairs"]][: n - len(out["pairs"])]
    return out


def t2():
    mp.mp.dps = 120
    print("T2: case (B), largest [log(density bound needed)]/n = [-1/2 logdet - 2(m+1) sum -log tanh]/n")
    b = 1.5  # |q^|^{-2} = C e^{|xi|}, so b > 1 is allowed
    al = mp.pi / (2 * b)
    for m in (2, 3):
        res = {}
        for n in (2, 4, 7) if m == 3 else (2, 4, 8, 12):
            for name, pts in configs(n, m, 1.0).items():
                A = hermite_cov(pts, kern_cauchy(m))
                ld = logdet(A)
                s = sum(-mp.log(mp.tanh(al * mp.sqrt(sum((x - y) ** 2 for x, y in zip(p, q))))) for p, q in itertools.combinations(pts, 2))
                res[(name, n)] = float((-ld / 2 - 2 * (m + 1) * s) / n)
        print("   m=%d" % m, {k: round(v, 2) for k, v in res.items()})


def t3():
    mp.mp.dps = 420
    print("T3a: case (A), one ball, largest [-1/2 logdet - 2(m+1) sum l_r]/k^2 with k <= 2r^2")
    for a in (0.1, 0.5, 4.0):
        res = {}
        for m, ks in ((2, (2, 4, 8, 12)), (3, (2, 6))):
            for k in ks:
                r = max(1.0, math.sqrt(k / 2))
                for name, pts in configs(k, m, 2 * r / math.sqrt(m)).items():
                    ld = logdet(hermite_cov(pts, kern_gauss(m, a)))
                    s = sum(mp.log(1 + 3 * r / mp.sqrt(sum((x - y) ** 2 for x, y in zip(p, q)))) for p, q in itertools.combinations(pts, 2))
                    res[(name, m, k)] = float((-ld / 2 - 2 * (m + 1) * s) / k ** 2)
        kk = max(res, key=res.get)
        print("   a=%g: max %.3f at %s" % (a, res[kk], kk))
    print("T3b: case (A), three balls (r=1,1,2): log det(I+E) against the separation factor L")
    for a in (0.5, 4.0):
        row = []
        for L in (1.0, 2.0, 4.0, 8.0):
            m = 2
            rs = [1.0, 1.0, 2.0]
            cs = [(0.0, 0.0), (L * 2.0, 0.0)]
            cs.append((L * 3.0, L * 3.0))
            groups = []
            for r, c in zip(rs, cs):
                k = int(2 * r * r)
                groups.append([[mp.mpf(c[0] + random.uniform(-1, 1) * r), mp.mpf(c[1] + random.uniform(-1, 1) * r)] for _ in range(k)])
            allp = [p for g in groups for p in g]
            v = logdet(hermite_cov(allp, kern_gauss(m, a))) - sum(logdet(hermite_cov(g, kern_gauss(m, a))) for g in groups)
            row.append((L, round(float(v), 4)))
        print("   a=%g:" % a, row)


def t4():
    print("T4: Lemma 5.2, worst ratio |P(z)| / bound over random exponential polynomials")
    worst = 0
    for _ in range(3000):
        n = random.randint(1, 7)
        Lam = random.choice([0.3, 1, 3])
        q = random.randint(1, n)
        mu = [Lam * math.sqrt(random.random()) * np.exp(2j * math.pi * random.random()) for _ in range(q)]
        mult = [1] * q
        for _ in range(n - q):
            mult[random.randrange(q)] += 1
        co = [np.random.randn(k) + 1j * np.random.randn(k) for k in mult]
        P = lambda z: sum((sum(c[j] * z ** j for j in range(len(c)))) * np.exp(u * z) for c, u in zip(co, mu))
        s = random.choice([0.2, 1, 2])
        th = np.exp(2j * np.pi * np.arange(256) / 256)
        M = np.max(np.abs(P(s * th)))
        for v in (1.0, 1.5, 4, 12):
            z = v * s * th
            worst = max(worst, np.max(np.abs(P(z))) / (n * v ** (n - 1) * math.exp(Lam * s * (1 + v)) * M))
    print("   worst ratio %.4f (must be <= 1)" % worst)


def t5():
    # Case (B) in one variable: field F(x+iy) with p(xi) = e^{-tau|xi|}, tau = 1, r0 = 1/8, weight 1{|y|<=3 r0};
    # the largest eigenvalue of the covariance operator on V x [-3r0,3r0] must stay bounded as |V| grows,
    # with intervals V = union of [u-1,u+2], u in U.  (Real and imaginary parts, crude quadrature.)
    print("T5: Lemma 2.3(b), largest eigenvalue / trace per cell for growing U (case (B), one variable)")
    tau, r0 = 1.0, 1 / 8
    ys = np.linspace(-3 * r0, 3 * r0, 5)
    wy = np.full(5, 6 * r0 / 5)
    for nU in (1, 4, 16, 48):
        xs = np.arange(-1, nU + 1, 0.25)
        X, Y = np.meshgrid(xs, ys, indexing="ij")
        z = (X + 1j * Y).ravel()
        w = np.repeat(np.full(len(xs), 0.25)[:, None], 5, 1).ravel() * np.tile(wy, len(xs))
        # E F(z) conj F(w) = int e^{i xi (z - conj w)} e^{-tau|xi|} = 2 tau/(tau^2 + (z-conj w)^2)
        D = z[:, None] - z.conj()[None, :]
        C = 2 * tau / (tau ** 2 + D ** 2)
        S = np.sqrt(w)[:, None] * C * np.sqrt(w)[None, :]
        ev = np.linalg.eigvalsh((S + S.conj().T) / 2)
        print("   |U|=%d: mu_max=%.3f, trace/|U|=%.3f" % (nU, ev[-1], ev.sum() / nU))


def t6():
    # every inequality in the proof of Lemma 4.3 and the bookkeeping of Proposition 6.2, on a grid
    print("T6: inequality chains of Lemma 4.3 (A), (B) on a grid")
    bad, tested, slack = [], 0, 1e9
    log = math.log
    for m in (2, 3, 4, 7, 12):
        for vk in (0.02, 0.5, 2.0, 20.0):  # varkappa
            A3 = 2 ** 19 * math.exp(1 + vk) * (1 + vk)
            A1, A2 = 9 * math.e * A3, 2 + vk ** -0.5
            for r in (1.0, 3.0, 40.0):
                for fac in (1.0, 1.7, 1e3):
                    Km = A1 * r * r * fac  # K^{1/m}
                    lK = m * log(Km)
                    for t in list(range(0, 12)) + [20, 40, 80]:
                        for frac in (0.0, 0.3, 0.7, 1.0):  # n between max(2,e^{-t/2}K) and K, on a log scale
                            ln = max(log(2), lK - t / 2)
                            ln = ln + frac * (lK - ln)
                            nm = math.exp(ln / m)
                            rho2 = 9 * r * r * 4.0 ** (-t)
                            lam = log(nm / (A3 * rho2))
                            tested += 1
                            ok = lam >= 1 + t - 1e-9
                            if ln >= log(4):
                                v = math.exp((ln - log(4)) / m)
                                for d1 in {max(1, math.floor(v))}:
                                    s2 = d1 / (2 * vk)
                                    ok &= nm / 4 <= d1 * (1 + 1e-12) and d1 <= v * (1 + 1e-12)
                                    ok &= rho2 <= s2 / 4 and r + math.sqrt(s2) <= A2 * math.sqrt(Km)
                                    G = d1 / 2 * log(d1 / (2 * math.e * vk * rho2)) - log(4)
                            else:
                                G = -log(4 * math.exp(vk) * rho2)
                                ok &= r + 1 <= A2 * math.sqrt(Km)
                            need = nm * lam / 8
                            ok &= G >= need and need >= (1 + t) * nm / 16
                            slack = min(slack, G / need)
                            if not ok:
                                bad.append((m, vk, r, fac, t, frac))
        for n in list(range(2, 60)) + [10 ** 3, 10 ** 5, 10 ** 8]:
            for t in range(0, 60):
                L = log(16) + t * log(2)
                nm = n ** (1 / m)
                tested += 1
                if n >= 4:
                    d1 = math.floor((n / 4) ** (1 / m) + 1e-12)
                    ok = d1 >= 1 and 2 * d1 ** m <= n / 2 + 1e-9 and d1 >= nm / 4 - 1e-12
                    G = d1 * L - log(4)
                else:
                    ok, G = True, 2 * L - log(4)
                ok = ok and G >= (1 + t) * nm / 16
                slack = min(slack, G / ((1 + t) * nm / 16))
                if not ok:
                    bad.append(("B", m, n, t))
    print("   tested %d, violations %d, least G/(needed) %.3f" % (tested, len(bad), slack), bad[:3])


if __name__ == "__main__":
    t6()
    t1()
    t1b()
    t4()
    t5()
    t2()
    t3()
