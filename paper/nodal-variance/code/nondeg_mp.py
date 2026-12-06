"""High-precision scan of s_n(rho) on the range where double precision fails (rho <= 3), plus the explicit
bound V(n) with the small-rho part done in mpmath.  Evidence for condition (ND_n) for every n >= 3 (not a proof)."""
import numpy as np
import mpmath as mp
from legendre_tools import detS, detS_mp, legendre_P_dP_ddP

mp.mp.dps = 80
lines = []


def log(s):
    print(s, flush=True)
    lines.append(s)


log("== s_n(rho)/min(rho,1)^10 on [0.0441, 3] (mpmath, 300 log-spaced points) and s_n on [3, pi nu/2] (double) ==")
grid = [mp.mpf(10) ** e for e in np.linspace(np.log10(0.0441), np.log10(3.0), 300)]
worst_all = mp.inf
for n in list(range(3, 31)) + [40, 60, 100, 200, 400, 800]:
    nu = np.sqrt(n * (n + 1.0))
    w = min(detS_mp(n, r) / min(r, 1) ** 10 for r in grid)
    rr = np.linspace(3.0, np.pi * nu / 2, 50000)
    s_far = detS(n, rr).min() if np.pi * nu / 2 > 3 else float('nan')
    worst_all = min(worst_all, w)
    log(f"n={n:4d}: min_[0.0441,3] s/min(rho,1)^10 = {float(w):.4e};  min_[3, pi nu/2] s = {s_far:.4e}")
log(f"overall min of s/min(rho,1)^10 on [0.0441, 3]: {float(worst_all):.4e}")

log("\n== explicit bound V(n) (small rho in mpmath) ==")
pref = 2 ** (5 / 3) / (8 * np.pi)
for n in [3, 5, 10, 20, 40, 80, 160, 320, 640, 1280]:
    nu = np.sqrt(n * (n + 1.0))
    # rho in (0, 3]: log grid, mpmath s
    rs = np.logspace(-9, np.log10(3.0), 1500)
    s_small = np.array([float(detS_mp(n, mp.mpf(r))) for r in rs])
    t_s = rs / nu
    P_s = legendre_P_dP_ddP(n, np.cos(t_s))[0]
    f_s = np.abs(P_s) * s_small ** (-1 / 6) * np.sin(t_s)
    I1 = np.trapezoid(f_s, t_s) + f_s[0] * t_s[0] * 3   # tail below 1e-9: integrand ~ t^{-2/3}
    t_b = np.linspace(3.0 / nu, np.pi / 2, 600000)
    s_b = detS(n, nu * t_b)
    P_b = legendre_P_dP_ddP(n, np.cos(t_b))[0]
    I2 = np.trapezoid(np.abs(P_b) * s_b ** (-1 / 6) * np.sin(t_b), t_b)
    V = pref * nu ** 4 * 2 * (I1 + I2)
    near = pref * nu ** 4 * 2 * I1
    log(f"n={n:5d}: V(n) = {V:.5e}  V/n^3.5 = {V/n**3.5:.4f}  (rho<=3 part / n^2 = {near/n**2:.4f}),  "
        f"min s on [3, pi nu/2] = {s_b.min():.4f}")

with open("nondeg_mp_output.txt", "w") as fh:
    fh.write("\n".join(lines) + "\n")
