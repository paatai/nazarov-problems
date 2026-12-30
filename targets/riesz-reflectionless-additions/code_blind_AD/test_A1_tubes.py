# Curated by Paata Ivanisvili
"""A1 on thin tubes around a line (the only dangerous case).

T4  Energy of R(phi mu) along the line versus total energy, for mu = dx_1 x sigma_delta with a bounded density:
    the ratio must be <= 1/2 (equality for d = 2); for sigma = point mass (not allowed in A1) it would be 1.
T5  d = 3, density rho(x_1) sigma_delta(x') with the slowly decreasing profile rho = (1 - eps log_+|x_1|)_+ :
    the tangential field is O(eps), but the normal field on the support is not small.
"""
import numpy as np
from scipy import integrate

rng = np.random.default_rng(7)


def sample(n, d, delta):
    """x_1 with density (3/4)(1-t^2) on [-1,1] (this is phi/int phi), x' uniform in the (d-1)-ball of radius delta"""
    t = 2 * rng.beta(2, 2, size=n) - 1
    v = rng.normal(size=(n, d - 1))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    v *= delta * rng.random((n, 1)) ** (1 / (d - 1))
    return np.column_stack([t, v])


def energies(d, delta, n=1000, rep=25):
    out = []
    for _ in range(rep):
        X = sample(n, d, delta)
        D = X[:, None, :] - X[None, :, :]
        r2 = np.sum(D * D, -1)
        np.fill_diagonal(r2, np.inf)
        KK = D / r2[..., None]
        s = KK.sum(1)
        q = (KK**2).sum(1)
        u = (s**2 - q).mean(0) / ((n - 1) * (n - 2))  # unbiased estimate of int (e_i.R)^2, i = 1..d
        out.append([u[0], u.sum()])
    out = np.array(out)
    return out.mean(0), out.std(0) / np.sqrt(rep)


print("T4: phi mu = probability measure (3/4)(1-t^2)dt x uniform ball of radius delta")
lim = np.pi**2 / 3 * integrate.quad(lambda t: (0.75 * (1 - t * t)) ** 3, -1, 1)[0]
print(f"  limit delta -> 0 of the tangential energy, (pi^2/3) int phi^3 = {lim:.4f}")
for d in (2, 3, 4):
    for delta in (0.3, 0.1, 0.03):
        (a, b), (sa, sb) = energies(d, delta)
        print(f"  d={d} delta={delta}: tangential {a:.4f} (+-{sa:.4f}), total {b:.4f} (+-{sb:.4f}), ratio {a / b:.4f}")


def field_tube(eps, delta, x1, r, nr=24, nth=48):
    """F = R^1 mu at (x1, r, 0) for d = 3, mu = rho(y1)dy1 x sigma, sigma = density (2/(pi delta^2))(1-s^2/delta^2)."""
    L = np.exp(1 / eps)
    gr, wr = np.polynomial.legendre.leggauss(nr)
    s = delta * (gr + 1) / 2
    ws = delta * wr / 2 * s * (2 / (np.pi * delta**2)) * (1 - s**2 / delta**2)
    th = (np.arange(nth) + 0.5) * np.pi / nth
    S, TH = np.meshgrid(s, th, indexing="ij")
    W = (ws[:, None] * np.ones(nth) * 2 * np.pi / nth).ravel()
    a = (r - S * np.cos(TH)).ravel()
    b = (S * np.sin(TH)).ravel()
    q = np.sqrt(a * a + b * b)
    # integral over y1 on a graded grid around x1, by Gauss-Legendre on geometric panels
    g, w = np.polynomial.legendre.leggauss(12)
    brk = np.concatenate([[0], np.geomspace(delta * 1e-4, L + abs(x1), 90)])
    F1 = 0.0
    Fr = 0.0
    for lo, hi in zip(brk[:-1], brk[1:]):
        u = (hi - lo) / 2 * g + (hi + lo) / 2
        wu = (hi - lo) / 2 * w
        rp = np.maximum(1 - eps * np.log(np.maximum(np.abs(x1 + u), 1)), 0)
        rm = np.maximum(1 - eps * np.log(np.maximum(np.abs(x1 - u), 1)), 0)
        den = u[:, None] ** 2 + q[None, :] ** 2
        F1 += np.sum(wu[:, None] * (rm - rp)[:, None] * u[:, None] / den * W[None, :])
        Fr += np.sum(wu[:, None] * (rm + rp)[:, None] * a[None, :] / den * W[None, :])
    return F1, Fr


print("T5: d = 3, rho = (1 - eps log_+|x_1|)_+, parabolic profile of width delta; mass per length 1 near 0, so M ~ 2")
for eps in (0.2, 0.1, 0.05):
    for delta in (0.1, 0.01):
        xs = [0.0, 0.5, 1.5, 3.0, 0.5 * np.exp(1 / eps), 0.9 * np.exp(1 / eps)]
        tang = max(abs(field_tube(eps, delta, x, 0.0)[0]) for x in xs)
        norm = max(np.hypot(*field_tube(eps, delta, x, delta)) for x in xs)
        print(f"  eps={eps} delta={delta}: max |tangential field on the axis| = {tang:.4f}, max |F| on the boundary of the tube = {norm:.4f}")
