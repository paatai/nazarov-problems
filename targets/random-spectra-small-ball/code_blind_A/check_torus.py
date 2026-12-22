# Curated by Paata Ivanisvili
# Test of Lemma 3 of blind_reconstruction_A.md (evidence only).  W = W_L(S), v_a = image of e_a in Z^S/(W cap Z^S) = Z^t.
# Part 1, random small S: the v_a are different; rank{v_a : a in S'} = |S'| - dim(W cap Q^{S'}); equal integrals of (1-|.|^2/s)^D, 2D <= L.
# Part 2, a spectrum with 20 elements whose short relations generate only a subgroup of index 2 of W cap Z^S: equal moments up to order L/2.
import itertools, random
from fractions import Fraction
from math import prod
import numpy as np

def relations(S, L):
    s = len(S); out = []
    def go(i, left, tot, k):
        if i == s:
            if tot == 0 and any(k): out.append(tuple(k))
            return
        for x in range(-left, left + 1): go(i + 1, left - abs(x), tot + x * S[i], k + [x])
    go(0, L, 0, [])
    return out

def rank(rows):
    M = [[Fraction(x) for x in r] for r in rows]; rk = 0
    if not M: return 0
    for c in range(len(M[0])):
        p = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(rk + 1, len(M)):
            if M[i][c]:
                f = M[i][c] / M[rk][c]; M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk

