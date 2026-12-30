# Curated by Paata Ivanisvili
"""Discrete test of the Proposition on the line: minimize and maximize H_{A_m}/N_m, A_m = (4-y^2)^{2m},
N_m = ||(S^2-1)^{2m} x||_2^2 + ||x||_{2m+2}^{2m+2}, over real sequences x of period 2n with sup norm <= delta.
H per period = trace over the n-cycle of Phi(J)-Phi(J_0) minus c_A sum log p (n > deg Phi, so no winding)."""
import numpy as np
from scipy.optimize import minimize
from line_lib import phi_poly, Apoly


def make(m, n):
    Phi, cA = phi_poly(Apoly(m))
    assert n > len(Phi)
    I = np.eye(n)
    S = np.roll(I, 1, axis=1)  # S[i, i+1] = 1

    def pol(J):
        R = np.zeros_like(J)
        for c in Phi[::-1]:
            R = R @ J + c * I
        return np.trace(R, axis1=-2, axis2=-1)

    J0 = S + S.T
    t0 = pol(J0)

    def H(x):  # x shape (B, 2n): x[2i] = 2(p_i - 1), x[2i+1] = q_i
        p = 1 + x[..., 0::2] / 2
        q = x[..., 1::2]
        # p_i couples i-1 and i
        off = p[..., None] * np.roll(I, -1, axis=1)  # row i, column i-1
        J = off + np.swapaxes(off, -1, -2) + q[..., None] * I
        return pol(J) - t0 - cA * np.sum(np.log(p), axis=-1)

    def N(x):
        y = x
        for _ in range(2 * m):
            y = np.roll(y, -2, axis=-1) - y
        return np.sum(y ** 2, -1) + np.sum(np.abs(x) ** (2 * m + 2), -1)

    return H, N


def ext(m, n, delta, starts, seed, sign=1):
    H, N = make(m, n)
    rng = np.random.default_rng(seed)

    def fun(v):
        h = 1e-5
        d = len(v)
        W = v[None, :] + h * np.concatenate([np.zeros((1, d)), np.eye(d), -np.eye(d)])
        x = delta * W / np.sqrt(1 + W ** 2)
        r = np.log(np.maximum(H(x), 1e-300) / N(x))
        return sign * r[0], sign * (r[1:d + 1] - r[d + 1:]) / (2 * h)

    best = None
    j = np.arange(2 * n)
    for s in range(starts):
        w = np.zeros(2 * n)
        for q in range(0, 4):
            w += rng.normal() * np.cos(np.pi * q * j / n + rng.uniform(0, 7)) / (1 + q)
            w += (-1.0) ** j * rng.normal() * np.cos(np.pi * q * j / n + rng.uniform(0, 7)) / (1 + q)
        w = w * 10 ** rng.uniform(-0.7, 0.7) + 10 ** rng.uniform(-3, -1) * rng.normal(size=2 * n)
        r = minimize(fun, w, jac=True, method="L-BFGS-B", options={"maxiter": 400})
        val = np.exp(sign * r.fun)
        best = val if best is None else (min(best, val) if sign > 0 else max(best, val))
    return best


if __name__ == "__main__":
    for m, ns in [(1, [12, 20, 28]), (2, [14, 22, 30])]:
        for n in ns:
            for delta in [0.4, 0.2]:
                lo = ext(m, n, delta, 8, 11 * m + n)
                hi = ext(m, n, delta, 3, 11 * m + n, sign=-1)
                print("m=%d n=%d delta=%.1f  min H/N_m %.4f   max %.3f" % (m, n, delta, lo, hi), flush=True)
