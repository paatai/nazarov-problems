"""V(n) for the small n not covered by nondeg_mp.py (same method: rho <= 3 in mpmath, rest in double)."""
import numpy as np
import mpmath as mp
from legendre_tools import detS, detS_mp, legendre_P_dP_ddP

mp.mp.dps = 80
pref = 2 ** (5 / 3) / (8 * np.pi)
lines = []
for n in [4, 6, 7, 8, 9]:
    nu = np.sqrt(n * (n + 1.0))
    rs = np.logspace(-9, np.log10(3.0), 1500)
    s_small = np.array([float(detS_mp(n, mp.mpf(r))) for r in rs])
    t_s = rs / nu
    P_s = legendre_P_dP_ddP(n, np.cos(t_s))[0]
    f_s = np.abs(P_s) * s_small ** (-1 / 6) * np.sin(t_s)
    I1 = np.trapezoid(f_s, t_s) + f_s[0] * t_s[0] * 3
    t_b = np.linspace(3.0 / nu, np.pi / 2, 600000)
    s_b = detS(n, nu * t_b)
    P_b = legendre_P_dP_ddP(n, np.cos(t_b))[0]
    I2 = np.trapezoid(np.abs(P_b) * s_b ** (-1 / 6) * np.sin(t_b), t_b)
    V = pref * nu ** 4 * 2 * (I1 + I2)
    s = f"n={n:3d}: V(n) = {V:.5e}  V/n^3.5 = {V/n**3.5:.4f}  V/n^4 = {V/n**4:.4f}"
    print(s, flush=True)
    lines.append(s)
with open("v_small_output.txt", "w") as fh:
    fh.write("\n".join(lines) + "\n")
