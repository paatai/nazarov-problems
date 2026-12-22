# Curated by Paata Ivanisvili
# Numerical illustration (evidence only, not part of the proof) of section 7 of constructor_A.md:
# f = F*(1+h), F = z^n e^{z/R}, n = R^2, with a random polynomial-type perturbation of relative size <= R^{-3}
# on the annulus; ascending curves from S = {| |z|-R | <= sqrt(log R), |arg z| <= pi-0.1} are followed to a critical point.
import numpy as np

rng = np.random.default_rng(7)


def run(R, ngrid=60):
    n = R * R
    d = np.sqrt(np.log(R))
    D = d + 1
    ks = np.arange(-n // 2, n // 2 + 1)
    amp = np.exp(-np.abs(ks) * D / R) / (1 + np.abs(ks)) ** 2      # keeps |h| bounded on the annulus
    co = amp * (rng.normal(size=ks.size) + 1j * rng.normal(size=ks.size))
    th = np.linspace(0, 2 * np.pi, 4 * ks.size, endpoint=False)

    def series(z, der=0):
        z = np.asarray(z)
        w = z[..., None] / R
        if der == 0:
            return np.sum(co * w ** ks, axis=-1)
        return np.sum(co * ks * w ** (ks - 1), axis=-1) / R

    sup = max(np.max(np.abs(series((R + s) * np.exp(1j * th)))) for s in (-D, D))
    scale = R ** -3.0 / sup

    def grad(z):
        h, h1 = scale * series(z), scale * series(z, 1)
        L = n / z + 1 / R + h1 / (1 + h)
        return np.conj(L) - z

    r = np.linspace(R - d, R + d, 7)
    t = np.linspace(-(np.pi - 0.1), np.pi - 0.1, ngrid)
    z = (r[:, None] * np.exp(1j * t[None, :])).ravel()
    # ascending flow dz/dt = grad U; fast radial contraction (rate 2), slow angular drift ~ 1/R^2
    dt = 0.4
    for _ in range(int(12 * R * R / dt)):
        k1 = grad(z); k2 = grad(z + dt * k1 / 2); k3 = grad(z + dt * k2 / 2); k4 = grad(z + dt * k3)
        z = z + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    spread = np.max(np.abs(z - z[0]))
    area = (2 * np.pi - 0.2) * 2 * R * d
    print("R=%2d: %d starting points, spread of the limits %.2e, |p-R| = %.3f, |grad U(p)| = %.1e, |S|/pi = %.1f"
          % (R, z.size, spread, abs(z[0] - R), np.max(np.abs(grad(z))), area / np.pi))


for R in (8, 12, 16):
    run(R)
