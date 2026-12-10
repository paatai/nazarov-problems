"""Hostile audit C: rigorous recomputation of the constants of constructor_C.md (ball arithmetic, python-flint arb).

Every check prints the enclosure and whether the claimed inequality is CERTAIN (arb comparison is True only if it holds
for the whole ball).  "SLIP" marks claimed numbers that are not upper bounds of what they are meant to bound.

Usage: nice -n 10 python3 hc_constants.py > hc_constants_out.txt
"""
from flint import arb, ctx

ctx.prec = 200
pi = arb.pi()
e = arb(1).exp()
r1 = 1 / arb(2).sqrt()
sqrt = lambda x: arb(x).sqrt()
exp = lambda x: arb(x).exp()
log = lambda x: arb(x).log()


def show(name, val, claim, rel="<="):
    claim = arb(claim)
    if rel == "<=":
        ok = val <= claim
    else:
        ok = val >= claim
    tag = "ok" if ok else ("SLIP" if not (val > claim if rel == "<=" else val < claim) else "SLIP (certain)")
    print(f"{name:60s} = {val.str(10, radius=False):>22s}   claim {rel} {claim.str(8, radius=False):>14s}   {tag}")
    return ok


print("=== Section 1 ===")
c0 = 1 / sqrt(2 * e)
show("c0 = (2e)^(-1/2)", c0, "0.42889")
c1 = (arb(3) / 2) ** (arb(3) / 2) * exp(-arb(3) / 2)
show("c1 = (3/2)^(3/2) e^(-3/2)", c1, "0.40992")
m = arb(3)
bnd = 1 / (8 * m) + 1 / (16 * m * m) - log(2 * pi) / 2
show("log c_j bound at m=3: 1/(8m)+1/(16m^2)-log(2pi)/2", bnd, "-0.8703")
show("exp(bound)", exp(bnd), "0.4189")
# direct check c_j < c0 for j = 1..20000 (rigorous for these j; analytic bound covers all j >= 2)
worst = arb(0)
for j in range(1, 20001):
    cj = (arb(j) + arb(1) / 2) ** (arb(j) + arb(1) / 2) * exp(-(arb(j) + arb(1) / 2)) / arb(j + 1).gamma()
    if not (cj < c0):
        print("  c_j >= c0 at j =", j)
    if cj > worst:
        worst = cj
print("  max_{1<=j<=20000} c_j =", worst.str(10), " (< c0 for all j checked)")
C2 = 1 / (2 * sqrt(2 * pi))
C2p = c0 / sqrt(2)
show("C2 = (2 sqrt(2 pi))^(-1)", C2, "0.199471")
show("C2' = c0/sqrt2 = (2 sqrt e)^(-1)", C2p, "0.30327")
show("C2' vs (2 sqrt e)^-1 difference (should be 0)", abs(C2p - 1 / (2 * sqrt(e))), "1e-50")

print("\n=== Section 2 (Theorem 2.2) ===")
g = arb(100)
st2 = 2 * (1 / sqrt(2) + 1 / sqrt(pi) / sqrt(g))
show("Step 2 factor 2(1/sqrt2 + pi^-1/2 g^-1/2), g=100", st2, "1.527")
show("Step 2: factor * C2", st2 * C2, "0.305")
CF100 = 2 * (1 + sqrt(2 / pi) / sqrt(g)) / (2 * sqrt(e))
show("C_F(100) = 2(1+sqrt(2/pi)/10)/(2 sqrt e)", CF100, "0.655")
show("1 + sqrt(2/pi)/10", 1 + sqrt(2 / pi) / 10, "1.0798")
show("limit C_F -> e^(-1/2)", 1 / sqrt(e), "0.6066")

print("\n=== Section 3 ===")
w = 1 + sqrt(5)
mw = w * exp(w / 2 - w * w / 8)
show("max_w w e^{w/2-w^2/8} at w=1+sqrt5", mw, "4.4079")


def Mbar(g):
    g = arb(g)
    ell = 16 / (g * g)
    return exp((g + 2) * ell) * g * g / (32 * sqrt(pi)) * mw


show("Mbar(100)/100^2", Mbar(100) / 10000, "0.0915")
show("e^{(gamma+2) l} at 100: exponent", arb(102) * 16 / arb(10000), "0.1632")


def vstar(g):
    return (1 + r1) * sqrt(g) / 2 - sqrt(2)


def eps_parts(g, t=arb("0.248"), oma=arb("0.2929")):
    g = arb(g)
    v = vstar(g)
    X = g / 4 - 1 - v
    T1 = oma * v / (exp(X) - 1)
    T2 = exp(-(v * t - oma) ** 2 / (4 * t)) / 2
    return v, X, T1, T2


