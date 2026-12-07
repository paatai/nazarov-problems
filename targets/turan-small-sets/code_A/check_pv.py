"""Numerical sanity check of Lemma PV (constructor_A.md, section 5bis).

For q in E_{n'} with frequencies in [0, sigma], the sum of the increases of arg q over disjoint
zero-free subintervals of [-1/2, 1/2] is at most V = (4 pi + 1)(n'-1) + (3 + 2/pi) sigma.
Numerically we compute the total positive variation of the unwrapped phase on a fine grid,
skipping grid steps where |q| is tiny (real zeros), and report the worst ratio PV/V found.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

rng = np.random.default_rng(1)
t = np.linspace(-0.5, 0.5, 200001)


def pv_plus(vals):
    a = np.abs(vals)
    ph = np.angle(vals)
    d = np.diff(ph)
    d = (d + np.pi) % (2 * np.pi) - np.pi
    ok = (a[1:] > 1e-9 * a.max()) & (a[:-1] > 1e-9 * a.max())
    return d[ok & (d > 0)].sum()


def V(npr, sigma):
    return (4 * np.pi + 1) * (npr - 1) + (3 + 2 / np.pi) * sigma


def esum(freqs, coef):
    return np.exp(1j * np.outer(t, freqs)) @ coef


worst = (0.0, None)
for trial in range(400):
    npr = int(rng.integers(2, 9))
    kind = trial % 4
    if kind == 0:  # random frequencies, random coefficients
        sigma = float(rng.uniform(0.1, 60))
        fr = np.sort(rng.uniform(0, sigma, npr)); fr[0] = 0; fr[-1] = sigma
        co = rng.normal(size=npr) + 1j * rng.normal(size=npr)
    elif kind == 1:  # polynomial-like with zeros just above the real axis: prod (u_eps(t) - z_j)
        eps = float(rng.uniform(1e-3, 0.3))
        zs = rng.uniform(-0.5, 0.5, npr - 1) + 1j * rng.uniform(1e-3, 0.05, npr - 1)
        # q = prod (u_eps(t) - z_j), u_eps(t) = (e^{i eps t}-1)/(i eps): an element of E_{n'} with
        # frequencies eps*{0..n'-1}; evaluated as a product (expanding it in exponentials is
        # numerically unstable for small eps)
        u = (np.exp(1j * eps * t) - 1) / (1j * eps)
        vals = np.prod(u[:, None] - zs[None, :], axis=1)
        sigma = eps * (npr - 1)
        r = pv_plus(vals) / V(npr, sigma)
        if r > worst[0]:
            worst = (r, (kind, npr, round(float(sigma), 3)))
        continue
    elif kind == 2:  # two-scale: cluster + far term (sigma large), dominant far coefficient
        sigma = float(rng.uniform(5, 80))
        fr = np.concatenate([np.sort(rng.uniform(0, 1, npr - 1)), [sigma]]); fr[0] = 0
        co = rng.normal(size=npr) + 1j * rng.normal(size=npr); co[-1] *= 3
    else:  # arithmetic progression, Dirichlet-like with a complex shift
        w = float(rng.uniform(0.5, 10))
        fr = w * np.arange(npr); sigma = fr[-1]
        co = np.exp(1j * rng.uniform(0, 2 * np.pi)) * (rng.uniform(0.5, 1.5, npr))
    vals = esum(fr, co)
    r = pv_plus(vals) / V(npr, sigma)
    if r > worst[0]:
        worst = (r, (kind, npr, round(float(sigma), 3)))

print("worst PV/V over 400 trials:", round(worst[0], 4), "config (kind, n', sigma):", worst[1])
