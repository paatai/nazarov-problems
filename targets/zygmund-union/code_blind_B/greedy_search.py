"""Own-witness search for R3(b) (heuristic; the final witness is certified by certify_witness.py).

Greedy growth of S = S1 u S2 (S1 Sidon, R(S2) <= 2, disjoint) inside a window [lo, hi]:
at each step add the element t (to S1 or to S2, whichever is admissible and better) that minimizes
lambda_min(M_S), M_S = (chi_J^(y-x)), J an arc of length 1/4.  lambda_min is evaluated with Arb (128 bits),
used here only as a fast accurate floating-point evaluator.  Since C(J, .) is monotone, adding elements
never increases lambda_min; the greedy therefore stops at a size cap.
"""
import sys
import random
from itertools import combinations
from collections import Counter

import flint
from flint import arb, arb_mat, acb_mat

flint.ctx.prec = 160

_chi = {}


def chi(r):
    if r not in _chi:
        _chi[r] = arb(1) / 4 if r == 0 else (arb(r) / 4).sin_pi() / (arb.pi() * r)
    return _chi[r]


def lam_min(S):
    n = len(S)
    M = arb_mat([[chi(S[b] - S[a]) for b in range(n)] for a in range(n)])
    ev = acb_mat(M).eig()
    return min(float(e.real.mid()) for e in ev)


def diffs_ok(S, t, bound):
    c = Counter(abs(t - s) for s in S)
    if any(v > bound for v in c.values()):
        return False
    base = Counter(y - x for x, y in combinations(sorted(S), 2))
    return all(base.get(r, 0) + v <= bound for r, v in c.items())


def greedy(S1, S2, lo, hi, cap, rng=None, topk=1, log=True):
    S1, S2 = list(S1), list(S2)
    while len(S1) + len(S2) < cap:
        S = S1 + S2
        cands = []
        for t in range(lo, hi + 1):
            if t in S:
                continue
            for part, (P, bd) in enumerate(((S1, 1), (S2, 2))):
                if diffs_ok(P, t, bd):
                    cands.append((lam_min(sorted(S + [t])), t, part))
        if not cands:
            break
        cands.sort()
        lam, t, part = cands[0] if rng is None else rng.choice(cands[:topk])
        (S1 if part == 0 else S2).append(t)
        if log:
            print(f"  |S|={len(S1) + len(S2):2d} add {t:3d} to S{part + 1}: lambda_min = {lam:.6e}", flush=True)
    return sorted(S1), sorted(S2), lam_min(sorted(S1 + S2))


if __name__ == "__main__":
    lo, hi, cap = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else None
    start = sys.argv[5] if len(sys.argv) > 5 else "ap9"
    if start == "ap9":
        S1, S2 = [0, 1, 4, 6], [2, 3, 5, 7, 8]
    else:
        S1, S2 = [], []
    rng = random.Random(seed) if seed is not None else None
    S1, S2, lam = greedy(S1, S2, lo, hi, cap, rng=rng, topk=3)
    print("RESULT S1 =", S1)
    print("RESULT S2 =", S2)
    print(f"RESULT lambda_min = {lam:.10e}   1/lambda = {1 / lam:.6e}")
