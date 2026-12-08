"""Numerical checks of the examples (Section 4) and of Theorem 1.4(a) (Section 5).

Evidence only; no proof in the paper uses this script.

  Lemma 4.2   mass of nu_m and formula (4.3) for u_m vs direct quadrature of U^{mu_m} + C_m.
  Lemma 4.5   x = ((1-m^2)/4)(R-rho)(R rho-1)/(R rho) and u_m = psi(rho).
  Lemma 4.8   u_m(x) = m log x + Theta(rho(x)); A_{1/2} = 4/27; A_m/m^2 -> 4e^{-2}.
  Prop. 4.10  A_m e^{-t/m} <= x_t(m) <= min{m^2 e^{-t/m}, A_m e^{-t/m} exp(12 e^{-t/m})},
              4e^{-4} m^2 <= A_m <= 16 e^{-2} m^2.
  Thm 1.1(b)  ratio f_m / (s_m^c L_m^{-2(1-c)}) <= (e^4/4)^c (delta+3)^{2(1-c)}, m L_m < delta+3,
              limit (2 delta/e)^{2(1-c)} as m -> 0, threshold s_{1/2} >= (4/27) e^{-2 delta},
              and solving s_m = s for prescribed s (Step 2 of the proof).
  Thm 1.4(a)  u = n^{-1} log|1-(1-z)^n|: F_delta(u) = [0,a] and |F_{c delta}(u)| <= 2a.

The sublevel sets x_t(m) are computed in logarithmic coordinates, rho = R - e^{-y},
so that sets of length 10^{-40000} are handled without underflow.
"""
import random

import mpmath as mp

mp.mp.dps = 60
random.seed(146)


def Rm(m):
    return (1 + m) / (1 - m)


def u_formula(m, x):
    if x >= m ** 2:
        return mp.mpf(0)
    return mp.acosh((1 + m ** 2 - 2 * x) / (1 - m ** 2)) - m * mp.acosh((2 * m ** 2 / x - 1 - m ** 2) / (1 - m ** 2))


def u_direct(m, x):
    """U^{mu_m}(x) + C_m by quadrature, t = 1 - v^2 in the integral against nu_m."""
    R = Rm(m)
    C = mp.log(4 / (1 - m ** 2)) - m * mp.log(R)
    vmax = mp.sqrt(1 - m ** 2)
    dens = lambda v: 2 * mp.sqrt(1 - m ** 2 - v ** 2) / (mp.pi * (1 - v ** 2))
    pts = [0, vmax]
    if m ** 2 < x < 1:
        pts = [0, mp.sqrt(1 - x), vmax]
    Unu = mp.quad(lambda v: mp.log(abs(x - 1 + v ** 2)) * dens(v), pts)
    return m * mp.log(x) + Unu + C


def nu_mass(m):
    vmax = mp.sqrt(1 - m ** 2)
    return mp.quad(lambda v: 2 * mp.sqrt(1 - m ** 2 - v ** 2) / (mp.pi * (1 - v ** 2)), [0, vmax])


def A(m):
    return 4 * m ** 2 / (1 - m) ** 2 * Rm(m) ** (-(1 + m) / m)


def log_xt(m, t):
    """log x_t(m), where u_m(x_t(m)) = -t, via rho = R - e^{-y} and bisection in y."""
    R = Rm(m)

    def psi_y(y):
        rho = R - mp.exp(-y)
        return mp.log(rho) - m * y - m * mp.log(R * rho - 1)

    lo = -mp.log(R - 1)
    hi = lo + 1
    while psi_y(hi) > -t:
        hi = lo + 2 * (hi - lo)
    for _ in range(400):
        mid = (lo + hi) / 2
        if psi_y(mid) > -t:
            lo = mid
        else:
            hi = mid
        if hi - lo < mp.mpf(10) ** -45 * max(1, abs(hi)):
            break
    y = (lo + hi) / 2
    rho = R - mp.exp(-y)
    return mp.log((1 - m ** 2) / 4) - y + mp.log(R * rho - 1) - mp.log(R * rho)


