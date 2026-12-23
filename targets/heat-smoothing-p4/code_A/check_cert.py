# Curated by Paata Ivanisvili
# Independent EXACT checker for the certificate files cert_d_D.json (written by sos_exact.py; no code shared with it).
# Statement checked for each file: for every m >= 1 and every real f on R^m with Hermite degrees in [d, D],
#     E f^3 Lf >= lambda E f^4.
# Checks, all in rational arithmetic:
#  (1) the kernel: for the harmonic projection P_j on j-subsets of [l] the formula h(t) (normalized, h(j) = 1) is compared
#      with exact linear algebra for all l <= 9 used; kappa_{p,p'}(i) = sum over R in S, R' in S' of h(|R cap R'|) by enumeration
#      of representative subsets for l <= 9, and by a counting formula (checked against the enumeration) for all l;
#  (2) every S_4-orbit of patterns k = (k12,k13,k14,k23,k24,k34) with all row sums in [d,D] gets the coefficient
#      |orbit| prod n_i!/prod k_ij! (K/2 - lambda), K = sum k_ij, from the channel forms of the certificate;
#  (3) every matrix B_{l,j} is positive definite (exact Cholesky-type elimination, all pivots > 0).
# usage: python3 check_cert.py file.json [file.json ...]
import sys
import json
import itertools
from fractions import Fraction as F
from math import comb, factorial


def harmonic_h(l, j):
    # normalized kernel of the projection onto functions u on j-subsets with zero sum over supersets of every (j-1)-set
    h = [F(1)]
    for t in range(j):
        h.append(-F(l - 2 * j + 1 + t, j - t) * h[-1])
    return [x / h[-1] for x in h]


def check_projection(l, j):
    # exact: the kernel h must be annihilated by the "up" map and must have the right value structure (rank = dim H_j)
    subs = [frozenset(s) for s in itertools.combinations(range(l), j)]
    h = harmonic_h(l, j)
    for Q in itertools.combinations(range(l), j - 1) if j else []:
        Q = frozenset(Q)
        for R0 in subs[:3]:
            s = sum(h[len((Q | {x}) & R0)] for x in range(l) if x not in Q)
            if s != 0:
                return False
    # trace positive and the kernel proportional to the projection: trace(h) = |J| h(j) > 0 and h^2 = c h with c = trace/dim
    n = len(subs)
    dim = comb(l, j) - (comb(l, j - 1) if j else 0)
    R0 = subs[0]
    row = [h[len(R0 & S)] for S in subs]
    c = sum(x * x for x in row)          # (h*h)(R0,R0) = c * h(j) if h is c times a projection
    return c == F(n, dim)


def kappa_count(l, j, p, p2, i):
    h = harmonic_h(l, j)
    tot = F(0)
    # R in S (|S| = p), R' in S' (|S'| = p2), |S cap S'| = i; X = R cap R' lies in S cap S'
    for t in range(0, min(i, j) + 1):
        for r1 in range(0, min(i - t, j - t) + 1):          # points of R outside X inside S cap S'
            if j - t - r1 > p - i or j - t - r1 < 0:
                continue
            for r2 in range(0, min(i - t - r1, j - t) + 1):  # points of R' outside X inside S cap S'
                if j - t - r2 > p2 - i or j - t - r2 < 0:
                    continue
                tot += h[t] * comb(i, t) * comb(i - t, r1) * comb(i - t - r1, r2) * comb(p - i, j - t - r1) * comb(p2 - i, j - t - r2)
    return tot


def kappa_brute(l, j, p, p2, i):
    S = frozenset(range(p))
    S2 = frozenset(list(range(i)) + list(range(p, p + p2 - i)))
    h = harmonic_h(l, j)
    return sum(h[len(frozenset(R) & frozenset(R2))] for R in itertools.combinations(sorted(S), j) for R2 in itertools.combinations(sorted(S2), j))


def canonical(k):
    M = [[0] * 4 for _ in range(4)]
    for (i, j), v in zip(((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)), k):
        M[i][j] = M[j][i] = v
    forms = set()
    for s in itertools.permutations(range(4)):
        forms.add(tuple(tuple(M[s[i]][s[j]] for j in range(4)) for i in range(4)))
    return min(forms), len(forms)


for fn in sys.argv[1:]:
    cert = json.load(open(fn))
    d, D, lam = cert["d"], cert["D"], F(cert["lambda"])
    lhs = {}
    kernel_ok = True
    pd_ok = True
    for key, blk in cert["blocks"].items():
        l, j = map(int, key.split(","))
        idx = [tuple(t) for t in blk["index"]]
        B = [[F(x) for x in row] for row in blk["B"]]
        n = len(idx)
        for I in range(n):
            a, b, k = idx[I]
            assert d <= b <= a <= D and 0 <= k <= b and a + b - 2 * k == l and min(a - k, b - k) >= j
            for J in range(n):
                assert B[I][J] == B[J][I]
        if l <= 9 and not check_projection(l, j):
            kernel_ok = False
        kap = {}
        for I in range(n):
            a, b, k = idx[I]
            p, q = a - k, b - k
            for J in range(n):
                c, e, k2 = idx[J]
                p2, q2 = c - k2, e - k2
                for i in range(max(0, p2 - q), min(p, p2) + 1):
                    if (p, p2, i) not in kap:
                        kap[(p, p2, i)] = kappa_count(l, j, p, p2, i)
                        if l <= 9 and kap[(p, p2, i)] != kappa_brute(l, j, p, p2, i):
                            kernel_ok = False
                    w = kap[(p, p2, i)] * F(factorial(l), factorial(i) * factorial(p - i) * factorial(p2 - i) * factorial(q - p2 + i))
                    if w == 0 or B[I][J] == 0:
                        continue
                    pat = (k, i, p - i, p2 - i, q - p2 + i, k2)
                    o = canonical(pat)[0]
                    lhs[o] = lhs.get(o, F(0)) + w * B[I][J]
        # positive definiteness by exact elimination
        A = [row[:] for row in B]
        for c in range(n):
            if A[c][c] <= 0:
                pd_ok = False
                break
            for r in range(c + 1, n):
                f = A[r][c] / A[c][c]
                if f:
                    A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    # targets
    eq_ok = True
    count = 0
    for k in itertools.product(range(D + 1), repeat=6):
        k12, k13, k14, k23, k24, k34 = k
        nn = (k12 + k13 + k14, k12 + k23 + k24, k13 + k23 + k34, k14 + k24 + k34)
        if min(nn) < d or max(nn) > D:
            continue
        o, size = canonical(k)
        if o in lhs.get("_seen", ()):
            continue
        lhs.setdefault("_seen", set()).add(o)
        count += 1
        num = 1
        for v in nn: num *= factorial(v)
        den = 1
        for v in k: den *= factorial(v)
        if lhs.get(o, F(0)) != size * F(num, den) * (F(sum(k), 2) - lam):
            eq_ok = False
    extra = set(lhs) - lhs["_seen"] - {"_seen"}
    print("%s: d=%d D=%d lambda=%s: kernel formulas %s; %d orbit equations %s; no other orbits %s; %d matrices positive definite %s"
          % (fn, d, D, lam, kernel_ok, count, eq_ok, not extra, len(cert["blocks"]), pd_ok), flush=True)
