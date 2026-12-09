"""Floating-point scan (40 digits) for the ratio L = 13 (m' = n/26, mu' = 1/26): the cap conditions of
constructor_B.md section 3.3, N_0(eta), and the first n in 26N with rho^- > 14 (count > m(m+1)).
Evidence only; the inequalities used in proofs are certified in certify_B.py.
Run: nice -n 10 python3 scan_L13.py > scan_L13.txt
"""
import mpmath as mp

mp.mp.dps = 40
MU = mp.mpf(1) / 26
L = 13
LAM = 26


def S(t):
    s, c = mp.sin(t), mp.cos(t)
    return mp.atanh(mp.sqrt(1 - 4 * s * s) / c) / 2 - mp.acosh(2 * c / mp.sqrt(3))


TH1 = mp.findroot(lambda t: S(t) - mp.log(2), mp.mpf('0.097'))
SIG1 = mp.sqrt(1 / (4 * mp.sin(TH1) ** 2) - 1)
ASMU = mp.asin(MU)


def G(mu, t):
    s, c = mp.sin(t), mp.cos(t)
    return (mp.pi / 2 * (1 - mu) - mp.asin(c / mp.sqrt(1 - mu * mu))
            + mu * mp.atan(mu * c / mp.sqrt(s * s - mu * mu)))


def Ieta(eta):
    return G(MU, TH1) - G(MU, ASMU + eta)


def delta_n(n):
    return ((1 + 1 / (4 * n)) * mp.log(mp.sqrt(3)) + mp.acosh(mp.cot(ASMU) / mp.sqrt(3)) / (2 * n)
            + n * mp.sqrt(4 * n + 5) / (2 * mp.sqrt(3) * mp.sqrt(n * n - 1) * (2 * n - 1)))


def cap(n, eta):
    n, eta = mp.mpf(n), mp.mpf(eta)
    om = mp.sqrt(n + mp.mpf(1) / 2)
    eps = n ** -6
    tha = ASMU + eta
    q = 1 - MU ** 2 / mp.sin(tha) ** 2
    q2 = 1 - MU ** 2 / mp.sin(ASMU + eta / 2) ** 2
    bp = n * mp.sqrt(q) / mp.sqrt(mp.pi)
    rc = bp / (40 * mp.sqrt(2) * n * n * om)
    kh = L / (n * q2 ** mp.mpf(1.5))
    b2c = (1 - kh) * n * mp.sqrt(q2) * rc / mp.pi ** mp.mpf(1.5)
    Dn = delta_n(n)
    Xt = n ** 10 * mp.exp(-SIG1 * (mp.sqrt(n) - 2 * n * rc))          # X/t
    Lp = mp.sqrt((2 * n + 1) / (4 * MU)) * mp.exp(Dn) * Xt            # Lambda_p = pi_p/t
    Lam = (1 + eps) * Lp
    slow = mp.sin(tha - 2 * rc)
    GE = mp.exp(n * rc / slow) * (n / slow + LAM ** 2 * n * n * rc)
    R = {"C0'": 4 * rc / eta,
         "C1": kh / mp.mpf(0.5),
         "C2": tha / (TH1 - 1 / mp.sqrt(n)),
         "C3": 4 * (n + 1) * rc / mp.pi,
         "C5'": Lam / (mp.mpf(3) / 4 * mp.mpf('0.495') * bp * rc * n * rc / mp.pi),
         "C6'": Lam / (mp.mpf(3) / 4 * b2c * n * rc / mp.pi),
         "C7": 104 * Lp / (mp.mpf('0.991') * bp * rc),
         "C8": Lp * (L * n / slow + LAM ** 3 / 2 * bp / om) / (mp.mpf('0.491') * bp),
         "C9": 16 * GE ** 2 * eps * Xt / (n * bp),
         "C10": 2 * rc * mp.sqrt(n)}
    return dict(q=q, q2=q2, bp=bp, rc=rc, kh=kh, Dn=Dn, Lp=Lp, slow=slow, GE=GE), R


