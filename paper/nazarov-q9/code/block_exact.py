"""Exact probabilities for the toy phase construction of Section 9 (s = (32, 16, 8), L = 256, eps = 0.1).  Evidence only.

block_mc.py follows, in each phase k, the diagonal that is central at the start of the phase.  The phase weights 2 s_k
and L are even, so the centre J_k - mu_{J_k} - E R_{J_k} is an integer and this diagonal starts at relative position 0.
At the start of the next phase its relative position is n_k + s_k (n_k - 2B), where B ~ Bin(n_k, 1/2) is the number of
digits 1 in phase k.  The 'success' event of block_mc.py is |n_k + s_k (n_k - 2B)| <= eps n_{k+1}, and
<= eps int(sqrt(L)) after the last phase.  The script prints its exact probability in each phase (rational arithmetic),
and the binomial standard errors of the frequencies recorded in block_mc_rerun.txt (2, 7 and 9 successes out of 120).
Usage: python3 block_exact.py
"""
from fractions import Fraction
from math import comb, isqrt, sqrt

s = [32, 16, 8]
L = 256
eps = Fraction(1, 10)
npaths = 120
n = [x * x for x in s]
recorded = [2, 7, 9]
for k in range(len(s)):
    nxt = n[k + 1] if k + 1 < len(s) else max(1, isqrt(L))
    good = [B for B in range(n[k] + 1) if abs(n[k] + s[k] * (n[k] - 2 * B)) <= eps * nxt]
    p = Fraction(sum(comb(n[k], B) for B in good), 2 ** n[k])
    f = recorded[k] / npaths
    se = sqrt(f * (1 - f) / npaths)
    print(f"phase {k + 1}: n_k = {n[k]}, s_k = {s[k]}, window |y| <= {float(eps * nxt)}, i.e. B in {good}: "
          f"exact probability {float(p):.5f}; recorded frequency {f:.4f} (standard error {se:.4f})")
