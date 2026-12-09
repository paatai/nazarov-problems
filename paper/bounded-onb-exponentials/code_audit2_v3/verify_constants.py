"""Independent ball-arithmetic recomputation (python-flint / Arb) of the decimal
constants in Section 7 of main.tex (v3): Theorems E, F, G, Lemma 7.x, Prop. HD3.

Written from the formulas in the paper, without reading code/*.py.
Run: python3 verify_constants.py > verify_constants.txt
"""
from flint import arb, arb_mat, ctx

ctx.prec = 256


def A(x):
    return arb(x)


def show(name, x, digits=12):
    print(f"{name:55s} = {x.str(digits, radius=False)}   (ball: {x.str(digits)})")


def check(label, cond):
    # cond is a Python bool computed from certified arb comparisons
    print(f"[{'OK ' if cond else 'FAIL'}] {label}")
    return cond


pi = arb.pi()
one = A(1)

# ---------------------------------------------------------------- weights
def bL(L):
    return 1 / (1 - 1 / (L * L)).sqrt()


def mM4(L):
    return 2 / (pi * L).sqrt() * (1 - 1 / (L * L)) ** (A(1) / 8)


L1 = A("1.24")
L3 = A(3)
b124 = bL(L1)
b3 = bL(L3)
f124 = mM4(L1)
f3 = mM4(L3)
print("== semicircle weights ==")
show("b_1.24", b124)
show("b_1.24^(1/2)", b124.sqrt())
show("(m M)^(1/4), L=1.24", f124)
show("b_3", b3)
show("(m M)^(1/4), L=3", f3)
check("b_1.24^(1/2) < 1.3005", b124.sqrt() < A("1.3005"))
check("(m_1.24 M_1.24)^(1/4) < 0.888579 ?", f124 < A("0.888579"))
check("(m_1.24 M_1.24)^(1/4) < 0.888580 ?", f124 < A("0.888580"))
check("(m_1.24 M_1.24)^(1/4) < 0.8886", f124 < A("0.8886"))
check("(m_3 M_3)^(1/4) < 0.641949", f3 < A("0.641949"))
print("   decimal string of (m_1.24 M_1.24)^(1/4):", f124.str(15, radius=False))


# ---------------------------------------------------------------- a(delta)
def a_delta(d):
    return 2 / pi * ((1 / (d / 4).tan()).log() + d + (2 * d / (d / 2).sin()).sqrt())


phi0 = (A(1) / 3).acos()
print("\n== Lemma JA / Prop remainders ==")
show("phi_0 = arccos(1/3)", phi0)
for d in ["0.2", "0.36", "0.62", "0.136"]:
    show(f"a({d})", a_delta(A(d)))
show("b_3 (1 + a(0.2))", b3 * (1 + a_delta(A("0.2"))))
check("b_3(1+a(0.2)) < 4.6", b3 * (1 + a_delta(A("0.2"))) < A("4.6"))
show("sin(phi0-0.2)", (phi0 - A("0.2")).sin())
check("sin(phi0-0.2) > 4/(3*1.56)", (phi0 - A("0.2")).sin() > A(4) / (3 * A("1.56")))
show("b_3 (1 + a(0.136))  [Sec. 8 'about 4.8']", b3 * (1 + a_delta(A("0.136"))))
# Sec. 8: D/n=1.5, L=3: Lambda = 2.25 n ; need Lambda sin(phi0-delta) >= n+l+1 = 2n (l=n-1)
show("2.25 sin(phi0-0.136)  (needs >= 2 for l=n-1)", A("2.25") * (phi0 - A("0.136")).sin())

# ---------------------------------------------------------------- below switch
print("\n== constants below the switching point (theta = 0.62*1.17) ==")
th = A("0.62") * A("1.17")
show("theta", th)
r = (1 - (1 - th * th).sqrt()) / th
beta = 2 - th * r
cp = 2 / (beta * beta - th * th)
cD = cp * th * th
cpp = (2 + cp * th * th) * (4 + 2 * cp * th * th) / beta ** 3 / (1 - r * r)
am = cp * th * th + r * cpp * th ** 3 + cp * cp * th ** 4 - 1
show("r", r)
show("beta", beta)
show("beta - theta/r (should be 0)", beta - th / r)
show("c'", cp)
show("c_Delta", cD)
show("2r^2/(1-r^2) (should equal c_Delta)", 2 * r * r / (1 - r * r))
show("c''", cpp)
show("a_-", am)
eta_bar = (1 + am) / 2
show("eta_bar=(1+a_-)/2", eta_bar)
show("lambda_theta=(theta/(2-theta))^2", (th / (2 - th)) ** 2)

