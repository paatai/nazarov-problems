"""Constants of Theorem A (Section 4) and Theorem B (Section 5).  Output: check_constants.txt.

Theorem A.  For K >= 2, mu0 > 0, eta in (0,1) with eta + beta0 < 1, where beta0 = (2 + mu0)/(K - 1):
  C1 = 1/eta + 2/g + 12 eta/g^2,  g = 1 - eta - beta0,
  C2 = 4K(2 + mu0)/((K^2 - 1) g^2),
  l0 = log(1 + mu0),  C3 = max(C1 mu0/l0, 1/l0),
  C_A = C3 (2 log K + 1) + 1.
The paper uses (K, mu0, eta) = (9, 1/15, 7/50).  The rational parts are computed exactly, the logarithms with 40 digits.

Theorem B.  Gamma(T, rho) = sum_{i>=1} T^{-i rho}(i log T + log 2) + 2 sum_{i>=1} T^{-i(1-rho)}, and
  c0(rho) = sup { s^2/((1+s)^2 T^2) : T > 3, 0 < s <= 1/2, log s < -Gamma(T, rho) }.
For T = e^{1/rho} the sums are geometric:
  Gamma(e^{1/rho}, rho) = (1/rho) e^{-1}/(1-e^{-1})^2 + log 2/(e-1) + 2/(e^{1/rho-1}-1).
"""
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np
from scipy.optimize import minimize

mp.mp.dps = 40


def theorem_A_exact(K, mu0, eta):
    K, mu0, eta = Fr(K), Fr(mu0), Fr(eta)
    beta0 = (2 + mu0) / (K - 1)
    g = 1 - eta - beta0
    assert g > 0
    C1 = 1 / eta + 2 / g + 12 * eta / g**2
    C2 = 4 * K * (2 + mu0) / ((K**2 - 1) * g**2)
    l0 = mp.log(mp.mpf(1) + mp.mpf(mu0.numerator) / mu0.denominator)
    C1m = mp.mpf(C1.numerator) / C1.denominator
    a = C1m * (mp.mpf(mu0.numerator) / mu0.denominator) / l0
    b = 1 / l0
    C3 = max(a, b)
    CA = C3 * (2 * mp.log(mp.mpf(K.numerator) / K.denominator) + 1) + 1
    return dict(beta0=beta0, g=g, C1=C1, C2=C2, l0=l0, C1mu0_over_l0=a, inv_l0=b, C3=C3, CA=CA)


def CA_float(x):
    K, mu0, eta = x
    if K <= 2 or mu0 <= 0 or eta <= 0:
        return np.inf
    beta0 = (2.0 + mu0) / (K - 1.0)
    g = 1.0 - eta - beta0
    if g <= 0:
        return np.inf
    C1 = 1.0 / eta + 2.0 / g + 12.0 * eta / g**2
    l0 = np.log1p(mu0)
    C3 = max(C1 * mu0 / l0, 1.0 / l0)
    return C3 * (2.0 * np.log(K) + 1.0) + 1.0


def optimize_CA():
    best = (np.inf, None)
    for K in np.linspace(3, 40, 75):
        for mu0 in np.linspace(0.01, 1.0, 100):
            for eta in np.linspace(0.02, 0.6, 59):
                v = CA_float((K, mu0, eta))
                if v < best[0]:
                    best = (v, (K, mu0, eta))
    res = minimize(CA_float, np.array(best[1]), method="Nelder-Mead",
                   options=dict(xatol=1e-10, fatol=1e-12, maxiter=40000))
    return best, res


def Gamma_series(T, rho, imax=20000):
    T, rho = mp.mpf(T), mp.mpf(rho)
    lt = mp.log(T)
    s1 = mp.nsum(lambda i: T ** (-i * rho) * (i * lt + mp.log(2)), [1, mp.inf])
    s2 = 2 * mp.nsum(lambda i: T ** (-i * (1 - rho)), [1, mp.inf])
    return s1 + s2


def Gamma_closed(rho):
    rho = mp.mpf(rho)
    e = mp.e
    return (1 / rho) * mp.exp(-1) / (1 - mp.exp(-1)) ** 2 + mp.log(2) / (e - 1) + 2 / (mp.exp(1 / rho - 1) - 1)


def log_c_at(T_log, rho):
    """log of sup_s s^2/((1+s)^2 T^2) over admissible s, for log T = T_log (supremum, not attained)."""
    T = mp.exp(T_log)
    G = Gamma_series(T, rho)
    s = min(mp.mpf(1) / 2, mp.exp(-G))
    return 2 * mp.log(s) - 2 * mp.log(1 + s) - 2 * T_log


def c0_numeric(rho):
    best = (-mp.inf, None)
    for x in np.linspace(0.05, 6.0, 239):
        lt = x / rho
        if lt <= float(mp.log(3)) or lt > 2000:
            continue
        v = log_c_at(mp.mpf(lt), rho)
        if v > best[0]:
            best = (v, x)
    # refine by golden-section search in x around the grid optimum
    x0 = best[1]
    f = lambda x: -log_c_at(mp.mpf(x) / rho, rho)
    a, b = max(0.05, x0 - 0.05), x0 + 0.05
    if a / rho <= float(mp.log(3)):
        a = float(mp.log(3)) * rho * 1.0001
    gr = (mp.sqrt(5) - 1) / 2
    c, d = b - gr * (b - a), a + gr * (b - a)
    for _ in range(60):
        if f(c) < f(d):
            b = d
        else:
            a = c
        c, d = b - gr * (b - a), a + gr * (b - a)
    x = (a + b) / 2
    return -f(x), x


