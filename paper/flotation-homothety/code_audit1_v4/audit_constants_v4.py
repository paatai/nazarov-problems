"""Paper audit 1, version 4: independent interval re-computation of the constants of Section 6.

Written from the formulas printed in main.tex (version 4) only; imports nothing from code/ or targets/.
Interval arithmetic: mpmath.iv (outward rounding), 50 digits.

Differences in method from the scripts in code/:
  * the three suprema in xi_3' are bounded by closed-form expressions (monotonicity in P, |P_1|, |C| and S on the
    box B' = [r_-, r_+] x [-eta_0, eta_0] x I_alpha, where S >= S_- and |C| <= C_+), not by a cell enclosure;
  * the normalisation constants C_M(eta) of eq. (normconst) are evaluated with explicit incomplete Bell polynomials
    for M <= 4 (no recurrence);
  * the thresholds of the proof of Theorem 1.8 are checked as printed: Gamma' <= printed bound, R/r evaluated at
    the printed bound, and each printed number in the chains is compared with an enclosure.
Every check prints OK or FAIL; the script ends with a summary line.
"""
from mpmath import iv, mpf
from fractions import Fraction
import math

iv.dps = 50
I = iv.mpf
checks = []


def up(x):
    return x.b


def lo(x):
    return x.a


def chk(name, ok, detail=""):
    checks.append((name, bool(ok)))
    print(("OK   " if ok else "FAIL ") + name + ("   " + detail if detail else ""))


def le(x, c):
    """interval x is certainly <= c (c a decimal string)"""
    return x.b <= I(c).a


def ge(x, c):
    return x.a >= I(c).b


def s(x, n=10):
    return "[" + iv.nstr(x.a, n) + ", " + iv.nstr(x.b, n) + "]"


def cosh(x):
    e = iv.exp(x)
    return (e + 1 / e) / 2


def sinh(x):
    e = iv.exp(x)
    return (e - 1 / e) / 2


eta0 = I(1) / 100
hp = rp = 1 + eta0
hm = rm = 1 - eta0
Rx = iv.sqrt(hp ** 2 + eta0 ** 2)
Fm = hm ** 2
Fp = hp * Rx
Qm = Fm ** 3 / (rp * hp ** 3)
Qp = Fp ** 3 / (rm * hm ** 3)

# C_* of Lemma 5.6 (quadratic defect) for K in K(h_-, R_x, r_-, r_+); gamma_0 = arccos(h_-/R_x) bracketed
cg = hm / Rx
g_float = math.acos(float(mpf(cg.a)))
ga, gb = I(g_float - 1e-12), I(g_float + 1e-12)
assert iv.cos(ga).a > cg.b and iv.cos(gb).b < cg.a  # cos decreasing: gamma_0 in [ga, gb]
gam0 = I([ga.a, gb.b])
c1 = iv.sin(2 * gam0) / (2 * gam0)
Lphi = Rx ** 2 / (rm * hm)
Cstar = Rx * rp * Lphi ** 2 / (2 * c1 ** 2 * hm ** 4)
chk("C_* <= 0.6069 (Lemma 5.6)", le(Cstar, "0.6069"), s(Cstar))

# C_S of Lemma 5.7 (stability)
sig0 = iv.sqrt((iv.pi ** 2 / 12 - I(11) / 16) / 8)
sig1 = iv.sqrt(I(3) / 8 + 4 * sig0 ** 2)
stot = 4 + 5 * sig0 + sig1
cnl = 6 + 4 * eta0 + eta0 ** 2
CS = stot / (1 - stot * cnl * eta0)
chk("C_S <= 7.8273 (Lemma 5.7)", le(CS, "7.8273"), s(CS))

