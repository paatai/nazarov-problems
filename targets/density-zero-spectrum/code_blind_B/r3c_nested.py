"""Evidence only for R3(c): exact nested-interval construction of P with ||P k_j|| <= eta_j = k_j/k_{j+1} (j >= j0),
for a skeleton with sum_j A_j k_j/k_{j+1} < infinity whose first terms are small (k_1 < 9W, so the paper's
Corollary fast(b) does not apply directly).  Then check sup_{lambda in Lambda_{<=J}} ||P lambda|| + P W <= 1/4.

Skeleton: A_j = 1, W = 1, k_j = (7/10) * 3^{j(j-1)/2}  (k_{j+1}/k_j = 3^j).
"""
from fractions import Fraction as Fr
import math
import itertools

W = Fr(1)
Jmax = 8
ks = [Fr(7, 10) * 3 ** (j * (j - 1) // 2) for j in range(1, Jmax + 2)]  # k_1..k_{Jmax+1}
A = [1] * (Jmax + 1)
t = [A[i] * ks[i] / ks[i + 1] for i in range(Jmax)]


def dist_Z(x):
    return abs(x - math.floor(x + Fr(1, 2)))


# choose j0: tail sum of t_j < 1/8 (tail is geometric: t_j = 3^-j) and k_{j0} >= 16 (r_{j0} + W)
for j0 in range(1, Jmax + 1):
    tail = sum(Fr(1, 3 ** j) for j in range(j0, 200))
    r = sum(A[i] * ks[i] for i in range(j0 - 1))
    if tail < Fr(1, 8) and ks[j0 - 1] >= 16 * (r + W):
        break
print("j0 =", j0, " tail =", float(tail), " k_j0 =", float(ks[j0 - 1]), " 16(r+W) =", float(16 * (r + W)))

# nested intervals, exact
eta = lambda j: ks[j - 1] / ks[j]  # j is 1-based
lo = (1 - eta(j0)) / ks[j0 - 1]
hi = (1 + eta(j0)) / ks[j0 - 1]
for j in range(j0 + 1, Jmax + 1):
    n = math.ceil(lo * ks[j - 1] + eta(j))
    nlo, nhi = (n - eta(j)) / ks[j - 1], (n + eta(j)) / ks[j - 1]
    assert lo <= nlo and nhi <= hi, "nested step failed"
    lo, hi = nlo, nhi
P = lo
print("P ~", float(P), " P <= 2/k_j0:", P <= 2 / ks[j0 - 1])
for j in range(j0, Jmax + 1):
    assert dist_Z(P * ks[j - 1]) <= eta(j)
print("||P k_j|| <= k_j/k_{j+1} verified for j0 <= j <=", Jmax)

worst = Fr(0)
for eps in itertools.product((-1, 0, 1), repeat=Jmax):
    lam = sum(e * k for e, k in zip(eps, ks[:Jmax]))
    worst = max(worst, dist_Z(P * lam))
print("max ||P lambda|| over Lambda_{<=8} =", float(worst), "  + P W =", float(worst + P * W), " (claim: <= 1/4)")
print("so Lambda_{<=8} + [-W,W] + (1/P)Z misses {xi : ||P xi|| > 1/4}, half of every period 1/P ~", float(1 / P))
