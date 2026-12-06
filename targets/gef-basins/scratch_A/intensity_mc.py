"""
Monte Carlo sanity check (evidence only) of the intensities used in constructor_A.md, Section 5:
zeros 1/pi, saddles 4/(3 pi), maxima 1/(3 pi), for the GEF potential U = log|f| - |z|^2/2.
Critical points = zeros of X(z) = z - conj(f'/f); found by damped Newton from a grid, deduplicated.
Classification by det Hess U = 1 - |(f'/f)'|^2 (<0 saddle, >0 maximum).
"""
import numpy as np
from math import lgamma

rng = np.random.default_rng(7)
N = 90           # truncation degree (R^2 = 9 << N)
R = 3.0          # count in the disc |z| < R
L = 3.6          # Newton grid on [-L, L]^2
n_grid = 90
n_samples = 120
k = np.arange(N + 1)
norm = np.exp(-0.5 * np.array([lgamma(j + 1.0) for j in k]))


def evals(c, z):
    # f, f', f'' by Horner (vectorised)
    f = np.zeros_like(z); f1 = np.zeros_like(z); f2 = np.zeros_like(z)
    for j in range(N, -1, -1):
        f2 = f2 * z + 2 * f1
        f1 = f1 * z + f
        f = f * z + c[j]
    return f, f1, f2


def find_crit(c):
    xs = np.linspace(-L, L, n_grid)
    Z = (xs[None, :] + 1j * xs[:, None]).ravel()
    for _ in range(80):
        f, f1, f2 = evals(c, Z)
        g = f1 / f
        gp = f2 / f - g ** 2
        X = Z - np.conj(g)
        a, b = gp.real, gp.imag
        # DX = [[1-a, b],[b, 1+a]] acting on (vx, vy)
        det = (1 - a) * (1 + a) - b * b
        vx = ((1 + a) * X.real - b * X.imag) / det
        vy = (-b * X.real + (1 - a) * X.imag) / det
        step = vx + 1j * vy
        s = np.abs(step)
        step = np.where(s > 0.3, step * 0.3 / s, step)
        Z = Z - step
        Z = np.where(np.abs(Z) > 2 * L, np.nan, Z)
    f, f1, f2 = evals(c, Z)
    X = Z - np.conj(f1 / f)
    ok = np.isfinite(Z) & (np.abs(X) < 1e-10) & (np.abs(Z) < R)
    Zc = Z[ok]
    # dedupe
    out = []
    for z in Zc:
        if all(abs(z - w) > 1e-7 for w in out):
            out.append(z)
    out = np.array(out)
    if len(out) == 0:
        return out, out
    f, f1, f2 = evals(c, out)
    gp = f2 / f - (f1 / f) ** 2
    detH = 1 - np.abs(gp) ** 2
    return out[detH < 0], out[detH > 0]


tot_s = tot_m = tot_z = 0
for it in range(n_samples):
    xi = (rng.standard_normal(N + 1) + 1j * rng.standard_normal(N + 1)) / np.sqrt(2)
    c = xi * norm
    S, M = find_crit(c)
    zr = np.roots(c[::-1])
    tot_z += np.sum(np.abs(zr) < R)
    tot_s += len(S); tot_m += len(M)
area = np.pi * R ** 2
print(f'samples={n_samples}, disc radius {R}, area {area:.3f}')
print(f'zeros  : mean {tot_z / n_samples:.3f}  expected {area / np.pi:.3f}')
print(f'saddles: mean {tot_s / n_samples:.3f}  expected {area * 4 / (3 * np.pi):.3f}')
print(f'maxima : mean {tot_m / n_samples:.3f}  expected {area / (3 * np.pi):.3f}')
print(f'Euler check mean(max - saddle + zero) = {(tot_m - tot_s + tot_z) / n_samples:.3f} (boundary effects O(R))')
