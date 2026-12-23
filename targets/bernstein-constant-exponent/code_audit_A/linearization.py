# Curated by Paata Ivanisvili
"""EVIDENCE ONLY.  Section 4, Claim 2: R'(p) from the linearized system of the report,
   (dF_p/dp)(x_j) - eta(x_j) - eps cos x_j = (-1)^j eps  (j >= 1),   0 - eta(0) - eps = eps  (j = 0),   eps = d'(p), eta in PW_e,
solved in the basis j_{2n} at the alternation points, against central difference quotients of R (no linearization)."""
from flint import arb, arb_mat
from bessel_remez import Approx, F, bess

N = 34
for a in ("0.3", "1", "2", "5"):
    p = arb(a).mid(); A = Approx(p, N); A.run()
    n = N + 2; M = arb_mat(n, n); b = arb_mat(n, 1); h = arb("1e-20")
    for i, x in enumerate(A.xs):
        if i == 0:
            M[0, 0], M[0, 1] = 2, 1; b[0, 0] = 0; continue
        j = bess(x, 2 * N + 1)
        M[i, 0] = x.cos().mid() + (-1) ** i
        for k in range(N + 1):
            M[i, k + 1] = j[2 * k]
        b[i, 0] = ((F((p + h).mid(), x) - F((p - h).mid(), x)) / (2 * h)).mid()
    s = M.solve(b, algorithm="approx")
    d = arb("1e-8")
    q = (Approx((p + d).mid(), N).run() - Approx((p - d).mid(), N).run()) / (2 * d)
    print(f"p={a}: R'(p) = {(2 * s[0, 0]).str(16, radius=False)} (linearized system), {q.str(16, radius=False)} (difference quotient)", flush=True)