def ok(n, eta):
    d, R = cap(n, eta)
    return all(v < 1 for v in R.values()) and mp.mpf(eta) < TH1 - ASMU


def rho_minus(n, eta):
    n, eta = mp.mpf(n), mp.mpf(eta)
    q = 1 - MU ** 2 / mp.sin(ASMU + eta) ** 2
    return n / mp.pi * (Ieta(eta) - 1 / mp.sqrt(n)) - 1 - mp.log((1 + 1 / n) ** 2 / q) / (4 * mp.pi)


print("L = 13: theta_1 =", mp.nstr(TH1, 20), " sigma_1 =", mp.nstr(SIG1, 20), " arcsin(1/26) =", mp.nstr(ASMU, 20))
print("c_0(1/26) =", mp.nstr(2 * MU / mp.pi * G(MU, TH1), 25))
print()
print("N_0(eta) = first n in 26N, n >= 1008, at which all conditions hold (and they hold up to 2e5):")
N0 = {}
for eta in ['0.01', '0.005', '0.003', '0.002', '0.0015', '0.001']:
    n = 26 * ((1008 + 25) // 26)
    while not ok(n, eta):
        n += 26
    N0[eta] = n
    d, R = cap(n, eta)
    worst = max(R, key=lambda k: R[k])
    print("  eta = %-6s N_0 = %5d  I(eta) = %s  c_0(1/26,eta) = %s  binding: %s ratio %s" % (
        eta, n, mp.nstr(Ieta(mp.mpf(eta)), 10), mp.nstr(2 * MU / mp.pi * Ieta(mp.mpf(eta)), 10), worst,
        mp.nstr(R[worst], 6)))
    print("      ratios at N_0:", ", ".join("%s %s" % (k, mp.nstr(v, 3)) for k, v in R.items()))
    if eta in ('0.005', '0.002', '0.001'):
        bad = [m for m in range(n, 200001, 26 * 37) if not ok(m, eta)]
        print("      check of n = N_0 + 962k up to 2e5: failures =", bad[:5])
print()
print("Threshold: the guaranteed count m(m-1) + 2m'(ceil(rho^-) - 1) exceeds m(m+1) iff rho^- > 14.")
for eta in ['0.005', '0.004', '0.003', '0.0025', '0.002']:
    n = 26 * 39
    while rho_minus(n, eta) <= 14:
        n += 26
    print("  eta = %-6s first n with rho^- > 14: n = %d (rho^- = %s; at n-26: %s); conditions hold there: %s" % (
        eta, n, mp.nstr(rho_minus(n, eta), 8), mp.nstr(rho_minus(n - 26, eta), 8), ok(n, eta)))
print()
print("Best eta per n near the threshold (eta on a grid of step 1e-5, admissible = all conditions hold):")
for n in range(2028, 2340, 26):
    best = None
    for k in range(100, 1000):
        eta = mp.mpf(k) / 100000
        if not ok(n, eta):
            continue
        r = rho_minus(n, eta)
        if best is None or r > best[1]:
            best = (eta, r)
    if best:
        print("  n = %d: best eta = %s, rho^- = %s %s" % (n, mp.nstr(best[0], 5), mp.nstr(best[1], 8),
                                                        "> 14" if best[1] > 14 else ""))
print()
print("Guaranteed counts N = m(m-1) + 2m'(ceil(rho^-)-1) for L = 13 vs L = 14 (paper Table 3):")
for (n, eta) in [(2236, '0.005'), (2340, '0.002'), (6396, '0.001'), (28002, '0.001'), (100802, '0.001')]:
    m, mm = n // 2, n // 26
    r = rho_minus(n, eta)
    k = int(mp.ceil(r))
    N = m * (m - 1) + 2 * mm * (k - 1)
    print("  n = %6d eta = %s: rho^- = %s, N >= %d, m(m+1) = %d, N/n^2 = %s, conditions: %s" % (
        n, eta, mp.nstr(r, 8), N, m * (m + 1), mp.nstr(mp.mpf(N) / n ** 2, 8), ok(n, eta)))
