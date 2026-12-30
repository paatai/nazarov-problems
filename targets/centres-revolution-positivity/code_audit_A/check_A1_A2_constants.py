# Curated by Paata Ivanisvili
# Hostile audit A: all numerical constants in the proofs of Theorems 1 and 2 (N121), in ball arithmetic (python-flint).
# (1) the formulas for e(beta), d = 3, 4, against the definition (numerical double integral, mpmath)
# (2) M'(0), k, max M, S(h), (1-n/R1)J(...) with certain comparisons
# (3) the integral I of the case d = 2
# (4) Theorem 2: alpha_0, C, the signs used in the text
from flint import arb, ctx
import mpmath as mp
ctx.prec = 120
pi = arb.pi()
F = lambda s: arb(s)


def show(name, x): print(f"  {name:58s} {x.str(12)}")


print("(1) e(beta): closed form against the definition")
mp.mp.dps = 25
Phi = lambda x: (1 + mp.erf(x / mp.sqrt(2))) / 2
ph = lambda x: mp.exp(-x * x / 2) / mp.sqrt(2 * mp.pi)


def e_def(beta, d):
    n = d - 1                      # rho = |G'|, G' standard Gaussian in R^n
    dens = lambda r: r ** (n - 1) * mp.exp(-r * r / 2) / (2 ** (mp.mpf(n) / 2 - 1) * mp.gamma(mp.mpf(n) / 2))
    kap = mp.sqrt(2 * mp.pi) * (mp.mpf(1) / 2 - mp.mpf(1) / (d + 1))
    pos = lambda a: a * Phi(a) + ph(a)             # E(t+a)^+
    return mp.quad(lambda r: dens(r) * (Phi(r * beta) - mp.mpf(1) / 2 - kap * (pos(r * beta) - pos(0))), [0, 1, 3, 6, 12, 20])


def e_closed(b, d):
    q = mp.sqrt(1 + b * b)
    if d == 3: return b / 2 * (1 / q - mp.pi / 4 - mp.atan(b) / 2)
    return (mp.atan(b) + b / q ** 2) / mp.pi - mp.mpf(3) / 5 * (b + q - mp.mpf(1) / 2 - 1 / (2 * q))


worst = 0
for d in (3, 4):
    for b in (-7, -2, -0.6, -0.1, 0.05, 0.3, 1, 2.5, 9):
        worst = max(worst, abs(e_def(mp.mpf(b), d) - e_closed(mp.mpf(b), d)))
print("  largest difference on 18 points:", mp.nstr(worst, 5))


def e(b, d):
    q = (1 + b * b).sqrt()
    if d == 3: return b / 2 * (1 / q - pi / 4 - b.atan() / 2)
    return (b.atan() + b / (1 + b * b)) / pi - F(3) / 5 * (b + q - F(1) / 2 - 1 / (2 * q))


def de(b, d):
    q = (1 + b * b).sqrt()
    if d == 3: return (1 / q - pi / 4 - b.atan() / 2) / 2 + b / 2 * (-b / q ** 3 - 1 / (2 * (1 + b * b)))
    # (atan b + b/(1+b^2))' = 2/(1+b^2)^2
    return 2 / (1 + b * b) ** 2 / pi - F(3) / 5 * (1 + b / q + b / (2 * q ** 3))


def sup_conc(f, df, z1, z2):
    """upper bound of the supremum on [0,oo) of a concave f, if df(z1) > 0 > df(z2)"""
    assert df(z1) > 0 and df(z2) < 0
    return f(z1) + df(z1) * (z2 - z1)


def bisect(df, a, b, n=200):
    """a, b exact dyadic; df(a) > 0 > df(b) certain at the end"""
    for _ in range(n):
        c = (a + b) / 2
        c = c.mid()
        v = df(c)
        if v > 0: a = c
        elif v < 0: b = c
        else: break
        if (b - a) < F(2) ** -60: break
    return a, b


