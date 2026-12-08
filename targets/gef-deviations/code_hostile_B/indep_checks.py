"""Hostile audit B (N078): independent numerical checks of constructor_B.md (evidence only).

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 indep_checks.py > indep_out.txt
(A) Lemma U bookkeeping: exact Psi_0 = -2 m x + sum_{n<m} log n! - m(m-1) log(eps rho) versus the closed form Psi, on a grid.
(B) Lemma R(a): worst case (all phases aligned) of sum_{n != m} |xi_n||e_n(z)| / |xi_m e_m(z)| on the boundary of E_m, t in [t1, t2].
(C) Lemma R(b): y_n <= 1/(3m) (exhaustive in n) and exact log P(E_m) >= bound, including extreme t1 = sqrt(m)/12 and tiny t1.
(D) Consistency: exact log P(E_m) with t1 = t2 = rho (a lower bound for P{n(rho) >= m}) <= log of Lemma U's upper bound (best eps).
(E) Krishnapur's lower-bound event for Theorem 3 (arXiv:math/0510588, lines 734-746): the claimed domination fails for |a_m| ~ m.
(F) log L_eta by an independent root finder.
(G) Corollary U': log(1.582 e^{-4 m^2 log L} + e^Psi) <= -(1/2 - eta) m^2 log L for L >= L_eta, eps = eta/8.
(H) Example h = (1-|z|^2)_+^3: limits r -> oo at fixed Q of the explicit bounds, with continuous optimisation in eps and delta.
"""
import math
import mpmath as mp
from scipy.optimize import minimize_scalar, brentq

mp.mp.dps = 30
lg = math.lgamma


def say(*a):
    print(" ".join(str(x) for x in a), flush=True)


# ---------------- (A) Lemma U bookkeeping ----------------
def psi0_exact(m, rho, eps):
    L = m / rho ** 2
    A = (1 + eps) / (1 - eps)
    B = (1 - eps) / (1 + eps)
    Lam = 4 * m * m * math.log(L)
    x = B * (m / 2 * math.log(L) - m / 2 - 0.5 * math.log(Lam + m)) - (A - B) * (rho ** 2 / 2 + 0.5 * math.log(1 + Lam + rho ** 2))
    slogfact = sum(lg(n + 1) for n in range(m))
    return -2 * m * x + slogfact - m * (m - 1) * math.log(eps * rho)


def psi_closed(m, rho, eps):
    L = m / rho ** 2
    return (-(0.5 - 2 * eps) * m * m * math.log(L) + m * m * (0.75 + math.log(1 / eps) + 2 * eps)
            + 9.5 * m * math.log(m) + 4.83 * m + 0.25)


say("(A) Lemma U: max over grid of [Psi_0(exact) - Psi]  (must be <= 0); also the smallest relative slack")
worst = -1e300
worst_case = None
count = 0
for m in [2, 3, 4, 5, 7, 10, 20, 50, 100, 300, 1000, 3000, 10000]:
    rho_max = math.sqrt(m / math.e)
    if rho_max < 1:
        continue
    for frac in [0.0, 0.25, 0.5, 0.75, 1.0]:
        rho = 1 + frac * (rho_max - 1)
        for eps in [0.5, 0.3, 0.1, 0.03, 0.01, 0.001]:
            d = psi0_exact(m, rho, eps) - psi_closed(m, rho, eps)
            count += 1
            if d > worst:
                worst, worst_case = d, (m, round(rho, 4), eps, round(m / rho ** 2, 4))
say("   cases =", count, " max [Psi_0 - Psi] =", round(worst, 4), " at (m, rho, eps, L) =", worst_case)

# ---------------- (B) Lemma R(a) worst-case ratio ----------------
say("(B) Lemma R(a): worst-case ratio (aligned phases) on |z| = t, t in [t1, t2]; proof bound 1/3 + 23/121 = 0.523416")