def smith(K, s):
    """rows K generate G in Z^s: diagonal d and unimodular V with G V = sum d_i Z e_i (row vectors)"""
    A = [list(r) for r in K]; V = [[int(i == j) for j in range(s)] for i in range(s)]; m = len(A); r = 0; d = []
    def colop(j, i, q):
        for R in A: R[j] -= q * R[i]
        for R in V: R[j] -= q * R[i]
    def swapc(i, j):
        for R in A: R[i], R[j] = R[j], R[i]
        for R in V: R[i], R[j] = R[j], R[i]
    while r < min(m, s):
        piv = [(abs(A[i][j]), i, j) for i in range(r, m) for j in range(r, s) if A[i][j]]
        if not piv: break
        _, i, j = min(piv); A[r], A[i] = A[i], A[r]; swapc(r, j)
        while True:
            done = True
            for i in range(r + 1, m):
                if A[i][r]:
                    q = A[i][r] // A[r][r]; A[i] = [a - q * b for a, b in zip(A[i], A[r])]
                    if A[i][r]: A[r], A[i] = A[i], A[r]; done = False
            for j in range(r + 1, s):
                if A[r][j]:
                    colop(j, r, A[r][j] // A[r][r])
                    if A[r][j]: swapc(r, j); done = False
            if done and all(A[i][r] == 0 for i in range(r + 1, m)) and all(A[r][j] == 0 for j in range(r + 1, s)): break
        d.append(abs(A[r][r])); r += 1
    return d, V

def moments(freq, c, D):
    """integrals of |sum c_a e(<freq_a, .>)|^(2i), i = 1..D ; frequencies are tuples"""
    P = {tuple([0] * len(freq[0])): 1.0 + 0j}; out = []
    for _ in range(D):
        Q = {}
        for k, x in P.items():
            for f, y in zip(freq, c):
                key = tuple(p + q for p, q in zip(k, f)); Q[key] = Q.get(key, 0) + x * y
        P = Q; out.append(sum(abs(x) ** 2 for x in P.values()))
    return np.array(out)

def part1(ncases=400):
    rnd = random.Random(5); rng = np.random.default_rng(5); worst = 0; ts = {}
    for _ in range(ncases):
        s = rnd.choice([3, 4, 4, 5, 5]); S = sorted(rnd.sample(range(1, rnd.choice([12, 20, 40])), s)); L = rnd.choice([4, 6]) if s < 5 else 4
        rel = relations(S, L); d, V = smith(rel, s) if rel else ([], [[int(i == j) for j in range(s)] for i in range(s)]); r = len(d)
        v = [tuple(V[a][r:]) for a in range(s)]; assert s - r >= 1 and len(set(v)) == s
        for m in range(1, s + 1):
            for J in itertools.combinations(range(s), m):
                out = [a for a in range(s) if a not in J]
                dim = r - (rank([[k[a] for a in out] for k in rel]) if out and rel else 0)
                assert rank([v[a] for a in J]) == m - dim
        c = rng.normal(size=s) + 1j * rng.normal(size=s); c /= np.linalg.norm(c)
        A, B = moments([(a,) for a in S], c, L // 2), moments(v, c, L // 2); worst = max(worst, abs(A - B).max()); ts[s - r] = ts.get(s - r, 0) + 1
    print("part 1: %d spectra, dimension t -> number %s, largest difference of the moments up to order L/2: %.1e" % (ncases, dict(sorted(ts.items())), worst))

def part2(m=5):
    # lattice {x in Z^m : all x_i of equal parity}, coordinates (x_i +- x_j)/2 ; l1-norm sum_{i<j} max(|x_i|,|x_j|)
    forms = [(i, j, e) for i in range(m) for j in range(i + 1, m) for e in (1, -1)]; s = len(forms)
    emb = lambda x: [(x[i] + e * x[j]) // 2 for i, j, e in forms]
    gens = [emb([2 * int(i == j) for j in range(m)]) for i in range(m)]; half = emb([1] * m)
    rnd = random.Random(3)
    d0, V0 = smith(gens + [half], s)
    # integer vectors orthogonal to W: solve by the Smith transform; random large combination, then flip signs to make it positive
    r = len(d0); basis = []                                                     # W^perp : kernel of gens
    M = [[Fraction(x) for x in g] for g in gens]; piv = []; row = 0
    for c in range(s):
        p = next((i for i in range(row, len(M)) if M[i][c]), None)
        if p is None: continue
        M[row], M[p] = M[p], M[row]; M[row] = [x / M[row][c] for x in M[row]]
        for i in range(len(M)):
            if i != row and M[i][c]: M[i] = [a - M[i][c] * b for a, b in zip(M[i], M[row])]
        piv.append(c); row += 1
    a = [Fraction(rnd.randrange(10 ** 14, 10 ** 15) * rnd.choice([1, -1])) if c not in piv else Fraction(0) for c in range(s)]
    for i, c in enumerate(piv): a[c] = -sum(M[i][k] * a[k] for k in range(s) if k != c)
    den = 1
    for x in a: den = den * x.denominator // np.gcd(den, x.denominator)
    a = [int(x * int(den)) for x in a]; eps = [1 if x > 0 else -1 for x in a]; S = [abs(x) for x in a]
    fl = lambda k: [e * x for e, x in zip(eps, k)]; gens = [fl(g) for g in gens]; half = fl(half)
    assert len(set(S)) == s and min(S) > 0 and all(sum(k * x for k, x in zip(g, S)) == 0 for g in gens + [half])
    L = sum(map(abs, gens[0])); nh = min(sum(map(abs, fl(emb(x)))) for x in itertools.product((1, -1), repeat=m))
    d, V = smith(gens, s); dd, VV = smith(gens + [half], s)
    v = [tuple(V[q][len(d):]) for q in range(s)]
    rng = np.random.default_rng(1); c = rng.normal(size=s) + 1j * rng.normal(size=s); c /= np.linalg.norm(c)
    A, B = moments([(x,) for x in S], c, L // 2), moments(v, c, L // 2)
    print("part 2: s = %d, L = %d, short relations: index %d in W cap Z^S (with the odd vectors, of norm >= %d: index %d); moments 1..%d: T %s  T^%d %s  largest difference %.1e"
          % (s, L, prod(d), nh, prod(dd), L // 2, A.round(6), s - len(d), B.round(6), abs(A - B).max()))

if __name__ == "__main__":
    part1(); part2()