# Theorem E, below switch
S1 = r / (1 - r) ** 2
S2 = r * (1 + r) / (1 - r) ** 3
T0 = (1 + cD) * r * (A(4) / 3 * S1 + S2 / 3)
T1 = r / (1 - r) + (A(5) / 4 + cD) * S1 + (1 + cD) / 4 * S2
show("S1", S1)
show("S2", S2)
show("T0 (Thm E)", T0)
show("T1 (Thm E)", T1)
# direct summation check of T0,T1 from the termwise bounds
T0d = A(0)
T1d = A(0)
rp = A(1)
for s in range(1, 3000):
    rp = rp * r
    T0d += (1 + A(s + 1) / 3) * rp * r * s * (1 + cD)
    T1d += (1 + A(s) / 4) * rp * (1 + s * (1 + cD))
show("T0 by direct summation (s<3000)", T0d)
show("T1 by direct summation (s<3000)", T1d)
BV_E = b124 * ((1 + T0) ** 2 + (1 + T1) ** 2).sqrt()
show("B_V (Thm E, below)", BV_E)
CE_below = BV_E * f124
show("C (Thm E, below) = B_V (mM)^(1/4)", CE_below)
check("C(Thm E below) < 8.8733", CE_below < A("8.8733"))
check("C(Thm E below) < 8.88", CE_below < A("8.88"))
check("9.985932*0.888579 < 8.8733 (paper's arithmetic)", A("9.985932") * A("0.888579") < A("8.8733"))

# Theorem E, above switch
print("\n== Theorem E above the switching point ==")
v = 1 / A("1.755")
v3 = v
Q0 = 1 - v * v
a11 = 1 / Q0
a12 = v3 / Q0
a22 = v3 * v3 / Q0 + 4
tr = a11 + a22
det = a11 * a22 - a12 * a12
lmax = (tr + (tr * tr - 4 * det).sqrt()) / 2
show("lambda_max(A) at v=v3=1/1.755", lmax)
X2 = A(8) / (3 * pi) * v ** 3 * lmax
show("||X||^2 bound = 8/(3pi) v^3 lambda_max", X2)
show("lambda_min(G) >= 1 - ||X||^2", 1 - X2)
check("||X||^2 <= 0.738329", X2 <= A("0.738329"))
check("lambda_max(A) <= 4.701780", lmax <= A("4.701780"))
lhs = A(4) / (3 * A("1.755"))
rhs = (phi0 - A("0.36")).sin()
show("4/(3*1.755)", lhs)
show("sin(phi0-0.36)", rhs)
check("4/(3*1.755) < sin(phi0-0.36)", lhs < rhs)
s036 = b3 * (1 + a_delta(A("0.36")))
show("b_3(1+a(0.36))", s036)
check("b_3(1+a(0.36)) <= 4.281983", s036 <= A("4.281983"))
BV_Ea = A(2).sqrt() * s036 / (1 - X2).sqrt()
show("B_V (Thm E above) = sqrt2 * s / sqrt(lambda)", BV_Ea)
CE_above = BV_Ea * f3
show("C (Thm E above)", CE_above)
check("C(Thm E above) < 7.5995", CE_above < A("7.5995"))
check("(9/8)^(1/4) < 7.5995", A(9) / 8 < A("7.5995") ** 4)
# also with the paper's rounded values
check("sqrt2*4.281983/sqrt(0.261671) <= 11.838098", A(2).sqrt() * A("4.281983") / A("0.261671").sqrt() <= A("11.838098"))
check("11.838098*0.641949 < 7.5995", A("11.838098") * A("0.641949") < A("7.5995"))
# Sum nu^2 <= (n+1)^3/3 for n>=1 (check identity margin symbolic: n(n+1)(2n+1)/6 <= (n+1)^3/3)
ok = all(n * (n + 1) * (2 * n + 1) * 3 <= 6 * (n + 1) ** 3 for n in range(1, 10000))
check("sum_{nu<=n} nu^2 <= (n+1)^3/3 for n<1e4 (and algebraically: n(2n+1)<=2(n+1)^2)", ok)

