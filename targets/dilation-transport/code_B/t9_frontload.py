"""exact check of the 'front-loading' construction against the ray information, model measure kappa=0 on (0,inf).
C = [x0, a] u [b, inf); B = (0, delta x0) u (a, a + delta (b-a)).  Type L gap: T(a) <= a."""
import numpy as np
best = (-1, None)
for d in np.linspace(0.05, 0.95, 19):
    for x0 in np.linspace(0.01, 3, 60):
        for a in np.linspace(x0 + 0.01, x0 + 4, 60):
            for l in np.linspace(0.02, 6, 60):
                m0 = 1 - np.exp(-x0); sig = np.exp(-a); g = 1 - np.exp(-l); m1 = sig * g
                s = 1 - m0 - m1
                # type L: mu(C cap (0,a))/s <= F(a)
                if (np.exp(-x0) - sig) / s > 1 - sig: continue
                muB = (1 - np.exp(-d * x0)) + sig * (1 - np.exp(-d * l))
                bound = 1 - s**d
                r = muB / bound
                if r > best[0]: best = (r, (d, x0, a, l, muB, bound))
print("max ratio of front-loaded construction:", best)
