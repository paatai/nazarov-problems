# Curated by Paata Ivanisvili
# (i) Lemma 4.1: hostile point sets.  For a given finite set Y' the smallest avg G compatible with (H) is bounded
#     below by a linear program; we take its value from the relaxation used in Step 1 (double counting) and also
#     from a direct greedy feasible G (an upper bound for the minimum).  The lemma says avg G >= a0 K^{1/m} max(1, avg l).
#     We print min over many configurations of  (avg of a feasible, nearly minimal G) / (K^{1/m} max(1, avg l)).
# (ii) Lemma 5.2: random exponential polynomials.
# (iii) Lemma 7.2: the generating function bound, on independent variables with the extreme law.
import numpy as np, math, cmath, random
rng = np.random.default_rng(3); random.seed(3)

def ratio(Y, m):
    K = len(Y)
    D = np.sqrt(((Y[:, None] - Y[None]) ** 2).sum(-1))
    rho0 = D.max() * 1.0000001 if D.max() > 0 else 1.0
    np.fill_diagonal(D, np.inf)
    avgl = np.log(1 + rho0 / D)[~np.eye(K, dtype=bool)].mean()
    np.fill_diagonal(D, 0)
    G = np.zeros(K)
    # nearly minimal G with (H): satisfy the constraints from the largest demand down, always at the points of the
    # ball that already have the largest G (they are the cheapest ones to raise)
    cons = []
    tmax = 60
    for t in range(tmax):
        r = rho0 * 2.0 ** (-t)
        B = D < r
        n = B.sum(1)
        thr = max(2, math.exp(-t / 2) * K)
        for x in np.nonzero(n >= thr)[0]:
            cons.append(((1 + t) * n[x] ** (1 / m) / 16, t, x))
        if n.max() < 2:
            break
    cons.sort(reverse=True)
    seen = set()
    for dem, t, x in cons:
        idx = np.nonzero(D[x] < rho0 * 2.0 ** (-t))[0]
        key = (t, tuple(idx)) if len(idx) < 40 else (t, len(idx), int(idx[0]), int(idx[-1]))
        if key in seen:
            continue
        seen.add(key)
        need = (len(idx) + 1) // 2 - int((G[idx] >= dem).sum())
        if need > 0:
            low = idx[G[idx] < dem]
            low = low[np.argsort(-G[low])][:need]
            G[low] = dem
    return G.mean() / (K ** (1 / m) * max(1.0, avgl))

worst = {}
for m in (2, 3, 4):
    w = 1e9
    for trial in range(60):
        K = int(rng.integers(2, 400))
        kind = trial % 6
        if kind == 0:
            Y = rng.random((K, m))
        elif kind == 1:                                   # one tight cluster + a sparse rest
            k1 = max(1, int(K * rng.random())); s = 10.0 ** (-rng.integers(1, 14))
            Y = np.vstack([rng.random((K - k1, m)), 0.5 + s * rng.random((k1, m))])
        elif kind == 2:                                   # nested clusters just below the threshold e^{-t/2}K
            r = np.array([2.0 ** (-2 * math.log(K / (i + 1))) for i in range(K)])
            v = rng.normal(size=(K, m)); v /= np.linalg.norm(v, axis=1)[:, None]
            Y = v * r[:, None]
        elif kind == 3:                                   # nested clusters just above the threshold
            r = np.array([2.0 ** (-1.9 * math.log(K / (i + 1))) for i in range(K)])
            v = rng.normal(size=(K, m)); v /= np.linalg.norm(v, axis=1)[:, None]
            Y = v * r[:, None]
        elif kind == 4:                                   # many equal clusters
            q = int(rng.integers(1, 20)); c = rng.random((q, m)); s = 10.0 ** (-rng.integers(1, 12))
            Y = c[rng.integers(0, q, K)] + s * rng.random((K, m))
        else:                                             # Cantor-like
            Y = np.zeros((K, m)); a = 3.0 ** (-np.arange(1, 14))
            for i in range(m):
                Y[:, i] = (rng.integers(0, 2, (K, 13)) * a).sum(1)
            Y += 1e-13 * rng.random((K, m))
        Y = np.unique(Y, axis=0)
        if len(Y) >= 2:
            w = min(w, ratio(Y, m))
    worst[m] = round(w, 4)
print("(i) min of avg G/(K^{1/m} max(1, avg l)) over hostile sets:", worst)

bad = 0; closest = 0
for _ in range(3000):
    n = random.randint(1, 9); Lam = 10 ** random.uniform(-2, 1); s = 10 ** random.uniform(-1, 1)
    mus = [Lam * math.sqrt(random.random()) * cmath.exp(2j * math.pi * random.random()) for _ in range(n)]
    if random.random() < 0.4 and n > 1:
        mus = [mus[0]] * n
    mult = {}
    terms = []
    for mu in mus:
        j = mult.get(mu, 0); mult[mu] = j + 1
        terms.append((mu, j, complex(random.gauss(0, 1), random.gauss(0, 1))))
    P = lambda z: sum(c * z ** j * cmath.exp(mu * z) for mu, j, c in terms)
    M = max(abs(P(s * cmath.exp(2j * math.pi * k / 400))) for k in range(400))
    R = s * 10 ** random.uniform(0, 1.3)
    if Lam * (s + R) > 300:
        continue
    z = R * cmath.exp(2j * math.pi * random.random())
    q = abs(P(z)) / (n * (R / s) ** (n - 1) * math.exp(Lam * (s + R)) * M)
    closest = max(closest, q)
    bad += q > 1.001
print("(ii) Lemma 5.2: violations", bad, " largest quotient", round(closest, 4))

# (iii) extreme law: P(X=k) = min-normalised 2 e^{-c k^th} 1{k>=T}; exact check of E e^{lam min(X,x)} <= 1 + lam eps0
bad = tested = 0
for th in (1.0, 2 / 3, 0.5):
    for c in (0.3, 1.0, 3.0):
        for T in (5, 20, 60, 200, 1000):
            k = np.arange(T, 200000 if th < 1 else 4000, dtype=float)
            lp = math.log(2) - c * k ** th
            if np.exp(lp).sum() > 1:
                continue
            eps0 = 2 * (k * np.exp(-0.75 * c * k ** th)).sum()
            for x in (1.0, 7.0, 50.0, 1e3, 1e5):
                lam = c / 4 * x ** (th - 1)
                # p (e^v - 1) written with one exponential: no overflow, no nan
                lhs = 1 + (np.exp(lp + lam * np.minimum(k, x)) - np.exp(lp)).sum()
                assert np.isfinite(lhs)
                tested += 1
                bad += lhs > (1 + lam * eps0) * (1 + 1e-9)
print("(iii) Lemma 7.2: cases", tested, " violations", bad)
