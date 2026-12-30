# Curated by Paata Ivanisvili
# Definition of Q_0 as a double integral (Monte Carlo) against the one-dimensional formula, Gaussian density exp(-|x|^2).
import numpy as np
from Q_multiplier import mp, mpf, gamma, rf, pi, quad, hyp1f1, exp
def direct(d, s, kap):
    a, b = mpf(s-1)/2, mpf(d)/2
    sg = mpf(d+1-s)/2
    C = pi**b*gamma(sg)/gamma(b)
    du = lambda r: C*(-2*r*a/b*hyp1f1(a+1, b+1, -r*r))
    om = 2*pi**b/gamma(b)
    return -2/mpf(s-1)*om*quad(lambda r: r**(-kap)*r*du(r)*exp(-r*r)*r**(d-1), [0, 1, 2, 4, 8])
rng = np.random.default_rng(1)
for (d, s, kap) in [(4, 2.5, 1.5), (5, 3.5, 2.5), (6, 3.0, 2.0), (6, 4.0, 1.7), (8, 6.0, 4.0)]:
    n, tot, tot2 = 0, 0.0, 0.0
    for _ in range(20):
        x = rng.normal(size=(200000, d))/np.sqrt(2); y = rng.normal(size=(200000, d))/np.sqrt(2)
        X = x*np.linalg.norm(x, axis=1)[:, None]**(-kap); Y = y*np.linalg.norm(y, axis=1)[:, None]**(-kap)
        z = x-y; f = ((X-Y)*z).sum(1)*np.linalg.norm(z, axis=1)**(-s-1)
        n += len(f); tot += f.sum(); tot2 += (f**2).sum()
    m = tot/n; se = np.sqrt((tot2/n-m*m)/n); vol = np.pi**d
    print(f"d={d}, s={s}, kappa={kap}: double integral {m*vol:.5f} +- {se*vol:.5f},  one-dim. formula {float(direct(d, s, kap)):.5f}")
