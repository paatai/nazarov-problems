"""Paper audit 1: rigorous (interval) re-check of the band and cap conditions and of rho_n^-.

Independent of code/: theta_1 and sigma_1 are re-enclosed here; sin(arcsin mu + x) is computed from the
exact identity mu cos x + sqrt(1-mu^2) sin x; arcsin/arctan are enclosed by endpoint checks with interval
sin/tan (monotone); I(eta) is enclosed both by the closed form G_mu and by left/right Riemann sums of the
increasing integrand (no closed form).  Every printed ratio is the UPPER end of an interval enclosure.
Run:  timeout 900 nice -n 10 python3 iv_conditions.py > iv_conditions.txt
"""
import mpmath as mp

mp.mp.dps = 60
iv = mp.iv
iv.dps = 60
TINY = mp.mpf(10) ** -55


def I(x):
    return iv.mpf(x)


def lo(x):
    return mp.mpf(x.a)


def hi(x):
    return mp.mpf(x.b)


def up(x, d=6):
    return mp.nstr(hi(x), d)


def iv_asin(y):
    a, b = mp.asin(lo(y)) - TINY, mp.asin(hi(y)) + TINY
    assert hi(iv.sin(I(a))) <= lo(y) and lo(iv.sin(I(b))) >= hi(y)
    return iv.mpf([a, b])


def iv_atan(y):
    a, b = mp.atan(lo(y)) - TINY, mp.atan(hi(y)) + TINY
    assert hi(iv.tan(I(a))) <= lo(y) and lo(iv.tan(I(b))) >= hi(y)
    return iv.mpf([a, b])


PI = iv.pi
MU = I(1) / 28
SQ = iv.sqrt(1 - MU * MU)          # cos(arcsin mu) = sqrt(783)/28
LOG2 = iv.log(I(2))


def S_iv(t):
    s, c = iv.sin(t), iv.cos(t)
    w = iv.sqrt(1 - 4 * s * s) / c
    x = 2 * c / iv.sqrt(I(3))
    return iv.log((1 + w) / (1 - w)) / 4 - iv.log(x + iv.sqrt(x * x - 1))


def S_f(t):
    s, c = mp.sin(t), mp.cos(t)
    return mp.atanh(mp.sqrt(1 - 4 * s * s) / c) / 2 - mp.acosh(2 * c / mp.sqrt(3))


th = mp.findroot(lambda t: S_f(t) - mp.log(2), mp.mpf("0.097"))
a, b = th - mp.mpf(10) ** -45, th + mp.mpf(10) ** -45
assert lo(S_iv(I(a))) > hi(LOG2) and hi(S_iv(I(b))) < lo(LOG2)      # S decreasing
TH1 = iv.mpf([a, b])
SIG1 = iv.mpf([lo(iv.sqrt(1 / (4 * iv.sin(I(b)) ** 2) - 1)), hi(iv.sqrt(1 / (4 * iv.sin(I(a)) ** 2) - 1))])
ASMU = iv_asin(MU)
print("theta_1 in [%s, %s]" % (mp.nstr(a, 25), mp.nstr(b, 25)))
print("sigma_1 in [%s, %s]" % (mp.nstr(lo(SIG1), 20), mp.nstr(hi(SIG1), 20)))
print("arcsin(1/28) in [%s, %s]" % (mp.nstr(lo(ASMU), 20), mp.nstr(hi(ASMU), 20)))


def sin_asmu_plus(x):
    return MU * iv.cos(x) + SQ * iv.sin(x)


def G_iv(t):
    s, c = iv.sin(t), iv.cos(t)
    return PI / 2 * (1 - MU) - iv_asin(c / SQ) + MU * iv_atan(MU * c / iv.sqrt(s * s - MU * MU))


def I_closed(eta):
    return G_iv(TH1) - G_iv(ASMU + I(eta))


