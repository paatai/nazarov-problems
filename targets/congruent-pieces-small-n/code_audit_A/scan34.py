# Curated by Paata Ivanisvili
# Test of Propositions 3.1 and 3.2: all angle sets whose angles are multiples of 180/N degrees, 3 | N.  "Balanced" = the vector (1,...,1)
# is a non-negative combination of types (sums 60, 180, 360) with a positive weight on sums 60 (necessary for a dissection, any n).
# Floating point LP on exact integer data; evidence for the hand proofs, not a proof.
import sys
import numpy as np
from scipy.optimize import linprog


def types(a, tau):
    out = []

    def rec(j, rest, cur):
        if j == len(a) - 1:
            if rest % a[j] == 0:
                out.append(cur + [rest // a[j]])
            return
        for m in range(rest // a[j] + 1):
            rec(j + 1, rest - m * a[j], cur + [m])
    rec(0, tau, [])
    return out


def balanced(a, N):
    C = types(a, N // 3)
    if not C:
        return False
    O = types(a, N) + types(a, 2 * N)
    if len(a) == 4 and not any(sum(m) == 3 and sum(x * y for x, y in zip(m, a)) == 2 * N for m in O):
        return False
    M = np.array(C + O, float).T
    if (M.sum(1) == 0).any():
        return False
    r = linprog([-1.0] * len(C) + [0.0] * len(O), A_eq=M, b_eq=np.ones(len(a)), bounds=(0, None), method="highs")
    return r.status == 0 and -r.fun > 1e-7


def parts(k, tot, mx, mn=1):
    if k == 1:
        if mn <= tot <= mx:
            yield (tot,)
        return
    for x in range(mn, min(mx, tot // k) + 1):
        for r in parts(k - 1, tot - x, mx, x):
            yield (x,) + r


found = {3: set(), 4: set()}
for k, Ns in ((3, range(3, 181, 3)), (4, range(3, 67, 3))):
    cnt = 0
    for N in Ns:
        for a in parts(k, (k - 2) * N, N - 1):
            deg = tuple(round(180 * x / N, 6) for x in a)
            if k == 3 and (any(3 * x == N or 3 * x == 2 * N for x in a)):
                continue
            if k == 4 and any(3 * x == N for x in a) and any(3 * x == 2 * N for x in a) :
                b = list(a)
                b.remove(N // 3)
                b.remove(2 * N // 3)
                if sum(b) == N:
                    continue
            cnt += 1
            if balanced(a, N):
                found[k].add(deg)
    print("k=%d, N up to %d: tested %d sets outside the families; balanced:" % (k, max(Ns), cnt), sorted(found[k]), flush=True)