def main():
    out = []
    p = out.append
    p("Theorem A with (K, mu0, eta) = (9, 1/15, 7/50)")
    r = theorem_A_exact(9, Fr(1, 15), Fr(7, 50))
    p("  beta0          = %s = %s" % (r["beta0"], mp.nstr(mp.mpf(r["beta0"].numerator) / r["beta0"].denominator, 12)))
    p("  1 - eta - beta0 = %s = %s" % (r["g"], mp.nstr(mp.mpf(r["g"].numerator) / r["g"].denominator, 12)))
    p("  C1 = %s = %s" % (r["C1"], mp.nstr(mp.mpf(r["C1"].numerator) / r["C1"].denominator, 12)))
    p("  C2 = %s = %s" % (r["C2"], mp.nstr(mp.mpf(r["C2"].numerator) / r["C2"].denominator, 12)))
    p("  l0 = log(16/15) = %s" % mp.nstr(r["l0"], 12))
    p("  C1*mu0/l0 = %s ,  1/l0 = %s" % (mp.nstr(r["C1mu0_over_l0"], 12), mp.nstr(r["inv_l0"], 12)))
    p("  C3 = %s" % mp.nstr(r["C3"], 12))
    p("  C_A = C3 (2 log 9 + 1) + 1 = %s" % mp.nstr(r["CA"], 15))
    p("  checks: C1*mu0/l0 > 1/l0: %s;  C_A < 85.19: %s;  C_A < 85.2: %s"
      % (r["C1mu0_over_l0"] > r["inv_l0"], r["CA"] < mp.mpf("85.19"), r["CA"] < mp.mpf("85.2")))
    (v0, x0), res = optimize_CA()
    p("  grid minimum of C_A over (K, mu0, eta): %.4f at K=%.3f mu0=%.4f eta=%.4f" % (v0, *x0))
    p("  refined minimum (Nelder-Mead):          %.4f at K=%.4f mu0=%.5f eta=%.5f" % (res.fun, *res.x))
    p("")
    p("Theorem B, T = e^{1/rho}: Gamma (series and closed form), bound 0.92068/rho + 1.5674, and log of the lower bound")
    p("  for c0 with s -> e^{-Gamma}, compared with -3.85/rho - 3.5")
    p("  %7s %16s %16s %14s %10s %14s %14s %8s" % ("rho", "Gamma(series)", "Gamma(closed)", "upper bound", "G>=1.84",
                                                   "log c(T)", "-3.85/r-3.5", "ok"))
    worst_margin = mp.inf
    for rho in ["0.5", "0.45", "0.4", "0.35", "0.3", "0.25", "0.2", "0.15", "0.1", "0.05", "0.02", "0.01", "0.005", "0.001"]:
        rr = mp.mpf(rho)
        Gs = Gamma_series(mp.exp(1 / rr), rr)
        Gc = Gamma_closed(rr)
        ub = mp.mpf("0.92068") / rr + mp.mpf("1.5674")
        lc = -2 * Gc - 2 * mp.log(1 + mp.exp(-Gc)) - 2 / rr
        target = -mp.mpf("3.85") / rr - mp.mpf("3.5")
        worst_margin = min(worst_margin, lc - target)
        p("  %7s %16s %16s %14s %10s %14s %14s %8s" % (rho, mp.nstr(Gs, 12), mp.nstr(Gc, 12), mp.nstr(ub, 10),
                                                       Gc >= mp.mpf("1.84"), mp.nstr(lc, 10), mp.nstr(target, 10),
                                                       (Gc <= ub) and (lc >= target)))
    p("  smallest margin log c(T) - (-3.85/rho - 3.5) over the table: %s" % mp.nstr(worst_margin, 8))
    e1 = mp.exp(-1)
    A = e1 / (1 - e1) ** 2
    B = (mp.log(2) + 2) * e1 / (1 - e1)
    p("  e^{-1}/(1-e^{-1})^2 = %s;  (log 2 + 2) e^{-1}/(1-e^{-1}) = %s;  log(1+e^{-1.84}) = %s"
      % (mp.nstr(A, 12), mp.nstr(B, 12), mp.nstr(mp.log(1 + mp.exp(mp.mpf("-1.84"))), 12)))
    p("  analytic bound: log c0 >= -(2*%s + 2)/rho - (2*%s + 2 log(1+e^{-1.84})) = -%s/rho - %s"
      % (mp.nstr(A, 8), mp.nstr(B, 8), mp.nstr(2 * A + 2, 8), mp.nstr(2 * B + 2 * mp.log(1 + mp.exp(mp.mpf("-1.84"))), 8)))
    g = lambda x: x * mp.exp(-x) / (1 - mp.exp(-x)) ** 2 + x
    xm = mp.findroot(lambda x: mp.diff(g, x), 1.0)
    p("  asymptotic optimum over T = e^{x/rho}: 2 min_x [x e^{-x}/(1-e^{-x})^2 + x] = %s at x = %s"
      % (mp.nstr(2 * g(xm), 8), mp.nstr(xm, 6)))
    p("")
    p("Theorem B, numerical optimization of c0(rho) over T (supremum over admissible s taken at s -> min(1/2, e^{-Gamma}))")
    p("  %7s %14s %12s %14s %16s" % ("rho", "log c0", "rho*log T", "rho*log c0", "log c0 + 3.85/rho + 3.5"))
    for rho in [0.5, 0.3, 0.2, 0.1, 0.05, 0.02, 0.01]:
        lc, x = c0_numeric(rho)
        p("  %7.3f %14s %12s %14s %16s" % (rho, mp.nstr(lc, 8), mp.nstr(x, 5), mp.nstr(rho * lc, 6),
                                          mp.nstr(lc + mp.mpf("3.85") / rho + mp.mpf("3.5"), 6)))
    text = "\n".join(out)
    print(text)
    with open("check_constants.txt", "w") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
