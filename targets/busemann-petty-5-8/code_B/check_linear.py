"""Check of constructor_B.md Remark 4.2: at the ball (R = Z = 1) the first-order part of the exact formal recursion of
Theorem 3.2 (jets_even.py) satisfies the linear relations
    (i)  P_k(j) dP_j = -lambda dE_j,        (ii) [P_k(-(1-x) d/dx) A]_m = -lambda dP_m,      lambda = (n-1) P_k(0),
with A = sum dE_j x^j, B = sum dP_j x^j. Exact rationals; E_1 = eps, quotients compared at eps = 10^-12.
Run: nice -n 10 python3 check_linear.py > check_linear.txt
"""
import io
import sys
from fractions import Fraction as F

sys.argv = [sys.argv[0], "20"]
import jets_even as J  # noqa: E402


def linear_recursion(k, a1, M):
    """dE_0 = 0, dE_1 = a1, dE_2..dE_{k-1} = 0; returns (a, b) up to index M."""
    lam = (2 * k + 1) * J.Pk_poly(k, F(0))
    a = [F(0)] * (M + k + 2)
    b = [F(0)] * (M + k + 2)
    a[1] = F(a1)
    for j in range(1, k):
        b[j] = -lam * a[j] / J.Pk_poly(k, F(j))

    def op_coeff(avec, m):
        """x^m coefficient of P_k(D) A, D = -(1-x) d/dx, A given by avec (list of coefficients)"""
        acc = list(avec)
        for j in range(k):
            d = [(i + 1) * acc[i + 1] for i in range(len(acc) - 1)] + [F(0)]
            Dacc = [-(d[i] - (d[i - 1] if i >= 1 else 0)) for i in range(len(acc))]
            acc = [Dacc[i] + (j + F(1, 2)) * acc[i] for i in range(len(acc))]
        return acc[m]

    for m in range(0, M + 1):
        # solve (ii)_m for a[m+k] (affine)
        trial0 = list(a); trial0[m + k] = F(0)
        trial1 = list(a); trial1[m + k] = F(1)
        c0 = op_coeff(trial0, m) + lam * b[m]
        c1 = op_coeff(trial1, m) + lam * b[m]
        a[m + k] = -c0 / (c1 - c0)
        j = m + k
        b[j] = -lam * a[j] / J.Pk_poly(k, F(j))
    return a, b


for k in [2, 3]:
    eps = F(1, 10 ** 12)
    res = J.run(k, F(1), F(1), [eps] + [F(0)] * (k - 2), "lin", [])
    E, P = res["E"], res["P"]
    M = 5
    a, b = linear_recursion(k, 1, M)
    print(f"n = {2*k+2} (k = {k}), R = Z = 1, E_1 = eps = 1e-12")
    for j in range(1, M + k):
        qE = E[j] / eps
        qP = P[j] / eps
        print(f"  j={j}: dE_j/eps exact = {float(qE): .12e}  linear = {float(a[j]): .12e}   "
              f"dP_j/eps exact = {float(qP): .12e}  linear = {float(b[j]): .12e}")