def I_riemann(eta, N=20000):
    # integrand f = sqrt(1 - mu^2/sin^2) is increasing; [A_hi, B_lo] subset [theta_a, theta_1] subset [A_lo, B_hi]
    ta = ASMU + I(eta)
    f = lambda x: iv.sqrt(1 - MU * MU / iv.sin(x) ** 2)
    # lower: left sum on [hi(ta), lo(TH1)]
    A, B = I(hi(ta)), I(lo(TH1))
    h = (B - A) / N
    acc = I(0)
    for k in range(N):
        acc += f(A + k * h)
    low = lo(h * acc)
    # upper: right sum on [lo(ta), hi(TH1)]
    A, B = I(lo(ta)), I(hi(TH1))
    h = (B - A) / N
    acc = I(0)
    for k in range(1, N + 1):
        acc += f(A + k * h)
    upp = hi(h * acc)
    return low, upp


def band(n):
    n = I(n)
    om = iv.sqrt(n + I(1) / 2)
    eps = n ** -6
    t = I(2) ** (-n) * n ** -10
    bst = PI ** (-I(1) / 2) * iv.exp(iv.log(PI / 2 * (n * n - 1)) / 3)
    rb = bst / (40 * iv.sqrt(I(2)) * n * n * om)
    c1 = (1 - 1 / (2 * PI)) / PI
    b2 = c1 * bst * rb
    p1 = eps + t * om
    gb = iv.exp(2 * n * rb) * (1 / I("0.49") + 4 * n * rb) + 12 * n ** -4 * om
    sthc = iv.sqrt(n * n - 1) / (2 * n + 1)
    return dict(beta_star=bst, r_b=rb, beta_2=b2, pi1b=p1, g_b=gb, sin_thc=sthc,
                B0=4 * (n + 1) * rb / PI, B1=32 * om / n ** 4, B2=64 * eps * n * gb ** 2 / (7 * bst),
                B3=p1 / (I("0.495") * bst * rb * n * rb / PI), B4=p1 / (b2 * n * rb / PI))


def cap(n, eta):
    n = I(n)
    e = I(eta)
    om = iv.sqrt(n + I(1) / 2)
    eps = n ** -6
    sa = sin_asmu_plus(e)
    q = 1 - MU * MU / sa ** 2
    q2 = 1 - MU * MU / sin_asmu_plus(e / 2) ** 2
    bsp = PI ** (-I(1) / 2) * n * iv.sqrt(q)
    rc = bsp / (40 * iv.sqrt(I(2)) * n * n * om)
    kh = 14 / (n * q2 * iv.sqrt(q2))
    b2c = PI ** (-I(3) / 2) * (1 - kh) * n * iv.sqrt(q2) * rc
    x = iv.sqrt(I(783)) / iv.sqrt(I(3))
    Dn = ((1 + 1 / (4 * n)) * iv.log(iv.sqrt(I(3))) + iv.log(x + iv.sqrt(x * x - 1)) / (2 * n)
          + n * iv.sqrt(4 * n + 5) / (2 * iv.sqrt(I(3)) * iv.sqrt(n * n - 1) * (2 * n - 1)))
    Lam = (1 + eps) * iv.sqrt(7 * (2 * n + 1)) * iv.exp(Dn) * n ** 10 * iv.exp(-SIG1 * iv.sqrt(n)) * iv.exp(SIG1 * n * rc)
    slow = sin_asmu_plus(e - rc)
    Vc = iv.exp(rc * (n + 4) / slow)
    G1 = Vc * (n / slow + 784 * n * n * rc)
    tha = ASMU + e
    d = dict(q=q, q2=q2, beta_p=bsp, r_c=rc, kappa_h=kh, Delta_n=Dn, Lambda=Lam, G_1=G1, s_low=slow)
    d["C0"] = rc / (e / 2)
    d["C1"] = kh * 2
    d["C2"] = tha / (TH1 - 1 / iv.sqrt(n))
    d["C3"] = 4 * (n + 1) * rc / PI
    d["C4"] = 8 * G1 ** 2 * Lam / (n * bsp)
    d["C5"] = Lam / (I("0.495") * bsp * rc * n * rc / PI)
    d["C6"] = Lam / (b2c * n * rc / PI)
    d["slow_gt_mu"] = lo(slow) > hi(MU)
    return d


def rho_minus(n, eta, Ival):
    n = I(n)
    q = 1 - MU * MU / sin_asmu_plus(I(eta)) ** 2
    return n / PI * (Ival - 1 / iv.sqrt(n)) - 1 - iv.log((1 + 1 / n) ** 2 / q) / (4 * PI)


