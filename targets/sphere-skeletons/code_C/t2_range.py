"""Numerical: distribution of Omega in the coordinates (x, y, rho) = (Re wc, Im wc, rho), via the (w0, fr) sampler."""
import numpy as np
from clib import sample_omega
rng = np.random.default_rng(5)
S = np.array([(wc.real, wc.imag, rho, abs(w0), fr) for wc, rho, w0, fr in sample_omega(rng, 20000)])
x, y, rho, a, fr = S.T
print("x  quantiles", np.quantile(x, [0, .01, .1, .5, .9, .99, 1]).round(3))
print("y  quantiles", np.quantile(y, [0, .01, .1, .5, .9, .99, 1]).round(3))
print("rho quantiles", np.quantile(rho, [0, .01, .1, .5, .9, .99, 1]).round(3))
print("arg wc (deg) quantiles", np.quantile(np.degrees(np.arctan2(y, x)), [0, .01, .5, .99, 1]).round(2))
print("|wc| rho^2 quantiles", np.quantile(np.hypot(x, y) * rho**2, [0, .01, .1, .5, .9, .99, 1]).round(3))
for lo, hi in [(0, .5), (.5, .8), (.8, 1.2), (1.2, 2), (2, 5), (5, 1e9)]:
    m = (rho >= lo) & (rho < hi)
    if m.any():
        print(f"rho in [{lo},{hi}): n={m.sum():5d}  |wc| max={np.hypot(x,y)[m].max():.3f}  |wc|rho^2 max={(np.hypot(x,y)*rho**2)[m].max():.3f}")
