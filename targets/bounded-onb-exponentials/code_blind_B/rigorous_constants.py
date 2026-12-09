"""Interval-arithmetic evaluation (mpmath.iv, outward rounding) of every constant used in the
proofs of R1-R3 in blind_reconstruction_B.md.  Inverse trigonometric values are never evaluated:
they enter only through explicit rationals whose defining inequalities are checked with iv.sin/iv.cos.
"""
from mpmath import iv, mpf

iv.dps = 40
pi = iv.pi
one = iv.mpf(1)


def I(x):
    return iv.mpf(x)


def sup(x):
    return x.b


def inf(x):
    return x.a


def a_claim(d):  # the bound a(delta) of R2
    d = I(d)
    return (2 / pi) * (iv.log(iv.cot(d / 4)) + d + iv.sqrt(2 * d / iv.sin(d / 2)))


def Nplus(d):  # rigorous upper bound for the semicircle near part
    d = I(d)
    return (1 + d / pi + d * d * iv.exp(d / 2) / 16) / iv.sqrt(1 - d * d / 12)


def a_hat(d):
    d = I(d)
    return (2 / pi) * iv.log(iv.cot(d / 4)) + Nplus(d)


def a_flat(d):  # (2/pi)[log cot(d/4) + 2 + d]
    d = I(d)
    return (2 / pi) * (iv.log(iv.cot(d / 4)) + 2 + d)


def consts(L):
    L = I(L)
    bL = L / iv.sqrt(L * L - 1)
    M = 4 / (pi * L)
    m = M * iv.sqrt(1 - 1 / (L * L))
    return bL, m, M


print("=== R2: near-part inequality N+(d) <= (2/pi)(2+d) on (0, pi/2] (grid check, monotone sandwich) ===")
# N+ is increasing in d; (2/pi)(2+d) increasing.  On [d_i, d_{i+1}]: N+(d) <= N+(d_{i+1}) and RHS >= RHS(d_i).
K = 2000
worst = None
for i in range(K):
    lo = (pi / 2) * i / K
    hi = (pi / 2) * (i + 1) / K
    gap = (2 / pi) * (2 + lo) - Nplus(hi)
    if worst is None or inf(gap) < worst:
        worst = inf(gap)
print("min over grid of RHS(d_i) - N+(d_{i+1}) >=", worst, "(positive => proved)")

print("\n=== R3 numbers ===")
b3, m3, M3 = consts(3)
phi0_cos = one / 3
d02 = I('0.2')
# sin(phi0 - 0.2) = sin(phi0)cos(0.2) - cos(phi0) sin(0.2), sin(phi0) = 2 sqrt(2)/3
s = (2 * iv.sqrt(2) * iv.cos(d02) - iv.sin(d02)) / 3
print("sin(phi0-0.2) in", s, " ; 2.34*sin(phi0-0.2) in", 2.34 * s, "(need >= 2)")
print("a(0.2) in", a_claim(d02))
print("b_3 in", b3, " ; b_3(1+a(0.2)) in", b3 * (1 + a_claim(d02)), "(need < 4.6)")
print("a_hat(0.2) in", a_hat(d02), " ; b_3(1+a_hat(0.2)) in", b3 * (1 + a_hat(d02)))
print("sin(phi0) = 2 sqrt(2)/3 in", 2 * iv.sqrt(2) / 3, " ; 1/b_3 in", 1 / b3)

print("\n=== R1, evanescent regime: L1 = 1.24, D <= 1.17(n+1), kappa = L1*1.17/2 ===")
L1 = I('1.24')
th1 = I('1.17')
bL, mL, ML = consts(L1)
kappa = L1 * th1 / 2
qstar = kappa / (1 + iv.sqrt(1 - kappa * kappa))
fac = (mL * ML) ** (one / 4)
CE_adm = iv.sqrt(ML / mL)
CE = bL * fac / (1 - qstar)
print("b_L1 =", bL, " (m M)^(1/4) =", fac, " (M/m)^(1/2) =", CE_adm)
print("kappa =", kappa, " q* =", qstar)
print("b_L1 (mM)^(1/4) =", bL * fac)
print("C_E = b_L1 (mM)^(1/4)/(1-q*) in", CE)

print("\n=== R1, unresolved regime: L = 3, D > 1.17(n+1), sigma = (n+1)/Lam < sigma0 = 2/(3*1.17) ===")
sigma0 = 2 / (3 * th1)
d0 = I('0.62')
s0 = (2 * iv.sqrt(2) * iv.cos(d0) - iv.sin(d0)) / 3
print("sigma0 =", sigma0, " ; sin(phi0 - 0.62) in", s0, " (need >= sigma0):", inf(s0) >= sup(sigma0))
alpha = I('0.6063')  # claimed upper bound for arcsin(sigma0)
print("sin(0.6063) in", iv.sin(alpha), " >= sigma0 ?", inf(iv.sin(alpha)) >= sup(sigma0))
g = (alpha - sigma0 * iv.sqrt(1 - sigma0 * sigma0)) / 2  # upper bound for g(sigma0) (g' = s^2/sqrt(1-s^2)>0 ... see text)
mass = (8 / pi) * g
rlow = iv.sqrt(1 - mass)
print("g(sigma0) <=", g, " ; (8/pi) g <=", mass, " ; ||r|| >=", rlow)
fac3 = (m3 * M3) ** (one / 4)
adm3 = iv.sqrt(M3 / m3)
for name, aval in [("a(0.62)  [R2 as stated]", a_claim(d0)), ("a_flat(0.62)", a_flat(d0)), ("a_hat(0.62) [sharper]", a_hat(d0))]:
    R = (1 + b3 * aval) / rlow
    CU = fac3 * R
    print(f"{name}: value in {aval};  R <= {R};  C_U in {CU}")
print("(M3/m3)^(1/2) =", adm3, " ; b_3 (m3 M3)^(1/4) =", b3 * fac3)