results = {}
for lam0s, c0s in (("0.4", "0.026"), ("0.5", "0.02173")):
    lam0 = I(lam0s)
    c0 = I(c0s)
    print("=" * 100)
    print("lambda_0 =", lam0s)
    u0 = lam0 * hp
    Cp = u0 + eta0
    Sm = iv.sqrt(1 - Cp ** 2)
    xi0 = 1 / (rm * Sm ** 3)
    xi1 = 1 / (rm ** 2 * Sm ** 3) + eta0 / (rm ** 3 * Sm ** 4) + 3 * Cp / (rm ** 2 * Sm ** 5)
    CE2 = hp ** 2 * xi0 / 2 + hp ** 3 * xi1 / 6
    M4B = 6 * (1 + 4 * u0 ** 2) * (1 - u0 ** 2) ** (-I(7) / 2)
    print("u0", s(u0), "C+", s(Cp), "S-", s(Sm), "xi0", s(xi0), "xi1", s(xi1), "C_E2", s(CE2), "M4B", s(M4B))
    tab1 = {"0.4": ("1.3392", "3.3954", "1.2662", "18.503"), "0.5": ("1.6038", "5.0453", "1.6844", "33.965")}[lam0s]
    chk("Table 1 xi_0, xi_1, C_E2, M_4^B", le(xi0, tab1[0]) and le(xi1, tab1[1]) and le(CE2, tab1[2]) and le(M4B, tab1[3]))

    # Lemma 6.3: w_0
    w0 = (1 / (rm * Sm ** 2) + 1 / (rm * Sm ** 3) + 2 * eta0 / (rm ** 2 * Sm ** 3) + eta0 ** 2 / (rm ** 3 * Sm ** 4)
          + 3 * eta0 * Cp / (rm ** 2 * Sm ** 5))
    w0p = {"0.4": "2.6058", "0.5": "3.0451"}[lam0s]
    chk("Lemma 6.3: w_0 <= " + w0p, le(w0, w0p), s(w0))

    # Lemma 6.4 (E3'): C_E3' = 1/2 lam0 xi0 h+^2 + 2 h+ eta0 xi0 + lam0 h+ xi0 eta0 + 1/2 h+^2 w0 (with printed w0 too)
    def CE3f(w):
        return lam0 * xi0 * hp ** 2 / 2 + 2 * hp * eta0 * xi0 + lam0 * hp * xi0 * eta0 + hp ** 2 * w / 2
    CE3 = CE3f(w0)
    CE3r = CE3f(I(w0p))
    CE3p = {"0.4": "1.6348", "0.5": "2.0027"}[lam0s]
    chk("Lemma 6.4: C_E3' <= " + CE3p + " (exact w0 / printed w0)", le(CE3, CE3p) and le(CE3r, CE3p), s(CE3) + " " + s(CE3r))

    # Lemma 6.4 (E4'): closed-form bounds for the three suprema on B' (alpha in I_alpha: S >= S_-, |C| <= C_+)
    #   |d_P g|  <= 3 eta0/(P^4 S^4) + 6 |C|/(P^3 S^5)            (decreasing in P, S; increasing in |C|)
    #   |d_P1 g|  = 1/(P^3 S^4)
    #   |d_a g|  <= 4 eta0 |C|/(P^3 S^5) + 3/(P^2 S^4) + 15 C^2/(P^2 S^6)
    gP = 3 * eta0 / (rm ** 4 * Sm ** 4) + 6 * Cp / (rm ** 3 * Sm ** 5)
    gP1 = 1 / (rm ** 3 * Sm ** 4)
    ga_ = 4 * eta0 * Cp / (rm ** 3 * Sm ** 5) + 3 / (rm ** 2 * Sm ** 4) + 15 * Cp ** 2 / (rm ** 2 * Sm ** 6)
    xi3p = gP + gP1 + ga_ / Sm
    pr = {"0.4": ("4.2245", "1.5011", "9.2884", "15.9295"), "0.5": ("7.0782", "1.9090", "16.2878", "27.9884")}[lam0s]
    chk("Lemma 6.4: sup|g_P|, sup|g_P1|, sup|g_alpha| <= %s, %s, %s" % pr[:3],
        le(gP, pr[0]) and le(gP1, pr[1]) and le(ga_, pr[2]), s(gP, 8) + " " + s(gP1, 8) + " " + s(ga_, 8))
    chk("Lemma 6.4: xi_3' <= " + pr[3] + " (closed-form bound)", le(xi3p, pr[3]), s(xi3p))
    xi3_from_rounded = I(pr[0]) + I(pr[1]) + I(pr[2]) / Sm
    print("     xi_3' recomputed from the ROUNDED table entries:", s(xi3_from_rounded, 9))

    def CE4f(x):
        return 2 * hp ** 4 * (x / 24 + lam0 * M4B / 48)
    CE4 = CE4f(xi3p)
    CE4_pr = CE4f(I(pr[3]))
    CE4_rr = CE4f(xi3_from_rounded)
    CE4p = {"0.4": "1.7023", "0.5": "3.1634"}[lam0s]
    chk("Lemma 6.4: C_E4' <= " + CE4p + " (with the closed-form bound for xi3')", le(CE4, CE4p), s(CE4, 8))
    print("     record: C_E4' from the printed xi3' = %s: upper end %s (%s); from xi3' recomputed from the rounded"
          " entries: upper end %s (%s)" % (pr[3], iv.nstr(CE4_pr.b, 12), "<= printed" if le(CE4_pr, CE4p) else "> printed " + CE4p,
                                           iv.nstr(CE4_rr.b, 12), "<= printed" if le(CE4_rr, CE4p) else "> printed " + CE4p))
    print("     record: xi3' from the rounded entries %s printed %s" % ("<=" if le(xi3_from_rounded, pr[3]) else ">", pr[3]))

    # Lemma 6.5 (blind) constants
    z3 = 1 / (rm * Sm ** 2) + 2 * eta0 / (rm ** 2 * Sm ** 3) + eta0 ** 2 / (rm ** 3 * Sm ** 4)
    z2 = Cp / (rm * Sm ** 3) + 3 * Cp * eta0 / (rm ** 2 * Sm ** 5)
    z1 = 2 * eta0 / (rm ** 2 * Sm ** 3) + eta0 ** 2 / (rm ** 3 * Sm ** 4) + 3 * Cp * eta0 / (rm ** 2 * Sm ** 5)
    ct3 = hp ** 2 * z3 / 2
    ct2 = hp ** 2 * (lam0 * xi0 + z2) / 2
    ct1 = xi0 * hp * eta0 * (lam0 + 2) + hp ** 2 * z1 / 2
    p3 = 1 / (rm ** 3 * Sm ** 4)
    p2 = 3 * Cp * (1 + rm) / (rm ** 2 * Sm ** 5)
    p1 = 3 / Sm * (1 / Sm ** 4 + 5 * Cp ** 2 / Sm ** 6)
    mB = 3 * (1 - u0 ** 2) ** (-I(5) / 2)
    om4 = hp ** 4 / 12
    et3, et2, et1, et0 = om4 * p3, om4 * p2, om4 * (p3 + p1), om4 * (p2 + Cp * p1 + mB * lam0)
    cmax = max(up(ct3), up(ct2), up(ct1))
    emax = max(up(et3), up(et2), up(et1), up(et0))
    bl = {"0.4": ("0.6357", "0.9770"), "0.5": ("0.8477", "1.7423")}[lam0s]
    print("     c~_3,2,1 =", s(ct3, 8), s(ct2, 8), s(ct1, 8))
    print("     e~_3,2,1,0 =", s(et3, 8), s(et2, 8), s(et1, 8), s(et0, 8))
    chk("Lemma 6.5: max c~_j <= %s, max e~_j <= %s" % bl, cmax <= I(bl[0]).a and emax <= I(bl[1]).a,
        "max c~ = %s, max e~ = %s" % (iv.nstr(cmax, 8), iv.nstr(emax, 8)))

    # Proposition 6.7 chain
    dmax = iv.pi / 2 * CE2 * lam0 ** 2 * eta0 / Fm
    kap3 = ((1 + dmax) ** 3 / (1 - dmax) - 1) / dmax

    def chain(CE3x, CE4x):
        A1 = 6 * (Cstar * CE2 ** 2 * lam0 * eta0 + CE4x)
        E1 = (2 * hp * lam0 ** 3 * CE2 ** 2 * eta0 + hp * Fp * CE3x + 2 * lam0 * Fp * CE2 * eta0) / (Fm ** 2 * rm)
        A2 = Fp ** 2 * (kap3 * iv.pi * CE2 * lam0 / (2 * Fm) + (1 + kap3 * dmax) * E1)
        A3 = (A2 + Qp * A1) / (Qm + Fm)
        A4 = (3 * Fp ** 2 * iv.pi / 2 * CE2 * lam0 + Fp ** 2 * A3) / Qm
        return A1, E1, A2, A3, A4, CS * A4

    names = ["A_1'", "E_1'", "A_2'", "A_3'", "A_4'", "C_A'"]
    tab = {"0.4": ["10.2369", "1.7842", "5.2792", "8.8036", "12.8717", "100.75"],
           "0.5": ["19.0321", "2.1954", "8.0328", "15.4217", "22.3043", "174.59"]}[lam0s]
    # rigorous: the chain evaluated at the constants as DEFINED in Lemma 6.4 (enclosed above in closed form)
    ch = chain(CE3, CE4)
    for n, v, t in zip(names, ch, tab):
        chk("Prop 6.7 (Lemma 6.4 constants as defined): %s <= %s" % (n, t), le(v, t), s(v, 9))
    # record only: the chain evaluated at the PRINTED rounded C_E3', C_E4' (and exact C_*, C_E2)
    chr_ = chain(I(CE3p), I(CE4p))
    print("     record, chain from printed C_E3' = %s, C_E4' = %s:" % (CE3p, CE4p),
          ", ".join("%s %s%s" % (n, iv.nstr(v.b, 9), "" if le(v, t) else " (> printed " + t + ")")
                    for n, v, t in zip(names, chr_, tab)))
    chb = chain(I(cmax), I(emax))
    tabb = {"0.4": ["5.8850", "0.7018", "4.1380", "5.6462", "9.2399", "72.33"],
            "0.5": [None, None, None, None, None, "123.18"]}[lam0s]
    for n, v, t in zip(names, chb, tabb):
        if t is None:
            print("     (Lemma 6.5 constants as defined) %s = %s" % (n, s(v, 9)))
        else:
            chk("Prop 6.7 (Lemma 6.5 constants as defined): %s <= %s" % (n, t), le(v, t), s(v, 9))
    chbr = chain(I(bl[0]), I(bl[1]))
    print("     record, chain from printed C_E3' = %s, C_E4' = %s:" % bl,
          ", ".join("%s %s%s" % (n, iv.nstr(v.b, 9), "" if (t is None or le(v, t)) else " (> printed " + t + ")")
                    for n, v, t in zip(names, chbr, tabb)))
    # Proposition 6.8
    G3 = {"0.4": ["0.000258", "0.00035"], "0.5": ["0.0001244"]}[lam0s]
    CAs = {"0.4": ["100.75", "72.33"], "0.5": ["174.59"]}[lam0s]
    for g, ca in zip(G3, CAs):
        prod = I(ca) * I(g)
        chk("Prop 6.8: %s * %s < c_0' = %s; Gamma_3 lambda_0 < eta_0" % (ca, g, c0s),
            prod.b < c0.a and (I(g) * lam0).b < eta0.a, s(prod, 8))
    if lam0s == "0.5":
        chk("flagged item 4: c_0'/123.18 >= 1.244e-4 (blind C_A' implies the lambda_0 = 1/2 case)",
            (c0 / I("123.18")).a >= I("0.0001244").b, s(c0 / I("123.18"), 6))
    # the delta_max and kappa_3 entries of Table 1
    print("     delta_max", s(dmax, 6), "kappa_3", s(kap3, 6))
    results[lam0s] = dict(c0=c0, lam0=lam0)


