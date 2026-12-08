"""Audit 2, section D: spot checks of the one-dimensional lemmas on the actual Ferrers functions.

p_n^mu (normalised, int p^2 sin = 1, positive near 0) is computed by the stable three-term recurrence in the
degree (float64, vectorised), and by the same recurrence in mpmath where values underflow (polar caps, mu = n/2).
Checks: normalisation; zeros of p_n^{n/28} in I_n against ceil(rho_n^-); slopes at zeros against beta'_*,
zero spacing; band zeros of p_n^{n/2} (slopes vs beta_*, spacing, tau_1 vs theta_c and pi/4); Lemma 4.3 (decay),
Lemma 4.4 (log-derivative), Lemma 7.3 (|P_cap| <= pi_1^c) for n = 1008; F(pi/2) >= 1/pi.
Run: nice -n 10 python3 ferrers_spot.py > ferrers_spot.txt
"""
import math

import mpmath as mp
import numpy as np

TH1 = 0.09706324851341022882
SIG1 = 5.0615392251009269434
MU = 1.0 / 28


def logcoef(m):
    return 0.5 * math.log((2 * m + 1) / 2) + 0.5 * math.lgamma(2 * m + 1) - m * math.log(2) - math.lgamma(m + 1)


def pnm(n, m, th):
    """returns p_n^m(th), p_n^m'(th), p_{n-1}^m(th) (float64 arrays)."""
    th = np.asarray(th, dtype=float)
    x, s = np.cos(th), np.sin(th)
    pm2 = np.exp(logcoef(m) + m * np.log(s))
    if n == m:
        p, pm1 = pm2, np.zeros_like(pm2)
    else:
        pm1 = pm2
        p = x * math.sqrt(2 * m + 3) * pm2
        pm2 = pm1
        for k in range(m + 2, n + 1):
            a = math.sqrt((4 * k * k - 1) / (k * k - m * m))
            b = math.sqrt((2 * k + 1) * ((k - 1) ** 2 - m * m) / ((k * k - m * m) * (2 * k - 3)))
            p, pm1 = a * x * p - b * pm1, p
        # pm1 is now p_{n-1}
    dp = (n * x * p - math.sqrt((2 * n + 1) * (n * n - m * m) / (2 * n - 1)) * pm1) / s
    return p, dp, pm1


def pnm_mp(n, m, th):
    th = mp.mpf(th)
    x, s = mp.cos(th), mp.sin(th)
    c = mp.sqrt(mp.mpf(2 * m + 1) / 2 * mp.factorial(2 * m)) / (mp.mpf(2) ** m * mp.factorial(m))
    pm1 = c * s ** m
    if n == m:
        return pm1, None
    p = x * mp.sqrt(2 * m + 3) * pm1
    for k in range(m + 2, n + 1):
        a = mp.sqrt(mp.mpf(4 * k * k - 1) / (k * k - m * m))
        b = mp.sqrt(mp.mpf(2 * k + 1) * ((k - 1) ** 2 - m * m) / ((k * k - m * m) * (2 * k - 3)))
        p, pm1 = a * x * p - b * pm1, p
    dp = (n * x * p - mp.sqrt(mp.mpf(2 * n + 1) * (n * n - m * m) / (2 * n - 1)) * pm1) / s
    return p, dp


def zeros(n, m, a, b, h):
    g = np.arange(a, b + h, h)
    v = pnm(n, m, g)[0]
    idx = np.where(np.sign(v[:-1]) * np.sign(v[1:]) < 0)[0]
    out = []
    for i in idx:
        lo_, hi_ = g[i], g[i + 1]
        flo = pnm(n, m, [lo_])[0][0]
        for _ in range(60):
            mid = 0.5 * (lo_ + hi_)
            fm = pnm(n, m, [mid])[0][0]
            if np.sign(fm) == np.sign(flo):
                lo_, flo = mid, fm
            else:
                hi_ = mid
        out.append(0.5 * (lo_ + hi_))
    return np.array(out)


