"""Paper audit 2 (version 2): independent check of Lemma 10.1(a) and Remark 10.2(3).

(1) The claim in the proof of Lemma 10.1(a): for M in N, finite S in [-M, M] (any R(S)) and Z = {M 4^j : 1 <= j <= k},
    R(S u Z) <= max(R(S), 1) and R(S u (-Z)) <= max(R(S), 1); also the interval bookkeeping: every r > 0 with a
    representation (x, y), x in Z, lies in I_j = [3M 4^(j-1), M 4^j + M] for x = M 4^j and has exactly one
    representation, and the intervals [1, 2M], I_1, I_2, ... are pairwise disjoint.
(2) The construction of Lemma 10.1(a) exactly as written (x_j = -M 4^j matched with b_j, y_j = M 4^j matched with a_j):
    R(A) <= 1, R(B) <= rho, i(a) >= 3M, a -> a + i(a) injective with image B, #A = #B, A n B = {}, S1 in A, S2 in B.
(3) Remark 10.2(3): #L1 <= 1 implies R(L1 u L2) <= R(L2) + 2.
Random instances (fixed seed), including empty pieces, negative elements, M = 1 and edge cases.
Usage: python3 check_padding.py > check_padding.txt
"""
import random
from collections import Counter
from itertools import combinations

random.seed(20261209)


def N(S):
    c = Counter()
    for x, y in combinations(sorted(S), 2):
        c[y - x] += 1
    return c


def R(S):
    return max(N(S).values(), default=0)


def rand_set_with_R(maxR, lo, hi, size):
    """greedy random subset of [lo, hi] with R <= maxR"""
    S = []
    cand = list(range(lo, hi + 1))
    random.shuffle(cand)
    for c in cand:
        if len(S) >= size:
            break
        if R(S + [c]) <= maxR:
            S.append(c)
    return sorted(S)


def check_claim(S, M, k):
    Z = [M * 4 ** j for j in range(1, k + 1)]
    ok = True
    for sign in (1, -1):
        T = sorted(set(S) | {sign * z for z in Z})
        if R(T) > max(R(S), 1):
            ok = False
    # interval bookkeeping for S u Z
    T = sorted(set(S) | set(Z))
    I = [(1, 2 * M)] + [(3 * M * 4 ** (j - 1), M * 4 ** j + M) for j in range(1, k + 1)]
    for (a, b), (c, d) in combinations(I, 2):
        if not (b < c or d < a):
            ok = False
    reps = {}
    for x in T:
        for y in T:
            if x > y:
                reps.setdefault(x - y, []).append((x, y))
    for r, lst in reps.items():
        zs = [p for p in lst if p[0] in Z]
        if zs:
            j = Z.index(zs[0][0]) + 1
            if not (3 * M * 4 ** (j - 1) <= r <= M * 4 ** j + M) or len(lst) != 1:
                ok = False
        else:
            if r > 2 * M:
                ok = False
    return ok


def lemma_pad(S1, S2):
    S1, S2 = sorted(S1), sorted(S2)
    M = max([1] + [abs(s) for s in S1 + S2])
    p, n = len(S1), len(S2)
    x = [-M * 4 ** j for j in range(1, n + 1)]
    y = [M * 4 ** j for j in range(1, p + 1)]
    A = S1 + x
    B = S2 + y
    i = {}
    for j in range(n):
        i[x[j]] = S2[j] - x[j]
    for j in range(p):
        i[S1[j]] = y[j] - S1[j]
    return M, A, B, i


def check_pad(S1, S2, rho):
    M, A, B, i = lemma_pad(S1, S2)
    img = [a + i[a] for a in A]
    return (len(set(A)) == len(A) and R(A) <= 1 and R(B) <= rho and min(i.values()) >= 3 * M
            and len(set(img)) == len(img) and sorted(img) == sorted(B) and len(A) == len(B)
            and not set(A) & set(B) and set(S1) <= set(A) and set(S2) <= set(B))


fails_claim = fails_pad = fails_rem = 0
n_claim = n_pad = n_rem = 0
# (1) claim, arbitrary R(S)
for trial in range(1500):
    M = random.choice([1, 1, 2, 3, 5, 10, 37, 100])
    maxR = random.choice([1, 2, 3, 5, 50])
    size = random.randint(0, min(2 * M + 1, 14))
    S = rand_set_with_R(maxR, -M, M, size)
    k = random.randint(0, 7)
    n_claim += 1
    if not check_claim(S, M, k):
        fails_claim += 1
# (2) construction of Lemma 10.1(a)
for trial in range(3000):
    rho = random.choice([1, 2])
    W = random.choice([1, 2, 5, 20, 60, 200])
    lo = random.randint(-W, 0)
    U = list(range(lo, lo + W + 1))
    s1 = rand_set_with_R(1, lo, lo + W, random.randint(0, 8))
    rest = [u for u in U if u not in s1]
    random.shuffle(rest)
    s2 = []
    for c in rest:
        if len(s2) >= random.randint(0, 10):
            break
        if R(s2 + [c]) <= rho:
            s2.append(c)
    if not s1 and not s2:
        continue
    assert R(s1) <= 1 and R(s2) <= rho and not set(s1) & set(s2)
    n_pad += 1
    if not check_pad(s1, s2, rho):
        fails_pad += 1
# edge cases
edge = [([0], []), ([], [0]), ([1], [-1]), ([-1, 1], [0]), ([-1, 0], [1]), ([], [-1, 0, 1]),
        ([0, 1, 4, 6], [2, 3, 5, 7, 8]),
        ([1, 5, 6, 8, 14, 24, 35, 49, 61], [2, 3, 4, 7, 10, 12, 16, 23, 33, 47, 59])]
for s1, s2 in edge:
    assert R(s1) <= 1 and R(s2) <= 2 and not set(s1) & set(s2)
    n_pad += 1
    if not check_pad(s1, s2, 2):
        fails_pad += 1
# (3) Remark 10.2(3)
for trial in range(1500):
    L2 = rand_set_with_R(random.choice([1, 2, 3]), -30, 30, random.randint(0, 12))
    L1 = [random.randint(-40, 40)]
    n_rem += 1
    if R(sorted(set(L1) | set(L2))) > R(L2) + 2:
        fails_rem += 1

print("(1) claim of Lemma 10.1(a) (sets S with arbitrary R(S), both signs, interval bookkeeping):",
      n_claim, "instances,", fails_claim, "failures")
print("(2) construction of Lemma 10.1(a), rho in {1,2}, incl. empty pieces, negative elements, edge cases:",
      n_pad, "instances,", fails_pad, "failures")
M, A, B, i = lemma_pad([1, 5, 6, 8, 14, 24, 35, 49, 61], [2, 3, 4, 7, 10, 12, 16, 23, 33, 47, 59])
print("    padded pair for J_A, J_B: M =", M, " #A = #B =", len(A), " R(A) =", R(A), " R(B) =", R(B),
      " min i =", min(i.values()), " max|elt| =", max(abs(t) for t in A + B))
print("(3) Remark 10.2(3): #L1 = 1 => R(L1 u L2) <= R(L2) + 2:", n_rem, "instances,", fails_rem, "failures")
