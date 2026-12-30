# Curated by Paata Ivanisvili
"""Discrete test of the Proposition on the circle: minimize and maximize H_m / N_m over periodic sequences with
sup norm <= delta (all frequencies allowed; alpha_n = delta w_n / sqrt(1+|w_n|^2)), W = (1-cos N theta)^m.
The minimum should stay away from 0, uniformly in the period P."""
import numpy as np
from scipy.optimize import minimize
from circle_lib import H, Nm


def ext(m, N, P, delta, starts, seed, sign=1, th0=0.0):
    rng = np.random.default_rng(seed)

    def ratio(V):
        w = V[:, :P] + 1j * V[:, P:]
        al = delta * w / np.sqrt(1 + np.abs(w) ** 2)
        return H(al, m, N, th0) / Nm(al, m, N, th0)

    def fun(v):
        h = 1e-5
        n = len(v)
        W = v[None, :] + h * np.concatenate([np.zeros((1, n)), np.eye(n), -np.eye(n)])
        r = np.log(ratio(W))
        return sign * r[0], sign * (r[1:n + 1] - r[n + 1:]) / (2 * h)

    res = []
    for s in range(starts):
        n = np.arange(P)
        w = np.zeros(P, dtype=complex)
        for k in range(N):
            for q in range(-2, 3):
                w += (rng.normal() + 1j * rng.normal()) * np.exp(-2j * np.pi * n * (k / N + q / P)) / (1 + abs(q))
        w = w * 10 ** rng.uniform(-0.7, 0.7) + 10 ** rng.uniform(-3, -1) * (rng.normal(size=P) + 1j * rng.normal(size=P))
        r = minimize(fun, np.concatenate([w.real, w.imag]), jac=True, method="L-BFGS-B", options={"maxiter": 300})
        res.append(np.exp(sign * r.fun))
    return (min(res) if sign > 0 else max(res)), res


if __name__ == "__main__":
    for (m, N) in [(1, 1), (2, 1), (3, 1), (2, 2), (3, 2), (2, 3)]:
        for P in [12, 24, 36]:
            for delta in [0.3, 0.1]:
                lo, _ = ext(m, N, P, delta, 5, 7 * m + N)
                hi, _ = ext(m, N, P, delta, 3, 7 * m + N, sign=-1)
                w0 = (N * N / 2) ** m / N ** (2 * m)
                print("m=%d N=%d P=%d delta=%.1f  min H/N_m %.4f  max %.4f   (2^{-m} = %.4f)" % (m, N, P, delta, lo, hi, w0), flush=True)