# ---------------------------------------------------------------- Prop HD3
print("\n== Proposition HD3 (m=3, theta=0.7254) ==")
def lbar(j, s):
    p = A(1)
    for l in range(3):
        if l != j:
            p = p * (1 + cD) * (s - l) / abs(j - l)
    return p

pis = [2, 1, 2]
Ts = []
for i in range(3):
    tot = A(0)
    S = 4000
    for s in range(3, S):
        g = (1 + A(s - i) / 3) * r ** (s - i)
        br = lbar(i, s) + (lbar(1, s) + 2 * lbar(2, s) + s) / (pis[i] * (1 - eta_bar))
        tot += g * br
    # tail bound: term(s) <= P(s) r^(s-i) with P cubic; for s >= S, term(s+1)/term(s) <= r*(1+1/S)^3*(1+1/(S))
    last = (1 + A(S - i) / 3) * r ** (S - i) * (lbar(i, S) + (lbar(1, S) + 2 * lbar(2, S) + S) / (pis[i] * (1 - eta_bar)))
    q = r * (1 + A(1) / S) ** 4
    tail = last / (1 - q)
    tot = tot + arb(0, tail.upper())
    Ts.append(tot)
    show(f"T_{i} bound (Prop HD3)", tot)
check("T_0 <= 21.976", Ts[0] <= A("21.976"))
check("T_1 <= 91.913", Ts[1] <= A("91.913"))
check("T_2 <= 96.472", Ts[2] <= A("96.472"))
BV_G = b124 * sum(((1 + T) ** 2 for T in Ts), A(0)).sqrt()
show("B_V (Thm G below)", BV_G)
show("C (Thm G below)", BV_G * f124)
check("B_V <= 231.03", BV_G <= A("231.03"))
check("C (Thm G below) <= 205.29", BV_G * f124 <= A("205.29"))

# ---------------------------------------------------------------- Theorem F, eps=1/2
print("\n== Theorem F, eps = 1/2 ==")
eps = A(1) / 2
sphi0 = 2 * A(2).sqrt() / 3
s_star = sphi0 / (1 + eps)
delta = phi0 - s_star.asin()
s1 = (1 + s_star) / 2
s2 = (1 + s1) / 2
k1 = (1 - s1 * s1).sqrt()
Om = 2 * (pi - 2 * s1.asin())
show("s_*", s_star)
show("delta", delta)
show("a(delta)", a_delta(delta))
show("s1", s1)
show("s2", s2)
show("kappa_1", k1)
show("|Omega|", Om)
phi2 = s2.asin()


def Icos(k):
    if k == 0:
        return pi - 2 * phi2
    return ((k * (pi - phi2)).sin() - (k * phi2).sin()) / k


def gram(m):
    M = arb_mat(m, m)
    for j in range(m):
        for l in range(m):
            M[j, l] = (Icos(j - l) - Icos(j + l + 2)) / pi
    return M


def is_pd(M):
    # Sylvester: all leading principal minors > 0 (certified)
    m = M.nrows()
    for k in range(1, m + 1):
        sub = arb_mat(k, k)
        for a_ in range(k):
            for b_ in range(k):
                sub[a_, b_] = M[a_, b_]
        if not (sub.det() > 0):
            return False
    return True


def shifted(M, a_):
    m = M.nrows()
    N = arb_mat(m, m)
    for i in range(m):
        for j in range(m):
            N[i, j] = M[i, j] - (a_ if i == j else 0)
    return N


def alpha_bracket(m, lo, hi, iters=60):
    M = gram(m)
    lo = A(lo)
    hi = A(hi)
    assert is_pd(shifted(M, lo)), "lo not certified"
    for _ in range(iters):
        mid = (lo + hi) / 2
        mid = A(mid.mid())
        if is_pd(shifted(M, mid)):
            lo = mid
        else:
            hi = mid
    return lo, hi


