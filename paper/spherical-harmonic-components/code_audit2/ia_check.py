"""Audit 2: interval-arithmetic re-verification of the explicit conditions of the paper.

Independent of code/: theta_1 is found from the closed form of S (checked against quadrature of sigma),
c_0(1/28) is recomputed by plain quadrature and certified from the closed form of G_mu (both closed forms
were differentiated by hand in the audit).  Every inequality below is decided from interval endpoints
(mpmath.iv, 50 digits); a line "OK" means the upper endpoint of the ratio is < 1 (or the stated bound holds).
Run: nice -n 10 python3 ia_check.py > ia_check.txt
"""
import mpmath as mp

mp.mp.dps = 60
iv = mp.iv
iv.dps = 50
TINY = mp.mpf(10) ** -44


def I(x):
    return iv.mpf(x)


def lo(x):
    return mp.mpf(x.a)


def hi(x):
    return mp.mpf(x.b)


def iv_asin(y):
    a, b = mp.asin(lo(y)) - TINY, mp.asin(hi(y)) + TINY
    assert hi(iv.sin(I(a))) <= lo(y) and lo(iv.sin(I(b))) >= hi(y)
    return iv.mpf([a, b])


def iv_atan(y):
    a, b = mp.atan(lo(y)) - TINY, mp.atan(hi(y)) + TINY
    assert hi(iv.tan(I(a))) <= lo(y) and lo(iv.tan(I(b))) >= hi(y)
    return iv.mpf([a, b])


def iv_acosh(x):
    return iv.log(x + iv.sqrt(x * x - 1))


def iv_atanh(x):
    return iv.log((1 + x) / (1 - x)) / 2


def iv_cbrt(x):
    return iv.exp(iv.log(x) / 3)


PI = iv.pi
LOG2 = iv.log(I(2))
MU = I(1) / 28


def S_iv(t):
    s, c = iv.sin(t), iv.cos(t)
    return iv_atanh(iv.sqrt(1 - 4 * s * s) / c) / 2 - iv_acosh(2 * c / iv.sqrt(I(3)))


def S_mp(t):
    s, c = mp.sin(t), mp.cos(t)
    return mp.atanh(mp.sqrt(1 - 4 * s * s) / c) / 2 - mp.acosh(2 * c / mp.sqrt(3))


def G_iv(mu, t):
    s, c = iv.sin(t), iv.cos(t)
    return PI / 2 * (1 - mu) - iv_asin(c / iv.sqrt(1 - mu * mu)) + mu * iv_atan(mu * c / iv.sqrt(s * s - mu * mu))


def p(x, k=12):
    return "[%s, %s]" % (mp.nstr(lo(x), k), mp.nstr(hi(x), k))


# ---------------- theta_1, sigma_1, c_0 ----------------
print("== theta_1, sigma_1, c_0(1/28) ==")
sig = lambda u: mp.sqrt(1 / (4 * mp.sin(u) ** 2) - 1)
Squad = lambda t: mp.quad(sig, [t, mp.pi / 6])
th_quad = mp.findroot(lambda t: Squad(t) - mp.log(2), mp.mpf("0.097"))
th_cf = mp.findroot(lambda t: S_mp(t) - mp.log(2), mp.mpf("0.097"))
print("theta_1 from quadrature of sigma :", mp.nstr(th_quad, 30))
print("theta_1 from closed form of S    :", mp.nstr(th_cf, 30), " difference", mp.nstr(th_quad - th_cf, 3))
w = mp.mpf(10) ** -40
TH1 = iv.mpf([th_cf - w, th_cf + w])
assert lo(S_iv(I(th_cf - w))) > hi(LOG2) and hi(S_iv(I(th_cf + w))) < lo(LOG2)
print("certified: theta_1 in", p(TH1, 30), "(S decreasing; S(lo) > log 2 > S(hi) in IA)")
SIG1 = iv.sqrt(1 / (4 * iv.sin(TH1) ** 2) - 1)
print("sigma_1 in", p(SIG1, 20))
assert lo(SIG1) >= mp.mpf("5.061539225")
print("sigma_1 >= 5.061539225 (paper's value): OK")
ASMU = iv_asin(MU)
G1 = G_iv(MU, TH1)
C0 = 2 * MU / PI * G1
print("c_0(1/28) in", p(C0, 25))
mu = mp.mpf(1) / 28
c0_quad = 2 * mu / mp.pi * mp.quad(lambda t: mp.sqrt(1 - mu ** 2 / mp.sin(t) ** 2), [mp.asin(mu), th_quad])
print("c_0(1/28) by quadrature (theta_1 from quadrature):", mp.nstr(c0_quad, 25))
print("1/4 + c_0 in", p(C0 + I(1) / 4, 20))
assert lo(C0) > mp.mpf("0.0010820722616943") and hi(C0) < mp.mpf("0.0010820722616944")
print("paper's 0.0010820722616943343979...: digits consistent: OK")
print()


