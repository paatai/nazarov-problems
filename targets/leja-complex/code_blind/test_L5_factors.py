"""Evidence for the cited per-digit estimate used in L5 (Hauke, arXiv:2111.12974, eq. (57) and proof of (54)).

For N = F_{a_1} + F_{a_2} + ... (Zeckendorf, a_1 > a_2 + 1 > ...), split P_N(alpha) = prod_{d<=N} |2 sin(pi d alpha)| into
consecutive blocks of lengths F_{a_1}, F_{a_2}, ...: the first block is P_{F_{a_1}}(alpha) (unshifted), block i >= 2 is the
product over d = M_i + r, 1 <= r <= F_{a_i}, with M_i = F_{a_1} + ... + F_{a_{i-1}} (a shifted Sudler product).
Hauke's bound says every block with i >= 2 is >= min{P(-0.19), P(0.3)} ~ 1.13. This script computes the minimum block factor
over all N <= NMAX, overall and per block length.
"""
import sys
import numpy as np
from test_L5 import logP_table

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 300000

F = [1, 2]
while F[-1] <= NMAX:
    F.append(F[-1] + F[-2])
F = [f for f in F if f <= NMAX]

logP = logP_table(NMAX)

# Prefixes M = sum of the larger Zeckendorf digits, stored with the index of their smallest digit.
best = {}
stack = [(F[a], a) for a in range(len(F))]
nblocks = 0
while stack:
    M, amin = stack.pop()
    for a in range(amin - 1):
        if M + F[a] > NMAX:
            break
        val = logP[M + F[a]] - logP[M]
        nblocks += 1
        if a not in best or val < best[a][0]:
            best[a] = (val, M)
        stack.append((M + F[a], a))

overall = min(best.values())
print(f"non-top blocks examined: {nblocks}")
print(f"min non-top block factor over N <= {NMAX}: {np.exp(overall[0]):.5f} (prefix M = {overall[1]})")
for a in sorted(best):
    val, M = best[a]
    print(f"  block length F = {F[a]:7d}: min factor {np.exp(val):.5f} (prefix M = {M})")
top = [np.exp(logP[f]) for f in F]
print(f"top blocks P_F, F <= {NMAX}: min {min(top):.5f}, max {max(top):.5f}, last {top[-1]:.5f}")