# ---------------------------------------------------------------------------------------------------------------
# Normalisation constants C_M(eta) of eq. (normconst), Lemma 5.13, Step 4; explicit Bell polynomials for M <= 4.
def bell(n, k, x):
    # x[1..] ; explicit incomplete Bell polynomials B_{n,k}(x_1, ..., x_{n-k+1}) for n <= 4
    x1, x2, x3, x4 = x[1], x[2], x[3], x[4]
    table = {(0, 0): I(1),
             (1, 1): x1,
             (2, 1): x2, (2, 2): x1 ** 2,
             (3, 1): x3, (3, 2): 3 * x1 * x2, (3, 3): x1 ** 3,
             (4, 1): x4, (4, 2): 4 * x1 * x3 + 3 * x2 ** 2, (4, 3): 6 * x1 ** 2 * x2, (4, 4): x1 ** 4}
    if k == 0:
        return I(1) if n == 0 else I(0)
    return table[(n, k)]


def CM(M, eta, sv):
    eta = I(eta)
    sv = I(sv)
    nu = 3 * eta
    W0 = (cosh(2 * nu) - 1) + sinh(2 * nu)
    Ws = (cosh(2 * nu) - 1) + sinh(2 * nu) * cosh(sv)
    assert Ws.b < 1
    Ma = Ws / (1 + iv.sqrt(1 - Ws))
    Mt = Ws / (1 - Ws)
    Ma0 = W0 / (1 + iv.sqrt(1 - W0))
    Mt0 = W0 / (1 - W0)
    alpha = [1 + Ma0] + [math.factorial(j) * Ma / (sv / 2) ** j for j in range(1, M + 1)]
    x = [None, 1 + Mt0] + [math.factorial(j) * Mt / (sv / 2) ** j for j in range(1, M + 1)]
    while len(x) < 5:
        x.append(I(0))
    beta = None
    for k in range(0, M + 1):
        col = sum((bell(n, k, x) for n in range(k, M + 1)), I(0))
        beta = col if beta is None else iv.mpf([max(beta.a, col.a), max(beta.b, col.b)])
    L = None
    for k in range(0, M + 1):
        col = sum((math.comb(n, k) * alpha[n - k] for n in range(k, M + 1)), I(0))
        L = col if L is None else iv.mpf([max(L.a, col.a), max(L.b, col.b)])
    AM = Ma0 + sum(alpha[1:M + 1], I(0))
    m0 = Ma0 + (1 + Ma0) * eta
    bound = (AM + L * beta * eta + m0) / (1 - m0)
    return bound / eta


