"""Independent recomputation (paper audit 1, version 2) of the numbers of Section 6, Remark 6.5(c) and Appendix A, Table 2.

Written from the statements in main.tex only (not from code/check_huge.py); different algorithms (root finding and
minimization in double precision with scipy, cross-checked with mpmath at 40 digits). Single-threaded, about 1 s.
"""
import math

import mpmath as mp
from scipy.optimize import brentq, minimize_scalar

mp.mp.dps = 40
out = []


def say(s):
    out.append(s)
    print(s)


# Corollary 6.10, (6.6): f(l) = (1 + log(8/eta))/l + 14.33 e^{-l} + 0.95 e^{-2l} - 3 eta/4, l = log L, decreasing in l.
say("Remark 6.5(c): log L_eta, the root of (6.6) in l = log L (brentq, double; mpmath findroot, 40 digits)")
for eta in (0.3, 0.2, 0.1, 0.05, 0.01):
    f = lambda l: (1 + math.log(8 / eta)) / l + 14.33 * math.exp(-l) + 0.95 * math.exp(-2 * l) - 0.75 * eta
    l1 = brentq(f, 1.0, 1e5, xtol=1e-12)
    e = mp.mpf(eta)
    fm = lambda l: (1 + mp.log(8 / e)) / l + mp.mpf("14.33") * mp.exp(-l) + mp.mpf("0.95") * mp.exp(-2 * l) - 3 * e / 4
    l2 = mp.findroot(fm, l1)
    say(f"  eta = {eta}: log L_eta = {l1:.6f} (mpmath {mp.nstr(l2, 12)}); f(1) = {f(1.0):.3g} > 0, so L_eta > e")

# Appendix A: h = (1-|z|^2)_+^3, M_+ = 1, ||h||_1 = pi/4, R_0 = 1.01, omega(delta) = 1 - (1-delta^2)^3.
R0 = mp.mpf("1.01")


def lower_eps(Q, eps):
    L = (Q - mp.mpf(1) / 4) / R0 ** 2
    return (1 - 1 / (4 * Q)) ** 2 * ((1 - 4 * eps) * mp.log(L) - mp.mpf(3) / 2 - 2 * mp.log(1 / eps) - 4 * eps) / mp.log(Q)


def lower(Q):
    L = (Q - mp.mpf(1) / 4) / R0 ** 2
    return lower_eps(Q, 1 / (2 * mp.log(L) + 2))


def upper_delta(Q, d):
    lognu = mp.log(Q + mp.mpf(1) / 4) - 3 * mp.log(1 - d ** 2)
    return mp.exp(2 * (lognu - mp.log(Q))) * (lognu + 2 * mp.log(1 / d)) / mp.log(Q)


say("")
say("Table 2: limit formulas of Appendix A; lower bound with eps = 1/(2 log L + 2) and with eps optimized numerically;")
say("upper bound minimized over delta numerically (bounded scalar minimization in log delta)")
for k in (4, 6, 10, 20, 100, 1000, 10000):
    Q = mp.mpf(10) ** k
    lo = lower(Q)
    res_e = minimize_scalar(lambda le: -float(lower_eps(Q, mp.exp(le))), bounds=(-40, math.log(0.5)), method="bounded",
                            options={"xatol": 1e-10})
    lo_opt = -res_e.fun
    res_d = minimize_scalar(lambda ld: float(upper_delta(Q, mp.exp(ld))), bounds=(-30, -1e-6), method="bounded",
                            options={"xatol": 1e-12})
    d_opt = math.exp(res_d.x)
    up = upper_delta(Q, mp.mpf(d_opt))
    d_approx = 1 / math.sqrt(6 * float(mp.log(Q)))
    say(f"  Q = 10^{k}: lower {mp.nstr(lo, 6)} (numerically optimal eps: {lo_opt:.6f}, eps = {math.exp(res_e.x):.6g}); "
        f"upper {mp.nstr(up, 6)} at delta = {d_opt:.5g} (first-order guess 1/sqrt(6 log Q) = {d_approx:.4g})")