v, X, T1, T2 = eps_parts(100)
show("v*(100)", v, "7.12", ">=")
show("R*(100) = 24/v*", arb(24) / v, "1.0", ">=")
show("gamma/4-1-v* at 100", X, "0", ">=")
show("0.248 v*(100)", arb("0.248") * v, "0.2929", ">=")
show("1 - r1", 1 - r1, "0.2929")
show("ell=16/gamma^2 at 100", arb(16) / 10000, "0.0016")
for gg, cl in [(100, "51.4"), (200, "6.5"), (400, "0.015"), (1000, "4e-12")]:
    v, X, T1, T2 = eps_parts(gg)
    show(f"eps({gg})", Mbar(gg) * (T1 + T2), cl)
v, X, T1, T2 = eps_parts(100)
print("  eps(100) =", (Mbar(100) * (T1 + T2)).str(8), "  T1 =", T1.str(5), "  T2 =", T2.str(8))

# rigorous sup of eps over [100, 1e4] by interval subdivision (monotone pieces, see audit report):
# Mbar increasing factor g^2, decreasing factor e^{(g+2)16/g^2}; v* increasing; X increasing; T2 decreasing.
import math
gs = [100 * (1 + 0.0005) ** k for k in range(0, 9300)]
gs = [x for x in gs if x <= 10000] + [10000]
sup_ub = arb(0)
arg = None
for g0f, g1f in zip(gs[:-1], gs[1:]):
    g0, g1 = arb(g0f), arb(g1f)
    Mb = exp((g0 + 2) * 16 / (g0 * g0)) * g1 * g1 / (32 * sqrt(pi)) * mw
    v1 = vstar(g1)
    X0 = g0 / 4 - 1 - vstar(g0)  # X is increasing (dX/dg >= 0.207)
    T1u = arb("0.2929") * v1 / (exp(X0) - 1)
    v0 = vstar(g0)
    T2u = exp(-(v0 * arb("0.248") - arb("0.2929")) ** 2 / arb("0.992")) / 2
    ub = Mb * (T1u + T2u)
    if ub > sup_ub:
        sup_ub, arg = ub, g0f
print("  rigorous upper bound of eps on [100,1e4] (subdivision):", sup_ub.str(8), "attained on the cell starting at", arg)
# derivative claims
u = arb(10)
der = 4 / u - (1 + r1) / 2 * 2 * arb("0.248") / arb("0.992") * (arb("0.248") * (1 + r1) / 2 * u - arb("0.248") * sqrt(2) - arb("0.2929"))
show("u-derivative of log(g^2 T2) at u=10 (must be < 0)", der, "0")
show("d/dg (g/4-1-v*) at g=100 (min over g>=100)", arb(1) / 4 - (1 + r1) / 4 / sqrt(100), "0.207", ">=")
show("d/dg log(g^2 v*) at g=100 (max over g>=100)", arb(2) / 100 + (1 + r1) / 4 / sqrt(100) / vstar(100), "0.026")

print("\n=== Section 4 (Lemma 4.5) ===")
for gg in [100, 200, 400, 1000]:
    g = arb(gg)
    CF = 2 * (1 + sqrt(2 / pi) / sqrt(g)) / (2 * sqrt(e))
    v, X, T1, T2 = eps_parts(gg)
    A = 4 * CF * sqrt(g) + Mbar(gg) * (T1 + T2)
    show(f"A({gg})/gamma^(1/2)", A / sqrt(g), "7.76")
show("4 C_F(100)", 4 * CF100, "2.62")
show("51.4/10", arb("5.14"), "5.14")
show("asymptotic 4 e^{-1/2}", 4 / sqrt(e), "2.43")

print("\n=== Section 5 (Theorem 5.1) ===")
show("2 sqrt(7.76)", 2 * sqrt(arb("7.76")), "5.572")
show("(gamma) 64 + 8 sqrt2", 64 + 8 * sqrt(2), "75.4")
show("(delta) 16 + 4 sqrt2 * sqrt2", 16 + 4 * sqrt(2) * sqrt(2), "24")
show("(delta) 4 sqrt2 * 5.572", 4 * sqrt(2) * arb("5.572"), "31.6")
show("(epsilon) e^{1/4}(64 + 8 sqrt2)", exp(arb(1) / 4) * (64 + 8 * sqrt(2)), "96.8")
show("(zeta) 128 sqrt2 + 256 sqrt2 = 384 sqrt2", 384 * sqrt(2), "543.1")
show("(zeta) 384 sqrt2 <= 680", 384 * sqrt(2), "680")
show("(zeta) e^{1/4}(40 + 8.5 sqrt2)", exp(arb(1) / 4) * (40 + arb("8.5") * sqrt(2)), "66.9")
show("(zeta) e^{1/4} 8.5 * 5.572", exp(arb(1) / 4) * arb("8.5") * arb("5.572"), "60.9")
show("H(0)-H(a1) bound gamma*(gamma^-1/2)^2/2", arb(1) / 2, "0.5")
show("640 pi / (2 pi)", arb(320), "320")
show("66.9/(2 pi)", arb("66.9") / (2 * pi), "10.7")
show("60.9/(2 pi)", arb("60.9") / (2 * pi), "9.7")
show("10.7 + 9.7 * (1e8)^(1/4)  vs 320 (max is 2nd for gamma>=1e8)", arb("10.7") + arb("9.7") * 100, "320", ">=")
show("crossover gamma where 10.7+9.7 g^(1/4) = 320", ((arb(320) - arb("10.7")) / arb("9.7")) ** 4, "1.03e6")
# asymptotic constant of Remark 5.2(b)
Aas = 2 * sqrt(4 / sqrt(e))
show("asymptotic (zeta)/(2pi): e^{1/4} 8.5 * 2 sqrt(4 e^{-1/2}) / (2 pi)", exp(arb(1) / 4) * arb("8.5") * Aas / (2 * pi), "5.5")