def ratio_R(m, t1, t):
    low = sum((t1 / t) ** k for k in range(1, m + 1)) / (3 * m)       # sum_{n<m} y_n t^n/sqrt(n!) / (t^m/sqrt(m!))
    tail = 0.0
    lt = math.log(t)
    lmf = lg(m + 1)
    for j in range(1, 4000):
        term = math.log(j + 1) + j * lt + 0.5 * (lmf - lg(m + j + 1))
        v = math.exp(term)
        tail += v
        if v < 1e-18 and j > 5:
            break
    return low, tail, low + tail


overall = 0.0
for m in [80, 100, 144, 500, 1000, 10000]:
    t2 = math.sqrt(m / 144)
    for t1 in sorted(set([t2, t2 / 2, min(1.0, t2), 0.1, 0.01])):
        best = 0.0
        for k in range(0, 41):
            t = t1 + (t2 - t1) * k / 40
            lo, ta, tot = ratio_R(m, t1, t)
            best = max(best, tot)
        overall = max(overall, best)
        say("   m = %6d  t1 = %8.4f  t2 = %8.4f   max_t ratio = %.6f" % (m, t1, t2, best))
say("   overall max =", round(overall, 6), "(<= 0.523416 required; < 1 suffices for Rouche)")

# ---------------- (C) Lemma R(b) ----------------
say("(C) Lemma R(b): max_n log(9 m^2 y_n^2) (must be <= 0) and exact log P(E_m) - bound (must be >= 0)")


def logP_Em(m, t1):
    """exact log P(E_m) = log e^{-1} + sum_{n<m} log(1 - exp(-y_n^2)) + sum_{j>=1} log(1 - exp(-(j+1)^2))."""
    s = -1.0
    lmf = lg(m + 1)
    worst_y = -1e300
    for n in range(m):
        ly2 = 2 * (-math.log(3 * m) + (m - n) * math.log(t1)) + lg(n + 1) - lmf
        worst_y = max(worst_y, ly2 + math.log(9 * m * m))
        y2 = math.exp(ly2)
        s += math.log(-math.expm1(-y2)) if y2 > 1e-300 else ly2
    s += sum(math.log1p(-math.exp(-(j + 1) ** 2)) for j in range(1, 40))
    return s, worst_y


minslack = 1e300
for m in [80, 81, 100, 200, 1000, 5000, 20000]:
    t2max = math.sqrt(m / 144)
    for t1 in sorted(set([t2max, 0.5 * t2max, 1.0 if 1.0 <= t2max else t2max, 0.3, 0.01])):
        lp, wy = logP_Em(m, t1)
        bound = -m * m * math.log(math.sqrt(m) / t1) - m * max(0.0, -math.log(t1))
        minslack = min(minslack, lp - bound)
        say("   m = %6d  t1 = %9.4f   max_n log(9m^2 y_n^2) = %10.3f   exact - bound = %.6g" % (m, t1, wy, lp - bound))
say("   min slack =", minslack)

# ---------------- (D) consistency Lemma R vs Lemma U ----------------
say("(D) Consistency: exact log P(E_m) [t1 = t2 = rho] <= log(Lemma U upper bound, best eps)")


def logU(m, rho):
    L = m / rho ** 2
    best = 1e300
    for k in range(1, 2001):
        eps = 0.5 * k / 2000
        best = min(best, psi_closed(m, rho, eps))
    first = math.log(1.582) - 4 * m * m * math.log(L)
    return max(first, best) + math.log1p(math.exp(-abs(first - best)))


for (m, rho) in [(80, 0.745), (200, 1.0), (1000, 2.0), (5000, 3.0), (20000, 5.0), (20000, 11.785)]:
    if m < max(80, 144 * rho ** 2):
        continue
    lp, _ = logP_Em(m, rho)
    if rho >= 1 and m / rho ** 2 >= math.e:
        u = logU(m, rho)
        say("   m = %6d rho = %7.3f L = %8.2f  exact log P(E_m) = %.6g  <=  log U-bound = %.6g : %s"
            % (m, rho, m / rho ** 2, lp, u, lp <= u))
    else:
        say("   m = %6d rho = %7.3f (rho < 1: Lemma U not applicable)  exact log P(E_m) = %.6g" % (m, rho, lp))