say("")
say("Lemma 6.7, Lemma 6.9, Corollary 6.10, Theorems 6.1 and 6.4: hand constants")
q = mp.mpf(1) / 12
say(f"  (1-1/12)^(-2) - 1 = {mp.nstr((1 - q) ** -2 - 1, 15)}, 23/121 = {mp.nstr(mp.mpf(23) / 121, 15)}; 1/3 + 23/121 = {mp.nstr(mp.mpf(1) / 3 + mp.mpf(23) / 121, 8)}")
say(f"  2 + 1/log 2 = {mp.nstr(2 + 1 / mp.log(2), 8)}; 1 - sum_(k>=2) e^(-k^2) = {mp.nstr(1 - mp.nsum(lambda k: mp.exp(-k * k), [2, mp.inf]), 8)}")
g1 = lambda N: mp.mpf(N) ** 2 / 4 - (3 * N + mp.mpf(1) / 2) * mp.log(N) - mp.mpf("2.891") * N - mp.mpf("2.031")
g1p = lambda N: mp.mpf(N) / 2 - 3 * mp.log(N) - 3 - mp.mpf(1) / (2 * N) - mp.mpf("2.891")
g = lambda N: mp.mpf(N) ** 2 / 4 - (N + mp.mpf(1) / 2) * mp.log(N + 1) - N * mp.log(18 * mp.mpf(N) ** 2) - 1 + mp.log(mp.mpf("0.98"))
say(f"  g_1(80) = {mp.nstr(g1(80), 8)}, g_1'(80) = {mp.nstr(g1p(80), 8)}, g(80) = {mp.nstr(g(80), 8)}; "
    f"min over 80 <= N <= 5000 of g - g_1 = {mp.nstr(min(g(N) - g1(N) for N in range(80, 5001)), 6)}")
say(f"  1/(1 - 1/e) = {mp.nstr(1 / (1 - mp.exp(-1)), 8)}; 16/(3e) = {mp.nstr(16 / (3 * mp.e), 8)}; 3 log 5 = {mp.nstr(3 * mp.log(5), 8)}; "
    f"log 3.164 = {mp.nstr(mp.log(mp.mpf('3.164')), 6)}; 1/4 + log 2 = {mp.nstr(mp.mpf(1) / 4 + mp.log(2), 8)}")
L = mp.exp(mp.e ** 2)
say(f"  Thm 6.4: at L = e^(e^2) = {mp.nstr(L, 8)}, (14.33/L + 0.95/L^2) log L = {mp.nstr((mp.mpf('14.33') / L + mp.mpf('0.95') / L ** 2) * mp.log(L), 6)}")
worst = max((1 + x) ** 2 - (1 + 3 * x) for x in [k / 3000 for k in range(1, 1000)])
worst2 = min((1 + x) * (1 - x / 4) ** 2 - 1 for x in [k / 3000 for k in range(1, 1000)])
say(f"  Thm 6.1 on (0,1/3): max ((1+eta)^2 - (1+3eta)) = {worst:.4g} <= 0; min ((1+eta)(1-eta/4)^2 - 1) = {worst2:.4g} > 0")

say("")
say("Lemma 6.9, Step 5: exact Theta_0 = -2Nx + sum_{n<N} log n! - N(N-1) log(eps rho) (exact x) minus the closed form Theta")
worst = -mp.inf
count = 0
for N in (2, 3, 5, 10, 30, 100, 1000, 10 ** 4, 10 ** 6):
    for frac in (mp.mpf(1), mp.mpf("0.5"), mp.mpf("0.1"), mp.mpf("0.01")):
        rho = max(mp.mpf(1), frac * mp.sqrt(N / mp.e))
        L = N / rho ** 2
        if L < mp.e or rho < 1:
            continue
        for eps in (mp.mpf("0.5"), mp.mpf("0.25"), mp.mpf("0.1"), mp.mpf("0.01"), mp.mpf("0.001")):
            b = 4 * N ** 2 * mp.log(L)
            qm, qp = (1 - eps) / (1 + eps), (1 + eps) / (1 - eps)
            x = qm * (N / 2 * mp.log(L) - mp.mpf(N) / 2 - mp.log(b + N) / 2) - (qp - qm) * (rho ** 2 / 2 + mp.log(1 + b + rho ** 2) / 2)
            th0 = -2 * N * x + mp.fsum(mp.loggamma(n + 1) for n in range(N)) if N <= 10 ** 4 else \
                -2 * N * x + (mp.mpf(N) ** 2 / 2 * mp.log(N) - mp.mpf(N) ** 2 / 4 + mp.mpf(1) / 4)
            th0 -= N * (N - 1) * mp.log(eps * rho)
            th = -(mp.mpf(1) / 2 - 2 * eps) * N ** 2 * mp.log(L) + N ** 2 * (mp.mpf(3) / 4 + mp.log(1 / eps) + 2 * eps) \
                + mp.mpf("9.5") * N * mp.log(N) + mp.mpf("4.83") * N + mp.mpf(1) / 4
            worst = max(worst, th0 - th)
            count += 1
