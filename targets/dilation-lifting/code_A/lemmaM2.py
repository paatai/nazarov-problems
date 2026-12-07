"""Lemma M' test (kappa = -1/m < 0, n = 1), piecewise tanh/exp quadrature aligned with b and kinks.  Evidence only.

Claim tested: if V > 0 is convex on K = (lo, hi) and V is nondecreasing on (b, hi), then
   LHS(b) = int G_s(b)^delta pi(ds)  >=  RHS(b) = phi_kappa(G(b)) = (delta G^{-1/m} + 1 - delta)^{-m},
where nu_s ~ exp(-sV), G_s(b) = nu_s((b,hi)), pi(ds) ~ s^m Z(s) ds, G(b) = mu((b,hi)), mu ~ V^{-(m+1)}.
"""
import numpy as np
from scipy.special import gammaln
import sys


def piece_grid(a, c, N=6001):
    if np.isfinite(a) and np.isfinite(c):
        t = np.linspace(-19, 19, N)
        x = a + (c - a) * (1 + np.tanh(t)) / 2
        w = (c - a) / 2 / np.cosh(t) ** 2
    elif np.isfinite(a):
        t = np.linspace(-40, 50, N)
        x = a + np.exp(t)
        w = np.exp(t)
    elif np.isfinite(c):
        t = np.linspace(-40, 50, N)
        x = c - np.exp(t)
        w = np.exp(t)
    else:
        raise ValueError
    wt = w * (t[1] - t[0])
    wt[0] *= 0.5
    wt[-1] *= 0.5
    return x, wt


def grids(lo, hi, cuts):
    pts = [lo] + sorted(c for c in cuts if lo < c < hi) + [hi]
    xs, ws = [], []
    for a, c in zip(pts[:-1], pts[1:]):
        if not np.isfinite(a) and not np.isfinite(c):
            for (a2, c2) in [(a, 0.0), (0.0, c)]:
                x, w = piece_grid(a2, c2)
                xs.append(x); ws.append(w)
        else:
            x, w = piece_grid(a, c)
            xs.append(x); ws.append(w)
    return np.concatenate(xs), np.concatenate(ws)


CASES = {
    "model": (lambda x, m: 1 + x / m, 0.0, np.inf, [], [0.3, 2.0, 10.0]),
    "trunc_model": (lambda x, m: 1 + x / m, 0.0, 3.0, [], [0.3, 1.5, 2.7]),
    "quad": (lambda x, m: 1 + x * x, -np.inf, np.inf, [0.0], [0.0, 0.3, 1.0, 3.0]),
    "quad_shift": (lambda x, m: 0.2 + x * x, -np.inf, np.inf, [0.0], [0.0, 0.3, 1.0]),
    "abs": (lambda x, m: 1 + np.abs(x), -np.inf, np.inf, [0.0], [0.0, 0.5, 2.0]),
    "abs_asym": (lambda x, m: 1 + np.where(x > 0, 3 * x, -0.2 * x), -np.inf, np.inf, [0.0], [0.0, 0.2, 1.0]),
    "abs_asym2": (lambda x, m: 1 + np.where(x > 0, 0.2 * x, -3 * x), -np.inf, np.inf, [0.0], [0.0, 0.5, 3.0]),
    "model_plus_quad": (lambda x, m: 1 + x / m + x * x, 0.0, np.inf, [], [0.2, 1.0, 3.0]),
    "kink": (lambda x, m: 1 + 5 * np.maximum(0.0, x - 1.0), 0.0, np.inf, [1.0], [0.5, 1.0, 1.2, 2.0]),
    "kink2": (lambda x, m: 1 + 0.05 * x + 5 * np.maximum(0.0, x - 1.0), 0.0, np.inf, [1.0], [0.5, 0.9, 1.2, 2.0]),
    "cosh": (lambda x, m: np.cosh(x), -np.inf, np.inf, [0.0], [0.0, 0.5, 1.5]),
    "const_then_lin": (lambda x, m: 1 + np.maximum(0.0, x - 2.0) / m, 0.0, np.inf, [2.0], [0.5, 1.9, 2.5, 5.0]),
    "bounded_vshape": (lambda x, m: 1 + 4 * np.abs(x - 0.3), 0.0, 1.0, [0.3], [0.3, 0.5, 0.9]),
    "box": (lambda x, m: 1 + 0 * x, 0.0, 1.0, [], [0.2, 0.7]),
}


def run(name, m, delta, Nu=1600):
    Vf, lo, hi, kinks, bs = CASES[name]
    res = []
    for b in bs:
        x, wt = grids(lo, hi, kinks + [b])
        Vx = Vf(x, m)
        Vmin = Vx.min()
        right = x > b
        Zmu = np.sum(wt * Vx ** (-(m + 1)))
        Gb = np.sum(wt * right * Vx ** (-(m + 1))) / Zmu
        u = np.linspace(-46, np.log(80.0 / Vmin) + 1.0, Nu)
        du = u[1] - u[0]
        s = np.exp(u)
        Zs = np.zeros(Nu)
        Ts = np.zeros(Nu)
        for i in range(0, Nu, 40):
            E = np.exp(-np.outer(s[i:i + 40], Vx - Vmin))
            Zs[i:i + 40] = E @ wt
            Ts[i:i + 40] = E @ (wt * right)
        logw = (m + 1) * u - s * Vmin - gammaln(m + 1) - np.log(Zmu)
        wu = np.exp(logw) * du
        wu[0] *= 0.5
        wu[-1] *= 0.5
        tot = np.sum(wu * Zs)
        chk = np.sum(wu * Ts)
        g = np.clip(Ts / Zs, 0, 1)
        lhs = np.sum(wu * Zs * g ** delta)
        rhs = (delta * Gb ** (-1.0 / m) + 1 - delta) ** (-m)
        res.append((b, Gb, chk, tot, lhs, rhs))
    return res


if __name__ == "__main__":
    names = sys.argv[1:] or list(CASES)
    for name in names:
        for m in [0.5, 1.0, 2.0, 3.0, 10.0]:
            for delta in [0.1, 0.5, 0.9]:
                for (b, Gb, chk, tot, lhs, rhs) in run(name, m, delta):
                    flag = "OK  " if lhs >= rhs - 1e-9 else "FAIL"
                    print(f"{flag} {name:15s} m={m:5.1f} d={delta:.1f} b={b:5.2f} G={Gb:.9f} "
                          f"errG={chk - Gb:+.1e} errTot={tot - 1:+.1e} LHS={lhs:.10f} RHS={rhs:.10f} "
                          f"diff={lhs - rhs:+.3e}", flush=True)
