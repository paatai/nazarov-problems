"""Hostile audit A (literature): compare the inviscid-limit steady Michelson-Sivashinsky slope of
Thual-Frisch-Henon, J. Physique 46 (1985), eqs. (4.9), (4.22),
    u(x) = -(1/pi^2) int_R cot((x - i y)/2) ln coth(|y|/4) dy = -(2/pi^2) int_0^inf ln coth(y/4) sin x / (cosh y - cos x) dy,
(2 pi-periodic, equation u_t + u u_x = Lambda u + nu u_xx, nu -> 0) with the closed form
    -W(x),  W(x) = V(x/(2 pi)) = (2/pi) log cot(x/4),
which solves (1/2) W^2 + Ht W = 1/2 on the 2 pi-circle (u -> -u maps the inviscid stationary MS equation to ours).
Also checks the TFH continuum equilibrium (4.8): nu P int rho(y') coth((y-y')/2) dy' = sign y with rho of (4.9).
"""
from mpmath import mp, mpf, quad, log, cot, coth, sin, cos, cosh, pi, inf

mp.dps = 25


def u_tfh(x):
    f = lambda y: log(coth(y / 4)) * sin(x) / (cosh(y) - cos(x))
    return -(2 / pi ** 2) * quad(f, [0, x / 4, x, 1, 4, inf])


for x in [mpf("0.01"), mpf("0.3"), mpf(1), mpf(2), mpf(3)]:
    w = (2 / pi) * log(cot(x / 4))
    print("x =", mp.nstr(x, 3), " TFH (4.22):", mp.nstr(u_tfh(x), 18), "  -(2/pi) log cot(x/4):", mp.nstr(-w, 18),
          "  TFH asymptotic (1/2pi) ln x:", mp.nstr(log(x) / (2 * pi), 8))


# equilibrium check (4.8) with nu*rho = (1/pi^2) ln coth(|y|/4)
def eq48(y):
    # principal value at s = y by symmetric subtraction: P int_{y-L}^{y+L} coth((y-s)/2) ds = 0;
    # rho decays like exp(-|s|/2), so the tails beyond |s - y| = L = 80 are negligible
    h = lambda s: (log(coth(abs(s) / 4)) - log(coth(abs(y) / 4))) / pi ** 2 * coth((y - s) / 2)
    L = mpf(80)
    return quad(h, sorted([y - L, mpf(0), y, y + L]))


for y in [mpf("0.5"), mpf(2), mpf(-1)]:
    print("y =", y, " (4.8) LHS =", mp.nstr(eq48(y), 12), "  sign y =", 1 if y > 0 else -1)
