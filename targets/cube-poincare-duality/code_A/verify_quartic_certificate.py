# Curated by Paata Ivanisvili
"""Exact verification (rational arithmetic only) of the certificate used in the proof of Theorem Q of constructor_A.md:

   for all real g on {-1,1}^n and all n :   |E g|^4 + E |grad Delta^{-1}(g - E g)|^4 <= E g^4 .

Certificate.  For finite sets A,B,C,D with A+B+C+D = 0 (symmetric difference), not all empty, let w(A) = max(1,|A|),
   s = |A|+|B|+|C|+|D| ,
   X = 3 w(A)w(B)w(C)w(D) - |A&B||C&D| - |A&C||B&D| - |A&D||B&C| .
Claim (CERT):   (s/4 + 4) X = K(A,B;C,D) + K(A,C;B,D) + K(A,D;B,C) ,
   K(A,B;C,D) = sum over blocks b and index sets I of  < phi_b,I(A,B) , G_b phi_b,I(C,D) > ,   G_b positive definite.

The script checks
  (1) positive definiteness of every G_b (exact LDL^T);
  (2) (CERT) for ALL quadruples of sets whose union has at most 6 elements (one representative per vector of the seven
      Venn-region counts).  By the degree argument in constructor_A.md this implies (CERT) for all finite sets;
  (3) as an independent test, the resulting identity
          D(g) + 4 F(g) = sum of squares ,   F(g) = E g^4 - (E g)^4 - E|b|^4 ,  D(g) = E g^3 Delta g - E |b|^2 <b, Delta b> ,
      by direct evaluation on {-1,1}^n, n = 1,...,4, for random integer-valued g (exact rationals, no Fourier formulas for D, F).
Run time: a few seconds.   usage: python3 verify_quartic_certificate.py
"""
import itertools
import random
from fractions import Fraction as Fr

C0 = 4                                   # the constant c in (s/4 + c)


def M(den, rows):
    return [[Fr(x, den) for x in r] for r in rows]


G = {
    "0":    M(48, [[44, 40], [40, 79]]),
    "1e":   M(48, [[48, -22, -43], [-22, 852, 123], [-43, 123, 56]]),
    "1o":   M(288, [[216, 573, 93, 339], [573, 2040, 411, 864], [93, 411, 98, 144], [339, 864, 144, 576]]),
    "2oo":  M(288, [[480, 201, 480], [201, 88, 192], [480, 192, 576]]),
    "2oe":  M(3, [[12, -6], [-6, 8]]),
    "2ee":  M(6, [[109, -18], [-18, 6]]),
    "3ooo": M(72, [[221, -108, -108], [-108, 221, -108], [-108, -108, 221]]),
    "3ooe": M(8, [[5, 0], [0, 44]]),
    "3oee": M(3, [[19]]),
    "3eee": M(1, [[1]]),
}


def positive_definite(A):
    """exact LDL^T; returns the list of pivots"""
    A = [r[:] for r in A]
    n, piv = len(A), []
    for i in range(n):
        assert all(A[i][j] == A[j][i] for j in range(n))
        piv.append(A[i][i])
        if A[i][i] <= 0:
            return False, piv
        for j in range(i + 1, n):
            f = A[j][i] / A[i][i]
            for k in range(n):
                A[j][k] -= f * A[i][k]
        for j in range(i + 1, n):
            A[i][j] = Fr(0)
    return True, piv


def phi(A, B):
    """feature vectors phi_{b,I}(A,B) of the unordered pair {A,B}: dict (block, I) -> vector"""
    out = {}
    if not A and not B:
        return out
    if not A or not B:                                   # pair {empty, S}
        S = A | B
        b = len(S)
        out["0", ()] = [0, b]
        for i in S:
            out["1o", (i,)] = [b, 0, 0, 1]
        for I in itertools.permutations(sorted(S), 2):
            out["2oo", I] = [0, 0, 1]
        return out
    P, U = A & B, A ^ B
    a, b, p = len(A), len(B), len(P)

    def oth(i):                                          # size of the set of the pair that does not contain i (i in U)
        return b if i in A else a

    def side(i):
        return i in A
    out["0", ()] = [a * b - p, 0]
    for i in P:
        out["1e", (i,)] = [a * b - 1, p - 1, len(U)]
    for i in U:
        out["1o", (i,)] = [a * b, p, oth(i) - p, 0]
    for i, j in itertools.permutations(sorted(U), 2):
        out["2oo", (i, j)] = [oth(i), 0, 0] if side(i) == side(j) else [0, 1, 0]
    for i in U:
        for j in P:
            out["2oe", (i, j)] = [1, oth(i)]
    for I in itertools.permutations(sorted(P), 2):
        out["2ee", I] = [1, a + b]
    for I in itertools.combinations(sorted(U), 3):
        t = [side(i) for i in I]
        if len(set(t)) == 2:
            out["3ooo", I] = [1 if t.count(x) == 1 else 0 for x in t]     # marks the index that is alone on its side
    for i, j in itertools.combinations(sorted(U), 2):
        for k in P:
            out["3ooe", (i, j, k)] = [1, 0] if side(i) == side(j) else [0, 1]
    for i in U:
        for j, k in itertools.combinations(sorted(P), 2):
            out["3oee", (i, j, k)] = [1]
    for I in itertools.combinations(sorted(P), 3):
        out["3eee", I] = [1]
    return out


