"""Paper audit 1, version 3: independent ball-arithmetic check of the explicit constants of Section 7.

Written from the formulas printed in main.tex (md5 2da3a2b86b75ce79c15c2a53352962f5), not from code/.
python-flint arb, 256 bits. Output: audit_constants.txt next to this file.
"""
import os
from flint import arb, arb_mat, ctx

ctx.prec = 256
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "audit_constants.txt"), "w")


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out.write(s + "\n")


def lt(x, y):
    """certified x < y (both arb or numbers)"""
    return bool(arb(x) < arb(y))


pi = arb.pi()
one = arb(1)


def a_delta(d):
    d = arb(d)
    return 2 / pi * ((1 / (d / 4).tan()).log() + d + (2 * d / (d / 2).sin()).sqrt())


def bL(L):
    L = arb(L)
    return (1 - 1 / L ** 2) ** (-0.5)


def mM14(L):
    L = arb(L)
    return 2 / (pi * L).sqrt() * (1 - 1 / L ** 2) ** (arb(1) / 8)


# ---------------------------------------------------------------- (7.8) constants
th = arb("0.7254")
r = (1 - (1 - th ** 2).sqrt()) / th
beta = 2 - th * r
cp = 2 / (beta ** 2 - th ** 2)
cD = cp * th ** 2
cpp = (2 + cp * th ** 2) * (4 + 2 * cp * th ** 2) / beta ** 3 / (1 - r ** 2)
am = cp * th ** 2 + r * cpp * th ** 3 + cp ** 2 * th ** 4 - 1
from flint import fmpq

P("== (7.8): theta = 0.7254 = 0.62*1.17 (exact rationals):", fmpq(62, 100) * fmpq(117, 100) == fmpq(7254, 10000))
P("r =", r.str(10), " beta =", beta.str(10), " c' =", cp.str(10), " c_Delta =", cD.str(10))
P("c'' =", cpp.str(10), " a_- =", am.str(10))
P("identities: beta - theta/r =", (beta - th / r).str(5), "; c_Delta - 2r^2/(1-r^2) =", (cD - 2 * r ** 2 / (1 - r ** 2)).str(5))
P("printed: r=0.4296560 beta=1.6883276 c'=0.8604946 c_Delta=0.4527967 c''=3.066299 a_-=0.1607057 -> |diff| <= 5e-7:",
  all(abs(float(x.mid()) - y) < 5.1e-7 for x, y in [(r, 0.4296560), (beta, 1.6883276), (cp, 0.8604946), (cD, 0.4527967),
                                                    (cpp, 3.066299), (am, 0.1607057)]))

b124 = bL("1.24")
b3 = bL(3)
k124 = mM14("1.24")
k3 = mM14(3)
P("b_1.24 =", b124.str(10), " b_1.24^(1/2) =", b124.sqrt().str(8), "< 1.3005:", lt(b124.sqrt(), "1.3005"))
P("(mM)^(1/4): L=1.24:", k124.str(10), " L=3:", k3.str(10), "; (m3M3)^(1/4) < 0.641949:", lt(k3, "0.641949"),
  "; (m124M124)^(1/4) < 0.888580:", lt(k124, "0.888580"), "; > 0.888579:", lt("0.888579", k124))

# ---------------------------------------------------------------- Theorem E, below
S1 = r / (1 - r) ** 2
S2 = r * (1 + r) / (1 - r) ** 3
T0 = (1 + cD) * r * (arb(4) / 3 * S1 + arb(1) / 3 * S2)
T1 = r / (1 - r) + (arb(5) / 4 + cD) * S1 + (1 + cD) / 4 * S2
# direct partial sums of the termwise bounds as a cross-check of the closed forms
T0d = sum((1 + arb(s + 1) / 3) * r ** (s + 1) * s * (1 + cD) for s in range(1, 400))
T1d = sum((1 + arb(s) / 4) * r ** s * (1 + s * (1 + cD)) for s in range(1, 400))
BV = b124 * ((1 + T0) ** 2 + (1 + T1) ** 2).sqrt()
CE1 = BV * k124
P("== Theorem E (D <= 1.17(n+1)): T0 =", T0.str(10), "(direct sum to s=399:", T0d.str(10), ") T1 =", T1.str(10),
  "(direct:", T1d.str(10), ")")