print("(2) constants of the case d = 3, 4")
for d, R1, tau, h0, low, sb in ((3, F(16) / 5, F(11) / 20, F(398) / 10000, "0.00990", "0.2187"), (4, F(6), F(1) / 2, F(19) / 10000, "0.00075", "0.073")):
    n = d - 1
    M = lambda z: e(z / 2, d)
    dM = lambda z: de(z / 2, d) / 2
    kap = (2 * pi).sqrt() * (F(1) / 2 - F(1) / (d + 1))
    Erho = (pi / 2).sqrt() if d == 3 else 2 * (2 / pi).sqrt()
    k = kap * Erho / 2
    print(f" d = {d}")
    show("kappa, sqrt(2/pi)", kap); show("", (2 / pi).sqrt()); assert kap < (2 / pi).sqrt()
    show("k (text: pi/8 resp. 3/5)", k)
    m0 = dM(F(0)); show("M'(0)", m0)
    a, b = bisect(dM, F(0), F(8))
    mx = sup_conc(M, dM, a, b); show("max M", mx); show("   at z =", a)
    J = lambda y: F(d) / (d + 1) * y * (1 - y) ** d
    f = 1 - F(n) / R1
    show("(1-n/R1) J(tau)", f * J(tau)); assert f * J(tau) > mx
    show("(1-n/R1) J(h0)", f * J(h0)); assert f * J(h0) > F(low) > mx
    show("(1-n/R1) J(tau/R1)", f * J(tau / R1)); assert tau / R1 < F(1) / (d + 1)     # J increases up to 1/(d+1)
    assert f * J(tau / R1) > mx
    c = m0 * (R1 - 1) * (1 - h0) / (tau - h0)
    show("slope c = M'(0)(R1-1)(1-h0)/(tau-h0)  (must be < k)", c); assert c < k
    a, b = bisect(lambda z: dM(z) + c, F(0), F(64))
    S = sup_conc(lambda z: M(z) + c * z, lambda z: dM(z) + c, a, b); show("S(h0)", S); show("   at z =", a)
    show("(1-n/R1) J(h0)/h0", f * J(h0) / h0)
    assert S < F(sb) and S < f * J(h0) / h0
    show("M'(0)(R1-1)/tau - k  (must be < 0)", m0 * (R1 - 1) / tau - k); assert m0 * (R1 - 1) / tau - k < 0
print("  all comparisons certain")

print("(3) case d = 2")
I = 1 / (8 * pi) + (pi / 2 - 1) / (6 * pi) + (2 - pi / 2) / 72
show("I (closed form)", I); show("3 I  (must be < 1/3)", 3 * I); assert 3 * I < F(1) / 3
Np = lambda z: 1 / (2 * mp.pi * (1 + z * z / 4)) - z / (24 * mp.sqrt(1 + z * z / 4))
print("   I by quadrature:", mp.nstr(mp.quad(lambda z: (Np(z) + mp.mpf(1) / 12) ** 2, [0, 1, 4, 20, 100, mp.inf]), 12))

print("(4) Theorem 2")
num = lambda a: a.cos() + a / 2 * a.sin()
den = lambda a: 2 + pi - 2 * a + 4 * (a / 2).sin()
dq = lambda a: (-a.sin() / 2 + a / 2 * a.cos()) * den(a) - num(a) * (-2 + 2 * (a / 2).cos())
a, b = bisect(dq, F(0.0), F(1.0))
al = a.union(b); C = num(al) / den(al)
show("alpha_0", al); show("C", C)
# uniqueness of the critical point in (0, pi/2): sign of dq on a grid of boxes (dq(0) = 0 is a boundary point)
N = 20000; bad = 0; lo, hi = F(1) / 64, pi / 2
for i in range(N):
    x = (lo + (hi - lo) * i / N).union(lo + (hi - lo) * (i + 1) / N)
    v = dq(x)
    if not (v > 0 or v < 0): bad += 1
print("  boxes in [1/64, pi/2] where the sign of q' is not certain:", bad, "(they must surround alpha_0)")
assert (al / 2).sin() < C and al.sin() > C
show("a = cos^2(al/2)+2C sin(al/2)", (al / 2).cos() ** 2 + 2 * C * (al / 2).sin()); assert (al / 2).cos() ** 2 + 2 * C * (al / 2).sin() < pi / 2
ph0 = (pi - al) / 2; aa = (al / 2).cos() ** 2 + 2 * C * (al / 2).sin()
show("c in J = 4C + c sin(phi)", (2 * C + ph0 * ph0.sin() + aa * ph0.cos() - 4 * C) / ph0.sin())
# (*): integral of sin(al-t)(sin t - C) over [al/2, al]:  int sin(al-t) sin t = -(1/2)[ (t) cos al ... ]
t = al
I1 = ((al / 2) * (-al.cos()) + (al.sin() - F(0)) / 2) / 2   # int_{al/2}^{al} sin(al-t) sin t dt = 1/2 int (cos(al-2t) - cos al) dt
I2 = 1 - (al / 2).cos()
show("(*)  (must contain 0)", I1 - C * I2)
print("  gamma_2 C, gamma check: thin cone value d=2: pi/12 =", (pi / 12).str(12))
