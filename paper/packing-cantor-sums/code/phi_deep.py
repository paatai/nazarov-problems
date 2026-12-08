"""Deeper run of the check of the bound (5.2) of Theorem 5.1 of the paper: a=0.1, I=[0.1,0.2], m=7, 400 random b,
r down to 1e-13 (float64; see phi_check.py).
Also reports the mean with b in [0.1,0.103] removed (theta=1 resonance at the endpoint b=a). Evidence only."""
import numpy as np
from phi_check import corr, dims
a, b1, b2, m = 0.1, 0.1, 0.2, 7
rng = np.random.default_rng(2)
bs = np.sort(rng.uniform(b1, b2, 400))
da = dims(a)
for n in range(6, 14):
    r = 10.0 ** (-n)
    E = np.array([corr(a, b, b ** m, r, tol=1e-3)[1] / r ** (da + dims(b)) for b in bs])
    far = bs > 0.103
    top = np.argsort(E)[-3:]
    print(f"r=1e-{n:02d} mean={E.mean():8.3f} mean(b>0.103)={E[far].mean():8.3f} median={np.median(E):8.3f} "
          f"max={E.max():8.2f} at b={bs[top[-1]]:.5f}; top3 b={np.round(bs[top],4)}", flush=True)
