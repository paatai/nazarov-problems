# Curated by Paata Ivanisvili
"""Importance sampling for the sign of b_rho just above the threshold rho = 2 j.

Kac-Rice at the critical point inside a small loop: with modes A_1 = 0, A_0 = a (real), A_k = z_k (k >= 2),
  nu_rho(0) = (1/pi) E[ (1/4) |a^2 - |z_2|^2| 1{loop around 0 has diameter <= rho} ],
and nu_rho(T)/nu_rho(0) = E_phi < exp(T X - T^2 Y) >, X = a c_0 + sum_{k>=2} 2 c_k Re z_k,
Y = c_0^2/2 + c_1^2 + sum_{k>=2} c_k^2, c_k = cos(phi + k pi/2).
Test: E_phi <X^2 - 2Y> must be 0 (vanishing second chaos).
Output: R4 = E_phi <X^4 - 12 X^2 Y + 12 Y^2> / 24, so [T^4] nu_rho(T) = nu_rho(0) R4 and b_rho = (8/3) nu_rho(0) R4.
"""
import sys
import numpy as np
from scipy.special import jv, jn_zeros

j = jn_zeros(0, 1)[0]
KMAX = 12
ks = np.arange(2, KMAX + 1)
NTH = 96
th = 2 * np.pi * np.arange(NTH) / NTH
E = np.exp(1j * np.outer(ks, th))  # (nk, nth)
rgrid = np.linspace(0.6, 1.5, 181) * j
J0g = jv(0, rgrid)
Jkg = np.array([jv(k, rgrid) for k in ks])  # (nk, nr)


def loop_diameter(a, z):
    """Vectorized over samples: a (N,), z (N, nk). Returns diameter (inf if no star-shaped loop near r=j)."""
    s = z / a[:, None]
    # P(r, theta) = sum_k 2 Re(s_k e^{ik th}) J_k(r)
    coef = 2 * np.real(s[:, :, None] * E[None, :, :])  # (N, nk, nth)
    P = np.einsum('nkt,kr->ntr', coef, Jkg)  # (N, nth, nr)
    U = J0g[None, None, :] + P
    pos = U > 0
    # first sign change from positive (inside) to negative along each ray
    ch = pos[:, :, :-1] & ~pos[:, :, 1:]
    has = ch.any(axis=2) & pos[:, :, 0]
    idx = ch.argmax(axis=2)
    n, t = np.indices(idx.shape)
    u0 = U[n, t, idx]
    u1 = U[n, t, idx + 1]
    r = rgrid[idx] + (rgrid[idx + 1] - rgrid[idx]) * u0 / (u0 - u1)
    ok = has.all(axis=1)
    jump = np.abs(np.diff(np.concatenate([r, r[:, :1]], axis=1), axis=1)).max(axis=1)
    ok &= jump < 0.25
    x = r * np.cos(th)
    y = r * np.sin(th)
    half = NTH // 2
    d2 = np.zeros(len(a))
    for sft in range(half - 8, half + 9):
        dx = x - np.roll(x, sft, axis=1)
        dy = y - np.roll(y, sft, axis=1)
        d2 = np.maximum(d2, (dx * dx + dy * dy).max(axis=1))
    d = np.sqrt(d2)
    d[~ok] = np.inf
    return d


def run(eta, N, rng, nbatch=40):
    rho = 2 * j + eta
    J1 = jv(1, j)
    Jkj = np.array([jv(k, j) for k in ks])
    # window sizes for s_k (proposal std), even ~ eta, odd ~ sqrt(eta)
    win = np.where(ks % 2 == 0, eta * J1 / (2 * Jkj), np.sqrt(eta) * J1 / (Jkj * np.sqrt(2.0 * (ks**2 + 1) / j)))
    # effective number of constrained modes to choose the proposal for a
    Nc = 1 + np.sum(1.0 / (1.0 + (2.5 * win) ** 2))
    dof = 2 * Nc + 1
    out = []
    phis = 2 * np.pi * np.arange(16) / 16
    for b in range(nbatch):
        a = np.sqrt(rng.chisquare(dof, size=N)) * rng.choice([-1.0, 1.0], size=N)
        absa = np.abs(a)
        sig = np.minimum(absa[:, None] * win[None, :] * 1.3, 1.0)  # std of |z_k|: E|z|^2 = sig^2
        z = sig * (rng.standard_normal((N, len(ks))) + 1j * rng.standard_normal((N, len(ks)))) / np.sqrt(2)
        # log weights: target / proposal
        logt = -a * a / 2 - np.sum(np.abs(z) ** 2, axis=1) + np.log(np.maximum(np.abs(a * a - np.abs(z[:, 0]) ** 2), 1e-300))
        logq = (dof - 1) * np.log(absa) - a * a / 2 - np.sum(np.abs(z) ** 2 / sig**2 + 2 * np.log(sig), axis=1)
        d = loop_diameter(a, z)
        w = np.where(d <= rho, np.exp(logt - logq), 0.0)
        X2 = np.zeros(N)
        X4 = np.zeros(N)
        for p in phis:
            c = np.cos(p + ks * np.pi / 2)
            X = a * np.cos(p) + 2 * (np.real(z) * c).sum(axis=1)
            Y = np.cos(p) ** 2 / 2 + np.cos(p + np.pi / 2) ** 2 + (c * c).sum()
            X2 += X * X - 2 * Y
            X4 += X**4 - 12 * X * X * Y + 12 * Y * Y
        X2 /= len(phis)
        X4 /= len(phis)
        out.append([w.sum(), (w * X2).sum(), (w * X4).sum(), (w * a * a).sum(), (w * w).sum()])
    o = np.array(out)
    tot = o.sum(axis=0)
    R2 = tot[1] / tot[0]
    R4 = tot[2] / tot[0] / 24
    a2 = tot[3] / tot[0]
    ess = tot[0] ** 2 / tot[4]
    # batch standard errors (ratio estimator)
    r2 = (o[:, 1] - R2 * o[:, 0]) / o[:, 0].mean()
    r4 = (o[:, 2] / 24 - R4 * o[:, 0]) / o[:, 0].mean()
    se2 = r2.std(ddof=1) / np.sqrt(nbatch)
    se4 = r4.std(ddof=1) / np.sqrt(nbatch)
    print(f"eta={eta:<8g} Nc~{Nc:5.2f}  <a^2>={a2:7.3f}  ESS={ess:9.0f}  second-order test={R2:+.4f}+-{se2:.4f}   R4={R4:+.4f}+-{se4:.4f}", flush=True)


if __name__ == "__main__":
    rng = np.random.default_rng(20261222)
    for eta in [float(x) for x in sys.argv[2:]] or [0.3, 0.1, 0.03, 0.01, 0.003]:
        run(eta, int(sys.argv[1]) if len(sys.argv) > 1 else 4000, rng)
