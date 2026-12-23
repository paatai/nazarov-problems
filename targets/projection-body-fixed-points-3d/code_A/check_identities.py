# Curated by Paata Ivanisvili
"""Sanity checks for constructor_A.md (exact rational arithmetic; logarithms in floating point only).

A zonotope K = sum_j [-b_j, b_j] is stored by its integer or rational vectors b_j = beta_j w_j.
proj(K) returns the vectors a_i = alpha_i e_i of Pi K = sum_i [-a_i, a_i]  (alpha_i = area of the facet with normal e_i).

1. prisms C x [-t, t] with Pi^2 K = c K: all relations of Section 3 (with the factor 1/c restored) and the laws of Section 5;
2. random zonotopes: H(side) >= H(vertex) for the random triangle p ~ |det| (Theorem 2), strict unless near-pencil;
3. random near-pencils: equality in 2.
"""
from fractions import Fraction as Fr
from itertools import combinations
from math import gcd, log
import random
import sys


def cross(u, v):
    return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])


def dot(u, v):
    return u[0]*v[0]+u[1]*v[1]+u[2]*v[2]


def key(v):
    """primitive integer representative of the line spanned by v"""
    den = 1
    for x in v:
        den = den*Fr(x).denominator//gcd(den, Fr(x).denominator)
    w = [int(Fr(x)*den) for x in v]
    g = gcd(gcd(abs(w[0]), abs(w[1])), abs(w[2]))
    w = [x//g for x in w]
    s = next(x for x in w if x != 0)
    return tuple(-x for x in w) if s < 0 else tuple(w)


def merge(vectors):
    d = {}
    for v in vectors:
        k = key(v)
        i = next(t for t in range(3) if k[t] != 0)
        d[k] = d.get(k, Fr(0)) + abs(Fr(v[i])/k[i])
    return {k: tuple(c*x for x in k) for k, c in d.items()}


def proj(B):
    """B: dict key -> vector b_j.  Returns the dict of a_i for Pi K."""
    d = {}
    for (j, b), (k, c) in combinations(B.items(), 2):
        n = cross(b, c)
        kk = key(n)
        i = next(t for t in range(3) if kk[t] != 0)
        d[kk] = d.get(kk, Fr(0)) + 4*abs(Fr(n[i])/kk[i])
    return {k: tuple(c*x for x in k) for k, c in d.items()}


def h(B, u):
    return sum(abs(dot(b, u)) for b in B.values())


def ratio(u, v):
    i = next(t for t in range(3) if v[t] != 0)
    return abs(Fr(u[i])/Fr(v[i]))


def check_solution(B):
    A = proj(B)
    B2 = proj(A)
    assert set(B2) == set(B)
    cs = {ratio(B2[k], B[k]) for k in B}
    assert len(cs) == 1
    c = cs.pop()
    # weights A_i = 16 alpha_i h_K(e_i)/c, B_j = 16 beta_j h_L(w_j)/c
    WA = {i: 16*h(B, a)/c for i, a in A.items()}
    WB = {j: 16*h(A, b)/c for j, b in B.items()}
    vol = 8*sum(abs(dot(cross(x, y), z)) for x, y, z in combinations(B.values(), 3))
    assert sum(WA.values()) == sum(WB.values()) == 24*vol/c
    J = {i: [j for j in B if dot(i, j) == 0] for i in A}
    I = {j: [i for i in A if dot(i, j) == 0] for j in B}
    # pi_i^{jj'} and rho_j^{ii'}
    cp, cc = {}, {}
    for i, a in A.items():
        tot = Fr(0)
        for j, k in combinations(J[i], 2):
            p = 4*ratio(cross(B[j], B[k]), a)
            tot += p
            cp[i, j] = cp.get((i, j), 0)+p
            cp[i, k] = cp.get((i, k), 0)+p
        assert tot == 1
    for j, b in B.items():
        tot = Fr(0)
        for i, k in combinations(I[j], 2):
            p = 4*ratio(cross(A[i], A[k]), b)/c
            tot += p
            cc[i, j] = cc.get((i, j), 0)+p
            cc[k, j] = cc.get((k, j), 0)+p
        assert tot == 1
    for i in A:
        for j in J[i]:
            assert WA[i] <= cc[i, j] <= 1 and WB[j] <= cp[i, j] <= 1
            assert cc[i, j]*WB[j] <= WA[i] and cp[i, j]*WA[i] <= WB[j]
            s = sum(cc[i, k]*4*ratio(cross(B[j], B[k]), A[i]) for k in J[i] if k != j)
            assert s == WB[j]
        s = sum(cc[i, j]*cc[i, k]*4*ratio(cross(B[j], B[k]), A[i]) for j, k in combinations(J[i], 2))
        assert s == WA[i]
        assert sum(cp[i, j] for j in J[i]) == 2
        assert sum(cc[i, j]*WB[j] for j in J[i]) == 2*WA[i]
    for j in B:
        s = sum(cp[i, j]*cp[k, j]*4*ratio(cross(A[i], A[k]), B[j])/c for i, k in combinations(I[j], 2))
        assert s == WB[j]
        assert sum(cc[i, j] for i in I[j]) == 2
        assert sum(cp[i, j]*WA[i] for i in I[j]) == 2*WB[j]
    laws(B, WA, WB)
    laws(A, WB, WA)
    return c/vol, max(WA.values()), max(WB.values())


def triangle_law(B):
    """marginal laws of a random vertex and of a random side for p(T) ~ |det(b_x,b_y,b_z)|"""
    pv, ps = {}, {}
    tot = Fr(0)
    for (x, bx), (y, by), (z, bz) in combinations(B.items(), 3):
        d = abs(dot(cross(bx, by), bz))
        if d == 0:
            continue
        tot += d
        for t in (x, y, z):
            pv[t] = pv.get(t, 0)+d
        for s, t in ((x, y), (y, z), (x, z)):
            k = key(cross(s, t))
            ps[k] = ps.get(k, 0)+d
    return ({k: v/(3*tot) for k, v in pv.items()}, {k: v/(3*tot) for k, v in ps.items()})


def laws(B, WA, WB):
    pv, ps = triangle_law(B)
    N = sum(WA.values())
    assert all(ps[i] == WA[i]/N for i in WA) and set(ps) == set(WA)
    assert all(pv[j] == WB[j]/N for j in WB) and set(pv) == set(WB)


def H(p):
    return -sum(float(x)*log(float(x)) for x in p.values() if x > 0)


def rnd_vec(r, m):
    while True:
        v = tuple(r.randint(-m, m) for _ in range(3))
        if v != (0, 0, 0):
            return v


def main():
    r = random.Random(5)
    n = 0
    for trial in range(60):
        k = r.randint(2, 6)
        base = [(r.randint(-5, 5), r.randint(-5, 5), 0) for _ in range(k)]
        base = [v for v in base if v != (0, 0, 0)]
        B = merge(base)
        if len(B) < 2:
            continue
        B.update(merge([(r.randint(-3, 3), r.randint(-3, 3), r.randint(1, 4))]))
        kappa, a, b = check_solution(B)
        assert kappa == 8 and a == 1 and b == 1
        n += 1
    print("prisms: all relations hold exactly;", n, "examples; c/|K| = 8, max A_i = max B_j = 1")
    worst, cnt = 1e9, 0
    for trial in range(1500):
        k = r.randint(4, 9)
        m = r.choice([1, 2, 4])
        B = merge([tuple(Fr(x*r.randint(1, 9), r.randint(1, 9)) for x in rnd_vec(r, m)) for _ in range(k)])
        # different scalings of the coordinates would leave the lattice; rescale whole vectors instead
        B = {q: tuple(Fr(r.randint(1, 40), r.randint(1, 40))*x for x in v) for q, v in B.items()}
        pts = list(B)
        if len(pts) < 4 or all(dot(cross(pts[0], pts[1]), q) == 0 for q in pts):
            continue
        lines = {key(cross(s, t)) for s, t in combinations(pts, 2)}
        pencil = any(sum(1 for q in pts if dot(l, q) == 0) >= len(pts)-1 for l in lines)
        pv, ps = triangle_law(B)
        d = H(ps)-H(pv)
        if pencil:
            assert abs(d) < 1e-9
        else:
            assert d > 1e-9
            worst = min(worst, d)
            cnt += 1
    print("random zonotopes: H(side) - H(vertex) > 0 in", cnt, "examples that are not near-pencils; smallest value", worst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
