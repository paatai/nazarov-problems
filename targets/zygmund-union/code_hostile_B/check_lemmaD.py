"""Hostile audit B: stress test of the padding in Lemma D (constructor_B.md, B1), plus quoted constants.

For random finite disjoint A (R <= 1) and B (R <= RB), with negative elements, interleaving, and empty pieces:
A' = A u {-L 8^j : 1 <= j <= n_B}, B' = B u {L^2 8^j : 1 <= j <= n_A}, L > 10(max|A| + max|B| + 1) (smallest integer).
Checks: R(A') <= 1, R(B') <= RB, A' n B' = {}, #A' = #B', the sorted matching a_j -> b_j has b_j - a_j >= 1,
and B' = {a + i(a)}.  Also: the new differences never coincide with old ones, and every new difference of A'
(resp. B') has exactly one representation.
"""
from collections import Counter
import numpy as np
import mpmath as mp

rng = np.random.default_rng(99)


def N(S):
    return Counter(x - y for x in S for y in S if x != y)


def R(S):
    c = N(S)
    return max(c.values()) if c else 0


def rand_set(n, Rcap, lo, hi, forbid):
    S = []
    for _ in range(5000):
        if len(S) == n:
            break
        x = int(rng.integers(lo, hi))
        if x in forbid or x in S:
            continue
        if R(S + [x]) <= Rcap:
            S.append(x)
    return S


def pad(A, B):
    mA = max((abs(a) for a in A), default=0)
    mB = max((abs(b) for b in B), default=0)
    L = 10 * (mA + mB + 1) + 1
    newA = [-L * 8 ** j for j in range(1, len(B) + 1)]
    newB = [L * L * 8 ** j for j in range(1, len(A) + 1)]
    return L, sorted(A + newA), sorted(B + newB), newA, newB


fails = 0
trials = 0
for RB in (1, 2):
    for t in range(400):
        nA, nB = int(rng.integers(0, 9)), int(rng.integers(0, 9))
        span = int(rng.integers(5, 400))
        A = rand_set(nA, 1, -span, span, set())
        B = rand_set(nB, RB, -span, span, set(A))
        if set(A) & set(B):
            continue
        trials += 1
        L, A2, B2, newA, newB = pad(A, B)
        disp = [b - a for a, b in zip(A2, B2)]
        oldA, oldB = set(N(A)), set(N(B))
        nAd, nBd = N(A2), N(B2)
        newdiffA = {r: c for r, c in nAd.items() if r not in oldA}
        newdiffB = {r: c for r, c in nBd.items() if r not in oldB}
        ok = (R(A2) <= 1 and R(B2) <= RB and not set(A2) & set(B2) and len(A2) == len(B2)
              and (min(disp) >= 1 if disp else True)
              and sorted(a + d for a, d in zip(A2, disp)) == B2
              and all(nAd[r] == N(A)[r] for r in oldA) and all(nBd[r] == N(B)[r] for r in oldB)
              and all(c == 1 for c in newdiffA.values()) and all(c == 1 for c in newdiffB.values()))
        if not ok:
            fails += 1
            print("FAIL", A, B)
print("Lemma D padding: %d random pairs (R(B) <= 1 and <= 2, incl. empty pieces and negative elements), failures: %d"
      % (trials, fails))

mp.mp.dps = 40
m = mp.mpf(1) / 4


def mu0(l, m):
    M = mp.matrix(l, l)
    for i in range(l):
        for j in range(l):
            r = i - j
            M[i, j] = m if r == 0 else mp.sin(mp.pi * r * m) / (mp.pi * r)
    return min(mp.eigsy(M, eigvals_only=True))


print("mu_0(12, 1/4) = %s (claimed 8.59e-16)" % mp.nstr(mu0(12, m), 6))
I1, I2 = mp.mpf(2) ** mp.mpf(-1.5), mp.mpf(2) ** mp.mpf(-0.5)
print("fibre prediction |I2| mu_0(3,|I1|) = %s (claimed 0.0060688327); |I2| beta(|I1|) = %s (claimed 0.048325)" % (
    mp.nstr(I2 * mu0(3, I1), 11), mp.nstr(I2 * (I1 - mp.sin(mp.pi * I1) / mp.pi), 6)))
print("beta(1/4) = %s" % mp.nstr(m - mp.sin(mp.pi * m) / mp.pi, 17))
