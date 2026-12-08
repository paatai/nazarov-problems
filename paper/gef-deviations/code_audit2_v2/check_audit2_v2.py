"""Paper audit 2 (version 2): independent numerical checks for Section 6 of main.tex.

Written from the statements in main.tex, not from code/check_huge.py. Single-threaded; run with `nice -n 10`.
Where check_huge.py tests a hand constant, this script instead evaluates the exact quantity that the constant bounds
(exact P(ii) in Lemma 6.7, exact Theta_0 in Lemma 6.9, the full bound of Lemma 6.9 against Corollary 6.10, the full lower-bound
chain of Theorem 6.4), and recomputes Remark 6.5(c) and Table 2 with a different root finder / optimizer.
"""
import math
import sys

import mpmath as mp
import sympy as sp

mp.mp.dps = 40
FAIL = []


def report(name, ok, detail):
    print(f"[{'ok' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        FAIL.append(name)


def lgam(x):
    return math.lgamma(x)


def log1m_exp_neg(v):
    """log(1 - exp(-e^v)) = log P{|zeta|^2 <= e^v}, stable for very negative v."""
    if v < -30:
        return v + math.log1p(-math.exp(v) / 2)
    return math.log(-math.expm1(-math.exp(v)))


# ---------------------------------------------------------------- Lemma 6.7
# (b): exact log P(E_N) >= log P(i) + log P(iii) + sum_n log(1 - exp(-y_n^2)) >= paper's bound.
def lemma67(N, rho1):
    logy = [-math.log(3 * N) + (N - n) * math.log(rho1) + 0.5 * (lgam(n + 1) - lgam(N + 1)) for n in range(N)]
    ymax = max(logy)
    exact_ii = sum(log1m_exp_neg(2 * ly) for ly in logy)
    hand_ii = sum(2 * ly - math.log(2) for ly in logy)
    p_i = -1.0
    p_iii = sum(math.log1p(-math.exp(-(j + 1) ** 2)) for j in range(1, 60))
    exact = p_i + p_iii + exact_ii
    bound = -N * N * math.log(math.sqrt(N) / rho1) - N * max(0.0, math.log(1 / rho1))
    return ymax, exact, p_i + p_iii + hand_ii, bound


worst_y, worst_gap, cases = -1e9, 1e18, 0
for N in (80, 81, 97, 144, 200, 500, 1000, 3000):
    rho2 = math.sqrt(N / 144)
    for rho1 in (0.01, 0.2, 0.5, 1.0, 1.5, rho2):
        if rho1 > rho2:
            continue
        ymax, exact, hand, bound = lemma67(N, rho1)
        worst_y = max(worst_y, ymax + math.log(3 * N))
        worst_gap = min(worst_gap, min(exact - hand, hand - bound))
        cases += 1
report("Lemma 6.7(b): y_n <= 1/(3N) and exact log P >= sum log(y_n^2/2) + ... >= stated bound", worst_y <= 1e-12 and worst_gap >= 0,
       f"{cases} cases (N from 80 to 3000, rho_1 from 0.01 to sqrt(N/144)); max log(3N y_n) = {worst_y:.3g}, min gap = {worst_gap:.3g}")


# (a): worst-case domination ratio, exact factorials, on circles s in [rho_1, rho_2] (all moduli at their bounds).
def ratio67(N, rho1, s):
    lower = sum(math.exp(-math.log(3 * N) + (N - n) * math.log(rho1) + n * math.log(s) - N * math.log(s)) for n in range(N))
    upper = 0.0
    for j in range(1, 400):
        t = math.log(j + 1) + j * math.log(s) + 0.5 * (lgam(N + 1) - lgam(N + j + 1))
        upper += math.exp(t)
        if t < -60:
            break
    return lower + upper


worst = 0.0
for N in (80, 200, 1000):
    rho2 = math.sqrt(N / 144)
    for rho1 in (0.05, 0.5 * rho2, rho2):
        for k in range(21):
            s = rho1 + (rho2 - rho1) * k / 20
            worst = max(worst, ratio67(N, rho1, s))
report("Lemma 6.7(a): sum_{n != N} |xi_n||e_n(z)| / |e_N(z)| < 1 on rho_1 <= |z| <= rho_2 (worst moduli)", worst < 190 / 363 + 1e-12,
       f"max ratio = {worst:.6f} <= 190/363 = {190 / 363:.6f}")


# ---------------------------------------------------------------- Lemma 6.9: exact Theta_0 <= Theta
def theta0(rho, N, eps):
    L = N / rho ** 2
    b = 4 * N * N * math.log(L)
    qm, qp = (1 - eps) / (1 + eps), (1 + eps) / (1 - eps)
    x = qm * (N / 2 * math.log(L) - N / 2 - 0.5 * math.log(b + N)) - (qp - qm) * (rho ** 2 / 2 + 0.5 * math.log(1 + b + rho ** 2))
    slf = sum(lgam(n + 1) for n in range(N))
    return -2 * N * x + slf - N * (N - 1) * math.log(eps * rho)


def theta(rho, N, eps):
    L = N / rho ** 2
    return (-(0.5 - 2 * eps) * N * N * math.log(L) + N * N * (0.75 + math.log(1 / eps) + 2 * eps)
            + 9.5 * N * math.log(N) + 4.83 * N + 0.25)


worst, cases = -1e18, 0
for rho in (1.0, 1.3, 2.0, 5.0, 17.0):
    for Lr in (math.e, 3.0, 10.0, 100.0, 1e4):
        N = math.ceil(Lr * rho ** 2)
        if N < 2 or N / rho ** 2 < math.e or N > 40000:
            continue
        for eps in (0.5, 0.3, 0.1, 0.01, 0.001):
            worst = max(worst, theta0(rho, N, eps) - theta(rho, N, eps))
            cases += 1
report("Lemma 6.9: Theta_0 (exact sums, exact x) <= Theta", worst <= 0, f"{cases} cases; max(Theta_0 - Theta) = {worst:.4g}")


# ---------------------------------------------------------------- Corollary 6.10 and Remark 6.5(c)
def lhs610(eta, ell):
    return (1 + mp.log(8 / eta)) / ell + mp.mpf("14.33") * mp.e ** (-ell) + mp.mpf("0.95") * mp.e ** (-2 * ell)


logL = {}
for eta in ("0.3", "0.2", "0.1", "0.05", "0.01"):
    e_ = mp.mpf(eta)

    def eq610(ell, e_=e_):
        return lhs610(e_, ell) - 3 * e_ / 4

    logL[eta] = mp.findroot(eq610, (mp.mpf(2), mp.mpf(5000)), solver="anderson")
report("Remark 6.5(c): log L_eta (root of (6.6) with equality)",
       all(abs(float(logL[k]) - v) < 0.05 for k, v in (("0.3", 19.0), ("0.2", 31.3), ("0.1", 71.8), ("0.05", 162.0), ("0.01", 1024.6))),
       ", ".join(f"eta={k}: {float(v):.4f}" for k, v in logL.items()))

def log_lemma69_bound(logN, lg, eps):
    """log(1.582 e^{-4N^2 log L} + e^Theta) for N = e^logN, log L = lg (mpmath, N may be astronomically large)."""
    N = mp.e ** logN
    th = (-(mp.mpf(1) / 2 - 2 * eps) * N ** 2 * lg + N ** 2 * (mp.mpf(3) / 4 + mp.log(1 / eps) + 2 * eps)
          + mp.mpf("9.5") * N * logN + mp.mpf("4.83") * N + mp.mpf(1) / 4)
    first = mp.log(mp.mpf("1.582")) - 4 * N ** 2 * lg
    hi, lo = max(first, th), min(first, th)
    return hi + mp.log1p(mp.e ** (lo - hi)), N


worst, cases = -mp.inf, 0
for eta in ("0.3", "0.1", "0.01"):
    e_ = mp.mpf(eta)
    for mult in (1, mp.mpf("1.5"), 10):
        for rho in (1, 3, 1000):
            lg = logL[eta] + mp.log(mult)  # log L >= log L_eta
            logN = lg + 2 * mp.log(rho)
            total, N = log_lemma69_bound(logN, lg, e_ / 8)
            worst = max(worst, (total + (mp.mpf(1) / 2 - e_) * N ** 2 * lg) / (N ** 2 * lg))
            cases += 1
report("Cor. 6.10: log(1.582 e^{-4N^2 log L} + e^Theta) <= -(1/2 - eta) N^2 log L at L >= L_eta", worst <= 0,
       f"{cases} cases; max of (log bound + (1/2-eta)N^2 log L)/(N^2 log L) = {float(worst):.3g}")

# ---------------------------------------------------------------- Theorem 6.4, lower-bound chain
worst, cases = -mp.inf, 0
for lgL in (mp.e ** 2, 8, 12, 30, 200, 2000):
    lgL = mp.mpf(lgL)
    for rho in (1, 2, 50):
        logN = lgL + 2 * mp.log(rho)
        total, N = log_lemma69_bound(logN, lgL, 1 / lgL)
        claim = N ** 2 * lgL / 2 * (1 - 2 * (mp.log(lgL) + 5) / lgL)
        worst = max(worst, (claim + total) / (N ** 2 * lgL))
        cases += 1
report("Thm 6.4: -log(Lemma 6.9 bound with eps = 1/log L) >= (1/2)N^2 log L (1 - 2(log log L + 5)/log L), L >= e^(e^2)",
       worst <= 0, f"{cases} cases; max normalized excess = {float(worst):.3g}")
ys = [k / 1000 for k in range(0, 501)]
report("Thm 6.4: (1-y)^(-2) <= 1 + 6y on [0, 1/2]", all((1 - y) ** -2 <= 1 + 6 * y + 1e-12 for y in ys), "grid of 501 points")

# ---------------------------------------------------------------- symbolic identities
eta, nu, dl, p = sp.symbols("eta nu delta p", positive=True)
id1 = sp.expand((1 + eta) * (1 - eta / 4) ** 2 - 1 - (eta / 2 - sp.Rational(7, 16) * eta ** 2 + eta ** 3 / 16))
report("Thm 6.1: (1+eta)(1-eta/4)^2 - 1 = eta/2 - 7eta^2/16 + eta^3/16", id1 == 0, f"difference expands to {id1}")
def Zp(q):
    return q ** 2 * (2 * sp.log(q) - 1) / 4

id2 = sp.simplify(sp.expand_log(dl ** 4 * Zp(nu / dl ** 2) - nu ** 2 / 4 * (2 * sp.log(nu) + 4 * sp.log(1 / dl) - 1), force=True))
id3 = sp.simplify(sp.integrate(sp.Symbol("x") * sp.log(sp.Symbol("x")), (sp.Symbol("x"), 0, p)) - Zp(p))
report("Remark 6.6: delta^4 Z_{nu/delta^2} = (nu^2/4)(2 log nu + 4 log(1/delta) - 1); Z_p = int_0^p x log x dx for p >= e",
       id2 == 0 and id3 == 0, f"differences {id2}, {id3}")


# ---------------------------------------------------------------- Table 2
R0 = mp.mpf("1.01")


def low_lim(Q, eps=None):
    L = (Q - mp.mpf(1) / 4) / R0 ** 2
    if eps is None:
        eps = 1 / (2 * mp.log(L) + 2)
    return (1 - 1 / (4 * Q)) ** 2 * ((1 - 4 * eps) * mp.log(L) - mp.mpf(3) / 2 - 2 * mp.log(1 / eps) - 4 * eps) / mp.log(Q)


def up_lim_u(Q, u):  # u = delta^2
    lognu = mp.log(Q + mp.mpf(1) / 4) - 3 * mp.log(1 - u)
    return mp.e ** (2 * lognu - 2 * mp.log(Q)) * (lognu - mp.log(u)) / mp.log(Q)


def up_opt(Q):
    A = mp.log(Q + mp.mpf(1) / 4)

    def stationarity(u):  # (1-u)/u = 6(A - 3 log(1-u) - log u) + 3
        return (1 - u) / u - 6 * (A - 3 * mp.log(1 - u) - mp.log(u)) - 3

    lo, hi = mp.mpf(10) ** -40, mp.mpf(1) / 2  # stationarity(lo) > 0 > stationarity(hi)
    for _ in range(400):
        mid = mp.sqrt(lo * hi)
        lo, hi = (mid, hi) if stationarity(mid) > 0 else (lo, mid)
    u = (lo + hi) / 2
    return up_lim_u(Q, u), mp.sqrt(u)


table = {6: (0.2548, 1.4177), 10: (0.5109, 1.2679), 20: (0.7262, 1.1468), 100: (0.9314, 1.0359), 1000: (0.9911, 1.0046),
         10000: (0.9989, 1.0006)}
okt, rows = True, []
for k, (lo_p, up_p) in table.items():
    Q = mp.mpf(10) ** k
    lo = low_lim(Q)
    # the stated eps is optimal: compare with a scan
    L = (Q - mp.mpf(1) / 4) / R0 ** 2
    eps_star = 1 / (2 * mp.log(L) + 2)
    scan = max(low_lim(Q, eps_star * mp.mpf(f)) for f in (0.5, 0.8, 0.95, 1.05, 1.25, 2))
    up, dbest = up_opt(Q)
    scan_u = min(up_lim_u(Q, (dbest * mp.mpf(f)) ** 2) for f in (0.5, 0.9, 0.99, 1.01, 1.1, 2))
    okk = (abs(float(lo) - lo_p) < 5e-5 and abs(float(up) - up_p) < 5e-5 and scan <= lo and scan_u >= up)
    okt = okt and okk
    rows.append(f"Q=10^{k}: lower {float(lo):.4f}, upper {float(up):.4f}, best delta {float(dbest):.4g}")
lo4 = low_lim(mp.mpf(10) ** 4)
_, d6 = up_opt(mp.mpf(10) ** 6)
_, d10000 = up_opt(mp.mpf(10) ** 10000)
report("Table 2 (independent optimizer) and the text below it", okt and lo4 < 0 and round(float(d6), 3) == 0.093
       and round(float(d10000), 4) == 0.0027, "; ".join(rows) + f"; lower at Q=10^4: {float(lo4):.4f}")


# finite-r evaluation of the actual bounds converges to the Table 2 limits (Q = 10^6)
def finite_upper(Q, delta, r):
    lam = Q * r ** 2
    N = mp.floor((lam + r ** 2 / 4) / (1 - delta ** 2) ** 3) + 1
    assert N >= max(80, 576 * R0 ** 2 * r ** 2)
    val = N ** 2 * mp.log(mp.sqrt(N) / (delta * r)) + N * max(0, mp.log(1 / (delta * r)))
    return val / (lam ** 2 * mp.log(Q) / 2)


def finite_lower(Q, r):
    lam = Q * r ** 2
    N = mp.ceil(lam - r ** 2 / 4)
    rho = R0 * r
    L = N / rho ** 2
    eps = 1 / (2 * mp.log(L) + 2)
    th = (-(mp.mpf(1) / 2 - 2 * eps) * N ** 2 * mp.log(L) + N ** 2 * (mp.mpf(3) / 4 + mp.log(1 / eps) + 2 * eps)
          + mp.mpf("9.5") * N * mp.log(N) + mp.mpf("4.83") * N + mp.mpf(1) / 4)
    tot = mp.log(mp.mpf("1.582") * mp.e ** (-4 * N ** 2 * mp.log(L)) + mp.e ** th)
    return -tot / (lam ** 2 * mp.log(Q) / 2)


Q6 = mp.mpf(10) ** 6
seq_u = [finite_upper(Q6, d6, mp.mpf(10) ** j) for j in (1, 2, 3)]
seq_l = [finite_lower(Q6, mp.mpf(10) ** j) for j in (1, 2, 3)]
report("Table 2: finite-r bounds at Q = 10^6 approach the stated limits", abs(seq_u[-1] - mp.mpf("1.4177")) < 1e-3
       and abs(seq_l[-1] - mp.mpf("0.2548")) < 1e-3,
       "upper at r=10,100,1000: " + ", ".join(f"{float(v):.5f}" for v in seq_u)
       + "; lower: " + ", ".join(f"{float(v):.5f}" for v in seq_l))

# ---------------------------------------------------------------- (6.2), float check to 10^6
s1 = s2 = lf = 0.0
w1 = w2 = -1e300
for N in range(1, 10 ** 6 + 1):
    s1 += N * math.log(N)
    s2 += lf
    lf += math.log(N)
    if N % 997 == 0 or N < 2000:
        b1 = (N + 1) ** 2 / 2 * math.log(N + 1) - (N + 1) ** 2 / 4 + 0.25
        b2 = N * N / 2 * math.log(N) - N * N / 4 + 0.25
        w1 = max(w1, (s1 - b1) / max(1.0, b1))
        w2 = max(w2, (s2 - b2) / max(1.0, b2))
report("(6.2) up to N = 10^6 (relative, float)", w1 < 1e-9 and w2 < 1e-9, f"max rel. excess {w1:.2e}, {w2:.2e} (negative = bound holds)")

print()
print("FAILED: " + ", ".join(FAIL) if FAIL else "ALL AUDIT CHECKS PASSED")
sys.exit(1 if FAIL else 0)