print("\n=== Section 6 ===")
kap = (1 + r1) / 2
show("(0) 1.5 * (1+r1)/2", arb(3) / 2 * kap, "1.2803", ">=")
show("(0) ratio delta/Delta >= 1.2803/2", arb(3) / 2 * kap / 2, "0.640", ">=")
z = sqrt(2) * exp(-arb(1) / 2) / (2 * sqrt(pi))
show("(2) sqrt2 e^{-1/2}/(2 sqrt pi)", z, "0.2420")
show("(2) * e^{1/2 + 1/100}", z * exp(arb("0.51")), "0.403")
show("(2) sqrt(0.806)", sqrt(arb("0.806")), "0.898")
show("(2) 8 + 8 sqrt2 * 0.898", 8 + 8 * sqrt(2) * arb("0.898"), "18.2")
k3 = exp(arb(1) / 4 + arb(1) / 200) * 4 / sqrt(pi)
show("(3) e^{0.255} * 8/(2 sqrt pi)", k3, "2.912")
show("(3) e^{1/4+1/(2g)} at g=100 is e^0.255", exp(arb(1) / 4 + arb(1) / 200), "1.29047")
show("(3) sqrt(2/e)", sqrt(2 / e), "0.858")
show("(3) sqrt(2/e) + e^{-1/2}", sqrt(2 / e) + 1 / sqrt(e), "1.47")
show("(3) p = (1-r1)/2 > 1/8", (1 - r1) / 2, "0.125", ">=")
show("(4) e'v' <= (1-r1)/2 * 1/8 (times gamma)", (1 - r1) / 2 / 8, "0.0183")
show("(4) 1 - sqrt2/(0.853553*10)", 1 - sqrt(2) / (kap * 10), "0.834", ">=")
show("(4) kappa/gamma/4", kap / 4, "0.2134", ">=")
coef = kap / 4 * arb("0.834") ** 2
show("(4) exponent coefficient kappa e'^2/(4 c) * 0.834^2 c", coef, "0.1485", ">=")
pref = exp(kap / 4 * 2 * arb("0.834")) / 2
show("(4) prefactor (1/2) e^{2*0.834*kappa/(4 gamma)}", pref, "0.714")
show("(4) 7/16 * kappa/gamma", arb(7) / 16 * kap, "0.3734", ">=")
supc = arb("0.714") / (arb("0.1485") * arb("0.3734") * e)
supt = pref / (coef * arb(7) / 16 * kap * e)
show("(4) 0.714 sup x e^{-0.1485*0.3734 x} (as written)", supc, "4.75")
show("(4) same with the correct coefficient 0.148424", supt, "4.75")
show("(4) first term 0.0092 g^2/(e^{0.125 g}-1) at g=100", arb("0.0092") * 10000 / (exp(arb("12.5")) - 1), "0.01")
show("(4) 8 * 2.91226 (F(u) constant)", 8 * k3, "23.3")
show("(4) 8 sqrt2 sqrt(23.3)", 8 * sqrt(2) * sqrt(arb("23.3")), "54.6")
xx = sqrt(arb("2.47")) * exp(-(arb(3) / 2 * kap / 4 - arb(1) / 8))
show("(4) sqrt(1+1.47) e^{-(0.32008-0.125)}", xx, "1.293")
show("(4) 8 + 54.611*1.29308", 8 + 8 * sqrt(2) * sqrt(arb("23.3")) * xx, "78.6")
show("(4) ... still <= 98", 8 + 8 * sqrt(2) * sqrt(arb("23.3")) * xx, "98")
show("(5) 16 + 8 sqrt2 sqrt(51.4)", 16 + 8 * sqrt(2) * sqrt(arb("51.4")), "97.2")
show("6.5: 16 sqrt(0.655)", 16 * sqrt(arb("0.655")), "12.95")
show("6.5: log(2 - r1)/4", log(2 - r1) / 4, "0.064", ">=")
show("6.5: 100^{1/4} e^{-1.6}", sqrt(10) * exp(-arb("1.6")), "0.64")
show("6.5: 8 + 12.95*0.64", 8 + arb("12.95") * arb("0.64"), "16.3")
show("6.4: gamma/4 log 2 at gamma=100 (sup of delta_a)", 25 * log(2), "17.33")