def bil(G, x, y):
    return sum(x[i] * G[i][j] * y[j] for i in range(len(x)) for j in range(len(y)) if x[i] and y[j])


def K(A, B, C, D):
    f, g = phi(A, B), phi(C, D)
    return sum((bil(G[key[0]], f[key], g[key]) for key in f if key in g), Fr(0))


def w(A):
    return max(1, len(A))


def lhs(A, B, C, D):
    s = len(A) + len(B) + len(C) + len(D)
    X = 3 * w(A) * w(B) * w(C) * w(D) - len(A & B) * len(C & D) - len(A & C) * len(B & D) - len(A & D) * len(B & C)
    return (Fr(s, 4) + C0) * X


def check_cert(total=6):
    regions = [(0, 1), (2, 3), (0, 2), (1, 3), (0, 3), (1, 2), (0, 1, 2, 3)]    # AB CD AC BD AD BC ABCD
    n_all = n_one = n_two = 0
    for cnt in itertools.product(range(total + 1), repeat=7):
        if not 1 <= sum(cnt) <= total:
            continue
        sets, r = [set(), set(), set(), set()], 0
        for reg, c in zip(regions, cnt):
            for _ in range(c):
                for i in reg:
                    sets[i].add(r)
                r += 1
        A, B, C, D = map(frozenset, sets)
        assert not (A ^ B ^ C ^ D)
        assert lhs(A, B, C, D) == K(A, B, C, D) + K(A, C, B, D) + K(A, D, B, C), cnt
        e = sum(1 for Z in (A, B, C, D) if not Z)
        n_all += e == 0
        n_one += e == 1
        n_two += e == 2
    return n_all, n_one, n_two


def direct_test(n, rng):
    """exact comparison of D(g)+4F(g) (computed pointwise on the cube) with the sum of squares"""
    pts = list(itertools.product([1, -1], repeat=n))
    N = len(pts)
    g = {x: Fr(rng.randint(-5, 5)) for x in pts}

    def E(f):
        return sum(f(x) for x in pts) / N

    def flip(x, j):
        return x[:j] + (-x[j],) + x[j + 1:]

    def Dj(f, j):
        return {x: (f[x] - f[flip(x, j)]) / 2 for x in pts}

    def Delta(f):
        ds = [Dj(f, j) for j in range(n)]
        return {x: sum(d[x] for d in ds) for x in pts}
    subsets = [frozenset(i for i in range(n) if (k >> i) & 1) for k in range(1 << n)]

    def chi(S, x):
        r = 1
        for i in S:
            r *= x[i]
        return r
    ghat = {S: E(lambda x: g[x] * chi(S, x)) for S in subsets}
    m = ghat[frozenset()]
    u = {x: sum(ghat[S] / len(S) * chi(S, x) for S in subsets if S) for x in pts}
    lap = Delta(u)
    assert all(lap[x] == g[x] - m for x in pts)                                  # Delta u = g - E g
    b = [Dj(u, j) for j in range(n)]
    db = [Delta(bj) for bj in b]
    dg = Delta(g)
    n2 = {x: sum(bj[x] ** 2 for bj in b) for x in pts}
    F = E(lambda x: g[x] ** 4) - m ** 4 - E(lambda x: n2[x] ** 2)
    D = E(lambda x: g[x] ** 3 * dg[x]) - E(lambda x: n2[x] * sum(b[j][x] * db[j][x] for j in range(n)))
    v = {S: (ghat[S] / len(S) if S else m) for S in subsets}
    sos = Fr(0)
    for U in subsets:
        acc = {}
        for A in subsets:
            B = A ^ U
            if v[A] and v[B]:
                for key, vec in phi(A, B).items():
                    cur = acc.setdefault(key, [Fr(0)] * len(vec))
                    for i, t in enumerate(vec):
                        cur[i] += v[A] * v[B] * t
        sos += sum((bil(G[key[0]], vec, vec) for key, vec in acc.items()), Fr(0))
    assert D + C0 * F == sos
    assert F >= 0
    return F, D


if __name__ == "__main__":
    for name, mat in G.items():
        ok, piv = positive_definite(mat)
        assert ok
        print(f"G[{name:4s}] positive definite, pivots", [str(x) for x in piv])
    print("(CERT) verified; numbers of count vectors with 0, 1, 2 empty sets:", check_cert(6))
    rng = random.Random(1)
    for n in (1, 2, 3, 4):
        for _ in range(6 if n < 4 else 3):
            direct_test(n, rng)
        print(f"n={n}: identity D+4F = sum of squares verified exactly for random integer-valued g")
    print("ALL CHECKS PASSED")
