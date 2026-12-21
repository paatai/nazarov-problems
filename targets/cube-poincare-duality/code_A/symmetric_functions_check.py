# Curated by Paata Ivanisvili
"""Independent numerical check (evidence only) of Theorem Q for functions of the Hamming weight on large cubes.
g(x) = G(k), k = number of coordinates equal to 1;  u = Delta^{-1}(g - E g) is found from the tridiagonal equation
Delta u(k) = (k (U_k-U_{k-1}) + (n-k)(U_k-U_{k+1}))/2 = G_k - m,   |grad u|^2(k) = (k (U_k-U_{k-1})^2 + (n-k)(U_k-U_{k+1})^2)/4.
Maximises  (|E g|^q + E|grad u|^q)/E|g|^q  over G; the theorem says <= 1 for 2 <= q <= 4."""
import numpy as np
from scipy.special import gammaln
from scipy.optimize import minimize

rng = np.random.default_rng(11)
for n in (10, 40, 100, 200):
    k = np.arange(n + 1)
    p = np.exp(gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1) - n * np.log(2))
    # difference e_k = U_k - U_{k+1}, k=0..n-1, from summation:  (n-k) p_k e_k / 2 = sum_{i<=k} p_i (G_i - m)
    # for k >= n/2 the equal quantity -sum_{i>k} is used, which avoids cancellation in the tails
    low = np.tril(np.ones((n + 1, n + 1)))[:n] * p[None, :]
    upp = (np.triu(np.ones((n + 1, n + 1)), 1))[:n] * p[None, :]
    half = (k[:n] < n / 2)[:, None]
    C = np.where(half, low, -upp)
    M = (C - np.outer(C.sum(axis=1), p)) * (2 / ((n - k[:n]) * p[:n]))[:, None]      # e = M G

    def val(G, q, grad=True):
        e = M @ G
        m = p @ G
        b2 = np.zeros(n + 1)
        b2[1:] += k[1:] * e ** 2 / 4
        b2[:n] += (n - k[:n]) * e ** 2 / 4
        A, B = abs(m) ** q + p @ b2 ** (q / 2), p @ np.abs(G) ** q
        w = p * (q / 2) * b2 ** (q / 2 - 1)
        ge = (w[1:] * k[1:] + w[:n] * (n - k[:n])) * e / 2
        gA = M.T @ ge + q * abs(m) ** (q - 1) * np.sign(m) * p
        gB = p * q * np.abs(G) ** (q - 1) * np.sign(G)
        return A / B, gA / B - A * gB / B ** 2
    for q in (2.5, 3.0, 4.0, 6.0, 8.0, 12.0):
        best = 0
        for s in range(30):
            z = (2 * k - n) / np.sqrt(n)
            G0 = [np.tanh(3 * rng.random() * (z - rng.standard_normal())), z + rng.standard_normal() * (z ** 2 - 1), rng.standard_normal(n + 1)][s % 3]
            G0 = G0 - rng.random() * (p @ G0)
            r = minimize(lambda G: tuple(-t for t in val(G, q)), G0, jac=True, method="L-BFGS-B", options={"maxiter": 2000})
            G = r.x
            if np.isfinite(r.fun) and np.sqrt(p @ (G - p @ G) ** 2) > 0.3 * np.sqrt(p @ G ** 2):
                best = max(best, -r.fun)
        print(f"n={n} q={q}: largest ratio found at functions with standard deviation > 0.3 ||g||_2: {best:.6f}", flush=True)
