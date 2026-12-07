"""Numerical test of Lemma M (gamma-mixture route for kappa = -1/m < 0, n = 1).  Evidence only.

For V > 0 convex on K = (lo, hi), mu ~ V^{-(m+1)}, nu_s ~ exp(-s V), pi(ds) ~ s^m Z(s) ds, Z(s) = int_K exp(-sV):
  LHS(b) = int G_s(b)^delta pi(ds),  G(b) = mu((b, hi)),  RHS(b) = (delta G^{-1/m} + 1 - delta)^{-m}.
Lemma M claims LHS >= RHS.  Vectorized trapezoid rules: x = phi(t) maps a t-grid onto K; u = log s.
"""
import numpy as np
from scipy.special import gammaln
import sys

CASES = {
    # name: (V(x, m), lo, hi, list of b)
    "model": (lambda x, m: 1 + x / m, 0.0, np.inf, [0.3, 2.0, 10.0]),
    "trunc_model": (lambda x, m: 1 + x / m, 0.0, 3.0, [0.3, 1.5, 2.7]),
    "quad": (lambda x, m: 1 + x * x, -np.inf, np.inf, [-1.0, 0.0, 1.0, 3.0]),
    "abs": (lambda x, m: 1 + np.abs(x), -np.inf, np.inf, [-1.0, 0.5, 2.0]),
    "model_plus_quad": (lambda x, m: 1 + x / m + x * x, 0.0, np.inf, [0.2, 1.0, 3.0]),
    "decr": (lambda x, m: 1 + (3.0 - x), 0.0, 3.0, [0.5, 2.0, 2.9]),
    "kink": (lambda x, m: 1 + 5 * np.maximum(0.0, x - 1.0), 0.0, np.inf, [0.5, 1.2, 2.0]),
    "kink2": (lambda x, m: 1 + 0.05 * x + 5 * np.maximum(0.0, x - 1.0), 0.0, np.inf, [0.5, 0.9, 1.2, 2.0]),
    "cosh": (lambda x, m: np.cosh(x), -np.inf, np.inf, [-1.0, 0.0, 1.5]),
    "const_then_lin": (lambda x, m: 1 + np.maximum(0.0, x - 2.0) / m, 0.0, np.inf, [0.5, 1.9, 2.5, 5.0]),
}


def tgrid(lo, hi, N=40001):
    if np.isfinite(lo) and np.isfinite(hi):
        # x = lo + (hi-lo) * (1 + tanh t)/2 , t in [-25, 25]
        t = np.linspace(-25, 25, N)
        x = lo + (hi - lo) * (1 + np.tanh(t)) / 2
        w = (hi - lo) / 2 / np.cosh(t) ** 2
    elif np.isfinite(lo):
        t = np.linspace(-30, 47, N)
        x = lo + np.exp(t)
        w = np.exp(t)
    else:
        t = np.linspace(-47, 47, N)
        x = np.sinh(t)
        w = np.cosh(t)
    dt = t[1] - t[0]
    wt = w * dt
    wt[0] *= 0.5
    wt[-1] *= 0.5
    return x, wt


def run(name, m, delta, Nu=1500):
    Vf, lo, hi, bs = CASES[name]
    x, wt = tgrid(lo, hi)
    Vx = Vf(x, m)
    Vmin = Vx.min()
    Zmu = np.sum(wt * Vx ** (-(m + 1)))
    u = np.linspace(-45, np.log(60.0 / Vmin) + 1.0, Nu)
    du = u[1] - u[0]
    s = np.exp(u)
    out = []
    masks = [(x > b) for b in bs]
    Zs = np.zeros(Nu)
    Ts = np.zeros((len(bs), Nu))
    for i in range(0, Nu, 50):
        E = np.exp(-np.outer(s[i:i + 50], Vx - Vmin))  # shape (chunk, Nx)
        Zs[i:i + 50] = E @ wt
        for j, mk in enumerate(masks):
            Ts[j, i:i + 50] = E @ (wt * mk)
    logw = (m + 1) * u - s * Vmin - gammaln(m + 1) - np.log(Zmu)
    wu = np.exp(logw) * du
    wu[0] *= 0.5
    wu[-1] *= 0.5
    for j, b in enumerate(bs):
        Gb = np.sum(wt * masks[j] * Vx ** (-(m + 1))) / Zmu
        chk = np.sum(wu * Ts[j])
        tot = np.sum(wu * Zs)
        with np.errstate(divide="ignore", invalid="ignore"):
            g = np.where(Zs > 0, Ts[j] / Zs, 0.0)
        lhs = np.sum(wu * Zs * g ** delta)
        rhs = (delta * Gb ** (-1.0 / m) + 1 - delta) ** (-m)
        out.append((b, Gb, chk, tot, lhs, rhs))
    return out


if __name__ == "__main__":
    names = sys.argv[1:] or list(CASES)
    worst = {}
    for name in names:
        for m in [0.5, 1.0, 3.0, 10.0]:
            for delta in [0.1, 0.5, 0.9]:
                for (b, Gb, chk, tot, lhs, rhs) in run(name, m, delta):
                    flag = "OK  " if lhs >= rhs - 1e-7 else "FAIL"
                    print(f"{flag} {name:15s} m={m:5.1f} d={delta:.1f} b={b:5.2f} G={Gb:.6f} chkG={chk:.6f} "
                          f"tot={tot:.6f} LHS={lhs:.8f} RHS={rhs:.8f} diff={lhs - rhs:+.3e}", flush=True)
