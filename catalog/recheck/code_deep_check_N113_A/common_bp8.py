# Curated by Paata Ivanisvili
"""Helpers for the re-check of arXiv:2612.41857v1 (Arb balls, exact rationals)."""
from fractions import Fraction as Q
from math import comb, factorial
from flint import arb, ctx, fmpq
ctx.prec = 192
def A(q):
    if isinstance(q, arb): return q
    q = Q(q); return arb(fmpq(q.numerator, q.denominator))
def ball(lo, hi): return A(lo).union(A(hi))
def certainly(c, name, info=""):
    if c is not True: raise SystemExit(f"FAIL {name} {info}")
def lgam(q): return A(q).lgamma()
def kappa(n): return (A(Q(n, 2)) * arb.pi().log() - lgam(Q(n, 2) + 1)).exp()
def M_(n): return n * kappa(n) / (2 * kappa(n - 1))
def ell(x): return x - 1 - x.log()
def mfun(x): return x * x.log() - x + 1
def g_(n):
    q = 1 / M_(n); return A(1 + Q(1, n)) * ell(q) / mfun(q)
def R_(n): return A(3).sqrt() / 2 * M_(n) * (n + 1) / (n * A(n + 2).sqrt())
def u_(n): return M_(n) * A(Q(2, n + 1)).sqrt()
def Bcal(n):
    u = u_(n); return (u**n * (u * u - 1) - 2 * (u - 1)) / (u**n - 1 - n * (u - 1))
def d_n(n):
    for end, v in ((46, "0"), (47, ".0098"), (50, ".0115"), (51, ".0135"), (54, ".0155"), (57, ".019"), (98, ".026"), (474, ".027")):
        if n <= end: return Q(v)
def a_star(n):
    g = g_(n); d = A(d_n(n)); return n * (1 + g) * d / (4 - g + g * d)
def Lent(n): return 10 / (1 + g_(n)) - 1
def upper_rational(x, digits=12):
    """a rational number that is certainly >= the ball x"""
    f = Q(int((x * 10**digits).ceil().upper().floor().unique_fmpz()) + 1, 10**digits); assert A(f) >= x; return f
# ---- polynomials with rational coefficients, increasing powers
def pmul(p, q):
    r = [Q(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q): r[i + j] += a * b
    return r
def padd(*ps):
    r = [Q(0)] * max(map(len, ps))
    for p in ps:
        for i, a in enumerate(p): r[i] += a
    return r
def scal(c, p): return [Q(c) * a for a in p]
def der(p): return [i * a for i, a in enumerate(p)][1:]
def bern_min(p, lo, hi):
    """minimum of the Bernstein coefficients of p on [lo,hi]: a lower bound for p there"""
    lo, hi = Q(lo), Q(hi); d = len(p) - 1; h = hi - lo
    c = [sum(p[i] * comb(i, k) * lo ** (i - k) for i in range(k, d + 1)) * h**k for k in range(d + 1)]
    return min(sum(Q(comb(j, i), comb(d, i)) * c[i] for i in range(j + 1)) for j in range(d + 1))
def poly_nonneg(p, lo, hi, depth=0):
    """certifies p >= 0 on [lo,hi] by Bernstein coefficients and bisection; returns the number of pieces"""
    if bern_min(p, lo, hi) >= 0: return 1
    if depth > 30: raise SystemExit(f"FAIL poly_nonneg near {float(lo)}")
    m = (Q(lo) + Q(hi)) / 2
    return poly_nonneg(p, lo, m, depth + 1) + poly_nonneg(p, m, hi, depth + 1)
def pjpoly(n, j):
    """p_j(z) of Section 6 as an exact polynomial in z"""
    one_z = [Q(1), Q(-1)]
    def pw(p, k):
        r = [Q(1)]
        for _ in range(k): r = pmul(r, p)
        return r
    s = scal(Q(1, j + 1), pw(one_z, j + 1))
    for i in range(j + 1):
        c = Q(factorial(j), factorial(j - i))
        for l in range(1, i + 1): c *= Q(n, n + l)
        s = padd(s, scal(c, pmul(pw(one_z, j - i), [Q(0)] * (i + 1) + [Q(1)])))
    return s
def c_pm(n): return Q(1, (n + 1) * (n + 3)), Q(3, (n + 1) * (n + 3) * (n + 5))
def F_(n, t):
    """F_n(t) of Lemma 5.2"""
    cm, cp = map(A, c_pm(n)); s = A(0)
    for i in range(n, -1, -1): s = s * t + (n + 1 - i)
    return (cm * t ** (n + 2) / (t + 1) + cp * ((t + 1) * s + n + 2 + 1 / (t + 1))) / 4
def first_exclusion(n, z, A0):
    """the three conditions (5.7); returns (truth value, F_n(R_n A0^z)/A0)"""
    f = F_(n, R_(n) * A0**z); return ((n + 2) * z < 1 and -z * A0 * A0.log() / (1 - A0) > A(c_pm(n)[1]) and f < A0 and A0 < 1), f / A0
def fourth_moment(n, k):
    """(6.2) with the constant k, by exact Bernstein coefficients; returns the number of pieces and the last polynomial"""
    Mu = upper_rational(M_(n)); L2 = Mu * Mu * Q((n + 1) ** 2, n * n * (n + 2)); h = Q(n + 4, 3 * (n + 2)); p1, p2, p4 = (pjpoly(n, j) for j in (1, 2, 4)); d1, d2, d4 = map(der, (p1, p2, p4))
    poly_nonneg(padd(p2, [Q(-1, 10)]), 0, 1); poly_nonneg(p1, 0, 1)
    pieces = poly_nonneg(padd(pmul(p1, d2), scal(-2, pmul(d1, p2))), 0, 1)      # X' <= 0  (p1 > 0)
    pieces += poly_nonneg(padd(pmul(d4, p2), scal(-2, pmul(p4, d2))), 0, 1)     # H' >= 0
    X0 = L2 * p1[0] ** 2 / p2[0]; H1 = h * sum(p4) / sum(p2) ** 2; certainly(k * k * X0 <= Q("1.2") and H1 <= 2 and 4 * k * k * X0 < Q("5.9"), f"Y<=1.2, H<=2, n={n}")
    P1, P2, kk = pmul(p1, p1), pmul(p2, p2), k * k * L2
    pol = padd(scal(kk * kk, pmul(pmul(P1, P1), padd(scal(2, P2), scal(-h, p4)))), scal(-(1 + Q(1, 10**7)) + Q("5.9"), pmul(P2, P2)), scal(-Q("5.9") * kk, pmul(P1, pmul(P2, p2))))
    return pieces + poly_nonneg(pol, 0, 1), pol, p2
