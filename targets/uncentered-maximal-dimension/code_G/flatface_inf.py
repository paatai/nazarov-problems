"""Flat-face model (limit n -> infinity of the l^infty-radial reduction, constructor_G.md section 2).

psi non-increasing on R, weight e^y, T psi(y) = average of psi over [y - alpha, y + beta],
alpha = (1+lam)/(2+lam), beta = (1-lam)/(2+lam).  Ratio = int (max(psi,Tpsi)^p - psi^p) e^y / int psi^p e^y.
psi is a step function on cells [j d, (j+1) d), j = 0..N-1, constant v_0 on (-inf, d), zero on [N d, inf);
alpha = a d, beta = b d with integers a, b (lam chosen so that alpha/beta = a/b).
We minimise the ratio over non-increasing step functions (evidence only).
"""
import sys
import numpy as np
from scipy.optimize import minimize

GL_X, GL_W = np.polynomial.legendre.leggauss(24)
GL_X = 0.5 * (GL_X + 1.0)
GL_W = 0.5 * GL_W


def ratio(v, a, b, d, p):
    """v[0..N-1] non-increasing, v[0] = 1.  Returns gain / mass."""
    N = len(v)
    L = a + b
    # padded values: index k -> value; k < 0 -> v[0]; k >= N -> 0
    pad_left = a + 2
    pad_right = a + b + 2
    vv = np.concatenate([np.full(pad_left, v[0]), v, np.zeros(pad_right)])
    off = pad_left
    # cells j = 0 .. N + a (gain possible); window over cells j-a .. j+b
    J = np.arange(0, N + a + 1)
    cs = np.concatenate([[0.0], np.cumsum(vv)])
    # full cells j-a+1 .. j+b-1
    full = cs[J + b - 1 + off + 1] - cs[J - a + 1 + off]
    left = vv[J - a + off]
    right = vv[J + b + off]
    vj = vv[J + off]
    # T(tau) = (full + (1-tau) left + tau right)/L, tau in [0,1]
    T0 = (full + left) / L
    T1 = (full + right) / L
    tau = GL_X[None, :]
    T = T0[:, None] + (T1 - T0)[:, None] * tau
    vjm = vj[:, None]
    g = np.maximum(T, vjm) ** p - vjm ** p
    w = np.exp((J[:, None] + tau) * d) * d
    gain = np.sum(g * w * GL_W[None, :])
    # mass
    mass = v[0] ** p * np.exp(d) + np.sum(v[1:] ** p * np.exp(np.arange(1, N) * d) * (np.exp(d) - 1.0))
    return gain / mass


def v_from_theta(theta):
    # v_j = exp(-sum_{k<=j} e^{theta_k}), v_0 = 1
    inc = np.exp(np.clip(theta, -30, 8))
    return np.exp(-np.concatenate([[0.0], np.cumsum(inc)]))


def run(lam, a, b, p, N, starts, seed=0):
    beta = (1 - lam) / (2 + lam)
    d = beta / b
    alpha = (1 + lam) / (2 + lam)
    assert abs(alpha - a * d) < 1e-12, (alpha, a * d)
    rng = np.random.default_rng(seed)
    f = lambda th: ratio(v_from_theta(th), a, b, d, p)
    best = (np.inf, None)
    # indicator-like start: all tiny increments -> v ~ 1 then jump to 0 at N
    inits = [np.full(N - 1, -20.0)]
    # exponential profiles e^{-y/q}
    for q in [0.3, 1.0, 3.0, p / 2, p, 2 * p]:
        inits.append(np.full(N - 1, np.log(d / q)))
    for _ in range(starts):
        inits.append(rng.normal(np.log(d), 2.0, N - 1))
    vals0 = []
    for th0 in inits:
        r0 = f(th0)
        res = minimize(f, th0, method="L-BFGS-B", options={"maxiter": 400})
        vals0.append((r0, res.fun))
        if res.fun < best[0]:
            best = (res.fun, res.x)
    ind = f(np.full(N - 1, -30.0))
    return best, ind, vals0, d


if __name__ == "__main__":
    out = []
    cases = [(1 / 3, 4, 2), (0.5, 6, 2), (0.8, 9, 1)]
    for lam, a, b in cases:
        for p in [2.0, 4.0, 8.0]:
            N = 40
            best, ind, vals0, d = run(lam, a, b, p, N, starts=4)
            v = v_from_theta(best[1])
            line = (f"lam={lam:.3f} p={p:.0f} N={N} d={d:.4f}: indicator ratio={ind:.5g}, "
                    f"min ratio found={best[0]:.5g}, min/indicator={best[0]/ind:.4f}, "
                    f"((1+lam)/2)^p/(p+1)={((1+lam)/2)**p/(p+1):.4g}")
            print(line, flush=True)
            prof = " ".join(f"{x:.3g}" for x in v[:: max(1, N // 20)])
            print("   profile (every few cells):", prof, flush=True)
            out.append(line)
