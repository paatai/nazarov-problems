#!/usr/bin/env python3
"""Hostile audit A2: exact checks of step (2) of Proposition 6.1 (blind_reconstruction_A.md, Section 6.2).

For odd n, the shift is h = T c_n int sigma(y) (y.x)^n dy, sigma = sgn(y.e). Writing x.e = sin(phi), the audit
(Section 2 of audit_hostile_A2.md) derives the closed forms, valid for every m >= 1:

    h(x)/T = W_n(phi) / W_n(pi/2),          W_n(phi) = int_0^phi cos^n t dt,
           = sgn(phi) I_{sin^2 phi}(1/2, (n+1)/2)          (regularized incomplete beta),
           = sgn(phi) P(|t_{n+1}| <= sqrt(n+1) tan|phi|)   (Student t with n+1 degrees of freedom),

and d/dphi (h/T) = cos^n(phi) / W_n(pi/2).  The third form is the reconstruction's Gaussian-coordinates
expression 1 - 2 E~[Phibar(|X| tan phi)], X^2 ~ chi^2_{n+1}, rewritten.

Checks:
  (a) the constants quoted in the proof: Phibar(1/(4 sqrt 2)) vs 0.4298, Wendel's ratio, 2 sqrt(n) tan(1/(4 sqrt n)) vs 0.508;
  (b) P{chi^2_{n+1} < n/2} vs exp(-0.0966(n+1)) and exp(-0.0965(n+1)), n up to 10^7;
  (c) the three closed forms agree, and the Gaussian-coordinates integral (direct chi quadrature) agrees with them;
  (d) for odd n in [1, 2001] and a log grid up to 10^7: exact h/T at phi = 1/(4 sqrt n) >= 0.13 and exact band slope
      >= 0.28 T sqrt n, and the reconstruction's lower bounds are below the exact values.
"""
import math

import mpmath as mp
from scipy import stats

mp.mp.dps = 40


def phibar(x):
    return mp.erfc(x / mp.sqrt(2)) / 2


def W_full(n):
    return mp.sqrt(mp.pi) * mp.gamma(mp.mpf(n + 1) / 2) / (2 * mp.gamma(mp.mpf(n) / 2 + 1))


def W_inc(n, phi):
    # substitute t = s/sqrt(n) so that the integrand is smooth on a unit-scale interval
    rn = mp.sqrt(n)
    return mp.quad(lambda s: mp.cos(s / rn) ** n, [0, phi * rn]) / rn


def h_over_T_beta(n, phi):
    return mp.betainc(mp.mpf(1) / 2, mp.mpf(n + 1) / 2, 0, mp.sin(phi) ** 2, regularized=True)


def h_over_T_gauss(n, phi):
    # 1 - 2 E[Phibar(|X| tan phi)], |X| ~ chi_{n+1}; quadrature in r with the chi density
    k = n + 1
    logc = (1 - k / 2) * mp.log(2) - mp.loggamma(mp.mpf(k) / 2)
    dens = lambda r: mp.exp(logc + (k - 1) * mp.log(r) - r * r / 2)
    rk = mp.sqrt(k)
    tp = mp.tan(phi)
    val = mp.quad(lambda r: dens(r) * phibar(r * tp), [0, rk - 8, rk - 2, rk, rk + 2, rk + 8, rk + 40] if rk > 9 else [0, rk, rk + 10, rk + 40])
    return 1 - 2 * val


def log_chi2_lower(k, x):
    return mp.log(mp.gammainc(mp.mpf(k) / 2, 0, mp.mpf(x) / 2, regularized=True))