say("(D2) Large L: -log P(E_m) [Lemma R, t1=t2=rho] >= -log P{n(rho)>=m} >= -log(U-bound); ratios to (1/2) m^2 log L")
for (m, rho) in [(10 ** 5, 1.0), (10 ** 6, 1.0), (10 ** 6, 3.0), (3 * 10 ** 6, 1.0)]:
    lp, _ = logP_Em(m, rho)
    u = logU(m, rho)
    L = m / rho ** 2
    D = 0.5 * m * m * math.log(L)
    say("   m = %8d rho = %4.1f L = %.3g:  -log P(E_m)/D = %.5f   -logU/D = %.5f   consistent: %s"
        % (m, rho, L, -lp / D, -u / D, -u <= -lp))
say("(D3) Disc counts, m = p r^2, t1 = t2 = r: -log P(E_m)/r^4 versus Ghosh-Nishry Z_p = (p^2/4)(2 log p - 1) (p >= e)")
for (r, p) in [(10, 150), (10, 300), (20, 150), (5, 1000)]:
    m = math.ceil(p * r * r)
    lp, _ = logP_Em(m, float(r))
    Zp = p * p / 4 * (2 * math.log(p) - 1)
    say("   r = %3d p = %5d m = %8d  -log P(E_m)/r^4 = %.6g   Z_p = %.6g   ratio = %.5f" % (r, p, m, -lp / r ** 4, Zp, -lp / r ** 4 / Zp))

# ---------------- (E) Krishnapur's lower-bound slip ----------------
say("(E) Krishnapur Thm 3 lower bound: with |a_m| = m, need gamma r^alpha + Tail <= m, Tail = sum_{n>m} n r^{n-m} sqrt(m!/n!)")
for (r, al, ga) in [(10, 3.0, 1.0), (20, 3.0, 1.0), (10, 2.5, 1.0), (30, 2.5, 0.5), (50, 3.0, 2.0), (100, 2.2, 1.0)]:
    m = math.ceil(r * r + ga * r ** al)
    tail = 0.0
    lmf = lg(m + 1)
    for n in range(m + 1, m + 20000):
        v = math.exp(math.log(n) + (n - m) * math.log(r) + 0.5 * (lmf - lg(n + 1)))
        tail += v
        if v < 1e-15 * tail:
            break
    lhs = ga * r ** al + tail
    say("   r = %4d alpha = %.1f gamma = %.1f  m = %9d  gamma r^alpha = %.6g  Tail = %.6g (r sqrt(m) = %.6g)  "
        "(gamma r^alpha + Tail)/m = %.5f  [> 1 means the claimed domination fails]"
        % (r, al, ga, m, ga * r ** al, tail, r * math.sqrt(m), lhs / m))

# ---------------- (F) L_eta ----------------
say("(F) log L_eta (independent root finder): least ell = log L >= 1 with (1+log(8/eta))/ell + 14.33 e^{-ell} + 0.95 e^{-2 ell} <= 3 eta/4")
for eta in [0.3, 0.2, 0.1, 0.05, 0.01]:
    f = lambda ell: (1 + math.log(8 / eta)) / ell + 14.33 * math.exp(-ell) + 0.95 * math.exp(-2 * ell) - 0.75 * eta
    ell = brentq(f, 1.0, 1e7, xtol=1e-12)
    say("   eta = %.2f  log L_eta = %.4f   (closed-form leading term (1+log(8/eta))/(3 eta/4) = %.4f)"
        % (eta, ell, (1 + math.log(8 / eta)) / (0.75 * eta)))