print("== recurrence vs mpmath.legenp (n = 12, m = 5), normalisation ==")
n, m = 12, 5
for th in [0.3, 1.1, 2.0]:
    ref = (mp.sqrt(mp.mpf(2 * n + 1) / 2 * mp.factorial(n - m) / mp.factorial(n + m))
           * mp.legenp(n, m, mp.cos(th)) * (-1) ** m)
    print("  th = %.1f: recurrence %.15e, legenp %.15e" % (th, pnm(n, m, [th])[0][0], float(ref)))
for (n, m) in [(1008, 36), (1008, 504)]:
    g = np.linspace(1e-9, math.pi - 1e-9, 400001)
    v = pnm(n, m, g)[0]
    print("  n = %d, mu = %d: int_0^pi p^2 sin = %.10f (trapezoid)" % (n, m, np.trapezoid(v * v * np.sin(g), g)))
print()

print("== cap zeros of p_n^{n/28} in I_n = [arcsin(1/28)+eta, theta_1 - n^-1/2] ==")
RHO = {(1008, "0.005"): 3.514, (2128, "0.005"): 15.311, (2268, "0.002"): 17.704, (6188, "0.001"): 67.163}
for (n, eta) in RHO:
    mm = n // 28
    e = float(eta)
    tha, thb = math.asin(MU) + e, TH1 - n ** -0.5
    z = zeros(n, mm, math.asin(MU), 0.12, 2e-5)
    zin = z[(z >= tha) & (z <= thb)]
    dz = pnm(n, mm, zin)[1]
    q = 1 - MU ** 2 / math.sin(tha) ** 2
    bp = n * math.sqrt(q) / math.sqrt(math.pi)
    sp = np.diff(z).min()
    print("  n = %d, eta = %s: rho_n = %d zeros in I_n (paper: >= ceil(rho^-) = %d); min |p'| at them = %.2f "
          "(beta'_* = %.2f, ratio %.3f); min spacing of zeros in (arcsin mu, 0.12) = %.6f >= pi/(n+1/2) = %.6f: %s"
          % (n, eta, len(zin), math.ceil(RHO[(n, eta)]), np.abs(dz).min(), bp, np.abs(dz).min() / bp, sp,
             math.pi / (n + 0.5), sp >= math.pi / (n + 0.5)))
print()

print("== band zeros of p_n^{n/2}, n = 1008 ==")
n, m = 1008, 504
z = zeros(n, m, 0.45, math.pi - 0.45, 2e-5)
dz = pnm(n, m, z)[1]
bst = (math.pi / 2 * (n * n - 1)) ** (1 / 3) / math.sqrt(math.pi)
thc = math.asin(math.sqrt(m * m - 0.25) / (n + 0.5))
print("  number of zeros = %d (expected m = %d); tau_1 = %.6f, theta_c(m) = %.6f, tau_1 < pi/4: %s"
      % (len(z), m, z[0], thc, z[0] < math.pi / 4))
print("  min |p'(tau_i)| = %.3f vs beta_* = %.3f (ratio %.3f); min spacing = %.6f vs pi/(n+1/2) = %.6f"
      % (np.abs(dz).min(), bst, np.abs(dz).min() / bst, np.diff(z).min(), math.pi / (n + 0.5)))
rb = bst / (40 * math.sqrt(2) * n * n * math.sqrt(n + 0.5))
c1 = (1 - 1 / (2 * math.pi)) / math.pi
worst = np.inf
for i in range(len(z) - 1):
    g = np.linspace(z[i] + rb / 2, z[i + 1] - rb / 2, 400)
    worst = min(worst, np.abs(pnm(n, m, g)[0]).min())
print("  Lemma 4.10(4): min over rows of min |p| on [tau_i + r_b/2, tau_(i+1) - r_b/2] = %.3e vs c_1 beta_* r_b = %.3e"
      % (worst, c1 * bst * rb))