def main():
    print("(a) constants quoted in step (2)")
    pb = phibar(1 / (4 * mp.sqrt(2)))
    print(f"    Phibar(1/(4 sqrt 2)) = {mp.nstr(pb, 12)}   (proof uses <= 0.4298: {'OK' if pb <= mp.mpf('0.4298') else 'FALSE'})")
    worst_tan = max(2 * math.sqrt(n) * math.tan(1 / (4 * math.sqrt(n))) for n in range(2, 200001))
    print(f"    max_(2<=n<=2e5) 2 sqrt(n) tan(1/(4 sqrt n)) = {worst_tan:.6f}  (proof: <= 0.508)")
    print(f"    sqrt(2/pi) = {math.sqrt(2 / math.pi):.6f}  (proof: 0.797)")
    wend_ok = True
    for n in list(range(1, 2001)) + [10**4, 10**5, 10**6, 10**7]:
        ratio = mp.gamma(mp.mpf(n) / 2) / (mp.sqrt(mp.pi) * mp.gamma(mp.mpf(n + 1) / 2))
        if ratio < mp.sqrt(2 / (mp.pi * n)):
            wend_ok = False
            print("    Wendel bound fails at n =", n)
    print(f"    Wendel: Gamma(n/2)/(sqrt(pi) Gamma((n+1)/2)) >= sqrt(2/(pi n)) for n in [1,2000] + 10^4..10^7: {wend_ok}")

    print("\n(b) P{chi^2_{n+1} < n/2} vs exp(-c (n+1))   [log scale; margin = log P + c (n+1), must be <= 0]")
    for n in [71, 101, 1001, 9469, 10**4, 10**5, 2 * 10**5, 3 * 10**5, 5 * 10**5, 10**6, 10**7]:
        lp = log_chi2_lower(n + 1, mp.mpf(n) / 2)
        m6 = lp + mp.mpf("0.0966") * (n + 1)
        m5 = lp + mp.mpf("0.0965") * (n + 1)
        print(f"    n={n:>9}: log P = {mp.nstr(lp, 12):>16}   c=0.0966: {mp.nstr(m6, 6):>10}   c=0.0965: {mp.nstr(m5, 6):>10}")
    lo, hi = 10**5, 10**6
    sgn = lambda n: log_chi2_lower(n + 1, mp.mpf(n) / 2) + mp.mpf("0.0966") * (n + 1) > 0
    assert (not sgn(lo)) and sgn(hi)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if sgn(mid):
            hi = mid
        else:
            lo = mid
    print(f"    the bound with c = 0.0966 first fails at n = {hi} (and stays false beyond, the gap growing linearly)")
    # Chernoff check behind the fix: P <= exp(-1/4) exp(-0.09657359 (n+1)) <= exp(-0.0965 (n+1)) for all n
    c_star = (math.log(2) - 0.5) / 2
    print(f"    Chernoff exponent per degree of freedom at a -> 1/2: (ln 2 - 1/2)/2 = {c_star:.8f}")

    print("\n(c) agreement of the closed forms with the Gaussian-coordinates integral")
    worst_beta, worst_gauss, worst_t = mp.mpf(0), mp.mpf(0), 0.0
    for n in [1, 3, 5, 7, 11, 21, 71, 101, 501, 2001]:
        for c in [0.05, 0.25, 0.5, 1.0, 2.0, 4.0]:
            phi = mp.mpf(c) / mp.sqrt(n)
            if phi >= mp.pi / 2:
                continue
            a = W_inc(n, phi) / W_full(n)
            worst_beta = max(worst_beta, abs(a - h_over_T_beta(n, phi)))
            worst_gauss = max(worst_gauss, abs(a - h_over_T_gauss(n, phi)))
            t = 2 * stats.t.cdf(float(mp.sqrt(n + 1) * mp.tan(phi)), n + 1) - 1
            worst_t = max(worst_t, abs(float(a) - t))
    print(f"    max |W-ratio - incomplete beta|      = {mp.nstr(worst_beta, 3)}  (40-digit arithmetic)")
    print(f"    max |W-ratio - Gaussian coordinates| = {mp.nstr(worst_gauss, 3)}  (direct chi_(n+1) quadrature of 1 - 2E[Phibar(|X| tan phi)])")
    print(f"    max |W-ratio - Student t cdf|        = {worst_t:.2e}  (double precision)")
    # the proof's slope formula at phi = 0 is exact: n M_{n-1} M_1 / M_n = 1 / W_n(pi/2)
    dev = max(abs(n * mp.gamma(mp.mpf(n) / 2) / (mp.sqrt(mp.pi) * mp.gamma(mp.mpf(n + 1) / 2)) * W_full(n) - 1) for n in range(1, 400, 2))
    print(f"    max_n |n M_(n-1) M_1/M_n * W_n(pi/2) - 1| over odd n < 400: {mp.nstr(dev, 3)}")

    print("\n(d) exact shape margins vs the proof's bounds, odd n")
    ns = list(range(1, 2002, 2)) + [int(round(10 ** (e / 4))) | 1 for e in range(14, 29)]
    min_h, min_s = (mp.inf, None), (mp.inf, None)
    worst_gap_h, worst_gap_s = mp.inf, mp.inf
    prev_h, prev_s, mono = mp.inf, mp.inf, True
    for n in ns:
        phi0 = 1 / (4 * mp.sqrt(n))
        h_exact = h_over_T_beta(n, phi0)
        slope_exact = mp.cos(phi0) ** n / (W_full(n) * mp.sqrt(n))  # min over |phi| <= phi0, in units of T sqrt n
        mono = mono and h_exact <= prev_h and slope_exact <= prev_s
        prev_h, prev_s = h_exact, slope_exact
        if h_exact < min_h[0]:
            min_h = (h_exact, n)
        if slope_exact < min_s[0]:
            min_s = (slope_exact, n)
        if n >= 71:
            p_chi = mp.gammainc(mp.mpf(n + 1) / 2, 0, mp.mpf(n) / 4, regularized=True)
            h_bound = 1 - 2 * (pb + p_chi)
            ratio = mp.gamma(mp.mpf(n) / 2) / (mp.sqrt(mp.pi) * mp.gamma(mp.mpf(n + 1) / 2))
            s_bound = mp.sqrt(n) * (ratio - 2 * mp.tan(phi0))
            worst_gap_h = min(worst_gap_h, h_exact - h_bound)
            worst_gap_s = min(worst_gap_s, slope_exact - s_bound)
            assert h_bound >= mp.mpf("0.13") and s_bound >= mp.mpf("0.28"), n
    print(f"    min over odd n of exact h/T at phi = 1/(4 sqrt n): {mp.nstr(min_h[0], 6)} (at n = {min_h[1]}); limit 2 Phi(1/4) - 1 = {mp.nstr(1 - 2 * phibar(mp.mpf(1) / 4), 6)}")
    print(f"    min over odd n of exact band slope / (T sqrt n): {mp.nstr(min_s[0], 6)} (at n = {min_s[1]}); limit exp(-1/32) sqrt(2/pi) = {mp.nstr(mp.exp(-mp.mpf(1) / 32) * mp.sqrt(2 / mp.pi), 6)}")
    print(f"    proof's bounds (n >= 71) hold (>= 0.13, >= 0.28) and lie below the exact values: min gaps {mp.nstr(worst_gap_h, 4)}, {mp.nstr(worst_gap_s, 4)}")
    print(f"    n checked: {len(ns)} values, max n = {max(ns)}; both exact margins nonincreasing in n along this list: {mono}")
    rig_h = mp.mpf(31) / 128 * mp.sqrt(2 / mp.pi)
    rig_s = mp.mpf(31) / 32 * mp.sqrt(2 / mp.pi)
    print(f"    rigorous all-n bounds (cos t <= e^(-t^2/2), Bernoulli): h/T >= (31/128) sqrt(2/pi) = {mp.nstr(rig_h, 6)}, "
          f"slope/(T sqrt n) >= (31/32) sqrt(2/pi) = {mp.nstr(rig_s, 6)}")


if __name__ == "__main__":
    main()
