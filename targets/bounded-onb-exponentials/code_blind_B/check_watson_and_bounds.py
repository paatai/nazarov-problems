"""Evidence: (1) Watson's inequality J_nu(x)^2 <= 2/(pi sqrt(x^2-nu^2)), x>nu>=1 (as quoted);
(2) proof quantities vs true values in R1: q (Bessel ratio) and ||r|| lower bound."""
import numpy as np
from scipy.special import jv, yv

worst = 0
for nu in range(1, 301):
    x = nu + np.concatenate([np.geomspace(1e-6, 1, 200), np.linspace(1, 20 * nu, 2000)])
    val = (jv(nu, x) ** 2 + yv(nu, x) ** 2) * np.pi * np.sqrt(x * x - nu * nu) / 2
    worst = max(worst, np.nanmax(val))
print("max over grid of (J^2+Y^2) * pi sqrt(x^2-nu^2)/2 =", worst, "(Watson: <= 1)")

# true q in the evanescent regime vs q* = 0.42966
kappa = 1.24 * 1.17 / 2
qs = []
for n in range(1, 400):
    Lam = kappa * (n + 1)
    nus = np.arange(n + 1, n + 60)
    beta = nus * jv(nus, Lam)
    q = np.max(beta[1:] / beta[:-1])
    qs.append(q)
print("evanescent regime: max true q over n<400 =", max(qs), " (proof uses q* = 0.42966)")

# true ||r||^2 = 1 - (4/Lam^2) sum nu^2 J_nu^2 in the L=3 regime at the threshold
sig0 = 2 / (3 * 1.17)
mins = []
for n in range(1, 400):
    Lam = (n + 1) / sig0 * (1 + 1e-12)
    nus = np.arange(1, n + 1)
    mass = 4 / Lam**2 * np.sum(nus**2 * jv(nus, Lam) ** 2)
    mins.append(np.sqrt(1 - mass))
print("L=3 regime at threshold: min true ||r|| over n<400 =", min(mins), " (proof uses 0.90787)")
