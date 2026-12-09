"""Part (c): sector-mass minimisation over locally univalent e^{i beta} f, f(z) = int_0^z exp(h(t)) dt, h(t) = sum_{k=1}^m b_k t^k.
(A constant b_0 multiplies f by e^{b_0}: Re b_0 does not change the ratio, Im b_0 is the rotation beta, optimised as an extra
variable.) f' = e^h never vanishes, f(0) = 0.
f and df/db_k = int_0^z t^k e^{h(t)} dt are computed from the Taylor series of e^h (recursion (n+1)a_{n+1} = sum_k k b_k a_{n+1-k}),
truncated at degree NS; the truncation is checked by the size of the last coefficients.
Same smoothed objective and continuation as sector_min.py; the reported value is the sharp ratio on a 2x finer grid.
Usage: python3 locuni_min.py EPS_DEG MMAX [restarts]
"""
import sys
import json
import numpy as np
from scipy.optimize import minimize
from quad import disk_grid, sector_mass

NS = 320


def exp_series(b):
    """Taylor coefficients a_0..a_NS of exp(h), h = sum_{k=1}^m b_k t^k (b[0] = b_1)."""
    m = len(b)
    kb = np.arange(1, m + 1) * b
    a = np.zeros(NS + 1, dtype=complex)
    a[0] = 1.0
    for n in range(NS):
        kmax = min(m, n + 1)
        a[n + 1] = np.dot(kb[:kmax], a[n + 1 - np.arange(1, kmax + 1)]) / (n + 1)
    return a


def basis(b, z):
    """f(z) and df/db_k(z), k = 1..m, by Horner on the integrated series."""
    a = exp_series(b)
    m = len(b)
    n = np.arange(NS + 1)
    out = []
    for k in range(0, m + 1):
        # int_0^z t^k e^h = sum_n a_n z^{n+k+1} / (n+k+1)
        c = a / (n + k + 1)
        poly = np.concatenate([c[::-1], np.zeros(k + 1)])
        out.append(np.polyval(poly, z))
    tail = np.max(np.abs(a[-10:])) / np.max(np.abs(a))
    return out[0], np.array(out[1:]).T, tail


def make_obj(z, w, ceps):
    def obj(x, tau):
        m = (len(x) - 1) // 2
        b = x[:m] + 1j * x[m:2 * m]
        with np.errstate(all="ignore"):
            p, Psi, tail = basis(b, z)
        if not (tail < 1e-10 and np.all(np.isfinite(p)) and np.all(np.isfinite(Psi))):
            return 1e3, np.zeros_like(x)
        # the ratio is invariant under f -> s f with s > 0, so rescaling f and df/db by one constant keeps value and gradient
        s = np.exp(-1j * x[-1]) * np.max(np.abs(p))
        p, Psi = p / s, Psi / s
        rho = np.abs(p) + 1e-300
        ux, uy = p.real / rho, p.imag / rho
        S = 0.5 * (1 + np.tanh(0.5 * (ux - ceps) / tau))
        Sp = S * (1 - S) / tau
        M = np.sum(rho * S * w)
        N = np.sum(rho * w)
        hx = ux * S + Sp * uy ** 2
        hy = uy * S - Sp * ux * uy
        gM = (np.conj(hx + 1j * hy) * w) @ Psi
        gN = (np.conj(p / rho) * w) @ Psi
        ga = gM.real / M - gN.real / N
        gb = -gM.imag / M + gN.imag / N
        gbeta = -np.sum(rho * Sp * uy * w) / M
        return np.log(M) - np.log(N), np.concatenate([ga, gb, [gbeta]])
    return obj


def sharp(b, beta, zf, wf, eps):
    p, _, tail = basis(b, zf)
    s, t = sector_mass(np.exp(1j * beta) * p, wf, eps)
    return s / t, tail


def valence_estimate(b, rng, nsample=200, r=0.999, nc=16384):
    """max over sampled w0 = f(z0), |z0| < r, of #{|z| < r : f(z) = w0}, by the winding number of f - w0 on |z| = r."""
    circ = r * np.exp(2j * np.pi * np.arange(nc) / nc)
    fc, _, _ = basis(b, circ)
    best = 0
    for _ in range(nsample):
        z0 = r * np.sqrt(rng.uniform()) * np.exp(2j * np.pi * rng.uniform())
        w0 = basis(b, np.array([z0]))[0][0]
        d = np.angle(np.roll(fc - w0, -1) / (fc - w0))
        best = max(best, int(round(d.sum() / (2 * np.pi))))
    return best


def run(eps_deg, mmax, restarts=6, seed=0):
    eps = np.radians(eps_deg)
    rng = np.random.default_rng(seed)
    z, w = disk_grid(96, 512)
    zf, wf = disk_grid(192, 1024)
    obj = make_obj(z, w, np.cos(eps))
    res = {}
    prev, prev_beta = None, 0.0
    for m in range(1, mmax + 1):
        starts = []
        if prev is not None:
            starts.append((np.concatenate([prev, [0.0]]), prev_beta))
        for _ in range(restarts):
            starts.append((rng.standard_normal(m) * 2.0 + 1j * rng.standard_normal(m) * 2.0, rng.uniform(-np.pi, np.pi)))
        best = None
        for b0, beta0 in starts:
            x = np.concatenate([b0.real, b0.imag, [beta0]])
            for tau in [0.3, 0.1, 0.03, 0.01]:
                r = minimize(obj, x, args=(tau,), jac=True, method="L-BFGS-B", options={"maxiter": 300})
                x = r.x
            b = x[:m] + 1j * x[m:2 * m]
            val, tail = sharp(b, x[-1], zf, wf, eps)
            if tail < 1e-10 and (best is None or val < best[0]):
                best = (val, b, x[-1])
        prev, prev_beta = best[1], best[2]
        v = valence_estimate(prev, rng)
        res[m] = (best[0], v)
        print(f"eps={eps_deg} deg h = {m:2d}: ratio <= {best[0]:.5f}  sampled valence {v}  |b| = {np.round(np.abs(prev), 2)}",
              flush=True)
        json.dump({"eps_deg": eps_deg, "ratio_by_m": {k: v[0] for k, v in res.items()},
                   "valence_by_m": {k: v[1] for k, v in res.items()},
                   "best_b_re": list(prev.real), "best_b_im": list(prev.imag), "best_beta": float(prev_beta)},
                  open(f"locuni_eps{int(eps_deg)}.json", "w"))


if __name__ == "__main__":
    run(float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 6)