# ---------------- band ----------------
def band(n):
    n = I(n)
    om = iv.sqrt(n + I(1) / 2)
    eps = 1 / n ** 6
    t = I(2) ** (-int(n.a)) / n ** 10
    bst = iv_cbrt(PI / 2 * (n * n - 1)) / iv.sqrt(PI)
    rb = bst / (40 * iv.sqrt(I(2)) * n * n * om)
    c1 = (1 - 1 / (2 * PI)) / PI
    b2 = c1 * bst * rb
    pi1 = eps + t * om
    gb = iv.exp(2 * n * rb) * (1 / I("0.49") + 4 * n * rb) + 12 * om / n ** 4
    sinthc = iv.sqrt(n * n - 1) / (2 * n + 1)
    r = {
        "B0": 4 * (n + 1) * rb / PI,
        "B1": 32 * om / n ** 4,
        "B2": 64 * eps * n * gb ** 2 / (7 * bst),
        "B3": pi1 / (I("0.495") * bst * rb * n * rb / PI),
        "B4": pi1 / (b2 * n * rb / PI),
    }
    return dict(beta_star=bst, r_b=rb, beta_2=b2, pi_1b=pi1, g_b=gb, sin_thc=sinthc), r


print("== band conditions (B0)-(B4) at n = 1008 and n = 2268 ==")
for n in [1008, 2268]:
    d, r = band(n)
    print("n = %d:" % n, ", ".join("%s=%s" % (k, mp.nstr(mp.mpf(v.b), 9)) for k, v in d.items()))
    for k, v in r.items():
        print("   ratio %s <= %s  %s" % (k, mp.nstr(hi(v), 4), "OK" if hi(v) < 1 else "FAIL"))
d, r = band(1008)
assert hi(d["g_b"]) <= mp.mpf("2.042") and lo(d["sin_thc"]) >= mp.mpf("0.4997") and hi(d["r_b"]) < mp.mpf("1e-7")
print("n = 1008: g_b <= 2.042, sin theta_c(m) >= 0.4997, r_b < 1e-7: OK")
print()


# ---------------- caps ----------------
def Delta(n):
    return ((1 + 1 / (4 * n)) * iv.log(iv.sqrt(I(3))) + iv_acosh(iv.sqrt(I(261))) / (2 * n)
            + n * iv.sqrt(4 * n + 5) / (2 * iv.sqrt(I(3)) * iv.sqrt(n * n - 1) * (2 * n - 1)))


