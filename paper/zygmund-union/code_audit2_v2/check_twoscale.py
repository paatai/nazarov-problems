"""Paper audit 2 (version 2): numerical check of Proposition 10.5 (two-scale sets) and of Remark 10.6.

For E = {x : D1 x in F1, D2 x in H}, F1 a union of k1 arcs, H a union of several arcs, D1 | D2 = q D1, the Fourier
coefficients of chi_E, chi_E1 (E1 = {D1 x in F1}) are computed exactly from the interval structure. We check
  Step 1:  chat_E(r) = 0 for D1 not dividing r (all |r| <= 2 D2), and for |r| <= d = D2/2 (the extreme case
           D2 = 2 diam Lambda) with D1 | r:  |chat_E(r) - mu(H) chat_E1(r)| <= k1/(sqrt3 q),
           |mu(E) - mu(H) mu(F1)| <= k1/(2 sqrt3 q);
  Step 2:  || T_E - mu(H) T_E1 || on L^2_Lambda <= eps_q = 2 k1 (1+R)^(1/2) (2/(3q))^(1/2), for Lambda = L1 u L2 with
           L1, L2 random greedy sets with R(L_i) <= R and diam Lambda = d;
  the count 2 floor(d/D1) + 1 <= q + 1 of Step 2 and the residue-class count floor(d/D1) + 1 <= floor(q/2) + 1 of Step 5;
  Remark 10.6: E_D = {x in [0,1/2] : D x in [0,1/2]} has ceil(D/2) components of positive length (length 1/(2D)),
           pairwise separated by gaps of positive length, for D = 2..80.
Reported are the largest ratios (observed)/(bound); all must be <= 1.
Usage: python3 check_twoscale.py > check_twoscale.txt
"""
import math
import random
from collections import Counter
from itertools import combinations

import numpy as np

random.seed(7)
np.random.seed(7)


def arcs_to_intervals(arcs):
    """arcs (start in [0,1), length in (0,1]) -> sorted disjoint intervals in [0,1]"""
    iv = []
    for a, l in arcs:
        if l >= 1:
            return [(0.0, 1.0)]
        b = a + l
        if b <= 1:
            iv.append((a, b))
        else:
            iv.append((a, 1.0))
            iv.append((0.0, b - 1))
    iv.sort()
    out = []
    for a, b in iv:
        if out and a <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def preimage(iv, D):
    return [((a + j) / D, (b + j) / D) for j in range(D) for a, b in iv]


def intersect(I1, I2):
    I1, I2 = sorted(I1), sorted(I2)
    out, i, j = [], 0, 0
    while i < len(I1) and j < len(I2):
        a, b = max(I1[i][0], I2[j][0]), min(I1[i][1], I2[j][1])
        if a < b:
            out.append((a, b))
        if I1[i][1] < I2[j][1]:
            i += 1
        else:
            j += 1
    return out


def fourier(iv, rs):
    rs = np.asarray(rs, dtype=float)
    res = np.zeros(len(rs), dtype=complex)
    a = np.array([p[0] for p in iv])
    b = np.array([p[1] for p in iv])
    for k, r in enumerate(rs):
        if r == 0:
            res[k] = np.sum(b - a)
        else:
            res[k] = np.sum((np.exp(-2j * np.pi * r * a) - np.exp(-2j * np.pi * r * b)) / (2j * np.pi * r))
    return res


def Rval(S):
    c = Counter(y - x for x, y in combinations(sorted(S), 2))
    return max(c.values(), default=0)


def greedy(maxR, lo, hi, size):
    S, cand = [], list(range(lo, hi + 1))
    random.shuffle(cand)
    for c in cand:
        if len(S) >= size:
            break
        if Rval(S + [c]) <= maxR:
            S.append(c)
    return sorted(S)


def random_arcs(k, total=None):
    arcs = []
    for _ in range(k):
        arcs.append((random.random(), random.uniform(0.02, 0.6 / k + 0.05)))
    return arcs


worst = {"vanish": 0.0, "step1": 0.0, "mass": 0.0, "step2": 0.0}
counts_ok = True
ntests = 0
cases = []
for D1 in (1, 2, 3, 5):
    for q in (1, 2, 3, 4, 6, 9, 16, 40):
        for k1 in (1, 2, 3):
            cases.append((D1, q, k1))