def check_family(out):
    out.append("Lemma 4.2:")
    worst_mass = max(abs(nu_mass(mp.mpf(m)) - (1 - mp.mpf(m))) for m in ["0.5", "0.3", "0.1", "0.01"])
    out.append("  max |nu_m(C) - (1-m)| over m in {1/2, 0.3, 0.1, 0.01} = %s" % mp.nstr(worst_mass, 3))
    worst = mp.mpf(0)
    for m in ["0.5", "0.3", "0.1", "0.02"]:
        m = mp.mpf(m)
        for x in [m ** 2 * mp.mpf(f) for f in ["0.001", "0.2", "0.7", "0.999"]] + [m ** 2, (1 + m ** 2) / 2, mp.mpf("0.9999")]:
            worst = max(worst, abs(u_direct(m, x) - u_formula(m, x)))
    out.append("  max |direct quadrature of U^{mu_m}+C_m - formula (4.3) or 0| = %s" % mp.nstr(worst, 3))

    out.append("Lemmas 4.5 and 4.8:")
    w1 = w2 = w3 = mp.mpf(0)
    mono_ok = True
    for _ in range(300):
        m = mp.mpf(random.uniform(1e-4, 0.5))
        R = Rm(m)
        x = m ** 2 * mp.mpf(10) ** (-random.uniform(0, 30))
        rho = mp.exp(mp.acosh((1 + m ** 2 - 2 * x) / (1 - m ** 2)))
        w1 = max(w1, abs((1 - m ** 2) / 4 * (R - rho) * (R * rho - 1) / (R * rho) / x - 1))
        psi = mp.log(rho) + m * mp.log(R - rho) - m * mp.log(R * rho - 1)
        w2 = max(w2, abs(psi - u_formula(m, x)))
        Theta = (1 + m) * mp.log(rho) - 2 * m * mp.log(((1 + m) * rho - (1 - m)) / 2)
        w3 = max(w3, abs(m * mp.log(x) + Theta - u_formula(m, x)))
        x2 = x * mp.mpf(random.uniform(1.0001, 1.5))
        if x2 < m ** 2 and not u_formula(m, x) < u_formula(m, x2):
            mono_ok = False
    out.append("  max relative error of (4.6)                 = %s" % mp.nstr(w1, 3))
    out.append("  max |psi(rho(x)) - u_m(x)|                  = %s" % mp.nstr(w2, 3))
    out.append("  max |m log x + Theta(rho(x)) - u_m(x)|      = %s" % mp.nstr(w3, 3))
    out.append("  u_m strictly increasing on sampled pairs     : %s" % mono_ok)
    out.append("  A_{1/2} - 4/27 = %s;  A_m/m^2 at m = 1e-6: %s  (4e^{-2} = %s)" % (
        mp.nstr(A(mp.mpf(1) / 2) - mp.mpf(4) / 27, 3), mp.nstr(A(mp.mpf("1e-6")) / mp.mpf("1e-12"), 12), mp.nstr(4 * mp.e ** -2, 12)))


def check_prop(out):
    out.append("Proposition 4.10 (m in (0,1/2], t in [1e-3, 50], 400 random pairs; logs of the ratios):")
    lo_margin = up_margin = mp.inf
    A_lo = A_up = mp.inf
    nrm_lo, nrm_hi, nsmall = mp.inf, -mp.inf, 0
    for _ in range(400):
        m = mp.mpf(10) ** mp.mpf(random.uniform(-4, mp.log10(0.5)))
        t = mp.mpf(10) ** mp.mpf(random.uniform(-3, mp.log10(50)))
        lx = log_xt(m, t)
        lA = mp.log(A(m)) - t / m
        lo_margin = min(lo_margin, lx - lA)
        upper = min(2 * mp.log(m) - t / m, lA + 12 * mp.exp(-t / m))
        up_margin = min(up_margin, upper - lx)
        if t / m <= 60:
            nsmall += 1
            nrm = (lx - lA) * mp.exp(t / m)
            nrm_lo, nrm_hi = min(nrm_lo, nrm), max(nrm_hi, nrm)
        A_lo = min(A_lo, A(m) / m ** 2 - 4 * mp.e ** -4)
        A_up = min(A_up, 16 * mp.e ** -2 - A(m) / m ** 2)
    out.append("  min (log x_t - log(A_m e^{-t/m}))            = %s  (must be >= 0 up to the bisection tolerance, ~1e-40)" % mp.nstr(lo_margin, 3))
    out.append("  min (log upper bound - log x_t)              = %s  (must be >= 0 up to the bisection tolerance, ~1e-40)" % mp.nstr(up_margin, 3))
    out.append("  %d pairs with t/m <= 60: e^{t/m} (log x_t - log(A_m e^{-t/m})) ranges in [%s, %s]  (the proposition gives [0, 12])" % (
        nsmall, mp.nstr(nrm_lo, 4), mp.nstr(nrm_hi, 4)))
    out.append("  min (A_m/m^2 - 4e^{-4}), min (16e^{-2} - A_m/m^2) = %s, %s  (must be >= 0)" % (mp.nstr(A_lo, 3), mp.nstr(A_up, 3)))


def ratio_data(m, c, delta):
    ls = log_xt(m, delta)
    lf = log_xt(m, c * delta)
    L = -ls
    lr = lf - c * ls + 2 * (1 - c) * mp.log(L)
    return ls, lf, L, mp.exp(lr)