print()
print("== band, n = 1008 (upper ends of interval enclosures) ==")
d = band(1008)
for k in ["beta_star", "r_b", "beta_2", "pi1b", "g_b", "sin_thc"]:
    print("  %-9s in [%s, %s]" % (k, mp.nstr(lo(d[k]), 9), mp.nstr(hi(d[k]), 9)))
for k in ["B0", "B1", "B2", "B3", "B4"]:
    print("  ratio %s <= %s   (< 1: %s)" % (k, up(d[k]), hi(d[k]) < 1))
print("  sin theta_c(m) >= 0.4997: %s ; g_b <= 2.042: %s" % (lo(d["sin_thc"]) >= mp.mpf("0.4997"), hi(d["g_b"]) <= mp.mpf("2.042")))

print()
print("== caps at n = N_0(eta) (upper ends of interval enclosures) ==")
for (n, eta) in [(1008, "0.005"), (2268, "0.002"), (6188, "0.001")]:
    d = cap(n, eta)
    print("n = %d, eta = %s: kappa_h in [%s, %s]; s_low > mu: %s" % (n, eta, mp.nstr(lo(d["kappa_h"]), 12),
                                                                   mp.nstr(hi(d["kappa_h"]), 12), d["slow_gt_mu"]))
    print("   " + "  ".join("%s<=%s" % (k, up(d[k], 5)) for k in ["C0", "C1", "C2", "C3", "C4", "C5", "C6"]))
    print("   all (C0)-(C6) < 1 rigorously: %s" % all(hi(d[k]) < 1 for k in ["C0", "C1", "C2", "C3", "C4", "C5", "C6"]))

print()
print("== failure one step below N_0 (lower ends) ==")
for (n, eta) in [(2240, "0.002"), (6160, "0.001")]:
    d = cap(n, eta)
    print("n = %d, eta = %s: ratio C1 >= %s (fails: %s)" % (n, eta, mp.nstr(lo(d["C1"]), 8), lo(d["C1"]) > 1))

print()
print("== I(eta): closed form (interval) and Riemann sums (independent) ==")
IV = {}
for eta in ["0.005", "0.002", "0.001"]:
    Ic = I_closed(eta)
    rl, ru = I_riemann(eta)
    IV[eta] = iv.mpf([max(lo(Ic), rl), min(hi(Ic), ru)])
    print("eta = %s: closed form in [%s, %s]; Riemann sums in [%s, %s]" % (eta, mp.nstr(lo(Ic), 14), mp.nstr(hi(Ic), 14),
                                                                         mp.nstr(rl, 10), mp.nstr(ru, 10)))
print()
print("== rho_n^- (interval) ==")
for (n, eta) in [(2100, "0.005"), (2128, "0.005"), (2240, "0.005"), (2268, "0.002"), (1008, "0.005"), (2016, "0.005"), (6188, "0.001")]:
    r = rho_minus(n, eta, IV[eta])
    print("n = %5d, eta = %s: rho^- in [%s, %s]" % (n, eta, mp.nstr(lo(r), 10), mp.nstr(hi(r), 10)))
r = rho_minus(2128, "0.005", I(lo(IV["0.005"])))
print("rho^-_2128 > 15 rigorously: %s" % (lo(r) > 15))
r = rho_minus(2268, "0.002", I(lo(IV["0.002"])))
print("rho^-_2268 > 17 rigorously: %s" % (lo(r) > 17))

print()
print("== Remark 8.2 instances (eta adapted to n): interval check ==")
for (n, eta) in [(2044, "0.00214"), (2072, "0.00212"), (2100, "0.0021")]:
    d = cap(n, eta)
    rl, ru = I_riemann(eta, 4000)
    r = rho_minus(n, eta, I(rl))
    print("n = %d, eta = %s: C1 in [%s, %s]; max other ratio <= %s; rho^- >= %s" % (
        n, eta, mp.nstr(lo(d["C1"]), 8), mp.nstr(hi(d["C1"]), 8),
        mp.nstr(max(hi(d[k]) for k in ["C0", "C2", "C3", "C4", "C5", "C6"]), 4), mp.nstr(lo(r), 8)))