cases.append((1, 8, 0))
cases.append((3, 10, 0))
for D1, q, k1 in cases:
    for rep in range(2):
        D2 = q * D1
        if k1 == 0:
            F1 = [(0.0, 1.0)]
            kk = 1
        else:
            F1 = random_arcs(k1)
            kk = k1
        H = random_arcs(random.choice([1, 3, 7]))
        IF1 = arcs_to_intervals(F1)
        IH = arcs_to_intervals(H)
        muH = sum(b - a for a, b in IH)
        muF1 = sum(b - a for a, b in IF1)
        E1 = preimage(IF1, D1)
        Psi = preimage(IH, D2)
        E = intersect(E1, Psi)
        d = D2 // 2
        if d == 0:
            continue
        ntests += 1
        rs = list(range(-2 * D2, 2 * D2 + 1))
        cE = dict(zip(rs, fourier(E, rs)))
        cE1 = dict(zip(rs, fourier(E1, rs)))
        for r in rs:
            if r % D1:
                worst["vanish"] = max(worst["vanish"], abs(cE[r]))
        b1 = kk / (math.sqrt(3) * q)
        for r in range(-d, d + 1):
            if r % D1 == 0 and r != 0:
                worst["step1"] = max(worst["step1"], abs(cE[r] - muH * cE1[r]) / b1)
        muE = cE[0].real
        worst["mass"] = max(worst["mass"], abs(muE - muH * muF1) / (kk / (2 * math.sqrt(3) * q)))
        if not (2 * (d // D1) + 1 <= q + 1 <= 2 * q and (d // D1) + 1 <= q // 2 + 1):
            counts_ok = False
        R = random.choice([1, 2])
        L1 = greedy(R, 0, d, random.randint(2, 12))
        L2 = greedy(R, 0, d, random.randint(2, 12))
        L2 = [x for x in L2 if x not in L1]
        Lam = sorted(set(L1) | set(L2) | {0, d})
        L1 = sorted(set(L1) | {0})
        L2 = sorted((set(L2) | {d}) - set(L1))
        if Rval(L1) > R or Rval(L2) > R:
            continue
        W = np.array([[cE[t - s] - muH * cE1[t - s] for t in Lam] for s in Lam])
        nrm = np.linalg.norm(W, 2)
        eps_q = 2 * kk * math.sqrt(1 + R) * math.sqrt(2 / (3 * q))
        worst["step2"] = max(worst["step2"], nrm / eps_q)

print("Proposition 10.5, %d random instances, D1 in {1,2,3,5}, q in {1,...,40}, k1 in {1,2,3} and F1 = T, D2 = 2d:"
      % ntests)
print("  max |chat_E(r)| over D1 not dividing r, |r| <= 2 D2:       %.2e" % worst["vanish"])
print("  max |chat_E(r) - mu(H) chat_E1(r)| / (k1/(sqrt3 q)), 0<|r|<=d: %.4f" % worst["step1"])
print("  max |mu(E) - mu(H) mu(F1)| / (k1/(2 sqrt3 q)):             %.4f" % worst["mass"])
print("  max ||T_E - mu(H) T_E1|| / eps_q on L^2_Lambda:            %.4f" % worst["step2"])
print("  counts 2 floor(d/D1)+1 <= q+1 <= 2q and floor(d/D1)+1 <= floor(q/2)+1:", counts_ok)
print("  floor((q0-1)/2)+1 == ceil(q0/2) for q0 = 1..10^4:",
      all((q0 - 1) // 2 + 1 == -(-q0 // 2) for q0 in range(1, 10001)))

ok = True
for D in range(2, 81):
    comps = []
    for j in range(D + 1):
        a, b = j / D, (j + 0.5) / D
        a, b = max(a, 0), min(b, 0.5)
        if b - a > 1e-15:
            comps.append((a, b))
    if len(comps) != -(-D // 2):
        ok = False
    if any(abs((b - a) - 1 / (2 * D)) > 1e-12 for a, b in comps):
        ok = False
    if any(comps[i + 1][0] - comps[i][1] < 1 / (4 * D) for i in range(len(comps) - 1)):
        ok = False
    if 1 - comps[-1][1] + comps[0][0] < 0.25:
        ok = False
print("Remark 10.6: E_D has ceil(D/2) components of length 1/(2D), separated by gaps, D = 2..80:", ok)