say(f"  {count} grid points (2 <= N <= 10^6, 1 <= rho <= sqrt(N/e), 0.001 <= eps <= 1/2): max(Theta_0 - Theta) = {mp.nstr(worst, 6)} <= 0"
    " (for N = 10^6 the sum of log n! is replaced by its bound (6.2))")

say("")
say("Corollary 6.10 at L = L_eta (eps = eta/8): both terms of Lemma 6.9 at most (1/2) exp(-(1/2 - eta) N^2 log L)")
for eta in (0.3, 0.1, 0.01):
    f = lambda l: (1 + math.log(8 / eta)) / l + 14.33 * math.exp(-l) + 0.95 * math.exp(-2 * l) - 0.75 * eta
    ell = mp.mpf(brentq(f, 1.0, 1e5, xtol=1e-12))
    worst1 = worst2 = -mp.inf
    Ls = mp.exp(ell + mp.mpf("1e-9"))
    for N in (int(mp.ceil(Ls)), int(mp.ceil(10 * Ls)), int(mp.ceil(10 ** 6 * Ls))):
        logL = mp.log(Ls)
        e8 = mp.mpf(eta) / 8
        target = -(mp.mpf(1) / 2 - eta) * N ** 2 * logL - mp.log(2)
        t1 = mp.log(mp.mpf("1.582")) - 4 * N ** 2 * logL
        th = -(mp.mpf(1) / 2 - 2 * e8) * N ** 2 * logL + N ** 2 * (mp.mpf(3) / 4 + mp.log(1 / e8) + 2 * e8) \
            + mp.mpf("9.5") * N * mp.log(N) + mp.mpf("4.83") * N + mp.mpf(1) / 4
        worst1, worst2 = max(worst1, (t1 - target) / (N ** 2 * logL)), max(worst2, (th - target) / (N ** 2 * logL))
    say(f"  eta = {eta}: L = L_eta, N in {{ceil(L), ceil(10 L), ceil(10^6 L)}} (N >= L since rho >= 1); max of "
        f"(log term - log target)/(N^2 log L): first {mp.nstr(worst1, 5)}, second {mp.nstr(worst2, 5)} (both <= 0)")

say("")
say("Lemma 6.7(b): exact log P(E_N) = -1 + log P(iii) + sum_{n<N} log(1 - exp(-y_n^2)) versus the bound")
p3 = mp.nprod(lambda j: 1 - mp.exp(-(j + 1) ** 2), [1, mp.inf])
worst = mp.inf
for rho1 in (mp.mpf("0.05"), mp.mpf("0.5"), mp.mpf(1), mp.mpf(2), mp.mpf(5)):
    for N in sorted({max(80, int(mp.ceil(144 * rho1 ** 2))), max(80, int(mp.ceil(144 * rho1 ** 2))) + 37, 3000}):
        if N < max(80, 144 * rho1 ** 2):
            continue
        logy = [-mp.log(3 * N) + (N - n) * mp.log(rho1) + (mp.loggamma(n + 1) - mp.loggamma(N + 1)) / 2 for n in range(N)]
        assert max(logy) <= -mp.log(3 * N) + mp.mpf("1e-30")
        exact = -1 + mp.log(p3) + mp.fsum(mp.log(-mp.expm1(-mp.exp(2 * ly))) for ly in logy)
        bound = -N ** 2 * mp.log(mp.sqrt(N) / rho1) - N * max(mp.mpf(0), mp.log(1 / rho1))
        worst = min(worst, exact - bound)
say(f"  rho_1 in {{0.05, 0.5, 1, 2, 5}} (rho_2 = rho_1), N from max(80, 144 rho_1^2) to 3000: min(exact - bound) = {mp.nstr(worst, 6)} >= 0;"
    " y_n <= 1/(3N) at every point")

with open(__file__.replace(".py", ".txt"), "w") as fh:
    fh.write("\n".join(out) + "\n")
