"""Cap facts: zeros of p_n^{n/28} in I_n, rho_n versus the Prop. C lower bound, slopes beta'_*,
Lemma A*, A(ii), A'' for p_n^{n/2} on the cap, and the Lemma-D/T(b) margins at the crossings."""
import sys
import numpy as np
from math import log, exp, sqrt, pi, asin, acosh, sin, cos
from legendre import pnm, p_and_dp, zeros

theta1, sigma1 = 0.0970632485134102, 5.061539225100927
mu = 1 / 28


def Delta(n, th):
    return ((1 + 1 / (4 * n)) * log(sqrt(3)) + acosh(1 / np.tan(th) / sqrt(3)) / (2 * n)
            + n * sqrt(4 * n + 5) / (2 * sqrt(3) * sqrt(n * n - 1) * (2 * n - 1)))


def Iint(lo, hi, N=200001):
    th = np.linspace(lo, hi, N)
    f = np.sqrt(np.maximum(0, 1 - mu ** 2 / np.sin(th) ** 2))
    return np.trapezoid(f, th)


args = sys.argv[1:]
n = int(args[0]) if args else 1008
etas = [float(a) for a in args[1:]] or [0.01, 0.005]
m, mp_ = n // 2, n // 28
om = sqrt(n + 0.5)
t = 2.0 ** (-n) * n ** -10.0   # only used through logs below
logt = -n * log(2) - 10 * log(n)
eps = n ** -6.0

# ---- Lemma A*, A(ii), A'' for p_n^m on (0, 0.1] and up to theta_c
thc = asin(sqrt(m * m - 0.25) / (n + 0.5))
ths = np.array([0.03, 0.0357219, 0.04, 0.05, 0.06, 0.0656, 0.08, 0.097, 0.1, 0.2, 0.3, 0.4, 0.5, thc - 1e-4])
sg, lp, r = pnm(n, m, ths)


def S(th, N=400001):
    u = np.linspace(th, pi / 6, N)
    f = np.sqrt(np.maximum(0, 1 / (4 * np.sin(u) ** 2) - 1))
    return np.trapezoid(f, u)


print(f"n={n}: Lemma A* check, log p - log RHS (must be <= 0), and A(ii): |p'/p| * 2 sin/(n+4) (<=1 on (0,0.1])")
for th, s_, l_, rr in zip(ths, sg, lp, r):
    rhs = 0.5 * log((2 * n + 1) / (4 * sin(th))) + Delta(n, th) - n * S(th)
    a2 = abs(rr) * 2 * sin(th) / (n + 4)
    print(f"  theta={th:.6f} sign={s_:+.0f} log p={l_:.4f}  log RHS={rhs:.4f}  diff={l_ - rhs:.4f}  A(ii) ratio={a2:.4f}")

# A'': p''/p from the Legendre ODE: p'' = -cot p' - (n(n+1) - m^2/sin^2) p
th = np.linspace(0.02, 0.1, 801)
sg, lp, r = pnm(n, m, th)
ppp = -np.cos(th) / np.sin(th) * r - (n * (n + 1) - m * m / np.sin(th) ** 2)
ratio2 = np.abs(ppp) * 4 * np.sin(th) ** 2 / (n + 2) ** 2
ratio1 = np.abs(r) * 2 * np.sin(th) / (n + 4)
print(f"  max over [0.02,0.1] of |p'|2sin/(n+4) = {ratio1.max():.4f};  |p''|4sin^2/(n+2)^2 = {ratio2.max():.4f}")

# ---- cap grid for h = p_n^{m'}
for eta in etas:
    tha = asin(mu) + eta
    I_hi = theta1 - n ** -0.5
    q = 1 - mu ** 2 / sin(tha) ** 2
    q2 = 1 - mu ** 2 / sin(asin(mu) + eta / 2) ** 2
    kap = 14 / (n * q2 ** 1.5)
    z = zeros(n, mp_, tha, I_hi, npts=20000) if I_hi > tha else np.array([])
    rho = len(z)
    Ieta = Iint(tha, theta1)
    lower = n / pi * (Ieta - n ** -0.5) - 1 - 1 / (4 * pi) * log((1 + 1 / n) ** 2 / q)
    bstar = pi ** -0.5 * n * sqrt(q)
    rc = bstar / (40 * sqrt(2) * n * n * om)
    b2c = pi ** -1.5 * (1 - kap) * n * sqrt(q2) * rc
    print(f"\n eta={eta}: I_n=[{tha:.5f},{I_hi:.5f}]  rho_n={rho}  lower bound={lower:.3f}  kappa_h={kap:.4f}"
          f"  q={q:.4f} q2={q2:.4f}")
    if rho:
        p, dp = p_and_dp(n, mp_, z)
        print(f"   zeros: {np.round(z, 5)}")
        print(f"   min|p_h'| at zeros={np.min(np.abs(dp)):.3f}  beta'_*={bstar:.3f}  r_c={rc:.4e}  beta_2^c={b2c:.4e}")
        # true minimum of |p_h| on [theta_i + r_c/2, theta_{i+1} - r_c/2] is at endpoints
        ends = np.concatenate([z[:-1] + rc / 2, z[1:] - rc / 2])
        pe, _ = p_and_dp(n, mp_, ends)
        print(f"   min |p_h| at cell ends = {np.min(np.abs(pe)):.4e} (>= beta_2^c ? {np.min(np.abs(pe)) >= b2c})")
    # perturbation size (log10) vs main-term lower bounds (log10), all multiplied by t
    logpi1c = log(1 + eps) + 0.5 * log((2 * n + 1) / (4 * mu)) + Delta(n, asin(mu)) - n * log(2) - sigma1 * (sqrt(n) - n * rc)
    pith = log((n + 5) / (2 * mu)) + logpi1c
    piph = log(n) + logpi1c
    L = {
        "t beta'_* n r_c/(2pi) vs pi_theta^c": (logt + log(bstar * n * rc / (2 * pi)), pith),
        "t m' beta_2^c/2 vs pi_phi^c": (logt + log(mp_ * b2c / 2), piph),
        "t beta_2^c n r_c/pi vs pi_1^c": (logt + log(b2c * n * rc / pi), logpi1c),
        "long side par: t 0.495 beta'_* r_c n r_c/pi vs pi_1^c": (logt + log(0.495 * bstar * rc * n * rc / pi), logpi1c),
    }
    for k, (a, b) in L.items():
        print(f"   {k}: log10 margin = {(a - b) / log(10):.2f}")
    # Lemma D at a cap crossing: sigma >= n t beta'_*, M r_c = t n beta'_*/20 (equality),
    # gamma <= C_gamma * pi_0 with C_gamma from A(ii) and the phi-derivative; pi_0 <= pi_1^c
    sig_ = log(n) + logt + log(bstar)
    Cg = (n + 4) / (2 * sin(tha - rc)) * exp((n + 4) / (2 * sin(tha - rc)) * rc) + 784 * m * m * rc + 28 * n
    D4 = (log(8) + 2 * log(Cg) + logpi1c) - sig_          # need <= 0  (8 gamma^2/sigma <= pi_0)
    D5 = logpi1c - (sig_ + 2 * log(rc) - log(20))          # need <= 0
    D3 = log(Cg) + logpi1c - (sig_ + log(rc) - log(20))   # need <= 0
    print(f"   Lemma D at cap crossings: log10[8 gamma^2/(sigma pi_0)] <= {D4 / log(10):.2f};"
          f" log10[pi_0/(sigma r^2/20)] <= {D5 / log(10):.2f}; log10[gamma/(sigma r/20)] <= {D3 / log(10):.2f}")
