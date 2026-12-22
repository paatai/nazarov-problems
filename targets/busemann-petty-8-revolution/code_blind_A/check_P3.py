"""Evidence only: the inequality behind P3, |L||L^o| <= |K||K^o| whenever S_K = rho_L^{n+1} sigma with L convex and origin-symmetric,
tested on bodies of revolution L with profile (|x|/Q)^a + (|z|/P)^b <= 1.  K is obtained from the flux equations (2.3) with q = 1."""
import numpy as np
from math import pi
from scipy.integrate import cumulative_simpson, simpson
from check_identities import Body, ball

N = 4001
u = np.linspace(0, 1, N); ph = (pi / 2) * u ** 2 * (3 - 2 * u); J = (pi / 2) * 6 * u * (1 - u)
S, C = np.sin(ph), np.cos(ph)

def vol_products(L, n):
    rho = np.array([L.rho(min(max(t, 1e-12), pi / 2 - 1e-12)) for t in ph])
    hL = np.array([max(rho * np.cos(ph - t)) for t in ph])
    w = S ** (n - 2) * J * 2 * (n - 1) * ball(n - 1)          # sigma, both hemispheres
    vL, vLo = simpson(rho ** n * w, x=u) / n, simpson(hL ** (-n) * w, x=u) / n
    f = rho ** (n + 1)
    F = (n - 1) * cumulative_simpson(f * S ** (n - 2) * C * J, x=u, initial=0)
    x = np.maximum(F, 0) ** (1 / (n - 1))
    ratio = np.where(x > 0, S / np.maximum(x, 1e-300), 1 / f[0] ** (1 / (n - 1)))
    G = cumulative_simpson(f * ratio ** (n - 2) * S * J, x=u, initial=0)
    z = G[-1] - G
    hK = x * S + z * C
    vK, vKo = simpson(hK * f * w, x=u) / n, simpson(hK ** (-n) * w, x=u) / n
    return vL * vLo, vK * vKo

for n in (3, 5):
    for par in ((1, 1, 2, 2), (0.6, 1.4, 2, 2), (1, 1, 1.5, 1.5), (1, 2, 4, 4), (1.3, 0.7, 1.4, 3), (0.5, 1, 6, 1.2)):
        a, b = vol_products(Body(*map(float, par)), n)
        print(f"n={n} L={par}: |L||L°|/w^2 = {a/ball(n)**2:.6f}   |K||K°|/w^2 = {b/ball(n)**2:.6f}   {'ok' if a <= b*(1+1e-5) else 'VIOLATION'}")
