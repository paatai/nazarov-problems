"""Cap constants and conditions (C0)-(C6) of Lemma 7.1 and Proposition 7.5 (Section 7 of the paper).

mu' = 1/28, m' = n/28, eta > 0 fixed, theta_a = arcsin mu' + eta, I_n = [theta_a, theta_1 - n^-1/2],
q = 1 - mu'^2/sin^2 theta_a,  q_2 = 1 - mu'^2/sin^2(arcsin mu' + eta/2),
beta'_* = pi^{-1/2} n q^{1/2},  r_c = beta'_*/(40 sqrt2 n^2 omega),
kappa_h = 14/(n q_2^{3/2}),  beta_2^c = pi^{-3/2}(1-kappa_h) n q_2^{1/2} r_c,
Delta_n = Delta_n(arcsin mu') (Lemma 4.3),
pi_1^c = (1+eps) sqrt((2n+1)/(4 mu')) e^{Delta_n} 2^-n e^{-sigma_1 (sqrt n - n r_c)},
s_low = sin(theta_a - r_c),  V_c = exp(r_c (n+4)/s_low),  G_1 = V_c (n/s_low + 784 n^2 r_c),
Lambda_n = pi_1^c/t  (t = 2^-n n^-10).
Conditions:
 (C0) r_c <= eta/2   (C1) kappa_h <= 1/2   (C2) theta_a < theta_1 - n^-1/2   (C3) 4(n+1) r_c/pi <= 1
 (C4) 8 G_1^2 Lambda_n/(n beta'_*) <= 1                     [diagonal edges, (K3)]
 (C5) Lambda_n/(0.495 beta'_* r_c n r_c/pi) < 1              [parallel edges, (K4)]
 (C6) Lambda_n/(beta_2^c n r_c/pi) < 1                       [meridian edges, (K5)]
sigma_1 and theta_1 are replaced by certified one-sided bounds (constants.txt).
Run:  nice -n 10 python3 caps.py > caps.txt
"""
import mpmath as mp

mp.mp.dps = 40
PI = mp.pi
MU = mp.mpf(1) / 28
TH1_LO = mp.mpf("0.0970632485134102288184519244856508995352")
SIG1_LO = mp.mpf("5.0615392251009269433972805606659051075")


def Delta(n):
    th = mp.asin(MU)
    return ((1 + 1 / (4 * n)) * mp.log(mp.sqrt(3)) + mp.acosh(mp.cot(th) / mp.sqrt(3)) / (2 * n)
            + n * mp.sqrt(4 * n + 5) / (2 * mp.sqrt(3) * mp.sqrt(n * n - 1) * (2 * n - 1)))


def cap(n, eta):
    n = mp.mpf(n)
    eta = mp.mpf(eta)
    om = mp.sqrt(n + mp.mpf(1) / 2)
    eps = n ** -6
    tha = mp.asin(MU) + eta
    q = 1 - MU ** 2 / mp.sin(tha) ** 2
    q2 = 1 - MU ** 2 / mp.sin(mp.asin(MU) + eta / 2) ** 2
    bsp = PI ** mp.mpf(-0.5) * n * mp.sqrt(q)
    rc = bsp / (40 * mp.sqrt(2) * n * n * om)
    kh = 14 / (n * q2 ** mp.mpf(1.5))
    b2c = PI ** mp.mpf(-1.5) * (1 - kh) * n * mp.sqrt(q2) * rc
    Dn = Delta(n)
    # Lambda_n = pi_1^c / t, computed without forming 2^-n
    Lam = (1 + eps) * mp.sqrt((2 * n + 1) / (4 * MU)) * mp.e ** Dn * n ** 10 * mp.e ** (-SIG1_LO * (mp.sqrt(n) - n * rc))
    slow = mp.sin(tha - rc)
    Vc = mp.e ** (rc * (n + 4) / slow)
    G1 = Vc * (n / slow + 784 * n * n * rc)
    d = dict(theta_a=tha, q=q, q2=q2, beta_p=bsp, r_c=rc, kappa_h=kh, beta_2c=b2c, Delta_n=Dn,
             Lambda=Lam, s_low=slow, V_c=Vc, G_1=G1)
    d["C0"] = rc / (eta / 2)
    d["C1"] = kh / mp.mpf("0.5")
    d["C2"] = tha / (TH1_LO - n ** mp.mpf(-0.5))
    d["C3"] = 4 * (n + 1) * rc / PI
    d["C4"] = 8 * G1 ** 2 * Lam / (n * bsp)
    d["C5"] = Lam / (mp.mpf("0.495") * bsp * rc * n * rc / PI)
    d["C6"] = Lam / (b2c * n * rc / PI)
    return d


KEYS = ["C0", "C1", "C2", "C3", "C4", "C5", "C6"]


def ok(n, eta):
    d = cap(n, eta)
    return all(d[k] < 1 for k in KEYS) and d["s_low"] > MU


ETAS = ["0.01", "0.005", "0.002", "0.001"]
N0 = {}
for eta in ETAS:
    n = 1008
    while not ok(n, eta):
        n += 28
    N0[eta] = n
print("N_0(eta) = least n in 28N, n >= 1008, with (C0)-(C6):")
for eta in ETAS:
    d = cap(N0[eta], eta)
    print()
    print("eta = %s : N_0 = %d" % (eta, N0[eta]))
    for k in ["theta_a", "q", "q2", "beta_p", "r_c", "kappa_h", "beta_2c", "Delta_n", "Lambda", "s_low", "V_c", "G_1"]:
        print("  %-8s = %s" % (k, mp.nstr(d[k], 8)))
    for k in KEYS:
        print("  ratio %-3s = %s" % (k, mp.nstr(d[k], 6)))
    if N0[eta] > 1008:
        dd = cap(N0[eta] - 28, eta)
        print("  at n = %d the failing conditions are: %s" % (N0[eta] - 28, [k for k in KEYS if dd[k] >= 1]))

print()
for (n, eta) in [(2128, "0.005"), (2268, "0.002")]:
    d = cap(n, eta)
    print("instance n = %d, eta = %s: ratios %s" % (n, eta, ", ".join("%s=%s" % (k, mp.nstr(d[k], 4)) for k in KEYS)))

print()
for eta in ETAS:
    good = True
    mono = True
    prev = None
    for n in range(N0[eta], 200001, 28):
        d = cap(n, eta)
        vals = [d[k] for k in KEYS]
        if max(vals) >= 1 or d["s_low"] <= MU:
            good = False
        if prev is not None and any(v > pv for v, pv in zip(vals, prev)):
            mono = False
        prev = vals
    print("eta = %-6s: (C0)-(C6) hold for all n in 28N, N_0 <= n <= 200000: %s ; ratios nonincreasing: %s" % (eta, good, mono))

print()
print("monotonicity threshold: Lambda_n n^k is decreasing once sqrt(n) > 2(10.5+k)/sigma_1;")
for k in [0, 1, 2]:
    print("  k = %d: n > %s" % (k, mp.nstr((2 * (mp.mpf(10.5) + k) / SIG1_LO) ** 2, 6)))

print()
print("Degrees below 2128 with eta adapted to n (Remark 8.2):")
for (n, eta) in [(2044, "0.00214"), (2072, "0.00212"), (2100, "0.0021")]:
    d = cap(n, eta)
    print("  n = %d, eta = %s: all of (C0)-(C6): %s ; kappa_h = %s" % (n, eta, all(d[k] < 1 for k in KEYS) and d["s_low"] > MU,
                                                                 mp.nstr(d["kappa_h"], 6)))