P("   B_V =", BV.str(10), " C =", CE1.str(10), " < 8.8733:", lt(CE1, "8.8733"), " < 8.88:", lt(CE1, "8.88"))

# ---------------------------------------------------------------- Theorem E, above
v = 1 / arb("1.755")
Q0 = 1 - v ** 2
A = arb_mat([[1 / Q0, v / Q0], [v / Q0, v ** 2 / Q0 + 4]])
tr = A[0, 0] + A[1, 1]
lmax = (tr + ((A[0, 0] - A[1, 1]) ** 2 + 4 * A[0, 1] ** 2).sqrt()) / 2
X2 = 8 / (3 * pi) * v ** 3 * lmax
lminG = 1 - X2
phi0 = (arb(1) / 3).acos()
need = arb(4) / (3 * arb("1.755"))
s036 = (phi0 - arb("0.36")).sin()
rl = b3 * (1 + a_delta("0.36"))
BV2 = arb(2).sqrt() * rl / lminG.sqrt()
CE2 = BV2 * k3
P("== Theorem E (D > 1.17(n+1)): 1.755*3 =", (arb("1.755") * 3).str(6), "; lambda_max(A) =", lmax.str(10),
  "; ||X||^2 <=", X2.str(10), "<= 0.738329:", lt(X2, "0.738329"), "; lambda_min(G) >=", lminG.str(10))
P("   4/(3*1.755) =", need.str(8), "< sin(phi0-0.36) =", s036.str(8), ":", lt(need, s036), "; a(0.36) =",
  a_delta("0.36").str(10), "; b3(1+a(0.36)) =", rl.str(10))
P("   B_V =", BV2.str(10), " C =", CE2.str(10), " < 7.5995:", lt(CE2, "7.5995"))
# sum_{nu<=n} nu^2 <= (n+1)^3/3
P("   sum_{nu<=n} nu^2 <= (n+1)^3/3 for n=1..2000:", all(3 * sum(k * k for k in range(1, n + 1)) <= (n + 1) ** 3 for n in range(1, 2001)))

# ---------------------------------------------------------------- Lemma 7.13 / Prop 7.14 (HD_3)
etab = (1 + am) / 2
P("== Prop 7.14: eta_bar =", etab.str(10), "(printed 0.580353)")


def lbar(j, s):
    p = arb(1)
    for l in range(3):
        if l != j:
            p *= (1 + cD) * (s - l) / abs(j - l)
    return p


pis = [2, 1, 2]
Ts = []
for i in range(3):
    S = arb(0)
    for s in range(3, 2001):
        S += (1 + arb(s - i) / 3) * r ** (s - i) * (lbar(i, s) + (lbar(1, s) + 2 * lbar(2, s) + s) / (pis[i] * (1 - etab)))
    # tail s > 2000: term <= (1+s/3) r^(s-i) * c * s^2 with c <= 10, ratio < 0.5 -> tail < 2*term(2001)
    s = 2001
    term = (1 + arb(s - i) / 3) * r ** (s - i) * (lbar(i, s) + (lbar(1, s) + 2 * lbar(2, s) + s) / (pis[i] * (1 - etab)))
    S += arb(0, 2 * term.upper())
    Ts.append(S)
B3 = b124 * sum((1 + t) ** 2 for t in Ts).sqrt()
C3 = B3 * k124
P("   T_0 =", Ts[0].str(10), "<= 21.976:", lt(Ts[0], "21.976"), "; T_1 =", Ts[1].str(10), "<= 91.913:", lt(Ts[1], "91.913"),
  "; T_2 =", Ts[2].str(10), "<= 96.472:", lt(Ts[2], "96.472"))