print("=" * 100)
for M, eta, sv, pr in ((2, "0.01", "1.73", "46.50"), (3, "0.01", "2.284", "122.24"), (2, "1.9e-5", "1.79", "41.384"),
                       (3, "6e-7", "2.48", "102.772"), (4, "0.01", "2.65", "357.5728")):
    c = CM(M, eta, sv)
    chk("Lemma 5.13: C_%d(%s) <= %s (s = %s)" % (M, eta, pr, sv), le(c, pr), s(c, 9))
# monotonicity spot check (the proof is in Step 4 of Lemma 5.13; hostile audit proved it)
for M, sv in ((2, "1.73"), (3, "2.284")):
    vals = [CM(M, e, sv).b for e in ("1e-9", "1e-7", "1e-5", "1e-3", "0.005", "0.01")]
    chk("C_%d(eta) non-decreasing on sample eta in [1e-9, 0.01] (s = %s)" % (M, sv),
        all(vals[i] <= vals[i + 1] for i in range(len(vals) - 1)))

# ---------------------------------------------------------------------------------------------------------------
# Proof of Theorem 1.8: each printed bound, with R/r evaluated at the printed (rounded-up) Gamma' bound.
print("=" * 100)
cases = [
    # name, M, lam0, eps, CM printed, gamma, eta_*, Gamma' printed, lambda-bound printed, form, numbers printed
    ("(a)", 3, "0.4", I(1) / 9, "122.24", "3.3e-6", "0.01", "4.49e-5", "0.34913", "chainA", ("4.0340e-4", "4.0519e-4"), "0.000258"),
    ("(a,dagger)", 3, "0.4", I(1) / 9, "102.772", "5.3e-6", "6e-7", "6.2e-5", "0.34916", "chainA2", ("3.4685e-4",), "0.00035"),
    ("(b)", 2, "0.4", I(1) / 9, "46.50", "1.37e-3", "0.01", "7.87e-4", "0.35017", "chainB", ("6.3705e-2", "6.3749e-2"), None),
    ("(b,dagger)", 2, "0.4", I(1) / 9, "41.384", "1.5e-3", "1.9e-5", "7.9e-4", "0.35018", "chainB2", ("0.025318",), None),
    ("(c,C3)", 3, "0.5", I("0.152"), "122.24", "1.59e-6", "0.01", "2.96e-5", "0.47758", "chainA", ("1.9437e-4", "1.9538e-4"), "0.0001244"),
    ("(c,C2)", 2, "0.5", I("0.152"), "46.50", "1.14e-3", "0.01", "1.23e-3", "0.47988", "chainB", ("5.3010e-2", "5.3091e-2"), None),
]
for name, M, lam0s, eps, CMs, gs, etas, Gps, lbs, form, nums, G3s in cases:
    lam0 = I(lam0s)
    c0 = results[lam0s]["c0"]
    CMv, g = I(CMs), I(gs)
    gee = g * eps ** (4 - M)
    ok_eta = gee.b <= I(etas).a and I(etas).b <= I("0.01").b
    Gp = CMv * g * eps ** (4 - M)
    GpB = I(Gps)
    ok_G = Gp.b <= GpB.a and GpB.b <= eta0.a
    Rr = (1 + GpB) / (1 - GpB)       # R/r at the printed upper bound for Gamma'
    lam_b = iv.pi * Rr ** 2 * eps
    ok_l = lam_b.b <= I(lbs).a and I(lbs).b <= lam0.a
    detail = "Gamma'=%s lam-bound=%s" % (s(Gp, 7), s(lam_b, 9))
    exact_ok = Fraction(CMs) * Fraction(gs) <= Fraction(nums[0])   # C_M gamma is an exact decimal product
    if form == "chainA":       # C_3 gamma <= n1 <= n2 <= pi/2 (r/R)^2 Gamma_3
        lhs = CMv * g
        rhs = iv.pi / 2 / Rr ** 2 * I(G3s)
        ok_c = exact_ok and Fraction(nums[0]) <= Fraction(nums[1]) and I(nums[1]).b <= rhs.a
        detail += " C3*gamma=%s rhs=%s" % (s(lhs, 8), s(rhs, 8))
    elif form == "chainA2":    # C_3 gamma 2/pi (R/r)^2 <= n1 < Gamma_3
        lhs = CMv * g * 2 / iv.pi * Rr ** 2
        ok_c = lhs.b <= I(nums[0]).a and I(nums[0]).b < I(G3s).a
        detail += " C3*gamma*2/pi*(R/r)^2=%s" % s(lhs, 8)
    elif form == "chainB":     # C_2 gamma <= n1 <= n2 <= pi^2/4 (r/R)^4 c_0'
        lhs = CMv * g
        rhs = iv.pi ** 2 / 4 / Rr ** 4 * c0
        ok_c = exact_ok and Fraction(nums[0]) <= Fraction(nums[1]) and I(nums[1]).b <= rhs.a
        detail += " C2*gamma=%s rhs=%s" % (s(lhs, 8), s(rhs, 8))
    else:                      # chainB2: C_2 gamma 4/pi^2 (R/r)^4 <= n1 < c_0'
        lhs = CMv * g * 4 / iv.pi ** 2 * Rr ** 4
        ok_c = lhs.b <= I(nums[0]).a and I(nums[0]).b < c0.a
        detail += " C2*gamma*4/pi^2*(R/r)^4=%s" % s(lhs, 8)
    chk("Thm 1.8 %s: eta_* admissible, Gamma' bound, lambda bound, closing chain" % name,
        ok_eta and ok_G and ok_l and ok_c, detail)
    # the bounds printed in the paper BEFORE the writer's loosening (STATUS item 3) - for the record
