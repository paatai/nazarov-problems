# Curated by Paata Ivanisvili
"""Paper audit 2 of version 3: exact check of the bookkeeping in the proof for exponents below 2/3.

Every quantity is a power kappa^(p + q*eps + r*eps^2 + ...), stored as a sympy polynomial in eps.
A claim "A << B" means: exponent(A) - exponent(B) >= c*eps > 0 on (0, 1/500]; powers of log(1/kappa)
and constants play no role.  The script was written independently of the scripts of the constructor.
Usage: python3 exponents_audit.py
"""
from fractions import Fraction as F
import sympy as sp

e = sp.symbols("e", positive=True)
Q = sp.Rational
EMAX = Q(1, 500)

b = Q(1, 3) + 10 * e
Y0 = b
Y = b - e
rho = Q(1, 5)
om = Q(1, 3) + e
kap = sp.Integer(1)
RT = -Q(2, 3) + 10 * e          # R(T) = b/kappa

bad = 0


def positive_on_interval(p):
    """exact: p(eps) > 0 on (0, 1/500]; p(0) = 0 is allowed if p'(0) > 0."""
    p = sp.expand(p)
    p0 = p.subs(e, 0)
    if p0 < 0:
        return False
    q = sp.expand(p / e) if p0 == 0 else p
    if q.subs(e, 0) <= 0:
        return False
    if q.subs(e, EMAX) <= 0:
        return False
    if q.free_symbols:
        for r in sp.Poly(q, e).real_roots():
            if 0 < r <= EMAX:
                return False
    return True


def ll(name, A, B):
    """claim kappa^A << kappa^B"""
    global bad
    ok = positive_on_interval(A - B)
    bad += (not ok)
    print(("ok  " if ok else "BAD ") + name + "   exponent difference " + str(sp.expand(A - B)))


print("--- parameters")
ll("kappa << b^2", kap, 2 * b)
ll("Y0 << Y", Y0, Y)
ll("Y << rho", Y, rho)
ll("b << omega", b, om)
ll("b^3 << kappa", 3 * b, kap)

print("--- times: T1 = (1+eps) log(b/kappa)/lambda0, lambda0 >= 0.74, a = 3/4 <= (1+eps) lambda0")
lhs = (1 + EMAX) * Q(2, 3) / Q(74, 100)
print("T1/L <= %s = %.4f <= 1:" % (lhs, float(lhs)), lhs <= 1)
bad += bool(lhs > 1)
g = Q(18, 100) * (1 + EMAX) ** 2
print("growth of the two modes: 0.18*(1+eps)^2 = %.5f <= 0.19:" % float(g), g <= Q(19, 100), "; 0.19*2/3 = %.5f <= 0.127:" % float(Q(19, 150)), Q(19, 150) <= Q(127, 1000))
bad += bool(g > Q(19, 100)) + bool(Q(19, 150) > Q(127, 1000))

print("--- stability (M_* = kappa^(4/9) e^(0.18 a t), e^(0.18 a T1) <= kappa^(-0.127))")
Ms_hi = Q(4, 9)                    # exponent at t = 0 (smallest value)
Ms_lo = Q(4, 9) - Q(127, 1000)     # exponent at T1 (largest value)
checks = [
    ("M_*(T1) <= kappa^0.317 <= kappa^0.3", Ms_lo >= Q(317, 1000)),
    ("kappa^(1/2) <= kappa^0.05 M_*", Q(1, 2) - Ms_hi > Q(5, 100)),
    ("b M_*^(1/2) <= kappa^0.1 M_*", Q(1, 3) - Ms_hi / 2 > Q(1, 10)),
    ("M_*^(3/2) <= kappa^0.15 M_*", Ms_lo / 2 > Q(15, 100)),
    ("b^(1/2) M_* <= kappa^0.16 M_*", Q(1, 6) > Q(16, 100)),
    ("second round: b M_*^(1/2)  <= kappa^0.49 e^(..)", Q(1, 3) + Q(2, 9) > Q(49, 100)),
    ("second round: M_*^(3/2)    <= kappa^0.49 e^(..)", Q(2, 3) - Q(127, 2000) > Q(49, 100)),
    ("second round: b^(1/2) M_*  <= kappa^0.49 e^(..)", Q(1, 6) + Q(4, 9) > Q(49, 100)),
    ("0.488 - 0.127 >= 0.36", Q(488, 1000) - Q(127, 1000) >= Q(36, 100)),
    ("kappa^0.36 <= b", Q(36, 100) >= Q(1, 3) + 10 * EMAX),
    ("b^2 <= kappa^(3/5)", Q(2, 3) > Q(3, 5)),
    ("barrier: b^3 kappa^2 >= kappa^(7/2)", 3 * (Q(1, 3) + 10 * EMAX) + 2 <= Q(7, 2)),
    ("barrier: 40 steps of kappa^(1/5) beat kappa^5", Q(40, 5) > 5),
]
for nme, ok in checks:
    ok = bool(ok)
    bad += (not ok)
    print(("ok  " if ok else "BAD ") + nme)

print("--- first bound of the plateau")
x1 = 2 * b + RT * (1 + e) ** 2
ll("x_1(T1) <= kappa^(27 eps) (without log: 28 eps)", x1, 28 * e)