print()

print("== polar cap behaviour of p_n^{n/2}, n = 1008 (mpmath, 30 digits) ==")
mp.mp.dps = 30
n, m = 1008, 504
eps = mp.mpf(n) ** -6


def S(t):
    t = mp.mpf(t)
    s, c = mp.sin(t), mp.cos(t)
    return mp.atanh(mp.sqrt(1 - 4 * s * s) / c) / 2 - mp.acosh(2 * c / mp.sqrt(3))


def Delta_of(n, t):
    return ((1 + mp.mpf(1) / (4 * n)) * mp.log(mp.sqrt(3)) + mp.acosh(mp.cot(t) / mp.sqrt(3)) / (2 * n)
            + n * mp.sqrt(4 * n + 5) / (2 * mp.sqrt(3) * mp.sqrt(n * n - 1) * (2 * n - 1)))


worst43, worst44 = mp.mpf(0), mp.mpf(0)
for t in [0.005, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.0970632, 0.1]:
    pv, dpv = pnm_mp(n, m, t)
    bound = mp.sqrt((2 * n + 1) / (4 * mp.sin(t))) * mp.e ** Delta_of(n, mp.mpf(t)) * mp.e ** (-n * S(t))
    worst43 = max(worst43, pv / bound)
    worst44 = max(worst44, abs(dpv) / pv * 2 * mp.sin(t) / (n + 4))
print("  Lemma 4.3: max over 12 points in (0, 0.1] of p / bound = %s (must be <= 1)" % mp.nstr(worst43, 6))
print("  Lemma 4.4: max of |p'|/p * 2 sin / (n+4) = %s (must be <= 1)" % mp.nstr(worst44, 6))
eta = mp.mpf("0.005")
tha = mp.asin(MU) + eta
q = 1 - mp.mpf(MU) ** 2 / mp.sin(tha) ** 2
om = mp.sqrt(n + mp.mpf(1) / 2)
rc = n * mp.sqrt(q) / mp.sqrt(mp.pi) / (40 * mp.sqrt(2) * n * n * om)
pi1c = ((1 + eps) * mp.sqrt((2 * n + 1) / (4 * mp.mpf(MU))) * mp.e ** Delta_of(n, mp.asin(MU)) * mp.mpf(2) ** (-n)
        * mp.e ** (-SIG1 * (mp.sqrt(n) - n * rc)))
lo_t = tha - rc
supv = max(pnm_mp(n, m, lo_t + k * (TH1 - n ** -0.5 + rc - lo_t) / 40)[0]
           + eps * mp.sin(lo_t + k * (TH1 - n ** -0.5 + rc - lo_t) / 40) ** n for k in range(41))
print("  Lemma 7.3 (eta = 0.005): sup over 41 points of Omega_c of p + eps sin^n = %s ; pi_1^c = %s ; ratio %s"
      % (mp.nstr(supv, 6), mp.nstr(pi1c, 6), mp.nstr(supv / pi1c, 6)))
t = 2 ** -1008 * mp.mpf(1008) ** -10
print("  t = 2^-n n^-10 = %s; P_cap / t at the inner edge theta_a - r_c: %s" % (
    mp.nstr(t, 6), mp.nstr((pnm_mp(n, m, lo_t)[0] + eps * mp.sin(lo_t) ** n) / t, 6)))
print()

print("== Sonin-Polya value F(pi/2) >= 1/pi ==")
for (n, m) in [(1008, 504), (1008, 36), (2268, 81), (1009, 36)]:
    p0, dp0, _ = pnm(n, m, [math.pi / 2])
    Q = (n + 0.5) ** 2 - (m * m - 0.25)
    F = p0[0] ** 2 + dp0[0] ** 2 / Q
    print("  n = %d, mu = %d: F(pi/2) = %.6f >= 1/pi = %.6f: %s" % (n, m, F, 1 / math.pi, F >= 1 / math.pi))
