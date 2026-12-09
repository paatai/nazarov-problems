"""Confirmation round, version 3 revision 1: ball-arithmetic (python-flint / Arb, 256 bits)
check of every decimal of Section 7 that the revision changed, from the formulas in main.tex.

New compared with verify_constants.py: alpha is bracketed from both sides (lower bound by
Sylvester's criterion, upper bound by a Rayleigh quotient), so that the integers n_0 printed
by the revision are certified, and the displayed chains with rounded numbers are checked.
Run: python3 confirm_v3r1.py > confirm_v3r1.txt
"""
import mpmath as mp
from flint import arb, arb_mat, ctx

ctx.prec = 256
A = arb
pi = arb.pi()
ok_all = True


def check(label, cond):
    global ok_all
    ok_all &= bool(cond)
    print(f"[{'OK ' if cond else 'FAIL'}] {label}")


def show(name, x, d=15):
    print(f"    {name} = {x.str(d, radius=False)}")


def bL(L):
    return 1 / (1 - 1 / (L * L)).sqrt()


def mM4(L):
    return 2 / (pi * L).sqrt() * (1 - 1 / (L * L)) ** (A(1) / 8)


def a_delta(d):
    return 2 / pi * ((1 / (d / 4).tan()).log() + d + (2 * d / (d / 2).sin()).sqrt())


b124, b3, f124, f3 = bL(A("1.24")), bL(A(3)), mM4(A("1.24")), mM4(A(3))
phi0 = (A(1) / 3).acos()

print("== Section 7.3 constants, theta = 0.7254 ==")
th = A("0.7254")
r = (1 - (1 - th * th).sqrt()) / th
beta = 2 - th * r
cp = 2 / (beta * beta - th * th)
cD = cp * th * th
cpp = (2 + cD) * (4 + 2 * cD) / beta ** 3 / (1 - r * r)
am = cD + r * cpp * th ** 3 + cp * cp * th ** 4 - 1
for nm, x in [("r", r), ("beta", beta), ("c'", cp), ("c_Delta", cD), ("c''", cpp), ("a_-", am)]:
    show(nm, x)
check("theta r^2 - 2r + theta = 0", abs(th * r * r - 2 * r + th) < A("1e-60"))
check("r < 0.4296560", r < A("0.4296560"))
check("beta = 1.6883275...", (beta >= A("1.6883275")) and (beta < A("1.6883276")))
check("c' < 0.8604946", cp < A("0.8604946"))
check("c_Delta < 0.4527967 and 1 + c_Delta < 1.4527967", cD < A("0.4527967"))
check("c'' < 3.066300", cpp < A("3.066300"))
check("a_- < 0.1607058", am < A("0.1607058"))
eta = (1 + am) / 2
show("eta_bar = (1+a_-)/2", eta)
check("eta_bar < 0.580353 (Prop. 7.14)", eta < A("0.580353"))

print("\n== Theorem E, D <= 1.17(n+1) ==")
S1 = r / (1 - r) ** 2
S2 = r * (1 + r) / (1 - r) ** 3
T0 = (1 + cD) * r * (A(4) / 3 * S1 + S2 / 3)
T1 = r / (1 - r) + (A(5) / 4 + cD) * S1 + (1 + cD) / 4 * S2
BV = b124 * ((1 + T0) ** 2 + (1 + T1) ** 2).sqrt()
for nm, x in [("T_0", T0), ("T_1", T1), ("B_V", BV), ("(m_1.24 M_1.24)^(1/4)", f124)]:
    show(nm, x)
check("T_0 < 1.788172", T0 < A("1.788172"))
check("T_1 < 4.204938", T1 < A("4.204938"))
check("B_V < 9.985932", BV < A("9.985932"))
check("(m_1.24 M_1.24)^(1/4) < 0.888580", f124 < A("0.888580"))
check("9.985932 * 0.888580 < 8.8733", A("9.985932") * A("0.888580") < A("8.8733"))
check("b_1.24^(1/2) < 1.3005", b124.sqrt() < A("1.3005"))

print("\n== Theorem E, D > 1.17(n+1) ==")
v = 1 / A("1.755")
Q0 = 1 - v * v
a11, a12, a22 = 1 / Q0, v / Q0, v * v / Q0 + 4
lmax = ((a11 + a22) + ((a11 - a22) ** 2 + 4 * a12 * a12).sqrt()) / 2
X2 = A(8) / (3 * pi) * v ** 3 * lmax
s036 = b3 * (1 + a_delta(A("0.36")))
show("lambda_max(A)", lmax)
show("||X||^2 bound", X2)
show("sin(phi_0 - 0.36)", (phi0 - A("0.36")).sin())
show("b_3(1 + a(0.36))", s036)
check("lambda_max(A) < 4.701780", lmax < A("4.701780"))
check("8/(3 pi) v^3 lambda_max <= 0.738329", X2 <= A("0.738329"))
check("4/(3*1.755) < 0.759735", A(4) / (3 * A("1.755")) < A("0.759735"))
check("0.764947 < sin(phi_0 - 0.36)", A("0.764947") < (phi0 - A("0.36")).sin())
check("b_3(1 + a(0.36)) < 4.281984", s036 < A("4.281984"))
chain = A(2).sqrt() * A("4.281984") / A("0.261671").sqrt()
show("2^(1/2) * 4.281984 * 0.261671^(-1/2)", chain)
check("2^(1/2) * 4.281984 * 0.261671^(-1/2) < 11.83811", chain < A("11.83811"))
check("(m_3 M_3)^(1/4) < 0.641949", f3 < A("0.641949"))
check("11.83811 * 0.641949 < 7.5995", A("11.83811") * A("0.641949") < A("7.5995"))
check("(9/8)^(1/4) < 7.5995", A(9) / 8 < A("7.5995") ** 4)

