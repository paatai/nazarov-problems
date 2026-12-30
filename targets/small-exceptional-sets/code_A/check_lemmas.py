# Curated by Paata Ivanisvili
# Sanity checks (floating point, not part of the proof) for constructor_A.md, target small-exceptional-sets:
#  part 1: Lemma 1 (kernel k_R, its bounds, the mean value inequality) on random exponential sums;
#  part 2: Lemma 2 (decay (2.1) of b_M, L1 norm of phi);
#  part 3: the list of constants of P3 and every inequality between them that the proof uses.
import numpy as np
from mpmath import mp, mpf, log, exp, sqrt, ceil

rng = np.random.default_rng(1)
print("Curated by Paata Ivanisvili")
print("== part 1: Lemma 1 ==")
# k_1(v) = (1/pi) int_{-1}^{1} (1/pi)[atan((v+a)/|y|)-atan((v-a)/|y|)] dy, a = sqrt(1-y^2); k_R(v) = k_1(v/R)/R
gy, gw = np.polynomial.legendre.leggauss(400)
yy = np.sin(np.pi / 4 * (gy + 1)) ** 2          # nodes in (0,1), clustered at both ends
ww = gw * np.pi / 4 * np.sin(np.pi / 2 * (gy + 1))
def k1(v):
    v = np.atleast_1d(v)[:, None]
    a = np.sqrt(1 - yy ** 2)[None, :]
    return 2 / np.pi ** 2 * ((np.arctan((v + a) / yy) - np.arctan((v - a) / yy)) * ww).sum(1)
grid = np.concatenate([np.linspace(0, 4, 2001)[1:], np.geomspace(4, 1e6, 3000)[1:]])
kv = np.concatenate([k1(g) for g in np.array_split(grid, 50)])
print("max k_1 =", kv.max(), "(bound 1);  max k_1 v^2 =", (kv * grid ** 2).max(), "(bound 4)")
trap = lambda f, x: float(((f[1:] + f[:-1]) / 2 * np.diff(x)).sum())
g0 = np.concatenate([[0], grid]); k0 = np.concatenate([k1(1e-9), kv])
print("total mass =", 2 * trap(k0, g0), "+ tail <= 1e-6;  half moment =", 2 * trap(k0 * np.sqrt(g0), g0), "(bound 16)")
print("mass of |v|>32 =", 2 * trap(kv[grid > 32], grid[grid > 32]), "(bound 1/4)")
worst = 1e9
# the kernel integral is done with the substitution v = tan(theta) (all of R), on a fine grid that resolves the oscillation up to |v| = 2000
vf = np.concatenate([np.arange(-400, 400, 2e-3)])
kf = np.interp(np.abs(vf), g0, k0); mass_f = kf.sum() * 2e-3
for trial in range(60):
    m = rng.integers(2, 9)
    om = rng.uniform(-1, 1, m) * rng.uniform(0.2, 12)
    c = (rng.normal(size=m) + 1j * rng.normal(size=m)) * np.exp(rng.normal(size=m) * 2)
    W = np.abs(om).max()
    F = lambda t: (c[None, :] * np.exp(1j * np.outer(t, om))).sum(1)
    lf = np.log(np.abs(F(vf)) + 1e-300)
    s_val = np.log(np.abs(F(np.array([0.0])))[0])
    far = lf.mean()                              # mean of log|F| far away replaces the tail |v|>400 (mass about 1e-3)
    rhs = W / 2 + (kf * lf).sum() * 2e-3 + (1 - mass_f) * far
    worst = min(worst, rhs - s_val)
print("60 random sums, R = 1: min(right side - left side) =", worst, "(should be >= 0 up to 1e-2)")

print("== part 2: Lemma 2 ==")
def log_bM(u, M, terms=60):
    s = np.zeros_like(u)
    for i in range(terms):
        Ni = 2.0 ** i * M; a = 2.0 ** (-i) / (8 * M * (i + 1) ** 2)
        x = a * u
        small = np.abs(x) < 1e-2
        val = np.where(small, -x ** 2 / 6 - x ** 4 / 180, np.log(np.abs(np.sinc(x / np.pi)) + 1e-300))
        s += Ni * val
    return s
for kap in (0.9, 0.1, 0.01):
    H = 2.0 ** 21 / kap ** 2
    w = -1e300
    for M in (1, 2, 8, 64, 1024):
        u = np.geomspace(1e-2, 1e13, 60001) * M
        w = max(w, float((log_bM(u, M) - kap * M / 32 + np.sqrt(2 * M * u / H)).max()))
    print("kappa =", kap, ": max over u, M of log|b_M(u)| - kappa M/32 + sqrt(2Mu/H) =", w, "(should be <= 0)")
v = np.geomspace(1, 1e12, 100000)
print("max log2(v)^2 / v^(1/4) =", (np.log2(v) ** 2 / v ** 0.25).max(), "(bound 19)")
# phi for a concrete eta: eta_hat = smooth step in |w| from 1 to e
def step(x):
    x = np.clip(x, 2e-3, 1 - 2e-3); return 1 / (1 + np.exp(1 / (1 - x) - 1 / x))
