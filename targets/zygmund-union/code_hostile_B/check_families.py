"""Hostile audit B: independent check that the test-family generators of code_B produce test-case pairs
(A Sidon, B = {a + i(a)} with i >= 1, #B = #A, A and B disjoint, R(B) <= 2), using an independent difference counter."""
import sys
from collections import Counter
import numpy as np

sys.path.insert(0, "../code_B")
from zyg import *          # noqa: E402,F401
from families import *     # noqa: E402,F401
from exp3 import distinct_displacements  # noqa: E402


def R(S):
    S = [int(x) for x in S]
    c = Counter(x - y for x in S for y in S if x != y)
    return max(c.values()) if c else 0


def check(A, B):
    A = [int(a) for a in A]
    B = [int(b) for b in B]
    disp = [b - a for a, b in zip(A, B)]
    return (R(A) <= 1 and R(B) <= 2 and len(set(B)) == len(A) and not (set(A) & set(B)) and min(disp) >= 1), R(A), R(B), min(disp)


bad = 0
for p in (31, 53, 101, 151):
    A = erdos_turan(p)
    for seed in range(4 if p < 151 else 2):
        rng = np.random.default_rng(1000 + seed)
        fams = [("shift", A + 1),
                ("rand", random_displacements(A, 2 * p, rng)),
                ("distinct", distinct_displacements(A, 4 * p, rng))]
        H = heavy_targets(A, 2 * p, 64)
        fams.append(("adv", adversarial_displacements(A, 2 * p, H, rng)))
        for name, B in fams:
            ok, ra, rb, dmin = check(A, B)
            bad += not ok
            print("p=%3d seed=%d %-8s ok=%s R(A)=%d R(B)=%d min i=%d" % (p, seed, name, ok, ra, rb, dmin))
        sys.stdout.flush()
print("failures:", bad)
