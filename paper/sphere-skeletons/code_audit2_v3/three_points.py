# Curated by Paata Ivanisvili
# Second paper audit of version 3: tests for Section 10 (Theorems 1.8(c), 1.10, Lemmas 10.1-10.5, Remark 10.6)
# and for Theorem 1.11 on random configurations with 4 <= N <= 7.
import sys
import numpy as np
from flow import critical_points, field, skeleton, to_sphere

rng = np.random.default_rng(1012)
unit = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True)


def farthest(x, A):
    return int(np.linalg.norm(A - x, axis=1).argmax())


def check_triple(A, circle=False):
    """Returns the number of maxima; raises AssertionError on a deviation from the statements."""
    M, s, out = skeleton(A, rng, starts=600)
    m = len(M)
    assert m - len(s) == -1 and m in (1, 2), ("count", m, len(s))
    d = {(i, j): np.linalg.norm(A[i] - A[j]) for i in range(3) for j in range(i + 1, 3)}
    lab = np.argsort([d[(1, 2)], d[(0, 2)], d[(0, 1)]])        # opposite sides, shortest first
    shortest_opp, middle_opp, longest_opp = lab[0], lab[1], lab[2]
    # all maxima are farthest from the point opposite to the longest side
    for q in M:
        assert farthest(q, A) == longest_opp, "maximum not in Lambda_1"
    far = sorted(farthest(y, A) for (y, _, _) in s)
    want = [shortest_opp, middle_opp] + ([longest_opp] if m == 2 else [])
    assert far == sorted(want), ("saddles per lune", far, want)
    for (y, _, _), (z, q) in zip(s, out):
        r = np.linalg.norm(A - y, axis=1)
        near = set(np.argsort(r)[:2])
        assert set(z) == near and z[0] != z[1], ("separatrix ends", z, near)
        assert -1 not in q
        if circle:
            assert abs(np.dot(y, circle_normal)) < 1e-7, "saddle not on the circle"
        else:
            lam = np.linalg.solve(A.T, y)
            assert (lam > 0).all(), "saddle not in the triangle T"
        if m == 2:
            assert q[0] != q[1], "loop of K_A for M = 2"
    return m


n = int(sys.argv[1]) if len(sys.argv) > 1 else 150
cnt = {1: 0, 2: 0}
for t in range(n):
    A = unit(rng.normal(size=(3, 3)))
    if t % 3 == 1:                       # nearly equilateral, where M = 2 is frequent
        th = 2 * np.pi * np.arange(3) / 3 + 0.25 * rng.normal(size=3)
        A = unit(np.stack([np.cos(th), np.sin(th), 0.3 * rng.normal(size=3)], 1))
    cnt[check_triple(A)] += 1
print(f"random triples: {n}, M = 1: {cnt[1]}, M = 2: {cnt[2]}; all statements of Theorem 1.10, the lunes and Lemma 10.2(c) hold")

cnt = {1: 0, 2: 0}
k = n // 5
for t in range(k):
    th = rng.uniform(0, 2 * np.pi, 3)
    A = np.stack([np.cos(th), np.sin(th), 0 * th], 1)
    circle_normal = np.array([0, 0, 1.0])
    cnt[check_triple(A, circle=True)] += 1
print(f"triples on a great circle: {k}, M = 1: {cnt[1]}, M = 2: {cnt[2]}; Lemma 10.5 holds")

# Lemma 10.1 at random points of the line L_k, for random triples with critical point at infinity
bad = 0
for t in range(2000):
    w = rng.normal(size=3) + 1j * rng.normal(size=3)
    w -= w.mean()
    A = to_sphere(w)
    p = np.array([0, 0, 1.0])
    assert np.linalg.norm(field(p, A)) < 1e-12
    k0 = rng.integers(3)
    i, j = [q for q in range(3) if q != k0]
    lam = rng.uniform(-3, 3)
    x = to_sphere(lam * w[k0])
    nrm = np.cross(A[k0], p)
    side = np.sign(nrm @ A[i])
    assert side == -np.sign(nrm @ A[j])
    v = np.sign(nrm @ field(x, A))
    farther = i if abs(w[i]) < abs(w[j]) else j
    target = farther if lam > -0.5 else (i + j - farther)
    bad += v != np.sign(nrm @ A[target])
print("Lemma 10.1: 2000 random points, violations:", bad)

# Remark 10.6: the example and general isosceles triples with a short base
for eps in (0.2, 0.1, 0.05):
    for al in (0.5, 1.0, 3.0):
        A = to_sphere(np.array([1j * eps, -1j * eps, al]))
        m, s = critical_points(A, rng, starts=800)
        zz = [(y[0] + 1j * y[1]) / (1 - y[2]) for (y, _, _) in s]
        zm = [(y[0] + 1j * y[1]) / (1 - y[2]) for y in m]
        root = np.sort(np.roots([1, 3 / al, -2]))
        print(f"Remark 10.6, eps = {eps}, alpha = {al}: maxima {np.round(zm, 4)}, saddles {np.round(sorted(zz, key=lambda c: c.real), 4)}, limits {np.round(root, 4)}")

# Theorem 1.11: smallest degree of a maximum for random configurations
for N in (4, 5, 6, 7):
    low, loops, nm = 99, 0, 0
    for t in range(max(4, n // 10)):
        A = unit(rng.normal(size=(N, 3)))
        M, s, out = skeleton(A, rng, starts=1500)
        assert len(M) - len(s) == 2 - N, "incomplete list of critical points"
        deg = np.bincount(np.array([q for (_, q) in out]).ravel(), minlength=len(M))
        assert deg.sum() == 2 * len(s)
        low, nm = min(low, deg.min()), nm + len(M)
        loops += sum(z[0] == z[1] for (z, _) in out)
    print(f"Theorem 1.11, N = {N}: {nm} maxima, smallest degree {low}, loop saddles {loops}")
