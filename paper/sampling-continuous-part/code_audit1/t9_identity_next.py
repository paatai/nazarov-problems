# Curated by Paata Ivanisvili
# Next version, Proposition 3.1: independent proof of the identity
#   int_R F S dx = int_{-1}^1 F (cosh c u)/u dx ,  u = sqrt(1-x^2),
# by Fourier transforms: on the band both functions have the transform pi I_0(c sqrt(1-t^2)).
# Also: the integral equation with the kernel sin(c r)/r, r^2 = x^2+y^2-1, for psi, and the
# crossing point of the second bound in (3.7) with the bound 18.34 c^{1/2} e^{-2c}.
from mpmath import mp, mpf, mpc, pi, cosh, sin, cos, sqrt, besseli, quad, linspace, nstr, log, euler, findroot, fsum
from t7_prolate_next import Psi, leg_even

mp.dps = 25
print("identity: int_0^pi cosh(c sin s) cos(c t cos s) ds - pi I_0(c sqrt(1-t^2))")
for c in (mpf('0.7'), mpf(3), mpf(9)):
    for t in (mpf(0), mpf('0.4'), mpf('0.95'), mpf(1)):
        a = quad(lambda s: cosh(c * sin(s)) * cos(c * t * cos(s)), linspace(0, pi, 5))
        print("   c =", nstr(c, 3), " t =", nstr(t, 3), "  difference", nstr(a - pi * besseli(0, c * sqrt(1 - t * t)), 4))

print("kernel K(x,y) = sin(c r)/r: (int K(x,y) psi(y) dy)/psi(x) at several x, and pi lambda_0 psi(0)/psi(1)")


def K(x, y, c):
    r = mp.sqrt(mpc(x * x + y * y - 1))
    return c if abs(r) < mpf(10) ** (-20) else (mp.sin(c * r) / r).real


for c in (mpf(1), mpf(5)):
    P = Psi(c)
    psi = lambda x: fsum(a * b for a, b in zip(P.co, leg_even(x, P.M)))
    mu = sqrt(2) * P.v[0] / psi(mpf(0))
    lam = c * mu ** 2 / (2 * pi)
    vals = [quad(lambda y: K(x, y, c) * psi(y), linspace(-1, 1, 5)) / psi(x) for x in (mpf(0), mpf('0.3'), mpf('0.8'), mpf(1))]
    print("   c =", nstr(c, 3), [nstr(v, 15) for v in vals], "  ", nstr(pi * lam * psi(mpf(0)) / psi(mpf(1)), 15))

cr = findroot(lambda c: (log(4 * c) + euler) / pi - mpf('18.34') / (4 * sqrt(pi)), 400)
print("crossing of the two upper bounds at c about", nstr(cr, 5))