print("\n== Theorem F, eps = 1/2 ==")
s_star = 2 * A(2).sqrt() / 3 / (1 + A(1) / 2)
delta = phi0 - s_star.asin()
s1 = (1 + s_star) / 2
s2 = (1 + s1) / 2
k1 = (1 - s1 * s1).sqrt()
Om = 2 * (pi - 2 * s1.asin())
phi2 = s2.asin()
show("delta", delta)
show("a(delta)", a_delta(delta))
check("delta = 0.55128...", (delta >= A("0.55128")) and (delta < A("0.55129")))
check("a(delta) < 2.890", a_delta(delta) < A("2.890"))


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
    m = M.nrows()
    for k in range(1, m + 1):
        sub = arb_mat(k, k)
        for i in range(k):
            for j in range(k):
                sub[i, j] = M[i, j]
        if not (sub.det() > 0):
            return False
    return True


def minus(M, a):
    N = arb_mat(M.nrows(), M.nrows())
    for i in range(M.nrows()):
        for j in range(M.nrows()):
            N[i, j] = M[i, j] - (a if i == j else 0)
    return N


def alpha_upper(M):
    mp.mp.dps = 60
    Mm = mp.matrix([[mp.mpf(M[i, j].mid().str(70, radius=False)) for j in range(M.nrows())] for i in range(M.nrows())])
    E, Q = mp.eigsy(Mm)
    k = min(range(M.nrows()), key=lambda i: E[i])
    x = [A(mp.nstr(Q[i, k], 55)) for i in range(M.nrows())]
    num = sum((x[i] * M[i, j] * x[j] for i in range(M.nrows()) for j in range(M.nrows())), A(0))
    return num / sum((xi * xi for xi in x), A(0))


def alpha_lower(M, hi):
    lo = A((hi - A("1e-45")).mid())
    assert is_pd(minus(M, lo)), "lower bound not certified"
    return lo


claims = {2: ("61.252", "0.11958", 326942, "62.65", "571.8"),
          3: ("66.636", "0.014126", 27727047, "649.50", "5265.7"),
          4: ("72.020", "0.001178", 4657117483, "8993.01", "68243.1")}
for m, (Kc, ac, n0c, Cc, Cov) in claims.items():
    print(f"  -- m = {m}")
    Km = (k1 / (s2 - s1) + m) / (s1 - s_star) + k1 / (s1 - s_star) ** 2
    M = gram(m)
    hi = alpha_upper(M)
    lo = alpha_lower(M, A(hi.upper()))
    show("K_m", Km)
    show("alpha lower (Sylvester)", lo)
    show("alpha upper (Rayleigh) ", A(hi.upper()))
    check(f"K_{m} < {Kc}", Km < A(Kc))
    check(f"alpha_{m} >= {ac} (Sylvester on M - a I)", is_pd(minus(M, A(ac))))
    check("alpha bracket [lo, hi] certified, width < 1e-40", (A(hi.upper()) - lo < A("1e-40")) and (lo <= A(hi.upper())))
    cst = 4 * s_star ** 2 * Km ** 2 * Om / pi
    Xhi, Xlo = cst / lo ** 2, cst / A(hi.upper()) ** 2
    show("4 s*^2 K^2 |Omega| / (pi alpha^2), alpha = lo", Xhi)
    show("4 s*^2 K^2 |Omega| / (pi alpha^2), alpha = hi", Xlo)
    fl_hi = int(Xhi.upper().floor().unique_fmpz())
    fl_lo = int(Xlo.lower().floor().unique_fmpz())
    check(f"ceiling certified and n_0 = {n0c}", fl_hi == fl_lo and fl_hi + 1 == n0c)
    Cn = f3 * 2 * A(m).sqrt() * b3 * (1 + a_delta(delta)) / lo
    show("C for n >= n_0 (true (m_3M_3)^(1/4))", Cn)
    Cn2 = A("0.641949") * 2 * A(m).sqrt() * b3 * (1 + a_delta(delta)) / lo
    show("C for n >= n_0 (with 0.641949)", Cn2)
    check(f"C(n >= n_0) <= {Cc}", Cn2 <= A(Cc))
    root = A(n0c + m).sqrt()
    show("(n_0 + m)^(1/2)", root)
    check(f"(n_0 + m)^(1/2) < {Cov} and it is the maximum in (7.12)", root < A(Cov) and root > Cn2 and root > A(9) / 8)
    if m == 3:
        check("Theorem G: (n_0(3,1/2) + 3)^(1/2) < 5266", root < A(5266))

print("\n== Theorem G (unchanged decimals, '=' replaced by '<') ==")


def lbar(j, s):
    p = A(1)
    for l in range(3):
        if l != j:
            p = p * (1 + cD) * (s - l) / abs(j - l)
    return p


Ts = []
for i, pi_i in enumerate([2, 1, 2]):
    tot, S = A(0), 4000
    term = lambda s: (1 + A(s - i) / 3) * r ** (s - i) * (lbar(i, s) + (lbar(1, s) + 2 * lbar(2, s) + s) / (pi_i * (1 - eta)))
    for s in range(3, S):
        tot += term(s)
    tot += arb(0, (term(S) / (1 - r * (1 + A(1) / S) ** 4)).upper())
    Ts.append(tot)
BVG = b124 * sum(((1 + T) ** 2 for T in Ts), A(0)).sqrt()
show("B_V (Theorem G, below)", BVG)
check("B_V < 231.03", BVG < A("231.03"))
check("C = B_V (m M)^(1/4) <= 205.29", BVG * f124 <= A("205.29"))

print("\nALL OK" if ok_all else "\nSOME CHECK FAILED")
