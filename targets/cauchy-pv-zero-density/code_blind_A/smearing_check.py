# Curated by Paata Ivanisvili
"""Sanity check (evidence only) of estimate (4) in Lemma 2 of blind_reconstruction_A.md.

mu = random atoms, many of them very close to a finite set E (distances log-uniform in [1e-6, 1], masses with heavy
tails); smearing profile psi = uniform disc, i.e. M(t) = min(t^2, 1).  For random z (again at log-uniform distances
from E) and random delta we compute
    ratio = |f_delta(z) - C_{4 rho} mu(e)| / sum_k 2^{-k} theta(e, 2^{k+2} rho),   rho = max(delta, d(z)),
which Lemma 2 bounds by an absolute constant, whatever mu does off E.
"""
import numpy as np

rng = np.random.default_rng(7)


def run(nE=40, nmu=4000, nz=400):
    E = rng.uniform(-1, 1, nE) + 1j * rng.uniform(-1, 1, nE)
    base = E[rng.integers(0, nE, nmu)]
    w = base + 10 ** rng.uniform(-6, 0, nmu) * np.exp(2j * np.pi * rng.uniform(size=nmu))
    m = rng.pareto(0.7, nmu) + 1e-3
    m *= np.abs(w - base) ** rng.uniform(0.2, 1.6)
    m /= m.sum()
    dw = np.min(np.abs(w[:, None] - E[None, :]), axis=1)
    worst = 0.0
    for _ in range(nz):
        delta = 10 ** rng.uniform(-6, -0.5)
        z = E[rng.integers(nE)] + 10 ** rng.uniform(-6.5, 0.7) * np.exp(2j * np.pi * rng.uniform())
        de = np.abs(z - E)
        e = E[np.argmin(de)]
        rho = max(delta, de.min())
        Phi = np.maximum(delta, dw / 2)
        d = z - w
        t = np.abs(d) / Phi
        k = np.where(t >= 1, 1.0, t * t) / np.where(d == 0, 1.0, d)
        f = np.sum(m * k)
        far = np.abs(w - e) > 4 * rho
        c4 = np.sum(m[far] / (e - w[far]))
        s = 0.0
        for j in range(60):
            R = 2.0 ** (j + 2) * rho
            s += 2.0 ** (-j) * m[np.abs(w - e) <= R].sum() / R
        if s > 0:
            worst = max(worst, abs(f - c4) / s)
    return worst


if __name__ == "__main__":
    print("largest ratio in (4), 12 random configurations:")
    print(np.round([run() for _ in range(12)], 3))
