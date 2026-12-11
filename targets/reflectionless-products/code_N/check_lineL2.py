"""Line Riemann inequality: mean of z^{-b} over [t,t+1] <= (t+kappa_b)^{-b}, kappa_b=(1-b)^{1/b}, all t>=0."""
import numpy as np
worst = np.inf
for b in (0.05, 0.2, 0.5, 0.8, 0.95, 0.99):
    k = (1 - b) ** (1 / b)
    t = np.concatenate([np.logspace(-12, 4, 20001)])
    A = ((t + 1) ** (1 - b) - t ** (1 - b)) / (1 - b)
    rel = ((t + k) ** (-b) - A) / A
    worst = min(worst, rel.min())
    print(f"beta={b}: min relative margin {rel.min():.3e} at t={t[np.argmin(rel)]:.2e}")
open("check_lineL2.txt", "w").write(f"min relative margin over beta grid and t in [1e-12,1e4]: {worst:.3e}\n")
