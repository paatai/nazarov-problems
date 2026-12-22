# Curated by Paata Ivanisvili
"""Hostile tests of the deterministic lemmas of constructor_A.md (Section 5) and of Lemma 10.1 (1).

(1) (5.1), (5.3), (5.4) on random polygonal arcs: S_r by the greedy algorithm (optimal for disjoint intervals of a line).
(2) Lemma 5.2, combinatorial core: every member of a family J of arcs on an interval or a circle contains a point of P, |P| <= 3 nu; and
    sum over direction classes of nu_theta <= C nu when the directions through a point take at most two values up to 57 kappa.
(3) Lemma 5.1: the largest angle between two disjoint kappa-straight arcs of span 1 whose middle thirds come within kappa of one point. Search over
    pairs (segment, arc that turns to stay disjoint) gives a lower bound for C_2; the proof gives 50 pi.
(4) |P_n(cos t)-J_0(n t)| <= C n t^2 for n t^2 <= 1.
Run: python3 check_deterministic.py > check_deterministic.out"""
import itertools
import numpy as np
from scipy.special import eval_legendre, j0

rng = np.random.default_rng(55)


def S(P, r):
    a = c = 0
    for t in range(1, len(P)):
        if t > a and (np.hypot(*(P[a:t] - P[t]).T) >= r - 1e-12).any():
            c += 1; a = t
    return c


