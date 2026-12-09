"""Numerical lower bounds for C00 (f(0) = 0) and C0 (Im f(0) = 0):
maximise ||p||_1 / ||Re p||_1 over polynomials p of degree <= n, plus a few explicit test functions.
Smoothing |x| ~ sqrt(x^2 + eta^2) during the optimisation; the final ratio is evaluated without smoothing on a finer grid.
Lower bounds obtained this way are numerical (quadrature error ~1e-4 relative), not rigorous, except the closed forms in
constructor_A Lemma 1.6.
"""
import sys
import numpy as np
from scipy.optimize import minimize
from quad import disk_grid, powers


def ratio(vals, w):
    return np.sum(np.abs(vals) * w) / np.sum(np.abs(vals.real) * w)


def optimise(n, z, w, start, rng, const=False, iters=400):
    Z = powers(z, n, start=0 if const else 1)
    m = Z.shape[1]

    def unpack(x):
        c = x[:m] + 1j * x[m:]
        if const:
            c[0] = c[0].real  # Im f(0) = 0
        return c

    def obj(x, eta):
        c = unpack(x)
        p = Z @ c
        ap = np.sqrt(np.abs(p) ** 2 + eta ** 2)
        ar = np.sqrt(p.real ** 2 + eta ** 2)
        N = np.sum(ap * w)
        D = np.sum(ar * w)
        # gradient of -log(N/D)
        gN_c = (w * p / ap) @ np.conj(Z)          # dN/da - i dN/db  (complex form)
        gD_a = (w * p.real / ar) @ Z.real
        gD_b = -(w * p.real / ar) @ Z.imag
        gN_a = gN_c.real
        gN_b = -gN_c.imag
        ga = -(gN_a / N - gD_a / D)
        gb = -(gN_b / N - gD_b / D)
        if const:
            gb[0] = 0.0
        return -np.log(N / D), np.concatenate([ga, gb])

    best = None
    for trial in range(start):
        x0 = rng.standard_normal(2 * m) / (1 + np.arange(2 * m) % m)
        x = x0
        for eta in [1e-1, 3e-2, 1e-2, 3e-3, 1e-3]:
            sc = np.sqrt(np.sum(np.abs(Z @ unpack(x)) ** 2 * w) / np.pi)
            res = minimize(obj, x, args=(eta * sc,), jac=True, method="L-BFGS-B", options={"maxiter": iters})
            x = res.x
        r = ratio(Z @ unpack(x), w)
        if best is None or r > best[0]:
            best = (r, unpack(x))
    return best


def main():
    rng = np.random.default_rng(1)
    z, w = disk_grid(160, 640)
    zf, wf = disk_grid(400, 2000)
    print("explicit test functions (fine grid):")
    tests = {
        "i z": 1j * zf,
        "i(z - z^3/3)": 1j * (zf - zf ** 3 / 3),
        "i log((1+z)/(1-z))": 1j * np.log((1 + zf) / (1 - zf)),
        "i z/(1-z^2)": 1j * zf / (1 - zf ** 2),
    }
    for k, v in tests.items():
        print(f"  {k:28s} ratio = {ratio(v, wf):.6f}")
    for t in [0.05, 0.1, 0.2, 0.3]:
        v = 1j * (zf - t * zf ** 3)
        print(f"  i(z - {t} z^3)               ratio = {ratio(v, wf):.6f}")
    print("polynomial search, f(0) = 0:")
    out = []
    for n in [1, 2, 3, 4, 6, 8, 12, 16]:
        r, c = optimise(n, z, w, start=6 if n > 1 else 1, rng=rng)
        Zf = powers(zf, n, start=1)
        rf = ratio(Zf @ c, wf)
        out.append((n, rf))
        print(f"  n = {n:3d}: ratio (coarse) {r:.6f}, (fine) {rf:.6f}; |c| = {np.round(np.abs(c[:6]) / np.abs(c).max(), 3)}")
        sys.stdout.flush()
    print("polynomial search, Im f(0) = 0 (C0):")
    for n in [2, 4, 8]:
        r, c = optimise(n, z, w, start=6, rng=rng, const=True)
        Zf = powers(zf, n, start=0)
        rf = ratio(Zf @ c, wf)
        print(f"  n = {n:3d}: ratio (fine) {rf:.6f}; c0/|c| = {np.round(c[0].real / np.abs(c).max(), 3)}")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