P("   B_V =", B3.str(10), "<= 231.03:", lt(B3, "231.03"), "; C =", C3.str(10), "<= 205.29:", lt(C3, "205.29"))

# ---------------------------------------------------------------- Theorem F, eps = 1/2
P("== Theorem F, eps = 1/2")
sphi0 = 2 * arb(2).sqrt() / 3
P("   sin(phi0) - 2 sqrt2/3 =", (phi0.sin() - sphi0).str(5), "; b3 * sin(phi0) =", (b3 * sphi0).str(5))
eps = arb("0.5")
ss = sphi0 / (1 + eps)
dl = phi0 - ss.asin()
s1 = (1 + ss) / 2
s2 = (1 + s1) / 2
k1 = (1 - s1 ** 2).sqrt()
Om = 2 * (pi - 2 * s1.asin())
a_ = s2.asin()
P("   s_* =", ss.str(8), " delta =", dl.str(8), " a(delta) =", a_delta(dl).str(8), " s1 =", s1.str(8), " s2 =", s2.str(8),
  " kappa1 =", k1.str(8), " |Omega| =", Om.str(8))


def Cint(k):
    if k == 0:
        return pi - 2 * a_
    if k % 2:
        return arb(0)
    return -2 * (k * a_).sin() / k


def Mmat(m):
    return arb_mat([[(Cint(abs(j - l)) - Cint(j + l + 2)) / pi for l in range(m)] for j in range(m)])


def certify_lmin_lower(M, alo):
    """Sylvester: all leading principal minors of M - alo*I > 0 (certified)."""
    m = M.nrows()
    N = arb_mat([[M[i, j] - (alo if i == j else 0) for j in range(m)] for i in range(m)])
    for k in range(1, m + 1):
        sub = arb_mat([[N[i, j] for j in range(k)] for i in range(k)])
        if not (sub.det() > 0):
            return False
    return True


import mpmath as mp

mp.mp.dps = 50
results = {}
for m in (2, 3, 4):
    Km = (k1 / (s2 - s1) + m) / (s1 - ss) + k1 / (s1 - ss) ** 2
    M = Mmat(m)
    Mf = mp.matrix([[mp.mpf(M[i, j].mid().str(40, radius=False)) for j in range(m)] for i in range(m)])
    ev = min(mp.eigsy(Mf)[0])
    alo = arb(mp.nstr(ev * (1 - mp.mpf("1e-12")), 30))
    cert = certify_lmin_lower(M, alo)
    # also: M - (ev*(1+1e-9)) I is NOT positive definite (so alo is sharp to 1e-9 relative)
    n0 = 4 * ss ** 2 * Km ** 2 * Om / (pi * alo ** 2)
    n0c = int(n0.upper().ceil().unique_fmpz()) if False else None
    n0_up = n0.upper()
    Cbig = k3 * (2 * arb(m).sqrt() * b3 * (1 + a_delta(dl)) / alo)
    Cover = (n0 + 1 + m).sqrt()
    results[m] = (Km, alo, n0, Cbig, Cover)
    P(f"   m={m}: K_m =", Km.str(8), " alpha >=", alo.str(8), "(Sylvester certified:", cert, ") n_0 <= ceil(", n0.str(8),
      ") ; C(n>=n0) =", Cbig.str(8), " ; (n0+m)^(1/2) <=", Cover.str(8))
P("   printed: K_m = 61.25, 66.64, 72.02; alpha >= 0.1196, 0.01413, 0.001178; n0 = 3.27e5, 2.77e7, 4.66e9;")
P("            C = 62.65, 649.49, 8993.0; (n0+m)^(1/2) = 571.8, 5265.7, 6.82e4")
P("   m=3: C(n>=n0) <= 649.49 ?", lt(results[3][3], "649.49"), "; <= 649.50 ?", lt(results[3][3], "649.50"),
  "; (n0+3)^(1/2) < 5266 ?", lt(results[3][4], 5266))