def check_sharpness(out):
    out.append("Theorem 1.1(b): r = f_m/(s_m^c L_m^{-2(1-c)}), B = (e^4/4)^c (delta+3)^{2(1-c)}, lim = (2 delta/e)^{2(1-c)}")
    out.append("  %5s %6s %8s %14s %12s %10s %10s %10s" % ("c", "delta", "m", "log10 s_m", "r", "B", "lim", "m*L_m"))
    all_ok = True
    for c in [mp.mpf("0.25"), mp.mpf("0.5"), mp.mpf("0.75")]:
        for delta in [mp.mpf("0.1"), mp.mpf("1"), mp.mpf("5")]:
            B = (mp.e ** 4 / 4) ** c * (delta + 3) ** (2 * (1 - c))
            lim = (2 * delta / mp.e) ** (2 * (1 - c))
            for m in [mp.mpf("0.5"), mp.mpf("0.1"), mp.mpf("1e-2"), mp.mpf("1e-3"), mp.mpf("1e-5")]:
                ls, lf, L, r = ratio_data(m, c, delta)
                ok = r <= B and m * L < delta + 3
                all_ok = all_ok and ok
                out.append("  %5s %6s %8s %14s %12s %10s %10s %10s" % (
                    mp.nstr(c, 2), mp.nstr(delta, 2), mp.nstr(m, 2), mp.nstr(ls / mp.log(10), 6),
                    mp.nstr(r, 6), mp.nstr(B, 5), mp.nstr(lim, 6), mp.nstr(m * L, 6)))
    worst_bound = mp.inf
    worst_mL = mp.inf
    for _ in range(300):
        c = mp.mpf(random.uniform(0.01, 0.99))
        delta = mp.mpf(10) ** mp.mpf(random.uniform(-2, 1.3))
        m = mp.mpf(10) ** mp.mpf(random.uniform(-4, mp.log10(0.5)))
        ls, lf, L, r = ratio_data(m, c, delta)
        B = (mp.e ** 4 / 4) ** c * (delta + 3) ** (2 * (1 - c))
        worst_bound = min(worst_bound, B / r)
        worst_mL = min(worst_mL, delta + 3 - m * L)
        all_ok = all_ok and r <= B and m * L < delta + 3
    out.append("  random (c, delta, m), 300 triples: min B/r = %s (must be >= 1), min (delta+3 - m L_m) = %s (must be > 0)" % (
        mp.nstr(worst_bound, 5), mp.nstr(worst_mL, 5)))
    thr_ok = all(log_xt(mp.mpf(1) / 2, d) >= mp.log(mp.mpf(4) / 27) - 2 * d for d in [mp.mpf(x) for x in ["0.01", "0.1", "1", "5", "20"]])
    out.append("  s_{1/2} >= (4/27) e^{-2 delta} for delta in {0.01, 0.1, 1, 5, 20}: %s" % thr_ok)
    out.append("  all table/random checks passed: %s" % all_ok)

    out.append("Step 2 of the proof (solve s_m = s by bisection in m; c = 1/2, delta = 1):")
    c, delta = mp.mpf("0.5"), mp.mpf(1)
    B = (mp.e ** 4 / 4) ** c * (delta + 3) ** (2 * (1 - c))
    for ls_target in [mp.log(mp.mpf("1e-3")), mp.log(mp.mpf("1e-10")), mp.log(mp.mpf("1e-30")), mp.log(mp.mpf("1e-300"))]:
        lo, hi = mp.mpf("1e-8"), mp.mpf("0.5")
        if log_xt(lo, delta) > ls_target:
            out.append("  target too small for m >= 1e-8")
            continue
        for _ in range(100):
            mid = (lo + hi) / 2
            if log_xt(mid, delta) < ls_target:
                lo = mid
            else:
                hi = mid
        m = (lo + hi) / 2
        ls, lf, L, r = ratio_data(m, c, delta)
        out.append("  s = %s: m = %s, |log s_m - log s| = %s, r = %s <= B = %s" % (
            mp.nstr(mp.exp(ls_target), 3), mp.nstr(m, 8), mp.nstr(abs(ls - ls_target), 3), mp.nstr(r, 6), mp.nstr(B, 6)))


def check_polynomial_examples(out):
    out.append("Theorem 1.4(a): u = n^{-1} log|1-(1-z)^n| with ((1-a)/(1-2a))^n >= 1/c (n minimal)")
    out.append("  %5s %8s %10s %14s %12s %12s" % ("c", "a", "n", "delta", "delta/a", "|F_cd|/a"))
    ok = True
    for c in [mp.mpf("0.1"), mp.mpf("0.5"), mp.mpf("0.9")]:
        for a in [mp.mpf(10) ** -k for k in range(1, 7)]:
            n = int(mp.ceil(mp.log(1 / c) / mp.log((1 - a) / (1 - 2 * a))))
            q = (1 - a) ** n
            delta = -mp.log(1 - q) / n
            x_delta = 1 - (1 - (1 - q)) ** (mp.mpf(1) / n)
            x_cd = 1 - (1 - (1 - q) ** c) ** (mp.mpf(1) / n)
            ok = ok and x_cd <= 2 * a and abs(x_delta - a) < mp.mpf(10) ** -40
            out.append("  %5s %8s %10d %14s %12s %12s" % (mp.nstr(c, 2), mp.nstr(a, 2), n, mp.nstr(delta, 6), mp.nstr(delta / a, 6), mp.nstr(x_cd / a, 6)))
    out.append("  |F_delta(u)| = a and |F_{c delta}(u)| <= 2a in all rows: %s" % ok)


def main():
    out = []
    check_family(out)
    check_prop(out)
    check_sharpness(out)
    check_polynomial_examples(out)
    text = "\n".join(out) + "\n"
    print(text, end="")
    with open(__file__.replace(".py", "_output.txt"), "w") as f:
        f.write(text)


if __name__ == "__main__":
    main()