Kvals = {}
for m in [2, 3, 4]:
    Km = (k1 / (s2 - s1) + m) / (s1 - s_star) + k1 / (s1 - s_star) ** 2
    Kvals[m] = Km
    lo, hi = alpha_bracket(m, "1e-6", "1")
    show(f"K_{m}", Km)
    print(f"   alpha_{m} certified lower bound (Sylvester) = {lo.str(12, radius=False)};  upper (not PD) ~ {hi.str(12, radius=False)}")
    for a_try in {2: ["0.1196", "0.11958"], 3: ["0.01413", "0.014126", "0.0141264"], 4: ["0.001178"]}[m]:
        check(f"alpha_{m} >= {a_try} (Sylvester on M - a I)", is_pd(shifted(gram(m), A(a_try))))
    # n0 with the certified lower bound lo (any n0' >= true n0 is admissible in the proof)
    n0real = 4 * s_star ** 2 * Km ** 2 * Om / (pi * lo ** 2)
    n0 = int(n0real.upper().ceil().unique_fmpz())
    print(f"   n0 real value with alpha_lo = {n0real.str(12, radius=False)}  (ceil -> {n0})")
    if m in (2, 3):
        alt = {2: "0.1196", 3: "0.01413"}[m]
        n0alt = 4 * s_star ** 2 * Km ** 2 * Om / (pi * A(alt) ** 2)
        print(f"   [with the paper's displayed alpha={alt}: n0 = {n0alt.str(10, radius=False)}, (n0+m)^(1/2) = {(n0alt + m).sqrt().str(8, radius=False)}]")
    bigC = f3 * 2 * A(m).sqrt() * b3 * (1 + a_delta(delta)) / lo
    show(f"   C for n>=n0: 0.6419.. * 2 m^(1/2) b3 (1+a(delta))/alpha (m={m})", bigC)
    show(f"   (n0+m)^(1/2) (m={m})", A(n0 + m).sqrt())
    if m == 3:
        check("n0(3,1/2)+3 < 5266^2  [Thm G]", n0 + 3 < 5266 ** 2)
        print(f"   5266^2 = {5266**2}; n0+3 = {n0+3}; margin = {5266**2 - n0 - 3}")
        check("0.641949 * 2 sqrt3 b3 (1+a(delta)) / alpha_lo <= 649.49", f3 * 2 * A(3).sqrt() * b3 * (1 + a_delta(delta)) / lo <= A("649.49"))

# Theorem G: D >= 1.5(n+3)/sqrt2 when D > 1.17(n+1) and n >= 19
print("\n== threshold checks ==")
ok = all(A("1.17") * (n + 1) >= A("1.5") * (n + 3) / A(2).sqrt() for n in range(19, 200))
check("1.17(n+1) >= 1.5(n+3)/sqrt2 for 19<=n<200 (linear in n)", ok)
check("fails at n=18 (so 19 is the threshold)", not (A("1.17") * 19 >= A("1.5") * 21 / A(2).sqrt()))
c1 = A("1.5") / A(2).sqrt()
show("Thm H: slope (1.5/sqrt2)/(1.17-1.5/sqrt2)", c1 / (A("1.17") - c1))
show("Thm H: intercept (1.17)/(1.17-1.5/sqrt2)", A("1.17") / (A("1.17") - c1))
# Section 8 kernel constants
print("\n== Section 8 kernel bound ==")
wa3 = 4 / (3 * pi) * A(5).sqrt() / 3
show("w_a (L=3, a=1/2)", wa3)
show("3N/(2a w_a) /N (L=3)", A(3) / (2 * A("0.5") * wa3))
t = (2 * A("1.081") - 1) / L1
wa124 = 4 / (pi * L1) * (1 - t * t).sqrt()
show("w_a (L=1.24, a=0.081)", wa124)
show("3/(2a w_a) (L=1.24)", A(3) / (2 * A("0.081") * wa124))
check("3/(2*0.5*0.3163) <= 9.49", A(3) / (2 * A("0.5") * A("0.3163")) <= A("9.49"))
check("3/(2*0.081*0.3584) <= 51.7", A(3) / (2 * A("0.081") * A("0.3584")) <= A("51.7"))
check("w_a(L=1.24) > 0.3584", wa124 > A("0.3584"))
check("w_a(L=3) > 0.3163", wa3 > A("0.3163"))
show("b_1.24^2/2", b124 ** 2 / 2)
