# Curated by Paata Ivanisvili
"""By-product (Section 12): behaviour of e_W(alpha_n, ..., alpha_{n+L}) along slowly varying sequences for the
weight (1-cos)^2 (1+cos) (critical points 0, pi with multiplicities 2, 1; L = 3).
Lukic's sequence alpha_n = eps (1+(-1)^n) (n+1)^{-1/4}: the integral is -infinity, so sum e_n must diverge (e_n ~ c/n).
Slow sequences alpha_n = eps (n+1)^{-s}: summable iff 6 s > 1."""
import numpy as np
from value_function import Weight

w = Weight([(0, 2), (np.pi, 1)])
L = w.L


def e(al):
    V1, _, r1 = w.V(al[1:])
    V0, psi, r0 = w.V(al[:-1])
    return w.h(al) + V1 - V0, abs(al[L] - psi) ** 2, max(r0, r1)


eps = 0.35
for name, f, pw in [("Lukic sequence", lambda n: eps * (1 + (-1.0) ** n) * (n + 1.0) ** (-0.25), 1.0),
                    ("slow, s=0.2", lambda n: eps * (n + 1.0) ** (-0.2), 1.2),
                    ("alternating, s=0.25", lambda n: eps * (-1.0) ** n * (n + 1.0) ** (-0.25), 1.0)]:
    print(name)
    for n0 in [100, 1000, 10000]:
        val, q, r = [], [], []
        for n in [n0, n0 + 1]:
            al = np.array([f(n + i) for i in range(L + 1)], dtype=complex)
            a, b, c = e(al)
            val.append(a * n0 ** pw)
            q.append(a / b)
            r.append(c)
        print("  n=%6d  n^%.1f e_n = %.5f, %.5f   e_n/|a_L-Psi|^2 = %.3f, %.3f  residual %.0e" % (n0, pw, val[0], val[1], q[0], q[1], max(r)))
