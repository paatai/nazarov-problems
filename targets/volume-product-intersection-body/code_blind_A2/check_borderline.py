"""Curated by Paata Ivanisvili
The borderline constant c = mu^2 = (3/(n+1))^2 in Statement 2.1 (not part of the claims; numerical evidence only).
a = eps*(G_4 + eps*sum_{l=6,8,10} z_l G_l), G_l the zonal harmonic of degree l with G_l(1) = 1, both signs of eps.
Then D(IK)/D(K) = mu^2 (1 + eps q1 + eps^2 q2(z) + ...); q1 = 0 (short computation in the report).  Printed: the maximum over z of
(D(IK)/D(K)/mu^2 - 1)/eps^2.  A positive value means that c = mu^2 is not possible for this n."""
import numpy as np
from scipy.optimize import minimize
from check_revolution import smooth_test
for n in (3, 4, 5, 6, 8):
    mu2 = (3/(n+1))**2
    for e in (0.02, -0.02, 0.01, -0.01):
        def f(z):
            DK, DI = smooth_test(n, {4: e, 6: e*e*z[0], 8: e*e*z[1], 10: e*e*z[2]}); return -(DI/DK/mu2-1)/e**2
        r = minimize(f, [0.0, 0.0, 0.0], method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-4, maxiter=400))
        print(f"n={n} eps={e:+.2f}: z=0: {-f([0,0,0]):+.4f}   max over z: {-r.fun:+.4f} at z = {np.round(r.x, 3)}", flush=True)
