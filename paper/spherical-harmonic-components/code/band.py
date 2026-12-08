"""Band constants and conditions (B0)-(B4) of Lemma 6.1 and Proposition 6.5 (Section 6 of the paper).

n in 28N, m = n/2, omega = sqrt(n+1/2), eps = n^-6, t = 2^-n n^-10,
beta_* = pi^{-1/2} ((pi/2)(n^2-1))^{1/3},  r_b = beta_*/(40 sqrt2 n^2 omega),
beta_2 = c_1 beta_* r_b with c_1 = (1-1/(2pi))/pi,  pi_1 = eps + t omega,
g_b = e^{2 n r_b}(1/0.49 + 4 n r_b) + 12 n^-4 omega.
Conditions (each printed as a ratio that must be <= 1, resp. < 1):
 (B0) 4(n+1) r_b/pi <= 1            (B1) 32 omega/n^4 <= 1
 (B2) 64 eps n g_b^2/(7 beta_*) <= 1 (B3) pi_1/(0.495 beta_* r_b * n r_b/pi) < 1
 (B4) pi_1/(beta_2 * n r_b/pi) < 1
Every ratio is a decreasing function of n (see the paper); the scan below confirms this
for all n in 28N up to 2*10^5.
Run:  nice -n 10 python3 band.py > band.txt
"""
import mpmath as mp

mp.mp.dps = 30
PI = mp.pi
C1 = (1 - 1 / (2 * PI)) / PI


def band(n):
    n = mp.mpf(n)
    om = mp.sqrt(n + mp.mpf(1) / 2)
    eps = n ** -6
    t = mp.mpf(2) ** (-n) * n ** -10
    bs = PI ** mp.mpf(-0.5) * (PI / 2 * (n * n - 1)) ** (mp.mpf(1) / 3)
    rb = bs / (40 * mp.sqrt(2) * n * n * om)
    b2 = C1 * bs * rb
    pi1 = eps + t * om
    gb = mp.e ** (2 * n * rb) * (1 / mp.mpf("0.49") + 4 * n * rb) + 12 * n ** -4 * om
    d = dict(omega=om, beta_star=bs, r_b=rb, n_r_b=n * rb, beta_2=b2, pi_1=pi1, g_b=gb,
             sin_theta_c=mp.sqrt(n * n - 1) / (2 * n + 1))
    d["B0"] = 4 * (n + 1) * rb / PI
    d["B1"] = 32 * om / n ** 4
    d["B2"] = 64 * eps * n * gb ** 2 / (7 * bs)
    d["B3"] = pi1 / (mp.mpf("0.495") * bs * rb * n * rb / PI)
    d["B4"] = pi1 / (b2 * n * rb / PI)
    d["B3_closed"] = (6400 * PI ** 1.5 / mp.mpf("0.495")) * (1 + t * om / eps) * (n + mp.mpf(1) / 2) / (n ** 3 * (n * n - 1))
    d["slope_loss"] = n * n * om * rb / (4 * bs)
    return d


KEYS = ["B0", "B1", "B2", "B3", "B4"]
print("c_1 = (1-1/(2pi))/pi =", mp.nstr(C1, 10))
print("1 - 1/(160 sqrt 2) =", mp.nstr(1 - 1 / (160 * mp.sqrt(2)), 10), "(slope bound factor; 0.495 <= (1/2)(1 - 1/(160 sqrt2)))")
for n in [1008, 2128, 2268, 6188]:
    d = band(n)
    print()
    print("n = %d" % n)
    for k in ["omega", "beta_star", "r_b", "n_r_b", "beta_2", "pi_1", "g_b", "sin_theta_c", "slope_loss"]:
        print("  %-12s = %s" % (k, mp.nstr(d[k], 8)))
    for k in KEYS:
        print("  ratio %-3s = %s" % (k, mp.nstr(d[k], 6)))
    print("  (B3) closed form ratio = %s" % mp.nstr(d["B3_closed"], 6))
    print("  r_b * n^(11/6) = %s" % mp.nstr(d["r_b"] * mp.mpf(n) ** (mp.mpf(11) / 6), 6))

prev = None
ok = True
mono = True
for n in range(1008, 200001, 28):
    d = band(n)
    vals = [d[k] for k in KEYS]
    if max(vals) >= 1:
        ok = False
    if prev is not None and any(v > pv for v, pv in zip(vals, prev)):
        mono = False
    prev = vals
print()
print("all of (B0)-(B4) hold for every n in 28N, 1008 <= n <= 200000:", ok)
print("each ratio is nonincreasing along this range:", mono)
