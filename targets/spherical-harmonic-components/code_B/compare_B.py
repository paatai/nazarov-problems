"""Numerical (40 digits, not interval): guaranteed counts K_L(n) = m(m-1) + (n/L)(ceil(rho^-) - 1) for L = 13 and L = 14,
with eta chosen as the smallest value allowed by the binding condition kappa_h <= 1/2 (rounded up to 1e-6), at n near
given sizes (n in 26N resp. 28N). The other cap conditions have huge margins there (checked: C2 and r_c <= eta/4).
Run: timeout 900 nice -n 10 python3 compare_B.py > compare_B.txt
"""
import mpmath as mp

mp.mp.dps = 40


def S(t):
    s, c = mp.sin(t), mp.cos(t)
    return mp.atanh(mp.sqrt(1 - 4 * s * s) / c) / 2 - mp.acosh(2 * c / mp.sqrt(3))


TH1 = mp.findroot(lambda t: S(t) - mp.log(2), mp.mpf("0.097"))


def G(mu, t):
    s, c = mp.sin(t), mp.cos(t)
    return mp.pi / 2 * (1 - mu) - mp.asin(c / mp.sqrt(1 - mu * mu)) + mu * mp.atan(mu * c / mp.sqrt(s * s - mu * mu))


def data(L, n):
    mu = mp.mpf(1) / (2 * L)
    am = mp.asin(mu)
    qf = lambda e: 1 - mu ** 2 / mp.sin(am + e) ** 2
    kap = lambda e: L / (n * qf(e / 2) ** 1.5)
    lo, hi = mp.mpf("1e-9"), TH1 - am
    for _ in range(200):
        mid = (lo + hi) / 2
        if kap(mid) <= 0.5:
            hi = mid
        else:
            lo = mid
    eta = mp.ceil(hi * 10 ** 6) / 10 ** 6
    q = qf(eta)
    om = mp.sqrt(n + mp.mpf(1) / 2)
    rc = mp.pi ** -0.5 * n * mp.sqrt(q) / (40 * mp.sqrt(2) * n * n * om)
    ok = (am + eta < TH1 - 1 / mp.sqrt(n)) and (4 * rc <= eta) and kap(eta) <= 0.5
    I = G(mu, TH1) - G(mu, am + eta)
    rho = n / mp.pi * (I - 1 / mp.sqrt(n)) - 1 - mp.log((1 + mp.mpf(1) / n) ** 2 / q) / (4 * mp.pi)
    m = n // 2
    K = m * (m - 1) + (n // L) * max(int(mp.ceil(rho)) - 1, 0)
    return eta, rho, K, ok


print("L = 13 vs L = 14: guaranteed count per n^2 (eta = smallest value with kappa_h <= 1/2)")
print("%9s | %9s %9s %10s %13s | %9s %9s %10s %13s | %s" % ("size", "n13", "eta13", "rho13", "K13/n^2", "n14", "eta14", "rho14",
                                                             "K14/n^2", "better"))
for size in [2200, 5000, 10 ** 4, 3 * 10 ** 4, 10 ** 5, 2 * 10 ** 5, 3 * 10 ** 5, 5 * 10 ** 5, 10 ** 6, 3 * 10 ** 6, 10 ** 7, 10 ** 8]:
    n13 = 26 * round(size / 26)
    n14 = 28 * round(size / 28)
    e13, r13, K13, ok13 = data(13, n13)
    e14, r14, K14, ok14 = data(14, n14)
    f13 = mp.mpf(K13) / n13 ** 2
    f14 = mp.mpf(K14) / n14 ** 2
    print("%9d | %9d %9s %10s %13s | %9d %9s %10s %13s | %s%s" % (
        size, n13, mp.nstr(e13, 6), mp.nstr(r13, 8), mp.nstr(f13, 10), n14, mp.nstr(e14, 6), mp.nstr(r14, 8), mp.nstr(f14, 10),
        "L=13" if f13 > f14 else "L=14", "" if (ok13 and ok14) else "  (condition check failed)"))
print("limits: 1/4 + c_0(1/26) = %s, 1/4 + c_0(1/28) = %s" % (
    mp.nstr(mp.mpf(1) / 4 + G(mp.mpf(1) / 26, TH1) / (13 * mp.pi), 15), mp.nstr(mp.mpf(1) / 4 + G(mp.mpf(1) / 28, TH1) / (14 * mp.pi), 15)))
