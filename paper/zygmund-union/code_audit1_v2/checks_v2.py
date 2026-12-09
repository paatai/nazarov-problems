"""Paper audit 1 (version 2): independent checks of new statements of Section 10 (evidence; the proofs were read by hand).

(1) Proposition 10.3(a): splittings of [0,l) by an independent enumeration (subsets as bitmasks, difference counts by
    numpy), and the case analysis of the hand proof: all orderings of the gap multiset {1,1,2,2,3}, the two adjacency
    constraints used in the proof, and the final contradiction for each surviving ordering.
(2) Lemma 10.1(a): the claim R(S u Z) <= max(R(S),1) and the padding construction on random instances (own code).
(3) Remark 10.6: E_D = {x in [0,1/2] : Dx mod 1 in [0,1/2]} is, up to a null set, a union of ceil(D/2) disjoint closed
    arcs of length 1/(2D) separated by gaps (exact rationals), D = 2..200.
(4) Proposition 10.5, Steps 1-2: exact Fourier coefficients of E = {D1 x in F1, D2 x in H} from the interval geometry of E
    (H a union of many random arcs), against the bounds k1/(sqrt3 q), k1/(2 sqrt3 q) and eps_q (operator norm).
(5) Remark 10.10: |X_E|^2 = sum_d |X^(d)|^2 on random test-case pairs; the per-block count of the proof of
    Theorem 1.7 (a)=>(c), #{sigma_j(X^(d)) > m - 1/(4C)} <= 16 (R(A) + R(B_d)) m (1-m) C^2 with C = C(E, A u B_d)
    (here 16 * (1 + 2) = 48); the rank-one example.
Usage: python3 checks_v2.py > checks_v2.txt   (one thread, fixed seeds)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from fractions import Fraction
from itertools import combinations, permutations
from collections import Counter
import math
import random

import numpy as np


def R(S):
    c = Counter(y - x for x, y in combinations(sorted(S), 2))
    return max(c.values(), default=0)


# ---------------------------------------------------------------- (1)
def splittings(l):
    cnt = 0
    diffs_cache = {}
    for mask in range(1 << l):
        S1 = [j for j in range(l) if mask >> j & 1]
        S2 = [j for j in range(l) if not mask >> j & 1]
        ok = True
        for S, bound in ((S1, 1), (S2, 2)):
            if len(S) >= 2:
                a = np.array(S)
                d = (a[None, :] - a[:, None])[np.triu_indices(len(S), 1)]
                if np.bincount(d).max() > bound:
                    ok = False
                    break
        cnt += ok
    return cnt


print("(1) splittings of [0,l), l = 1..12 (independent enumeration):", [splittings(l) for l in range(1, 13)])
perms = sorted(set(permutations((1, 1, 2, 2, 3))))
ones_nonadj = [g for g in perms if all(not (g[i] == 1 and g[i + 1] == 1) for i in range(4))]
one_12 = [g for g in ones_nonadj if sum(1 for i in range(4) if {g[i], g[i + 1]} == {1, 2}) <= 1]
print("    orderings of {1,1,2,2,3}: %d; with the 1's non-adjacent: %d; and at most one adjacent pair {1,2}: %s"
      % (len(perms), len(ones_nonadj), one_12))
for g in one_12:
    S2 = [0]
    for x in g:
        S2.append(S2[-1] + x)
    S1 = [x for x in range(10) if x not in S2]
    print("      gaps %s: S2 = %s (R = %d), S1 = %s (R = %d) -> splitting: %s"
          % (g, S2, R(S2), S1, R(S1), R(S2) <= 2 and R(S1) <= 1))
six = [S for S in combinations(range(10), 6) if R(S) <= 2]
gapsets = sorted(set(tuple(sorted(b - a for a, b in zip(S, S[1:]))) for S in six))
print("    6-element R<=2 subsets of [0,10): %s; their sorted gap multisets: %s" % (six, gapsets))

# ---------------------------------------------------------------- (2)
rng = random.Random(20261209)


def random_set(n, lo, hi, bound):
    S = []
    tries = 0
    while len(S) < n and tries < 5000:
        tries += 1
        x = rng.randint(lo, hi)
        if x not in S and R(S + [x]) <= bound:
            S.append(x)
    return S


def pad(S1, S2):
    S1, S2 = sorted(S1), sorted(S2)
    M = max([1] + [abs(s) for s in S1 + S2])
    X = [-M * 4 ** j for j in range(1, len(S2) + 1)]
    Y = [M * 4 ** j for j in range(1, len(S1) + 1)]
    A, B = sorted(S1 + X), sorted(S2 + Y)
    i = {x: b - x for x, b in zip(X, S2)}
    i.update({a: y - a for a, y in zip(S1, Y)})
    return A, B, i


bad_claim = bad_pad = 0
ntests = 0
for trial in range(1500):
    rho = rng.choice((1, 2))
    span = rng.choice((1, 3, 10, 40))
    S1 = random_set(rng.randint(0, 7), -span, span, 1)
    S2 = [x for x in random_set(rng.randint(0, 9), -span, span, rho) if x not in S1]
    if not S1 and not S2:
        continue
    ntests += 1
    M = max([1] + [abs(s) for s in S1 + S2])
    for S in (S1, S2, S1 + S2):
        k = rng.randint(0, 6)
        Z = [M * 4 ** j for j in range(1, k + 1)]
        if R(S + Z) > max(R(S), 1) or R(S + [-z for z in Z]) > max(R(S), 1):
            bad_claim += 1
    A, B, i = pad(S1, S2)
    img = [a + i[a] for a in A]
    if not (R(A) <= 1 and R(B) <= rho and min(i.values()) >= 1 and len(set(img)) == len(A) and set(img) == set(B)
            and not set(A) & set(B) and set(S1) <= set(A) and set(S2) <= set(B)):
        bad_pad += 1
print("(2) Lemma 10.1(a): %d random instances (incl. empty parts, negative elements, M = 1): claim failures %d, padding failures %d"
      % (ntests, bad_claim, bad_pad))

# ---------------------------------------------------------------- (3)
bad = []
for D in range(2, 201):
    arcs = []
    for j in range(0, D + 1):
        a, b = Fraction(j, D), Fraction(2 * j + 1, 2 * D)
        a, b = max(a, Fraction(0)), min(b, Fraction(1, 2))
        if b > a:
            arcs.append((a, b))
    gaps_ok = all(arcs[t + 1][0] > arcs[t][1] for t in range(len(arcs) - 1)) and arcs[-1][1] < 1 and arcs[0][0] >= 0
    lens_ok = all(b - a == Fraction(1, 2 * D) for a, b in arcs)
    if not (len(arcs) == -(-D // 2) and gaps_ok and lens_ok):
        bad.append(D)
print("(3) E_D: number of arcs == ceil(D/2), all of length 1/(2D), separated by gaps, for D = 2..200: failures %s" % bad)

# ---------------------------------------------------------------- (4)


def arcs_preimage(arcs, D):
    out = []
    for a, b in arcs:
        for j in range(D):
            out.append(((a + j) / D, (b + j) / D))
    return sorted(out)


def intersect(I1, I2):
    out, p, q = [], 0, 0
    while p < len(I1) and q < len(I2):
        a, b = max(I1[p][0], I2[q][0]), min(I1[p][1], I2[q][1])
        if b > a:
            out.append((a, b))
        if I1[p][1] < I2[q][1]:
            p += 1
        else:
            q += 1
    return out


def coeffs(intervals, rs):
    a = np.array([u for u, v in intervals])
    b = np.array([v for u, v in intervals])
    out = {}
    for r in rs:
        if r == 0:
            out[r] = float(np.sum(b - a))
        else:
            out[r] = complex(np.sum((np.exp(-2j * np.pi * r * b) - np.exp(-2j * np.pi * r * a)) / (-2j * np.pi * r)))
    return out


def random_arcs(k, total=None):
    pts = sorted(rng.random() for _ in range(2 * k))
    return [(pts[2 * t], pts[2 * t + 1]) for t in range(k)]


worst1 = worst0 = worst2 = 0.0
zero_bad = 0
for trial in range(60):
    Rb = rng.choice((1, 2))
    L1 = random_set(rng.randint(3, 6), 0, 30, Rb)
    L2 = [x for x in random_set(rng.randint(3, 6), 0, 30, Rb) if x not in L1]
    Lam = sorted(L1 + L2)
    d = Lam[-1] - Lam[0]
    k1 = rng.choice((1, 2, 3))
    F1 = random_arcs(k1)
    H = random_arcs(rng.choice((5, 50, 300)))
    D1 = rng.choice((1, 2, 3))
    q = -(-2 * d // D1) + rng.choice((0, 0, 1, 5))
    D2 = D1 * q
    E1 = arcs_preimage(F1, D1)
    E = intersect(E1, arcs_preimage(H, D2))
    muH = sum(v - u for u, v in H)
    rs = range(-d, d + 1)
    cE, cE1 = coeffs(E, rs), coeffs(E1, rs)
    for r in rs:
        w = abs(cE[r] - muH * cE1[r])
        if r % D1:
            zero_bad += abs(cE[r]) > 1e-9 or abs(cE1[r]) > 1e-9
        elif r == 0:
            worst0 = max(worst0, w / (k1 / (2 * math.sqrt(3) * q)))
        else:
            worst1 = max(worst1, w / (k1 / (math.sqrt(3) * q)))
    n = len(Lam)
    TE = np.array([[cE[Lam[j] - Lam[i]] for j in range(n)] for i in range(n)])
    TE1 = np.array([[cE1[Lam[j] - Lam[i]] for j in range(n)] for i in range(n)])
    nrm = np.linalg.norm(TE - muH * TE1, 2)
    eps_q = 2 * k1 * math.sqrt(1 + max(R(L1), R(L2), 1)) * math.sqrt(2 / (3 * q))
    worst2 = max(worst2, nrm / eps_q)
print("(4) Proposition 10.5, 60 random cases: chi_E^(r) = chi_E1^(r) = 0 for D1 not dividing r: violations %d;"
      " worst ratio to k1/(sqrt3 q) %.3f; to k1/(2 sqrt3 q) (r = 0) %.3f; ||T_E - mu(H) T_E1|| / eps_q %.3f"
      % (zero_bad, worst1, worst0, worst2))

# ---------------------------------------------------------------- (5)


def arc_coeff(r, a, b):
    return (b - a) if r == 0 else (np.exp(-2j * np.pi * r * b) - np.exp(-2j * np.pi * r * a)) / (-2j * np.pi * r)


ok_id, ok_cnt, cases = 0, 0, 0
for trial in range(20):
    A = random_set(rng.randint(5, 9), 0, 60, 1)
    disp, B = {}, []
    for a in A:
        for _ in range(200):
            dd = rng.randint(1, 6)
            b = a + dd
            if b not in A and b not in B and R(B + [b]) <= 2:
                disp[a], B = dd, B + [b]
                break
    A = [a for a in A if a in disp]
    if len(A) < 3:
        continue
    cases += 1
    m = rng.choice((0.25, 0.4))
    arcs = random_arcs(rng.choice((1, 3, 6)))
    scale = m / sum(v - u for u, v in arcs)
    arcs = [(u, u + (v - u) * scale) for u, v in arcs]
    chi = lambda r: sum(arc_coeff(r, u, v) for u, v in arcs)
    X = np.array([[chi(b - a) for a in A] for b in B])  # rows B, columns A: <chi_E e_a, e_b> = chi^(b - a)
    blocks = {}
    for row, a in enumerate(A):
        blocks.setdefault(disp[a], []).append(row)  # row index of b = a + i(a) in B (B listed in the order of A)
    lhs = X.conj().T @ X
    rhs = sum(X[rows].conj().T @ X[rows] for rows in blocks.values())
    ok_id += np.allclose(lhs, rhs, atol=1e-13)
    good = True
    for dd, rows in blocks.items():
        Bd = [B[t] for t in rows]
        Lam = A + Bd
        T = np.array([[chi(y - x) for y in Lam] for x in Lam])
        C = 1 / np.linalg.eigvalsh(T).min()
        sv = np.linalg.svd(X[rows], compute_uv=False)
        if np.sum(sv > m - 1 / (4 * C)) > 16 * (R(A) + R(Bd)) * m * (1 - m) * C ** 2:
            good = False
    ok_cnt += good
print("(5) Remark 10.10: %d random test-case pairs; |X_E|^2 = sum_d |X^(d)|^2 holds in %d; per-block count bound holds in %d"
      % (cases, ok_id, ok_cnt))
nI, c = 7, 0.3
Y = [np.outer(np.eye(nI + 3)[d], np.eye(nI)[d]) * c for d in range(nI)]  # e_{a_d} -> c e_{b_d}, distinct a_d, b_d
joint = sum(y.T @ y for y in Y)
print("    rank-one example with %d blocks: each block has %s singular value(s) equal to |c|; the joint operator has %d"
      % (nI, sorted(set(int(np.sum(np.isclose(np.linalg.svd(y, compute_uv=False), c))) for y in Y)),
         int(np.sum(np.isclose(np.sqrt(np.clip(np.linalg.eigvalsh(joint), 0, None)), c)))))