loosened = [("(a,dagger) lambda-bound 0.34915", "6.2e-5", I(1) / 9, "0.34915", "lam"),
            ("(b,dagger) lambda-bound 0.35017", "7.9e-4", I(1) / 9, "0.35017", "lam"),
            ("(c,C2) lambda-bound 0.47987", "1.23e-3", I("0.152"), "0.47987", "lam")]
for nm, Gps, eps, val, _ in loosened:
    Rr = (1 + I(Gps)) / (1 - I(Gps))
    lam_b = iv.pi * Rr ** 2 * eps
    print("     record: old printed %s would %s (enclosure %s)" % (nm, "hold" if lam_b.b <= I(val).a else "FAIL", s(lam_b, 9)))
Rr = (1 + I("7.9e-4")) / (1 - I("7.9e-4"))
v = I("41.384") * I("1.5e-3") * 4 / iv.pi ** 2 * Rr ** 4
print("     record: old printed (b,dagger) 0.025317 would %s (enclosure %s)" % ("hold" if v.b <= I("0.025317").a else "FAIL", s(v, 9)))
Rr = (1 + I("7.87e-4")) / (1 - I("7.87e-4"))
v = iv.pi ** 2 / 4 / Rr ** 4 * I("0.026")
print("     record: old printed (b) middle term 6.3750e-2 would %s (enclosure of rhs %s)" % ("hold" if v.a >= I("6.3750e-2").b else "FAIL", s(v, 9)))
Rr = (1 + I("1.23e-3")) / (1 - I("1.23e-3"))
v = iv.pi ** 2 / 4 / Rr ** 4 * I("0.02173")
print("     record: old printed (c,C2) middle term 5.3094e-2 would %s (enclosure of rhs %s)" % ("hold" if v.a >= I("5.3094e-2").b else "FAIL", s(v, 9)))

