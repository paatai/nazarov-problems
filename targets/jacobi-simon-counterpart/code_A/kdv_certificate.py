# Curated by Paata Ivanisvili
"""Rigorous check (interval arithmetic, mpmath.iv) of the pointwise inequality behind Lemma 8.2 (second KdV energy).

gamma(u,p) = p rho^4 S(u/rho^2), rho = (u^6+p^4)^{1/12}, S(U) = c0 + c1 U + c2 U^2 + c3 U^3 + c4 U^4 (rational c_i below).
On the curve rho = 1 put U = u, v = 1-U^6 = p^4, s = sqrt(v) = p^2 (p >= 0 suffices, both sides are even in p):
   gamma_u p = s (2 U^5 S + v S'),    gamma_p = (1 + 4v/3) S - (2/3) U v S'.
Claim: f(U) = (5/4) U^4 - 5 U s + s (2 U^5 S + v S') - (1/4) ( (1+4v/3) S - (2/3) U v S' )^2 >= 1/25 for all U in [-1,1].
"""
from mpmath import iv, mpf
iv.dps = 30
C = [(-108, 100), (180, 100), (45, 100), (25, 100), (55, 100)]
c = [iv.mpf(a) / b for a, b in C]


def f(U):
    U2 = U ** 2
    v = 1 - U2 ** 3
    v = iv.mpf([max(mpf(0), v.a), max(mpf(0), v.b)])
    s = iv.sqrt(v)
    S = c[0] + U * (c[1] + U * (c[2] + U * (c[3] + U * c[4])))
    S1 = c[1] + U * (2 * c[2] + U * (3 * c[3] + U * 4 * c[4]))
    gup = s * (2 * U2 * U2 * U * S + v * S1)
    gp = (1 + 4 * v / 3) * S - iv.mpf(2) / 3 * U * v * S1
    return iv.mpf(5) / 4 * U2 ** 2 - 5 * U * s + gup - gp ** 2 / 4


def verify(lo, hi, target, depth=0):
    """adaptive bisection; lo, hi are exact binary fractions"""
    global count
    val = f(iv.mpf([lo, hi]))
    if val.a >= target:
        count += 1
        return True
    if depth > 40:
        print("FAIL near", lo, hi, val)
        return False
    mid = (lo + hi) / 2
    return verify(lo, mid, target, depth + 1) and verify(mid, hi, target, depth + 1)


if __name__ == "__main__":
    count = 0
    n = 256
    ok = all(verify(mpf(-1) + mpf(2 * k) / n, mpf(-1) + mpf(2 * k + 2) / n, mpf(1) / 25) for k in range(n))
    print("f >= 1/25 on [-1,1]:", ok, " intervals used:", count)
    import numpy as np
    U = np.linspace(-1, 1, 200001)
    vals = min(float(f(iv.mpf([mpf(x), mpf(x)])).a) for x in U[::200])
    print("sampled minimum of f:", vals)
    # independent check of the derivative formulas by finite differences
    cf = [a / b for a, b in C]
    def gam(u, p):
        r = (u ** 6 + p ** 4) ** (1 / 12)
        X = u / r ** 2
        return p * r ** 4 * sum(cf[k] * X ** k for k in range(5))
    rng = np.random.default_rng(0)
    err = 0
    for _ in range(200):
        x = rng.uniform(-0.99, 0.99); p = (1 - x ** 6) ** 0.25
        h = 1e-5
        gu = (gam(x + h, p) - gam(x - h, p)) / (2 * h); gp = (gam(x, p + h) - gam(x, p - h)) / (2 * h)
        lhs = 1.25 * x ** 4 - 5 * x * p ** 2 + gu * p - gp ** 2 / 4
        err = max(err, abs(lhs - float(f(iv.mpf([mpf(x), mpf(x)])).mid)))
    print("finite-difference check, max error:", err)
