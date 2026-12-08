# Direct simulation (evidence only) of X_r = int Delta h(z/r) (log|F^(z)| + gamma/2) dm(z), for the test function
# h(z) = (1-|z|^2)_+^3/12, Delta h(z) = (1-s)(3s-1) with s = |z|^2 (G = max|Delta h| = 1).
# Reports Var X_r / r^2, the third cumulant kappa_3 / r^2 and the ratio log E e^{lambda(X-EX)} / (lambda^2 Var/2).
# F is a Taylor polynomial of degree (r+8)^2 + 9; the integral is a midpoint sum on a square grid of spacing 0.1.
# Single-threaded; run:  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 gef_sim.py
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "1")
import math
import numpy as np
from scipy.special import gammaln

EG = 0.5772156649015329


def basis(z, nterms):
    n = np.arange(nterms)[:, None]
    logmod = n * np.log(np.abs(z)[None, :] + 1e-300) - 0.5 * gammaln(n + 1) - 0.5 * np.abs(z)[None, :] ** 2
    return np.exp(logmod + 1j * n * np.angle(z)[None, :])


def simulate(r, nsamp, rng, hgrid=0.1, batch=200):
    m = int(math.ceil(r / hgrid))
    c = (np.arange(-m, m) + 0.5) * hgrid
    X, Y = np.meshgrid(c, c, indexing="ij")
    z = (X + 1j * Y).ravel()
    s = np.abs(z) ** 2 / r**2
    keep = s < 1
    z, s = z[keep], s[keep]
    wts = (1 - s) * (3 * s - 1) * hgrid**2
    nterms = int((r + 8) ** 2) + 10
    B = basis(z, nterms)
    out = []
    for _ in range(nsamp // batch):
        zeta = (rng.standard_normal((batch, nterms)) + 1j * rng.standard_normal((batch, nterms))) / math.sqrt(2)
        out.append((np.log(np.abs(zeta @ B)) + EG / 2) @ wts)
    return np.concatenate(out)


def cum(x):
    d = x - x.mean()
    return x.mean(), np.mean(d**2), np.mean(d**3)


def ratio(x, lam):
    return np.log(np.mean(np.exp(lam * (x - x.mean())))) / (lam**2 * np.var(x) / 2)


if __name__ == "__main__":
    rng = np.random.default_rng(20261208)
    for r, ns in [(2, 100000), (3, 100000), (5, 40000), (8, 20000), (10, 20000)]:
        x = simulate(r, ns, rng)
        g = np.array_split(x, 10)
        m, k2, k3 = cum(x)
        se = np.array([cum(gi) for gi in g]).std(0, ddof=1) / math.sqrt(10)
        rt = ratio(x, 0.1)
        rse = np.std([ratio(gi, 0.1) for gi in g], ddof=1) / math.sqrt(10)
        print("r=%d N=%d  mean=%+.4f(%.4f)  Var/r^2=%.4f(%.4f)  kappa3/r^2=%+.4f(%.4f)  ratio(lambda=0.1)=%.4f(%.4f)"
              % (r, ns, m, se[0], k2 / r**2, se[1] / r**2, k3 / r**2, se[2] / r**2, rt, rse))
