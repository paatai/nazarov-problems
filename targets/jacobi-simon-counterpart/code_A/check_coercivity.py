# Curated by Paata Ivanisvili
"""Evidence only: minimize H/(Q+||x||_4^4) over small finitely supported perturbations (Jacobi and circle), several supports and amplitudes."""
import numpy as np
from numpy.polynomial import polynomial as P
from scipy.optimize import minimize
from check_limit import cos_coeffs, H, Q
from check_circle import H_circle, Q_circle

rng = np.random.default_rng(11)

def jac(ths, amp, n, tries=3):
    A = np.array([1.0])
    for t in ths:
        A = P.polymul(A, P.polymul([-2 * np.cos(t), 1.0], [-2 * np.cos(t), 1.0]))
    s = cos_coeffs(A)
    def ratio(y):
        x = amp * np.tanh(y)
        dp, dq = x[:n] / 2, x[n:]
        return H(dp, dq, s) / (Q(dp, dq, A) + np.sum(np.abs(x) ** 4))
    best = 9
    for _ in range(tries):
        k = np.arange(n)
        t = ths[rng.integers(len(ths))]
        env = np.exp(-((k - n / 2) / (n / 4)) ** 2)
        y0 = np.concatenate([env * np.cos(2 * k * t), env * np.cos((2 * k + 1) * t)]) * rng.uniform(0.3, 1) + 0.05 * rng.standard_normal(2 * n)
        r = minimize(ratio, y0, method="L-BFGS-B", options={"maxiter": 60})
        best = min(best, r.fun)
    return best

def circ(ths, amp, n, tries=3):
    def ratio(y):
        a = amp * (np.tanh(y[:n]) + 1j * np.tanh(y[n:])) / 1.5
        return H_circle(a, ths, M=1024) / (Q_circle(a, ths) + np.sum(np.abs(a) ** 4))
    best = 9
    for _ in range(tries):
        k = np.arange(n); t = ths[rng.integers(len(ths))]
        env = np.exp(-((k - n / 2) / (n / 4)) ** 2)
        w = env * np.exp(-1j * t * k)
        y0 = np.concatenate([w.real, w.imag]) + 0.05 * rng.standard_normal(2 * n)
        r = minimize(ratio, y0, method="L-BFGS-B", options={"maxiter": 40})
        best = min(best, r.fun)
    return best

if __name__ == "__main__":
    for amp in (0.3, 0.1):
        print("Jacobi  ths=(1.0,2.2) amp", amp, "n=20: min ratio", jac((1.0, 2.2), amp, 20))
        print("Jacobi  ths=(1.0,)    amp", amp, "n=20: min ratio", jac((1.0,), amp, 20))
        print("circle  ths=(0.4,1.7,3.9) amp", amp, "n=20: min ratio", circ((0.4, 1.7, 3.9), amp, 20))
