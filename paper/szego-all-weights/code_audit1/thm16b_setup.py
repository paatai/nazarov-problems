# Curated by Paata Ivanisvili
# Paper audit 1 of szego-all-weights: attempt to refute Theorem 1.6(b).  H_A(x) = -w_0 sum log p_n - sum_n (w_n/n) tr(T_n(J/2)-T_n(J_0/2)),
# W_A = 4 sin^2(t) A(2cos t) = sum w_n cos(nt) (Case sum rules; for A=1 this is sum(q^2/2+p^2-1-log p^2)).  Ratio H_A/(|(S-1)^m x|_2^2+|x|_{m+2}^{m+2}), A=(2-x)^m.
import numpy as np, sys
from scipy.optimize import minimize
rng = np.random.default_rng(3)
def setup(m, N):
    K = m + 2; M = 64; t = 2 * np.pi * np.arange(M) / M; WA = 4 * np.sin(t) ** 2 * (2 - 2 * np.cos(t)) ** m
    w = [np.mean(WA)] + [2 * np.mean(WA * np.cos(n * t)) for n in range(1, K + 1)]
    pad = K + 1; sz = N // 2 + 2 * pad; J0 = np.diag(np.ones(sz - 1), 1); J0 = J0 + J0.T
    ev = np.arange(0, N, 2) // 2 + pad; od = np.arange(1, N, 2) // 2 + pad
    b = np.array([1.0])
    for _ in range(m): b = np.convolve(b, [-1.0, 1.0])
    def chebs(J):
        T = [np.eye(sz), J / 2]; U = [np.eye(sz), J]
        for n in range(2, K + 1): T.append(J @ T[-1] - T[-2]); U.append(J @ U[-1] - U[-2])
        return T, U
    T0, _ = chebs(J0); d0 = [np.diag(T) for T in T0]
    def H(x):
        p = 1 + x[0::2] / 2; q = x[1::2]; J = J0.copy()
        J[ev - 1, ev] = p; J[ev, ev - 1] = p; J[od, od] = q[:len(od)]
        T, U = chebs(J); h = -w[0] * np.sum(np.log(p)); G = np.zeros((sz, sz))
        for n in range(1, K + 1): h -= w[n] / n * np.sum(np.diag(T[n]) - d0[n]); G -= w[n] / 2 * U[n - 1]
        g = np.zeros(N); g[0::2] = .5 * (2 * G[ev - 1, ev] - w[0] / p); g[1::2] = G[od, od]
        return h, g
    def Q(x):
        r = m + 2; y = np.convolve(x, b); g = 2 * np.convolve(y, b[::-1])[m:m + N] + r * x ** (r - 1)
        return y @ y + np.sum(x ** r), g
    return H, Q
def run(m, N, dl, starts, sign):
    H, Q = setup(m, N); best = np.inf; bx = None
    def f(y):
        x = dl * np.tanh(y); h, gh = H(x); q, gq = Q(x); s = dl / np.cosh(y) ** 2
        return sign * np.log(max(h, 1e-300) / q), sign * (gh / max(h, 1e-300) - gq / q) * s
    for k in range(starts):
        j = np.arange(N); L = N * rng.uniform(.1, .4); c = N / 2 + rng.normal() * N / 10; e = np.exp(-((j - c) / L) ** 2)
        x0 = dl * rng.choice([.03, .1, .4, .8]) * e * (rng.normal() + rng.normal() * np.cos(rng.uniform(0, .3) * j) + .3 * rng.normal() * (-1.) ** j) / 2 + 1e-4 * dl * rng.normal(size=N)
        r = minimize(f, np.arctanh(np.clip(x0 / dl, -.98, .98)), jac=True, method="L-BFGS-B", options=dict(maxiter=1500, maxcor=30))
        if r.fun < best: best, bx = r.fun, dl * np.tanh(r.x)
    return np.exp(sign * best), np.max(abs(bx))
if __name__ == "__main__":
    print("Curated by Paata Ivanisvili")
    H, Q = setup(4, 12); x = .1 * rng.normal(size=12); h, g = H(x); e = 1e-6
    print("gradient check:", np.max(abs(g - [(H(x + e * v)[0] - H(x - e * v)[0]) / (2 * e) for v in np.eye(12)])))
    for m, dl in ((4, .1), (6, .1)):
        for N in (16, 32, 64, 96):
            a, xa = run(m, N, dl, 6, 1); b_, xb = run(m, N, dl, 2, -1)
            print("A=(2-x)^%d, |x|<=%.2f, N=%3d: min ratio %.4g (max|x| %.2g), max ratio %.4g" % (m, dl, N, a, xa, b_), flush=True)