# ---------------- (G) Corollary U' ----------------
say("(G) Corollary U': slack = -(1/2-eta) m^2 log L - log(1.582 e^{-4 m^2 log L} + e^Psi(eps=eta/8))  (must be >= 0)")
for eta in [0.3, 0.1]:
    f = lambda ell: (1 + math.log(8 / eta)) / ell + 14.33 * math.exp(-ell) + 0.95 * math.exp(-2 * ell) - 0.75 * eta
    ellL = brentq(f, 1.0, 1e7, xtol=1e-12)
    for rho in [1.0, 3.0]:
        for extra in [0.0, 1.0, 10.0]:
            # L = exp(ellL + extra) is astronomically large; work with log L directly and m = L rho^2 (as a float in logs)
            logL = ellL + extra
            logm = logL + 2 * math.log(rho)
            # Psi with m huge: use m^2 = exp(2 logm); compare after dividing by m^2 log L to avoid overflow
            eps = eta / 8
            # divided quantities:
            psi_div = (-(0.5 - 2 * eps) + (0.75 + math.log(1 / eps) + 2 * eps) / logL
                       + 9.5 * logm * math.exp(-logm) / logL + 4.83 * math.exp(-logm) / logL + 0.25 * math.exp(-2 * logm) / logL)
            first_div = -4.0  # 1.582 e^{-4 m^2 log L}: log(1.582)/(m^2 log L) is negligible
            target_div = -(0.5 - eta)
            # log(a+b) <= max(log a, log b) + log 2; divide log 2 by m^2 log L (negligible but kept)
            slack_div = target_div - (max(psi_div, first_div) + math.log(2) * math.exp(-2 * logm) / logL)
            say("   eta = %.2f rho = %.1f  log L = %.3f   slack/(m^2 log L) = %.6f" % (eta, rho, logL, slack_div))

# ---------------- (H) example table ----------------
say("(H) Example h = (1-|z|^2)_+^3 (M=1, ||h||_1 = pi/4, R0 = 1.01): limits of the explicit bounds on -log P / D, continuous optimisation")
M, H1, R0 = 1.0, math.pi / 4, 1.01


def lower_ratio(logQ):
    # m ~ ell r^2, ell = (Q - H1/pi)/M, L_inf = ell/R0^2; -log P >= -Psi ~ r^4 ell^2 [(1/2-2eps) log L - (3/4+log(1/eps)+2eps)]
    Q = mp.e ** logQ
    ell = (Q - H1 / mp.pi) / M
    logLinf = float(mp.log(ell / R0 ** 2))
    g = lambda eps: -((0.5 - 2 * eps) * logLinf - (0.75 + math.log(1 / eps) + 2 * eps))
    res = minimize_scalar(g, bounds=(1e-12, 0.5), method="bounded", options={"xatol": 1e-14})
    val = -res.fun
    ratio = float((ell / Q) ** 2) * val / (0.5 * logQ)
    return ratio, res.x


def upper_ratio(logQ):
    Q = mp.e ** logQ

    def g(logd):
        d = math.exp(logd)
        om = 1 - (1 - d * d) ** 3
        nu = (Q + H1 / mp.pi) / (M - om)
        if nu < 576 * R0 ** 2:
            return 1e300
        return float((nu / Q) ** 2 * (mp.log(nu) / 2 + math.log(1 / d)) / (0.5 * logQ))
    res = minimize_scalar(g, bounds=(-60, 0), method="bounded", options={"xatol": 1e-12})
    return res.fun, math.exp(res.x)


for e10 in [4, 6, 10, 20, 50, 100, 300, 1000, 10000]:
    logQ = e10 * math.log(10)
    lo, eps_opt = lower_ratio(logQ)
    up, d_opt = upper_ratio(logQ)
    say("   Q = 1e%-5d lower = %.6f (eps* = %.3g)   upper = %.6f (delta* = %.3g)   loglogQ/logQ = %.4g"
        % (e10, lo, eps_opt, up, d_opt, math.log(logQ) / logQ))
say("done")
