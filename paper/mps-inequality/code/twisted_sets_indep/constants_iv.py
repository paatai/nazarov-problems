"""Hostile audit C: interval-arithmetic recomputation of the constants of Theorems G and H (constructor_C.md).

rho0 = 8 kM eta + 4 eps + kappa (7 + 2 log 2 + 12 L + 4 L^2),  L = log(1/eps),  kM = 2 + sqrt 2
E_eta = 1/(1 - exp(-eta));  1/c_G = E_eta/(1 - rho0)
Lup = (1/pi)(eps^-2 + 2 log(1/eps) + 2.47);  Ldown' = 0.8420 + 2 kM (sqrt2 kM eta + eps/sqrt2)
C_H = (E_eta + 2 Lup + 2 Ldown')/(1 - rho0)
Also: the inherited numerical constants 0.8420, 2.47 (and E_1(1/2) <= 0.56), the kappa = 0 value 110.3,
and an independent re-derivation of the Step-3 constant from its pieces.
"""
from mpmath import iv, mp, mpf, quad, log, inf, e1, pi, exp, sqrt, findroot, diff

iv.dps = 40
mp.dps = 40


def I(x):
    return iv.mpf(str(x)) if not isinstance(x, iv.mpf) else x


kM = I(2) + iv.sqrt(I(2))


def rho0(kap, eta, eps):
    kap, eta, eps = I(kap), I(eta), I(eps)
    L = iv.log(1 / eps)
    return 8 * kM * eta + 4 * eps + kap * (7 + 2 * iv.log(I(2)) + 12 * L + 4 * L * L)


def E(eta):
    eta = I(eta)
    return 1 / (1 - iv.exp(-eta))


def Lup(eps):
    eps = I(eps)
    return (1 / eps ** 2 + 2 * iv.log(1 / eps) + I('2.47')) / iv.pi


def Ldown(eta, eps):
    eta, eps = I(eta), I(eps)
    return I('0.8420') + 2 * kM * (iv.sqrt(I(2)) * kM * eta + eps / iv.sqrt(I(2)))


def show(name, x):
    lo, hi = mpf(x.a.a), mpf(x.b.b)
    print("  %-34s in [%s, %s]" % (name, mp.nstr(lo, 12), mp.nstr(hi, 12)))


print("Theorem G")
for kap, eta, eps, claim in [("1e-3", "0.0148", "0.0119", "166.9"), ("5e-3", "0.0073", "0.0458", "687")]:
    r = rho0(kap, eta, eps)
    cG_inv = E(eta) / (1 - r)
    print(" kappa=%s eta=%s eps=%s  (side conditions: eps <= e^-1/2: %s, eta <= 1: %s)" %
          (kap, eta, eps, I(eps) < iv.exp(I(-0.5)), I(eta) <= 1))
    show("rho0", r)
    show("E_eta", E(eta))
    show("1/c_G", cG_inv)
    print("  claim 1/c_G <= %s : %s" % (claim, bool(cG_inv.b <= mpf(claim))))

print("Theorem G, kappa = 0 (eps -> 0): maximize (1 - 8 kM eta)/E_eta")
f = lambda t: (1 - 8 * (2 + sqrt(2)) * t) * (1 - exp(-t))
tstar = findroot(lambda t: diff(f, t), mpf('0.018'))
print("  eta* = %s, 1/c = %s" % (mp.nstr(tstar, 8), mp.nstr(1 / f(tstar), 8)))
print("  interval check at eta = 0.01822:", end="")
show("1/c", E("0.01822") / (1 - 8 * kM * I("0.01822")))

print("Theorem H")
for kap, eta, eps, claim in [("1e-3", "0.0079", "0.0845", "583.7"), ("5e-3", "0.0051", "0.0782", "1381.4")]:
    r = rho0(kap, eta, eps)
    CH = (E(eta) + 2 * Lup(eps) + 2 * Ldown(eta, eps)) / (1 - r)
    print(" kappa=%s eta=%s eps=%s" % (kap, eta, eps))
    show("rho0", r)
    show("E_eta", E(eta))
    show("Lup", Lup(eps))
    show("Ldown'", Ldown(eta, eps))
    show("C_H", CH)
    print("  claim C_H <= %s : %s" % (claim, bool(CH.b <= mpf(claim))))

print("Inherited constants")
show("(1/pi)(1 + pi^2/6) [< 0.8420?]", (1 + iv.pi ** 2 / 6) / iv.pi)
show("0.56 + 2(log 1.5 + 0.5 log 3) [<= 2.47?]", I('0.56') + 2 * (iv.log(I('1.5')) + iv.log(I(3)) / 2))
print("  E_1(1/2) = %s  (<= 0.56?)" % mp.nstr(e1(mpf('0.5')), 12))

print("Step 3 pieces (independent re-derivation):")
# x>2y piece: 2 y * int_{2y}^inf log(u/y) u^-2 du = 1 + log 2
v = quad(lambda u: log(u) / u ** 2, [2, inf])
print("  2*int_2^inf log v / v^2 dv = %s ; 1 + log 2 = %s" % (mp.nstr(2 * v, 15), mp.nstr(1 + log(2), 15)))
print("  monotonicity threshold of log(u/y)/u^2: u = sqrt(e) y = %s y < 2y" % mp.nstr(sqrt(mp.e), 8))
print("  total: 2 + (1 + 2 log 2) + (4L + 4L^2) + (8L + 4) = 7 + 2 log 2 + 12 L + 4 L^2")
