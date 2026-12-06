"""Exact + ball-arithmetic verification of the one-variable inequality P >= 0 of the alternative argument
(Remark 8.3 of the paper).

For x = 1+p in [x1, 1/2], x1 = 2k/(1-2k), with eta = 1/2 - k/x, the certificate
condition reduces to
    P(x) = (x^2-2kx-2k)^3 + 3x^4 - (2+6k)x^3 + 6k x^2 >= 0,
k = kappa = unique positive root of S.  Steps:
 1. disc_x(P) = c * k^8 * S(k)  (exact, sympy);
 2. degree-1 subresultant s11(k) x + s10(k) of (P, P_x) over Z[k]; at k=kappa
    s11 != 0 so gcd(P,P_x) = x - x0 with x0 = -s10/s11 (exact in Q(kappa));
 3. kappa enclosed by exact rational bisection of S (by a Sturm count S has
    exactly one positive root, so a positive interval on which S changes sign
    encloses kappa); Q = P/(x-x0)^2 by synthetic division in ball arithmetic
    (arb); Q > 0 on [x1, 1/2] by subdivision.
"""
import sympy as sp
from flint import arb, ctx, fmpq

ctx.prec = 300
x, k = sp.symbols('x k')
S = 360*k**6 + 1992*k**5 + 3876*k**4 - 1890*k**3 + 129*k**2 + 34*k - 3
P = sp.expand((x**2 - 2*k*x - 2*k)**3 + 3*x**4 - (2 + 6*k)*x**3 + 6*k*x**2)
Px = sp.diff(P, x)

print("disc_x(P) =", sp.factor(sp.discriminant(P, x)))
print("S irreducible over Q:", sp.Poly(S, k).is_irreducible)

Sp = sp.Poly(S, k)
assert Sp.count_roots(0, None) == 1
print("positive roots of S (Sturm count):", Sp.count_roots(0, None))
lo, hi = sp.Rational(9028658295807, 10**14), sp.Rational(9028658295808, 10**14)
assert Sp.eval(lo) < 0 < Sp.eval(hi)
for _ in range(200):
    mid = (lo + hi) / 2
    if Sp.eval(mid) < 0:
        lo = mid
    else:
        hi = mid


def qa(q):
    q = sp.Rational(q)
    return arb(fmpq(int(q.p), int(q.q)))


K = qa(lo).union(qa(hi))
print("kappa in", K.str(40))


def ev(expr, kb=K):
    poly = sp.Poly(expr, k)
    v = arb(0)
    for c in poly.all_coeffs():
        v = v * kb + qa(c)
    return v


subs = sp.subresultants(sp.Poly(P, x), sp.Poly(Px, x))
lin = [s for s in subs if s.degree() == 1][0]
s11, s10 = [sp.expand(c) for c in lin.all_coeffs()]
s11v, s10v = ev(s11), ev(s10)
print("s11(kappa) =", s11v.str(10), " nonzero:", not s11v.contains(0))
x0 = -s10v / s11v
print("x0 =", x0.str(30))
# exact check in Q(kappa) = Q[k]/(S): P(x0) = P'(x0) = 0 with x0 = -s10/s11
Pe = sp.Poly(P, x)
num6 = sp.expand(sum(c * (-s10)**i * s11**(6 - i)
                     for i, c in enumerate(reversed(Pe.all_coeffs()))))
dPe = sp.Poly(Px, x)
num5 = sp.expand(sum(c * (-s10)**i * s11**(5 - i)
                     for i, c in enumerate(reversed(dPe.all_coeffs()))))
print("s11^6 P(x0) mod S == 0:", sp.rem(sp.Poly(num6, k), Sp).is_zero,
      "  s11^5 P'(x0) mod S == 0:", sp.rem(sp.Poly(num5, k), Sp).is_zero,
      "  s11 mod S != 0:", not sp.rem(sp.Poly(s11, k), Sp).is_zero)
print("p0 = x0-1 =", (x0 - 1).str(30))

# P coefficients as balls, synthetic division by (x-x0) twice
Pc = [ev(c) for c in sp.Poly(P, x).all_coeffs()]


def synth(coeffs, r):
    out = [coeffs[0]]
    for c in coeffs[1:]:
        out.append(c + out[-1] * r)
    return out[:-1], out[-1]


Q1, rem1 = synth(Pc, x0)
Q2, rem2 = synth(Q1, x0)
print("remainders (must contain 0):", rem1.str(5), rem2.str(5),
      rem1.contains(0), rem2.contains(0))


def horner(cs, X):
    v = arb(0)
    for c in cs:
        v = v * X + c
    return v


x1 = 2 * K / (1 - 2 * K)
xl = arb(x1.lower()) - arb("1e-6")
xr = arb("0.5")
N = 2000
ok = True
mn = None
for i in range(N):
    X = (xl + (xr - xl) * i / N).union(xl + (xr - xl) * (i + 1) / N)
    v = horner(Q2, X)
    if not (v > 0):
        ok = False
        print("FAIL", X, v)
        break
    lb = float(v.lower().str(15, radius=False)) if hasattr(v, 'lower') else None
    mn = lb if mn is None else min(mn, lb)
print("x1 =", x1.str(20))
print("Q = P/(x-x0)^2 > 0 on [x1-1e-6, 1/2]:", ok, "  min lower bound ~", mn)
print("Q coefficients:", [c.str(12) for c in Q2])