def cap(n, eta):
    n = I(n)
    eta = I(eta)
    om = iv.sqrt(n + I(1) / 2)
    eps = 1 / n ** 6
    tha = ASMU + eta
    q = 1 - MU ** 2 / iv.sin(tha) ** 2
    q2 = 1 - MU ** 2 / iv.sin(ASMU + eta / 2) ** 2
    bsp = n * iv.sqrt(q) / iv.sqrt(PI)
    rc = bsp / (40 * iv.sqrt(I(2)) * n * n * om)
    kh = 14 / (n * q2 * iv.sqrt(q2))
    b2c = (1 - kh) * n * iv.sqrt(q2) * rc / (PI * iv.sqrt(PI))
    Dn = Delta(n)
    Lam = (1 + eps) * iv.sqrt(7 * (2 * n + 1)) * iv.exp(Dn) * n ** 10 * iv.exp(-SIG1 * (iv.sqrt(n) - n * rc))
    slow = iv.sin(tha - rc)
    Vc = iv.exp(rc * (n + 4) / slow)
    Gc = Vc * (n / slow + 784 * n * n * rc)
    r = {
        "C0": rc / (eta / 2),
        "C1": kh / I("0.5"),
        "C2": tha / (TH1 - 1 / iv.sqrt(n)),
        "C3": 4 * (n + 1) * rc / PI,
        "C4": 8 * Gc ** 2 * Lam / (n * bsp),
        "C5": Lam / (I("0.495") * bsp * rc * n * rc / PI),
        "C6": Lam / (b2c * n * rc / PI),
    }
    assert lo(slow) > hi(MU)
    return dict(q=q, q2=q2, kappa_h=kh, r_c=rc, Delta_n=Dn, Lambda=Lam, G_1=Gc), r


def rho_minus(n, eta):
    n = I(n)
    tha = ASMU + I(eta)
    Ie = G1 - G_iv(MU, tha)
    q = 1 - MU ** 2 / iv.sin(tha) ** 2
    return n / PI * (Ie - 1 / iv.sqrt(n)) - 1 - iv.log((1 + 1 / n) ** 2 / q) / (4 * PI), Ie


print("== cap conditions (C0)-(C6) ==")
for (n, eta) in [(1008, "0.005"), (2268, "0.002"), (6188, "0.001"), (2128, "0.005")]:
    d, r = cap(n, eta)
    print("n = %d, eta = %s: kappa_h in %s, q in %s, q_2 in %s" % (n, eta, p(d["kappa_h"], 10), p(d["q"], 9), p(d["q2"], 9)))
    for k, v in r.items():
        print("   ratio %s in %s  %s" % (k, p(v, 6), "OK" if hi(v) < 1 else "FAIL"))
print("binding condition (C1), exact form kappa_h = 14/(n q_2^{3/2}) (decreasing in n):")
for (n, eta) in [(2268, "0.002"), (6188, "0.001"), (2240, "0.002"), (6160, "0.001")]:
    d, r = cap(n, eta)
    print("   n = %d, eta = %s: (C1) ratio in %s -> %s" % (n, eta, p(r["C1"], 12),
                                                         "holds" if hi(r["C1"]) <= 1 else ("fails" if lo(r["C1"]) > 1 else "undecided")))
print()

print("== rho_n^- (Proposition 8.1) ==")
for (n, eta, need) in [(2100, "0.005", None), (2128, "0.005", 15), (2268, "0.002", 17), (6188, "0.001", 67), (1008, "0.005", 3)]:
    rm, Ie = rho_minus(n, eta)
    msg = ""
    if need is not None:
        msg = "rho^- > %d: %s" % (need, "OK" if lo(rm) > need else "FAIL")
    print("   n = %d, eta = %s: I(eta) in %s, rho^- in %s  %s" % (n, eta, p(Ie, 12), p(rm, 10), msg))
print()

print("== Remark 8.2 instances (eta adapted to n) ==")
for (n, eta) in [(2044, "0.00214"), (2072, "0.00212"), (2100, "0.0021")]:
    d, r = cap(n, eta)
    rm, Ie = rho_minus(n, eta)
    allok = all(hi(v) < 1 for v in r.values())
    print("   n = %d, eta = %s: (C0)-(C6) %s (C1 ratio <= %s); rho^- in %s, > 15: %s" % (
        n, eta, "OK" if allok else "FAIL", mp.nstr(hi(r["C1"]), 8), p(rm, 8), lo(rm) > 15))
print()

print("== counts ==")
for (n, rho) in [(2128, 16), (2268, 18)]:
    m, mm = n // 2, n // 28
    N = m * (m - 1) + 2 * mm * (rho - 1)
    print("   n = %d: m = %d, m' = %d, N >= %d, D >= %d, k^2+k+1 = %d, m(m+1) + n/14 = %d" % (
        n, m, mm, N, N + 1, m * m + m + 1, m * (m + 1) + n // 14))
