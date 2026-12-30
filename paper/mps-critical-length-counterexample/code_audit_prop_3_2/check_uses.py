# Curated by Paata Ivanisvili
"""Uses of Proposition 3.2 outside Section 3.6: the condition lambda_j - lambda_1 <= Q j of Question 5.3 / (7) / (8)."""
from fractions import Fraction as F
import math
from check_block import block


def frequencies(r, k0, K, alpha):
    R, out = F(0), []
    for k in range(k0, K + 1):
        L, b, n = 2**k, alpha / k, math.ceil(F(k) / alpha**2)
        P, bl = block(L, r, n, b, R)
        out += [x for x, _ in bl]
        R += (4 * n - 4) * P + L
    return out


for (r, k0, K) in [(1, 1, 5), (2, 1, 5), (3, 2, 5), (4, 2, 5), (10, 4, 6)]:
    fr = frequencies(r, k0, K, F(1, 2))
    Q = 1 + F(1, r)                                            # = 1+delta with delta = 1/r
    assert max(y - x for x, y in zip(fr, fr[1:])) < Q
    assert all(x - fr[0] <= Q * j for j, x in enumerate(fr, 1))
    first_bad = next(j for j, x in enumerate(fr, 1) if x - fr[0] > j)
    print("r=%2d k=%d..%d: N=%6d, lambda_j-lambda_1 <= Qj for all j with Q=1+1/r; for Q=1 it fails first at j=%d; "
          "total excess sum(gap-1)=%.2f" % (r, k0, K, len(fr), first_bad, float(fr[-1] - fr[0] - (len(fr) - 1))))

# Theorem 1.3 with sums of this kind: gaps of the concatenated sequence for delta = 1/nu (structure only, eps not reached)
seq, sup = [], []
for nu in range(1, 6):
    k0 = max(1, math.ceil(math.log2(nu)))
    g = frequencies(nu, k0, k0 + 1, F(1, 2))
    shift = 0 if not seq else seq[-1] + 1 - g[0]
    start = len(seq)
    seq += [x + shift for x in g]
    gaps = [y - x for x, y in zip(seq[max(start - 1, 0):], seq[max(start - 1, 0) + 1:])]
    assert min(gaps) == 1 and max(gaps) < 1 + F(1, nu)
    sup.append("%.4f" % max(gaps))
print("largest gap in the nu-th part (transition gap included), nu=1..5:", ", ".join(sup))
