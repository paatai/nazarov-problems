"""Exact rational check of Lemma 2.1 (constructor_A.md section 2) for all 1 <= k, l <= 121 (any parity).
beta_{k,l}/pi = 2 k l [P_{k+l-2}(0) - P_{k-1}(0) P_{l-1}(0)],  P_{2m}(0) = (-1)^m C(2m,m)/4^m,  P_odd(0) = 0.
Claims checked: closed form for odd k, l; zero iff min(k,l) = 1 (odd case); sign (-1)^{(k+l-2)/2}; mixed parity -> 0;
even k, l -> 2 k l P_{k+l-2}(0) != 0; the six listed values; Vandermonde term i = a-1 positive iff a, b >= 1.
Also lambda_k (Prop. 6.5): exact lambda_3 = 15/2 pi, lambda_5 = 735/32 pi, ratio lambda_k/(pi k(k+1)) >= 5/8 for k <= 401."""
from fractions import Fraction as Fr
from math import comb
def P0(n):
    return Fr(0) if n % 2 else Fr((-1)**(n // 2) * comb(n, n // 2), 4**(n // 2))
K = 121
cnt = 0
for k in range(1, K + 1):
    for l in range(1, K + 1):
        b = 2 * k * l * (P0(k + l - 2) - P0(k - 1) * P0(l - 1))
        if k % 2 and l % 2:
            a_, b_ = (k - 1) // 2, (l - 1) // 2
            closed = 2 * k * l * (-1)**(a_ + b_) * Fr(comb(2*a_ + 2*b_, a_ + b_) - comb(2*a_, a_) * comb(2*b_, b_), 4**(a_ + b_))
            assert b == closed
            if min(k, l) == 1:
                assert b == 0
            else:
                assert b != 0 and (b > 0) == ((a_ + b_) % 2 == 0)
                assert comb(2*a_, a_ - 1) * comb(2*b_, b_ + 1) > 0
        elif (k + l) % 2:
            assert b == 0
        else:
            assert b == 2 * k * l * P0(k + l - 2) and b != 0
        cnt += 1
vals = {(3,3): Fr(9,4), (3,5): Fr(-15,4), (3,7): Fr(315,64), (5,5): Fr(425,64), (5,7): Fr(-1155,128), (7,7): Fr(6419,512)}
for (k, l), v in vals.items():
    assert 2 * k * l * (P0(k + l - 2) - P0(k - 1) * P0(l - 1)) == v
lam = lambda k: Fr(k * (k + 1)) - 2 * k * k * P0(k - 1)**2       # lambda_k / pi
assert lam(3) == Fr(15, 2) and lam(5) == Fr(735, 32) and lam(1) == 0
worst = min((lam(k) / (k * (k + 1)), k) for k in range(2, 402))
print(f"Lemma 2.1: all {cnt} pairs 1 <= k,l <= {K} pass (closed form, zero set, sign, parity cases); listed values exact.")
print(f"Prop 6.5: lambda_3 = 15/2 pi, lambda_5 = 735/32 pi exact; min_(2<=k<=401) lambda_k/(pi k(k+1)) = {worst[0]} = {float(worst[0]):.6f} at k = {worst[1]}")