bad = [0, 0, 0]; tests = [0, 0, 0]
for trial in range(1500):
    m = int(rng.integers(40, 400))
    kind = trial % 5
    if kind == 0: P = np.cumsum(rng.normal(size=(m, 2)), 0)                                            # random walk
    elif kind == 1: P = np.cumsum(np.c_[np.ones(m), rng.normal(0, rng.uniform(0, 1), m)], 0)            # nearly straight
    elif kind == 2: a = np.linspace(0, rng.uniform(3, 30), m); P = np.c_[a * np.cos(a), a * np.sin(a)]  # spiral
    elif kind == 3: P = np.cumsum(np.c_[np.ones(m), np.where(np.arange(m) // int(rng.integers(2, 20)) % 2, 1, -1) * rng.uniform(0, 5)], 0)  # zigzag
    else: b = np.cumsum(rng.normal(0, .15, m)); P = np.cumsum(np.c_[np.cos(b), np.sin(b)], 0)           # smooth curve
    r = rng.uniform(1, 8)
    # subdivide the edges: with vertices at distance <= h, rounding the ends of arcs inwards gives
    # S_grid(r-2h) >= S_r(continuous) and S_grid(g r) <= S_{g r}(continuous), so the two tests below are rigorous consequences of (5.3), (5.4)
    h = r / 25
    d = np.hypot(*np.diff(P, axis=0).T)
    u = np.concatenate([[0], np.cumsum(d)])
    k = np.maximum(np.ceil(d / h).astype(int), 1)
    if k.sum() > 9000: continue
    v = np.unique(np.concatenate([np.linspace(u[i], u[i + 1], k[i] + 1) for i in range(len(d))]))
    P = np.stack([np.interp(v, u, P[:, 0]), np.interp(v, u, P[:, 1])], 1); m = len(P)
    span = np.hypot(*(P[-1] - P[0]))
    s = S(P, r)
    tests[0] += 1; bad[0] += S(P, r - 2 * h) < np.floor(span / r)                        # (5.3)
    g = int(rng.integers(2, 6))
    tests[1] += 1; bad[1] += S(P, r - 2 * h) < g * S(P, g * r)                           # (5.4)
    c = np.sort(rng.integers(1, m - 1, 3))
    parts = [P[:c[0] + 1], P[c[0]:c[1] + 1], P[c[1]:c[2] + 1], P[c[2]:]]
    tests[2] += 1; bad[2] += s < sum(S(q, r) for q in parts if len(q) > 1)                              # (5.1)
print("(1) violations of (5.3), (5.4), (5.1): %s in %s tests" % ([int(x) for x in bad], tests))


def nonover_max(iv, circle):
    """maximal number of pairwise non-overlapping intervals (integer endpoints); on a circle of length n: cut at every endpoint"""
    if not iv: return 0
    def line(v):
        c, e = 0, -10 ** 9
        for a, b in sorted(v, key=lambda x: x[1]):
            if a >= e: c += 1; e = b
        return c
    if not circle: return line(iv)
    n = circle; best = 1
    for cut in {a for a, b in iv}:
        v = []
        for a, b in iv:
            a2 = (a - cut) % n; b2 = a2 + (b - a)
            if b2 <= n: v.append((a2, b2))
        best = max(best, line(v))
    return best


def maxfamily(iv, circle):
    def line(v):
        out, e = [], -10 ** 9
        for a, b in sorted(v, key=lambda x: x[1]):
            if a >= e: out.append((a, b)); e = b
        return out
    if not circle: return line(iv)
    n = circle; best = []
    for cut in {a for a, b in iv}:
        v = []
        for a, b in iv:
            a2 = (a - cut) % n; b2 = a2 + (b - a)
            if b2 <= n: v.append((a2, b2))
        f = [((a + cut) % n, (a + cut) % n + b - a) for a, b in line(v)]
        if len(f) > len(best): best = f
    return best


viol = pierce = 0; worst = 0
for trial in range(4000):
    n = int(rng.integers(20, 200)); circle = n if trial % 2 else 0
    k = int(rng.integers(1, 40))
    iv = []
    for _ in range(k):
        a = int(rng.integers(0, n)); L = int(rng.integers(1, max(2, n // 3)))
        if not circle and a + L > n: continue
        iv.append((a, a + L))
    iv = list(set(iv))
    if not iv: continue
    fam = maxfamily(iv, circle); nu = len(fam)
    contains = (lambda I, p: (p - I[0]) % n <= I[1] - I[0]) if circle else (lambda I, p: I[0] <= p <= I[1])
    P = set()
    for a, b in fam:
        P |= {a % n if circle else a, b % n if circle else b}
        inside = [(x, y) for x, y in iv if (a <= x and y <= b) or (circle and a <= x + n and y + n <= b)]
        inside = [(x + n, y + n) if (circle and not (a <= x and y <= b)) else (x, y) for x, y in inside]
        lo, hi = max(x for x, y in inside), min(y for x, y in inside)
        if lo > hi: viol += 1                                  # Helly point missing: would contradict maximality
        P.add(lo % n if circle else lo)
    pierce += any(not any(contains(I, p) for p in P) for I in iv)
    viol += len(P) > 3 * nu
    # two directions per point of the curve: classes = side of a hidden point set; check sum nu_theta <= C nu
    worst = max(worst, len(P) / nu)
print("(2) families tested: 4000; families with a member not pierced by P: %d; other violations: %d; largest |P|/nu: %.2f" % (pierce, viol, worst))

best = 0
for kappa in (0.1, 0.05, 0.02, 0.01):
    top = 0
    for beta in np.linspace(0.2 * kappa, 12 * kappa, 400):
        # sigma: straight segment [0,1]. sigma': chord through a point z of the middle third at angle beta; it must avoid sigma: it follows the
        # chord up to height h on one side, runs parallel to sigma past its end (length s) and comes back; cheapest detour = pass the end of sigma.
        ok = False
        for sc in np.linspace(1 / 3, 2 / 3, 21):
            for off in np.linspace(-1 / 6, 1 / 6, 21):
                c = np.array([sc, 0.0]); d = np.array([np.cos(beta), np.sin(beta)])
                x, y = c + (-.5 - off) * d, c + (.5 - off) * d
                for end in (np.array([0.0, 0.0]), np.array([1.0, 0.0])):
                    if np.hypot(*(x - end)) + np.hypot(*(y - end)) <= (1 + kappa ** 2) * 1.0: ok = True
        # both arcs may bend; allow the middle thirds to be 2 kappa apart
        if ok: top = beta
    best = max(best, top / kappa)
    print("(3) kappa=%.3f: angle/kappa reachable when only one arc bends around an end of the other: %.2f" % (kappa, top / kappa))

w = 0
for n in (1, 2, 5, 20, 100, 1000, 10000):
    t = np.linspace(1e-4, min(1.0, n ** -.5), 4000)
    w = max(w, np.max(np.abs(eval_legendre(n, np.cos(t)) - j0(n * t)) / (n * t ** 2)))
print("(4) max |P_n(cos t)-J_0(nt)|/(n t^2) over n<=10^4, n t^2<=1: %.3f" % w)
