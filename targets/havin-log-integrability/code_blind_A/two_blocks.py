"""One full step of the construction for s = 2 in high precision.  Evidence only, not part of the proof.

Block 1: p1 = 5,  g1 = combination of e^{i lambda x}, lambda in Lambda(p1), with a zero of order m1 = 4 at x = 0.
Block 2: p2 = least prime > 2 D1; coefficients b_lambda (lambda in Lambda(p2)) of least l^2-norm with
         sum b_lambda P(lambda) = - sum g1^(nu) P(nu)  for all polynomials P of degree <= n2,
         so g2 = g1 + f2 has a zero of order n2 + 1 at x = 0.
Printed: the size of f2 (l^1-norm of coefficients) against the bound of Lemma 4, and log|g1|, log|f| at points of J_2.
The proof uses a very small ratio n/p; here the realistic ratios n2/p2 = 0.1, 0.2, 0.3 are used.
"""
import sys
from flint import arb, arb_mat, ctx
from check_arithmetic import block, next_prime

ctx.dps = 260


def cheb_row(x, n):
    T = [arb(1), x]
    for _ in range(2, n + 1):
        T.append(2 * x * T[-1] - T[-2])
    return T[: n + 1]


def step(ratio):
    lam1 = block(5, 2)
    # g1: null vector of the 4 x 5 moment system, by Lagrange weights 1/prod(l - l')
    g1 = []
    for l in lam1:
        w = arb(1)
        for q in lam1:
            if q != l:
                w /= arb(l - q)
        g1.append(w)
    nrm = sum((abs(w) for w in g1), arb(0))
    g1 = [w / nrm for w in g1]
    m1 = 4
    D1 = max(map(abs, lam1))
    p2 = next_prime(2 * D1)
    lam2 = block(p2, 2)
    N2 = 16 * p2 ** 2 // 1            # N(p) = L p / 2 = 2 * 16 p * p / 2 = 16 p^2
    n2 = int(ratio * p2)
    A = arb_mat([cheb_row(arb(l) / N2, n2) for l in lam2])          # p2 x (n2+1)
    G = arb_mat([cheb_row(arb(l) / N2, n2) for l in lam1])          # 5 x (n2+1)
    rhs = -(arb_mat([g1]) * G).transpose()                          # n2+1
    At = A.transpose()
    y = (At * A).solve(rhs, algorithm="approx")
    b = A * y                                                       # least-norm solution
    res = At * b - rhs
    err = max(float(abs(res[i, 0]).mid()) for i in range(n2 + 1))
    bl1 = sum((abs(b[i, 0]).mid() for i in range(p2)), arb(0))
    ratio4 = arb(12) * arb(1).exp() * D1 * n2 / (m1 * N2)
    bound = 2 * ratio4 ** m1
    print(f"p1=5 D1={D1} m1={m1} | p2={p2} N2={N2} n2={n2} (n2/p2={n2/p2:.2f})")
    print(f"   sum|b| = {float(bl1):.3e}   bound (4.1) = {float(bound):.3e}   moment residual {err:.1e}")
    print("   x*N2/(n2+1)    ln|g1(x)|    ln|g1(x)+f2(x)|    -(n2+1)")
    for c in (0.05, 0.1, 0.2, 0.3678):
        x = arb(c) * (n2 + 1) / N2
        def val(lams, co):
            re = sum((co[i] * (arb(l) * x).cos() for i, l in enumerate(lams)), arb(0))
            im = sum((co[i] * (arb(l) * x).sin() for i, l in enumerate(lams)), arb(0))
            return re, im
        r1, i1 = val(lam1, g1)
        r2, i2 = val(lam2, [b[i, 0].mid() for i in range(p2)])
        a1 = ((r1 ** 2 + i1 ** 2).sqrt()).log()
        a2 = (((r1 + r2) ** 2 + (i1 + i2) ** 2).sqrt()).log()
        print(f"   {c:8.4f}     {float(a1.mid()):10.2f}   {float(a2.mid()):12.2f}      {-(n2+1)}")
    # contribution of J_2 to the integral of log(1/|f|): mu(J_2) * m2 with d_2 = m2/(e^2 N2)
    m2 = n2 + 1
    print(f"   m2 * mu(J_2) >= m2^2/(pi e^2 N2) = {m2**2/(3.14159*7.389*N2):.2e}  (depends on n2/p2 only)")


if __name__ == "__main__":
    for r in ([float(sys.argv[1])] if len(sys.argv) > 1 else [0.1, 0.2, 0.3]):
        step(r)
