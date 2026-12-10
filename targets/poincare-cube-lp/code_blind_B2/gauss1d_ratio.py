"""Evidence only: minimize E|psi'|^p / Ent_p(psi) over continuous piecewise-linear psi on [-L, L] (constant outside),
Z ~ N(0,1), Ent_p(psi) = E|psi|^p - |E psi|^p. Expected (R2 and main.tex): minimum > 1 near p = 2, attained by linear psi,
value 1/E|Z|^p = 1 + 0.365 delta + O(delta^2).

Quadrature: per cell, Gauss-Legendre (12 nodes) on the two sub-pieces split at the zero of psi (|psi|^p has a kink there).
Analytic gradient (the split point moves with psi, but the integrand vanishes there, so its contribution is zero in the
exact integral). Multi-start L-BFGS on log(ratio).
"""
import numpy as np
from math import gamma, sqrt, pi
from scipy.optimize import minimize
from scipy.special import ndtr

L, N, M = 6.0, 240, 12
t = np.linspace(-1, 1, N + 1)
x = L * np.sign(t) * np.abs(t) ** 1.3  # denser near 0
hcell = np.diff(x)
gl_t, gl_w = np.polynomial.legendre.leggauss(M)
cellmass = ndtr(x[1:]) - ndtr(x[:-1])
tailL, tailR = ndtr(x[0]), 1 - ndtr(x[-1])
phi = lambda z: np.exp(-z * z / 2) / sqrt(2 * pi)


def quad_nodes(v):
    v0, v1 = v[:-1], v[1:]
    sc = v0 * v1 < 0
    c = np.where(sc, x[:-1] + hcell * v0 / np.where(sc, v0 - v1, 1.0), 0.5 * (x[:-1] + x[1:]))
    a = np.stack([x[:-1], c], 1)
    b = np.stack([c, x[1:]], 1)
    mid, half = (a + b) / 2, (b - a) / 2
    xq = mid[..., None] + half[..., None] * gl_t
    wq = half[..., None] * gl_w * phi(xq)
    lam = (xq - x[:-1, None, None]) / hcell[:, None, None]
    return xq, wq, lam


def ratio_and_grad(v, p):
    s = np.diff(v) / hcell
    A = np.sum(np.abs(s) ** p * cellmass)
    dA_ds = p * np.sign(s) * np.abs(s) ** (p - 1) * cellmass
    dA = np.zeros_like(v)
    dA[:-1] -= dA_ds / hcell
    dA[1:] += dA_ds / hcell
    xq, wq, lam = quad_nodes(v)
    vq = v[:-1, None, None] * (1 - lam) + v[1:, None, None] * lam
    Ip = np.sum(wq * np.abs(vq) ** p) + abs(v[0]) ** p * tailL + abs(v[-1]) ** p * tailR
    I1 = np.sum(wq * vq) + v[0] * tailL + v[-1] * tailR
    fq = wq * p * np.sign(vq) * np.abs(vq) ** (p - 1)
    dIp = np.zeros_like(v)
    dIp[:-1] += np.sum(fq * (1 - lam), axis=(1, 2))
    dIp[1:] += np.sum(fq * lam, axis=(1, 2))
    dIp[0] += p * np.sign(v[0]) * abs(v[0]) ** (p - 1) * tailL
    dIp[-1] += p * np.sign(v[-1]) * abs(v[-1]) ** (p - 1) * tailR
    dI1 = np.zeros_like(v)
    dI1[:-1] += np.sum(wq * (1 - lam), axis=(1, 2))
    dI1[1:] += np.sum(wq * lam, axis=(1, 2))
    dI1[0] += tailL
    dI1[-1] += tailR
    B = Ip - abs(I1) ** p
    dB = dIp - p * np.sign(I1) * abs(I1) ** (p - 1) * dI1
    return A / B, dA / A - dB / B  # value and gradient of log(ratio)


def starts(rng):
    out = []
    for a in [0, 0.3, 1, 3]:
        out.append(("affine a=%g" % a, a + x))
    out.append(("x^2", x ** 2))
    out.append(("|x|", np.abs(x)))
    out.append(("tanh(2x)", np.tanh(2 * x)))
    out.append(("sign-ramp", np.clip(5 * x, -1, 1)))
    out.append(("x^3", x ** 3 / 10))
    for k in range(10):
        c = rng.normal(size=6) / np.arange(1, 7)
        out.append(("random poly %d" % k, np.polynomial.hermite_e.hermeval(x / 2, c) + rng.normal(0, 0.05, x.size)))
    for k in range(4):
        out.append(("x + noise %d" % k, x + rng.normal(0, 0.3, x.size)))
    return out


def main():
    rng = np.random.default_rng(1)
    for p in [1.5, 1.9, 1.95, 1.99]:
        lin = 1 / (2 ** (p / 2) * gamma((p + 1) / 2) / sqrt(pi))
        best = (np.inf, None)
        vals = []
        for name, v0 in starts(rng):
            f = lambda v: ratio_and_grad(v, p)
            res = minimize(lambda v: np.log(f(v)[0]), v0, jac=lambda v: f(v)[1], method="L-BFGS-B",
                           options={"maxiter": 3000, "maxfun": 6000})
            r = np.exp(res.fun)
            vals.append(r)
            if r < best[0]:
                best = (r, name, res.x)
        r, name, v = best
        vc = v - v[N // 2]
        slope = np.polyfit(x[np.abs(x) < 2], vc[np.abs(x) < 2], 1)[0]
        dev = np.max(np.abs(vc - slope * x)[np.abs(x) < 3]) / abs(slope)
        print(f"p={p}: min ratio over {len(vals)} starts = {r:.6f} (start '{name}'); "
              f"1/E|Z|^p = {lin:.6f}; (min-1)/delta = {(r - 1) / (2 - p):.4f}; "
              f"rel. deviation of minimizer from linear on |x|<3: {dev:.2e}; "
              f"all starts > 1: {min(vals) > 1}")


if __name__ == "__main__":
    main()
