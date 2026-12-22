# Curated by Paata Ivanisvili
"""Test of Lemmas 7.2 and 9.2 (own code; evidence only).  u(y) = |y - z|^(2-n) and u(y) = (1 + |y/d|^2)^(-(n-2)/2) shifted to z.
For a ball B(0,1) and x = rho e with |x| = rho <= lambda we compute  Avg_B(u^alpha) / u(x)^alpha - 1  and divide by n lambda^2 (rho = lambda is
the worst case along the axis).  Averages: exact radial integral over s, Gauss-Jacobi in the angle."""
import numpy as np
from scipy.special import roots_jacobi, roots_legendre

def ratio(n, alpha, lam, zpos, kind, d=1.0):
    t, wt = roots_jacobi(400, (n - 3)/2, (n - 3)/2); wt = wt/wt.sum()            # angle on the sphere, density (1-t^2)^((n-3)/2)
    g, wg = roots_legendre(200)
    # s in [0,1]: split at zpos if inside
    cuts = sorted({0.0, 1.0} | ({abs(zpos)} if 0 < abs(zpos) < 1 else set()))
    tot = 0.0
    for a, b in zip(cuts[:-1], cuts[1:]):
        s = a + (b - a)*(g + 1)/2; w = wg*(b - a)/2
        r2 = s[:, None]**2 + zpos**2 - 2*s[:, None]*zpos*t[None, :]
        v = r2**(-(n - 2)/2*alpha) if kind == 0 else (1 + r2/d**2)**(-(n - 2)/2*alpha)
        tot += np.sum(w*n*s**(n - 1)*(v @ wt))
    r2 = (lam - zpos)**2
    ux = r2**(-(n - 2)/2*alpha) if kind == 0 else (1 + r2/d**2)**(-(n - 2)/2*alpha)
    return tot/ux - 1

for alpha in (0.5, 5/6, 0.95):
    for n in (3, 4, 5, 10, 40, 160):
        row = []
        for nl2 in (1e-3, 1e-2, 5e-2, 0.2):
            lam = np.sqrt(nl2/n); best = -9
            for z in np.concatenate([np.linspace(0.3, 0.98, 18), np.linspace(1.02, 3, 40), np.geomspace(3, 300, 25)]):
                for sg in (1, -1):
                    best = max(best, ratio(n, alpha, lam, sg*z, 0))
                    for d in (0.1, 0.3, 1, 3): best = max(best, ratio(n, alpha, lam, sg*z, 1, d))
            row.append(best/nl2)
        print(f"alpha={alpha:.3f} n={n:4d}: sup (Avg(u^alpha)/u(x)^alpha - 1)/(n lambda^2) for n lambda^2 = 0.001, 0.01, 0.05, 0.2: " + "  ".join(f"{v:7.3f}" for v in row))
