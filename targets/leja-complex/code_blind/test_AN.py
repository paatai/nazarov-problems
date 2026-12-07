"""Sanity check (evidence only) of the AN real Key Lemma used as a black box:
real x_0..x_q, |x_j-x_0|<=D (j<=q), >=Delta (j<=q-1)  =>  I_tau <= (2/tau^2)(D/Delta)^kappa."""
import numpy as np
from itau import log_I_tau, kappa

rng = np.random.default_rng(11)
worst = -np.inf
for trial in range(20000):
    q = int(rng.integers(2, 60))
    mode = rng.integers(0, 3)
    if mode == 0:
        x = rng.normal(size=q + 1)
    elif mode == 1:
        x = np.sign(rng.normal(size=q + 1)) * np.exp(rng.uniform(-6, 0, size=q + 1))
    else:
        L = 1 + 1 / rng.uniform(0.3, 1)
        x = np.concatenate([[0.0], (-L) ** np.arange(q) * (1 + 1e-3 * rng.normal(size=q))])
    x[0] = 0.0 if mode != 0 else x[0]
    x[q] = x[0] + (x[q] - x[0]) * rng.choice([1.0, 1e-4])
    if np.min(np.abs(np.diff(np.sort(x)))) < 1e-14:
        continue
    tau = rng.choice([1.0, rng.uniform(0.3, 1.0)])
    d = np.abs(x[1:] - x[0])
    D, Delta = d.max(), d[:-1].min()
    val = log_I_tau(x.astype(complex), tau) - (np.log(2 / tau**2) + kappa(tau) * np.log(D / Delta))
    worst = max(worst, val)
print("max over 20000 real configs of log(I_tau / AN bound) (should be <= 0):", worst)