wg = np.linspace(0, np.e, 3001); eh = np.where(wg <= 1, 1.0, step((np.e - wg) / (np.e - 1)))
dw = wg[1] - wg[0]
ug = np.linspace(0, 60, 3001)
eta = np.concatenate([(np.cos(np.outer(uu, wg)) * eh * dw).sum(1) for uu in np.array_split(ug, 30)]) / np.pi - dw * eh[0] / (2 * np.pi)
cum = np.concatenate([[0], np.cumsum((eta[1:] + eta[:-1]) / 2 * np.diff(ug))])
print("int_0^60 eta =", cum[-1], "(1/2 up to the discretization)")
I = lambda x: np.interp(x, ug, cum)
C6 = 0
for q in (4, 5, 6, 8, 12, 20, 40):
    t = np.geomspace(1e-6 * np.exp(-q), 60, 100001)
    inner = np.abs(I(np.exp(q - 2) * t) - I(np.e * t)) / t
    nrm = 2 / (q - 3) * trap(inner, t)
    C6 = max(C6, (nrm - 1) * (q - 3)); print("q =", q, " ||phi||_1 =", nrm, " (norm-1)(q-3) =", (nrm - 1) * (q - 3))

print("== part 3: constants ==")
mp.dps = 60
A = mpf(316)
for beta in (mpf('0.9'), mpf('0.5'), mpf('0.1'), mpf('0.001')):
    C0 = log(2 * A); C1 = log(32 * A); C2 = C1 + 4; C3 = C1 + C2 + 1
    r = beta ** 2 / 1152; s0 = beta / (32 * C2); kap = s0 / 8; H = 2 ** 21 / kap ** 2
    C4 = max(4 * C0, 8 * log(8 / s0)); N0 = 16 * C2 * C4 / beta; D = 240 * C1 * (1 + C4) / beta; D1 = 60 * C3 * D
    q = max(ceil(4 + log(C3 * H * D)), 3 + ceil(mpf(C6 + 1) / (exp(kap / 16) - 1)))
    lK = log(800 * H * D * C3 ** 2 * (C2 + 1) ** 2 / r)            # log K
    K = exp(lK)
    lC5 = log(mpf(2) ** 18 + 32 + 8 * exp(2 * q) * H * D1); lc = -log(40) - lC5
    R0 = min(beta / (8 * K * exp(q)), r * beta ** 2 / (2 ** 17 * C3 ** 2)); rho = min(mpf(1) / 8, R0 / 5)
    lx = (1 + N0) * lc + log(rho) - log(2)
    ok = {
     "(3.1) 2K/H >= 4(C2+1)^2/r": 2 * K / H >= 4 * (C2 + 1) ** 2 / r,
     "noise set 1-4r-2rho >= 1/2": 1 - 4 * r - 2 * rho >= 0.5,
     "(b) H C3^2 D/K <= r/800": H * C3 ** 2 * D / K <= r / 800,
     "(c) 16hR^.5": 8192 * 4 * exp(-2 * q) / (3 * kap * H) <= 1,
     "(c) tails": K >= 96 * C3 / r,
     "(c) 32R <= r/100": 8 * C3 / K <= r / 100,
     "(d) l>=2": D1 / (8 * D) >= exp(2) and D1 / (C3 * D) >= exp(4),
     "(d) b<=A/32": D1 >= 64 * log(2),
     "(d) level": mpf(13) / 16 - mpf(1) / 32 - 1 / (4 * D1) >= 0.5,
     "(d) (5.4)": exp(q - 2) >= 22 * C3 * H * D / 2 ** 14,
     "(d) tails": 48 * 32 * C3 ** 2 * H * D / (2 ** 18 * r * K) <= 1 and 48 * H * C3 ** 2 * D / (2 ** 18 * r * K) <= 0.25,
     "P6 (i)": 2 * s0 * C2 <= beta / 16, "P6 (ii)": C2 * C4 / N0 <= beta / 16,
     "P6 (iii)": (1 + C4) * (mpf('5.1') * C1 + mpf('6.4') * C0 + mpf('1.6')) / D <= beta / 16,
     "P7 good steps (equality allowed)": 8 / s0 * exp(-C4 / 4) <= s0 / 8 * (1 + mpf(10) ** -40) and C4 >= 4 * C0 and C4 >= 4,
     "P7 bad steps": kap / s0 <= mpf(1) / 8, "P7 D>=C4/2": D >= C4 / 2,
     "P7 intervals": (r / 8) / (1 - exp(-(q - 1))) <= r,
     "P8 type": K * exp(q) * R0 / 2 <= beta / 16, "P8 penalty": 16 * C1 * sqrt(2 * R0 / r) <= beta / 16,
     "P8 tails": 48 * C3 * R0 / r <= beta / 16 and 48 * R0 / r <= 0.25 and 32 * R0 < r / 2,
     "P8 rho": rho < R0 / 4, "ends": 6 * sqrt(8 * r) <= beta / 2 + mpf(10) ** -50 and r <= mpf(1) / 16,
    }
    bad = [k for k, b in ok.items() if not b]
    print("beta =", mp.nstr(beta, 4), ": inequalities checked:", len(ok), " failing:", bad)
    print("   kappa=%s H=%s C4=%s N0=%s D=%s q=%s log K=%s log(1/c)=%s log(1/x)=%s  beta^2 log(1/x)/log(e/beta)=%s" % tuple(
        mp.nstr(z, 5) for z in (kap, H, C4, N0, D, q, lK, -lc, -lx, beta ** 2 * (-lx) / log(mp.e / beta))))
