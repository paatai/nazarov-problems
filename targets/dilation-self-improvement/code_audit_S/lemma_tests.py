# Curated by Paata Ivanisvili
# N104, hostile audit of constructor_S.md: attempts to refute Lemmas 2-4 and property (E).
# Not a proof.  Run:  OMP_NUM_THREADS=1 nice -n 10 python lemma_tests.py
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, vstack

rng = np.random.default_rng(104)


def concave(kind):
    """positive concave function on (0,1)"""
    if kind == "affine":
        p, q = rng.uniform(0, 1, 2)
        if rng.random() < .4:
            p = 0.0
        if rng.random() < .5:
            p, q = q, p
        return lambda r: p + (q - p) * r + 1e-300
    k = rng.integers(2, 6)
    pts = rng.uniform(0, 1, k)
    sl = rng.normal(0, 3, k)
    c = rng.uniform(.2, 1.5, k)
    lo = lambda r: np.min([c[i] + sl[i] * (r - pts[i]) for i in range(k)], axis=0)
    e0, e1 = float(lo(np.array([0.]))[0]), float(lo(np.array([1.]))[0])
    # subtract the chord if an end value is negative, so that the function is >= 0 and may vanish at an end
    s0, s1 = min(e0, 0), min(e1, 0)
    return lambda r: lo(r) - (s0 + (s1 - s0) * r) + 1e-300


def Phi(u, n, d):
    return (d * u ** (1 / n) + 1 - d) ** n


# 1. monotonicity of w = -h' = n (eta/phi)^(n-1) in eta (direction used in Lemma 3), concavity of G^(1/n)
worst = 1.0
for _ in range(400):
    n = rng.choice([1.5, 2, 3, 5, 8])
    f = concave(rng.choice(["affine", "pl"]))
    N = 20000
    x = np.linspace(0, 1, N + 1)
    mid = (x[1:] + x[:-1]) / 2
    cell = f(mid) ** (n - 1) / N
    G = np.append(np.cumsum(cell[::-1])[::-1], 0)
    eta = G[:-1] ** (1 / n)                     # decreasing in x
    w = n * (eta[1:-200] / f(x[1:-201])) ** (n - 1)  # as a function of x it must be nonincreasing
    worst = min(worst, np.min((w[:-1] - w[1:]) / w[:-1]))
print("1. w nondecreasing in eta: smallest relative step %.1e (>= -grid error)" % worst)

# 2. equality case of Lemma 3: phi = 1-r, B' = (0, d b), any real n
e = 0
for n in [1, 1.5, 2, 3, 7]:
    for d in [.1, .5, .9]:
        for b in [.2, .7, .95]:
            VJ = 1 / n
            left = (1 - (1 - d * b) ** n) / n
            right = VJ * (1 - Phi((1 - b) ** n, n, d))
            e = max(e, abs(left - right))
print("2. equality case of Lemma 3: largest deviation %.1e" % e)


# 3. linear program: largest V-mass of a density 0<=beta<=1 on a gap (a,b) under the two families of constraints
def lp(f, n, d, a, b, left, right, N=300):
    x = np.linspace(a, b, N + 1)
    hcell = (b - a) / N
    q = (np.arange(8) + .5) / 8
    c = np.mean([f(x[:-1] + t * hcell) ** (n - 1) for t in q], axis=0) * hcell
    T = np.tril(np.ones((N, N))) * hcell
    rows, rhs = [], []
    if left:                                  # |B cap (a,y)| <= d (y-a)
        rows.append(csr_matrix(T)); rhs.append(d * (x[1:] - a))
    if right:                                 # |B cap (y,b)| <= d (b-y)
        rows.append(csr_matrix(T.T)); rhs.append(d * (b - x[:-1]))
    r = linprog(-c, A_ub=vstack(rows), b_ub=np.concatenate(rhs), bounds=(0, 1), method="highs")
    assert r.status == 0
    return -r.fun


def mass(f, n, a, b, N=40000):
    t = a + (b - a) * (np.arange(N) + .5) / N
    return np.mean(f(t) ** (n - 1)) * (b - a)


res = {"end gap": [], "interior gap": [], "affine, heavy end": []}
for it in range(360):
    n = float(rng.choice([1, 1.5, 2, 3, 5]))
    d = rng.uniform(.05, .95)
    f = concave("affine" if it % 3 == 0 else "pl")
    tot = mass(f, n, 0, 1)
    if it % 2 == 0:
        b = rng.uniform(.05, .98)
        val = lp(f, n, d, 0, b, False, True) / tot
        v = mass(f, n, 0, b) / tot
        res["end gap"].append((1 - Phi(1 - v, n, d) - val) / v)
    else:
        a, b = np.sort(rng.uniform(.01, .99, 2))
        if b - a < .03:
            continue
        val = lp(f, n, d, a, b, True, True) / tot
        v = mass(f, n, a, b) / tot
        res["interior gap"].append((1 - Phi(1 - v, n, d) - val) / v)
    if it % 3 == 0:                            # shortcut for monotone density: V(B) <= d V(gap)
        a, b = np.sort(rng.uniform(0, 1, 2))
        if b - a > .03:
            dec = f(np.array([0.]))[0] >= f(np.array([1.]))[0]
            val = lp(f, n, d, a, b, dec, not dec)
            res["affine, heavy end"].append(d - val / mass(f, n, a, b))
for k, r in res.items():
    print("3. %-18s %3d programs, smallest (bound - maximum)/mass of the gap = %+.1e" % (k, len(r), min(r)))


# 4. property (E) for A_delta: exact cores of finite unions of intervals
def in_core(x, B, d, lo, hi):
    if any(p < x < q for p, q in B):
        return False
    right = lambda y: sum(max(0, min(q, y) - max(p, x)) for p, q in B)
    left = lambda y: sum(max(0, min(q, x) - max(p, y)) for p, q in B)
    ok = all(right(q) <= d * (q - x) + 1e-13 for p, q in B if p >= x)
    return ok and all(left(p) <= d * (x - p) + 1e-13 for p, q in B if q <= x)


cnt = bad = 0
for _ in range(20000):
    k = rng.integers(1, 5)
    t = np.sort(rng.uniform(0, 1, 2 * k))
    B = [(t[2 * i], t[2 * i + 1]) for i in range(k)]
    d = rng.uniform(.05, .95)
    x = rng.uniform(t[-1], 1)
    if in_core(x, B, d, 0, 1):
        cnt += 1
        z = 1 + rng.exponential(2)
        bad += not all(in_core(q, B, d, 0, z) for q in np.linspace(x, z, 7)[:-1])
print("4. (E) for A_delta: %d cases, %d failures" % (cnt, bad))