print("--- velocity in the box (i): all << omega")
for nme, A in [("kappa/Y", kap - Y), ("b Y0^2 rho^-3", 3 * b - 3 * rho), ("kappa/rho", kap - rho), ("rho^2", 2 * rho), ("rho b", rho + b)]:
    ll(nme + " << omega", A, om)
print("--- velocity in the box (ii)")
ll("kappa << omega Y", kap, om + Y)
print("--- velocity in the box (iii): Y*Gamma <= kappa^(1/10) omega")
for nme, A in [("kappa/Y", kap - Y), ("Y b Y0^2 rho^-4", Y + 3 * b - 4 * rho), ("Y kappa rho^-2", Y + kap - 2 * rho), ("Y rho", Y + rho), ("Y b", Y + b)]:
    ll(nme + " << kappa^(1/10) omega", A, Q(1, 10) + om)

print("--- sharp plateau")
dA = -Y - RT * (1 + e) * (1 + e / 4)
ll("lower bound of pi-|y|: Y^-1 (b/kappa)^-(1+eps)(1+eps/4) >> kappa^(1/3-18 eps)", Q(1, 3) - 18 * e, dA)
ll("b << kappa^(1/3-18 eps)", b, Q(1, 3) - 18 * e)
ll("rho Y << b", rho + Y, b)
for nme, A in [("kappa/b", kap - b), ("kappa^(3/5)", Q(3, 5)), ("b", b), ("b Y0^2 rho^-3", 3 * b - 3 * rho), ("kappa/Y", kap - Y)]:
    ll(nme + " << omega", A, om)
ll("(iii) b Y0^2 Y^-3 << kappa b / Y / kappa", 3 * b - 3 * Y, b - Y)
ll("(iii) omega << b/Y", om, b - Y)

print("--- the front: identities for the sizes")
Sig = 2 * e + b + rho + 2          # Sigma(T)
idents = [
    ("rho Y^3 (kappa omega)^2/(kappa b) = kappa^(9 eps) b rho kappa^2", rho + 3 * Y + 2 * (1 + om) - 1 - b, 9 * e + b + rho + 2),
    ("kappa^-eps omega^2 rho b kappa Y = kappa^(10 eps) b rho kappa^2", -e + 2 * om + rho + b + 1 + Y, 10 * e + b + rho + 2),
    ("kappa^-eps omega^2 rho b h^2 = kappa^(11 eps) b rho kappa^2 R(T)/R(t)^2 (h = kappa R(T)/R(t))", -e + 2 * om + rho + b + 2 * (1 + RT), 11 * e + b + rho + 2 + RT),
    ("rho kappa Y0^2 Y^-4 = kappa^(8/15-16 eps)", rho + 1 + 2 * Y0 - 4 * Y, Q(8, 15) - 16 * e),
]
for nme, A, B in idents:
    ok = sp.expand(A - B) == 0
    bad += (not ok)
    print(("ok  " if ok else "BAD ") + nme)
ll("rho kappa Y0^2 Y^-4 << kappa^(1/5)", rho + 1 + 2 * Y0 - 4 * Y, Q(1, 5))
ll("kappa Y << Y0^2", kap + Y, 2 * Y0)
ll("kappa Y^2 << b Y0^2", kap + 2 * Y, 3 * b)
ll("alpha_0: b Y0^2 rho/(kappa^(2 eps) b rho kappa^2) << kappa^-2", 2 * Y0 - 2 * e - 2, sp.Integer(-2))
ll("R(T)^(1/2) << Y^(-7/2)", RT / 2, -Q(7, 2) * Y)

print("--- the two bad modes (interval bounds, exact)")
nu_lo, nu_hi = Q(3867, 10000), Q(3868, 10000)
sq = lambda lo, hi, n: lo ** 2 < n < hi ** 2
# nu = 5/sqrt(13) - 1, l_N = 1 - sqrt5/3, l_1 = 1 - sqrt10/4, l_3 = 1 - 5 sqrt2/12
t = [
    ("nu", (1 + nu_lo) ** 2 * 13 < 25 < (1 + nu_hi) ** 2 * 13),
    ("l_N in (0.2546, 0.2547)", (3 * (1 - Q(2547, 10000))) ** 2 < 5 < (3 * (1 - Q(2546, 10000))) ** 2),
    ("l_1 in (0.2094, 0.2095)", (4 * (1 - Q(2095, 10000))) ** 2 < 10 < (4 * (1 - Q(2094, 10000))) ** 2),
    ("l_3 in (0.4107, 0.4108)", (12 * (1 - Q(4108, 10000))) ** 2 < 50 < (12 * (1 - Q(4107, 10000))) ** 2),
    ("3 l_N/nu < 2", 3 * Q(2547, 10000) / nu_lo < 2),
    ("3 + l_3 + 9 l_1 < 5.2964", 3 + Q(4108, 10000) + 9 * Q(2095, 10000) < Q(52964, 10000)),
    ("5.2964*nu/64 < 0.179^2", Q(52964, 10000) * nu_hi / 64 < Q(179, 1000) ** 2),
]
for nme, ok in t:
    ok = bool(ok)
    bad += (not ok)
    print(("ok  " if ok else "BAD ") + nme)

print("failures:", bad)
