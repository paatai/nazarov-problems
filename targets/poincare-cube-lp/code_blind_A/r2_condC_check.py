"""Condition (C) of the R2 proof at eta = 1/2:  k(p) = (p/2) 3^(p-2) - p(p-1)/2 - (2-p)/18 > 0 on [1, 1.5].
(i) analytic: k >= q (tangent line of the convex 3^(p-2) at p=1.5), q concave quadratic, q(1), q(1.5) > 0;
(ii) rigorous arb interval evaluation of k on 2000 subintervals."""
import math
from flint import arb, fmpq, ctx

ctx.prec = 100


def q(p):
    return p / (2 * math.sqrt(3)) * (1 + (p - 1.5) * math.log(3)) - p * (p - 1) / 2 - (2 - p) / 18


print("q(1) =", q(1.0), " q(1.5) =", q(1.5), " coefficient of p^2 in q =", math.log(3) / (2 * math.sqrt(3)) - 0.5)
worst = None
N = 2000
for i in range(N):
    a = fmpq(1) + fmpq(i, 2 * N)
    b = fmpq(1) + fmpq(i + 1, 2 * N)
    P = (arb(a) + arb(b)) / 2 + arb(0, (arb(b) - arb(a)).upper() / 2)
    k = P / 2 * arb(3) ** (P - 2) - P * (P - 1) / 2 - (2 - P) / 18
    lo = k.lower()
    worst = lo if worst is None or lo < worst else worst
print("arb: min over 2000 p-intervals covering [1,1.5] of lower(k) =", worst)
