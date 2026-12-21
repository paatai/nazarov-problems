# Curated by Paata Ivanisvili
# Sanity checks (evidence only, not proof) for constructor_A.md: Lemma 1, Lemma 2/Theorem 2 (V_J), Lemma 4, Lemma 5, coupling.
import itertools, math
import numpy as np

rng = np.random.default_rng(20261221)


def lemma1():
    print("Lemma 1: max over tests of E|P|^{-b} * ||P||_2^{b}, b = 1/(2(n-1)); claimed <= 3")
    th = (np.arange(200000) + 0.5) * 2 * math.pi / 200000
    z = np.exp(1j * th)
    for n in (2, 3, 5, 8, 13):
        b = 1 / (2 * (n - 1))
        best = 0
        tests = [np.array([math.comb(n - 1, k) * (-1) ** k for k in range(n)], float)]
        tests += [rng.normal(size=n) + 1j * rng.normal(size=n) for _ in range(30)]
        for c in tests:
            v = np.abs(np.polyval(c, z)) ** (-b)
            best = max(best, v.mean() * np.linalg.norm(c) ** b)
        print("  n=%d  max=%.4f" % (n, best))


def field_graph(n, l):
    # irreducible monic polynomial of degree l over F_n by brute force (l = 1, 2, 3: no roots suffices)
    if l == 1:
        return [((x,), ((x * x) % n,)) for x in range(n)]
    for co in itertools.product(range(n), repeat=l):
        if all((pow(t, l, n) + sum(co[i] * pow(t, i, n) for i in range(l))) % n for t in range(n)):
            break
    red = [(-c) % n for c in co]  # t^l = sum red[i] t^i

    def mul(a, b):
        p = [0] * (2 * l - 1)
        for i in range(l):
            for j in range(l):
                p[i + j] = (p[i + j] + a[i] * b[j]) % n
        for d in range(2 * l - 2, l - 1, -1):
            c = p[d]
            p[d] = 0
            for i in range(l):
                p[d - l + i] = (p[d - l + i] + c * red[i]) % n
        return tuple(p[:l])

    return [(x, mul(x, x)) for x in itertools.product(range(n), repeat=l)]


def lemma5():
    print("Lemma 5: graph {(x,x^2)}: B_2 property in Z^r, minimal distance, thinning")
    out = {}
    for n, l in ((3, 2), (5, 2), (3, 3), (7, 2), (5, 3)):
        S = [a + b for a, b in field_graph(n, l)]
        r = 2 * l
        sums = {}
        ok = True
        for i in range(len(S)):
            for j in range(i, len(S)):
                s = tuple(a + b for a, b in zip(S[i], S[j]))
                if s in sums:
                    ok = False
                sums[s] = 1
        dmin = min(sum(a != b for a, b in zip(u, v)) for u, v in itertools.combinations(S, 2))
        F = []
        for u in S:
            if all(sum(a != b for a, b in zip(u, v)) >= r / 2 for v in F):
                F.append(u)
        print("  n=%d r=%d |S|=%d B2=%s dmin=%d  thinned to distance r/2: %d points" % (n, r, len(S), ok, dmin, len(F)))
        out[(n, l)] = (S, F)
    return out


def small_ball(F, n, r, name, trials=6, Nmc=200000):
    # f with spectrum F: empirical P(|f|<=e^{-u}) for random and structured coefficients
    M = np.array(F)
    res = np.zeros(6)
    for t in range(trials):
        c = rng.normal(size=len(F)) + 1j * rng.normal(size=len(F))
        if t == 0:
            c = np.ones(len(F), complex)
        if t == 1:
            c[len(F) // 2:] = 0
        c /= np.linalg.norm(c)
        th = rng.uniform(0, 2 * math.pi, size=(Nmc, r))
        f = np.abs(np.exp(1j * th @ M.T) @ c)
        res = np.maximum(res, [(f <= math.exp(-u)).mean() for u in range(1, 7)])
    print("  %s |F|=%d: max P(|f|<=e^-u), u=1..6:" % name_pair(name, F), " ".join("%.4f" % x for x in res))


def name_pair(name, F):
    return (name, len(F))


def variance_formula():
    print("V_J: Monte Carlo variance against sum |g^(h)|^2 over h vanishing on J")
    n, r = 3, 6
    allp = list(itertools.product(range(n), repeat=r))
    F = [allp[i] for i in rng.choice(len(allp), 25, replace=False)]
    c = rng.normal(size=25) + 1j * rng.normal(size=25)
    c /= np.linalg.norm(c)
    J = [0, 1]
    g = {}
    for i, a in enumerate(F):
        for j, b in enumerate(F):
            h = tuple(x - y for x, y in zip(a, b))
            g[h] = g.get(h, 0) + c[i] * np.conj(c[j])
    exact = sum(abs(v) ** 2 for h, v in g.items() if any(h) and all(h[j] == 0 for j in J))
    th = rng.uniform(0, 2 * math.pi, size=(400000, r))
    V = np.zeros(400000)
    for a in itertools.product(range(n), repeat=2):
        idx = [i for i, m in enumerate(F) if (m[0], m[1]) == a]
        if idx:
            V += np.abs(np.exp(1j * th[:, 2:] @ np.array([F[i][2:] for i in idx]).T) @ c[idx]) ** 2
    print("  exact %.5f  Monte Carlo %.5f  mean %.5f" % (exact, V.var(), V.mean()))


def lemma4():
    print("Lemma 4 (one coordinate): ||phi||_{q'} against 2 n^{1/q}")
    th = (np.arange(100000) + 0.5) * 2 * math.pi / 100000
    z = np.exp(1j * th)
    for n in (2, 5, 17, 101):
        phi = np.polyval(np.ones(2 * n), z) * np.polyval(np.ones(n), 1 / z) / n
        for q in (2.5, 4.5, 8):
            qq = q / (q - 1)
            print("  n=%d q=%.1f  %.4f <= %.4f" % (n, q, (np.abs(phi) ** qq).mean() ** (1 / qq), 2 * n ** (1 / q)))


def coupling():
    print("Coupling: Q=(1,40,1600,64000): correlation of zhat-monomials (should be 0) and max |z-zhat|*q/(2 pi)")
    q = 40
    Q = [1, 40, 1600, 64000]
    Nmc = 400000
    x = rng.uniform(0, 2 * math.pi, Nmc)
    z = [np.exp(1j * k * x) for k in Q]
    zh = [z[i] * np.exp(2j * math.pi * rng.uniform(size=Nmc) / q) for i in range(3)] + [z[3]]
    big = 0
    for h in itertools.product((-40, -1, 0, 1, 40), repeat=4):
        if any(h):
            big = max(big, abs(np.mean(zh[0] ** h[0] * zh[1] ** h[1] * zh[2] ** h[2] * zh[3] ** h[3])))
    print("  max |E zhat^h| = %.4f (noise level ~ %.4f); without coupling E z_1^40 conj(z_2) = %.4f" %
          (big, 4 / math.sqrt(Nmc), abs(np.mean(z[0] ** 40 * np.conj(z[1])))))
    print("  max |z-zhat| q/(2pi) = %.4f" % max((np.abs(z[i] - zh[i]) * q / (2 * math.pi)).max() for i in range(3)))


if __name__ == "__main__":
    lemma1()
    sets = lemma5()
    variance_formula()
    lemma4()
    coupling()
    print("Small balls (Monte Carlo, coefficients: all ones / half / random):")
    for (n, l), (S, F) in sets.items():
        if len(S) <= 130:
            small_ball(S, n, 2 * l, "graph n=%d r=%d" % (n, 2 * l))