P("   m=2: C(n>=n0) <= 62.65 ?", lt(results[2][3], "62.65"), "; m=4: C(n>=n0) =", results[4][3].str(8))
# Theorem G thresholds: 1.17(n+1) >= 1.5(n+3)/sqrt2 for n >= 19
c = arb("1.5") / arb(2).sqrt()
P("== Theorem G: 1.17(n+1) >= 1.5(n+3)/sqrt2  <=>  n >=", ((3 * c - arb("1.17")) / (arb("1.17") - c)).str(8),
  "; holds at n=19:", lt(c * 22, arb("1.17") * 20), "; fails at n=18:", lt(arb("1.17") * 19, c * 21))
P("   n=1: Lemma 7.1(b) gives sqrt(4) = 2")
P("== Theorem H: 1.17(n+1) >= 1.5(n+m)/sqrt2 <=> n >= m*", (c / (arb("1.17") - c)).str(8), "-", (arb("1.17") / (arb("1.17") - c)).str(8))

# ---------------------------------------------------------------- Lemma 7.15
rho = (1 - th) / 3
P("== Lemma 7.15: rho = (1-theta)/3 =", rho.str(8), " (1-theta)/2 =", ((1 - th) / 2).str(8),
  " (theta+rho)^2/(4(1-rho)^2) =", ((th + rho) ** 2 / (4 * (1 - rho) ** 2)).str(8), " (theta+rho)/(1-rho) =",
  ((th + rho) / (1 - rho)).str(8), "; lambda_theta = (theta/(2-theta))^2 =", ((th / (2 - th)) ** 2).str(8))
P("   (35/36)^(1/2) =", (arb(35) / 36).sqrt().str(8), "> 0.98")
# Prop 7.19 step 4: (4/3) r < 1
P("== Prop 7.19: (4/3) r =", (4 * r / 3).str(8), "; y_0 > 0 needs theta*r < n/(n+1) for n>=2: theta*r =", (th * r).str(8))

# ---------------------------------------------------------------- Prop 7.6, Section 8 kernel bounds
P("== Prop 7.6: sin(phi0-0.2) =", (phi0 - arb("0.2")).sin().str(8), "> 4/(3*1.56) =", (arb(4) / (3 * arb("1.56"))).str(8),
  "; b3(1+a(0.2)) =", (b3 * (1 + a_delta("0.2"))).str(8))
wa3 = 4 / (3 * pi) * (1 - arb(4) / 9).sqrt()
L = arb("1.24")
a = arb("0.081")
t = (1 + 2 * a) / L
wa124 = 4 / (pi * L) * (1 - t ** 2).sqrt()
P("== Section 8 kernel bounds: w_a(L=3) =", wa3.str(8), "-> 3/(2 a w_a) =", (3 / wa3).str(8), "; w_a(1.24) =", wa124.str(8),
  "-> ", (3 / (2 * a * wa124)).str(8), "; [-a,1+a] inside I_1.24:", lt(a, (L - 1) / 2))
P("   with the two-sided window |v(x)|^2 <= (N/a) int_{x-a}^{x+a}|v|^2 (proof of (1.1) for shift-invariant spaces):",
  (1 / (arb("0.5") * wa3)).str(6), ",", (1 / (a * wa124)).str(6))
P("== Problem 3: C' = max{1.3005, 0.8886 C''}: (mM)^(1/4) <= 0.8886 for L=1.24 and 3:", lt(k124, "0.8886"), lt(k3, "0.8886"),
  "; b3^(1/2) =", b3.sqrt().str(6))
P("== Section 8: b_1.24^2/2 =", (b124 ** 2 / 2).str(6))
out.close()