# Theorem 1.8 text: the radius in (a) exceeds that in (b) iff 1/2 - D < 3.3e-6/1.37e-3
print("     3.3e-6/1.37e-3 =", iv.nstr(I("3.3e-6") / I("1.37e-3"), 8))

# Proposition 6.6 numbers
v1 = 1 / (2 * I("3.6") * (1 + I(1) / 8 + I(1) / 64 + I(1) / 512))
nk = iv.sqrt(I("0.84")) - I(1) / 4 - 2 + I(16) / 6
v2 = 2 * I("1.3331") / (I("5.6") ** 3 * (1 + I(1) / 12 + I(1) / 144 + I(1) / 1728))
chk("Prop 6.6: 1/(2*3.6*1.14258...) > 0.1215, n_k lower bound > 1.3331, second limit > 0.0139",
    v1.a > I("0.1215").b and nk.a > I("1.3331").b and v2.a > I("0.0139").b, s(v1, 7) + " " + s(nk, 7) + " " + s(v2, 7))
chk("Prop 6.6: 1 + 1/8 + 1/64 + 1/512 <= 1.14258", (1 + I(1) / 8 + I(1) / 64 + I(1) / 512).b <= I("1.14258").a)
# Proposition 6.10(i): 2 sqrt2 * 1.11 < 3.2
chk("Prop 6.10(i): 2*sqrt(2)*1.11 < 3.2", (2 * iv.sqrt(2) * I("1.11")).b < I("3.2").a)
# asymptotic ratio 2(pi^2/6 - 1)/pi^3 and 3/128
print("     2(pi^2/6-1)/pi^3 =", iv.nstr(2 * (iv.pi ** 2 / 6 - 1) / iv.pi ** 3, 8), " 1/pi =", iv.nstr(1 / iv.pi, 8),
      " 3/128 =", iv.nstr(I(3) / 128, 8))

print("=" * 100)
nfail = sum(1 for _, ok in checks if not ok)
print("%d checks, %d failed" % (len(checks), nfail))
