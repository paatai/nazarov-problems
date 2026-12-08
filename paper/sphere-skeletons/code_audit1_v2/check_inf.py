"""Revision 1 spot check: Proposition 8.1 when a point of A is at infinity (deg p = N - 1),
including x with -x in A. Evidence only; single-threaded numpy."""
import numpy as np

rng = np.random.default_rng(7)


def W(w):
    if np.isinf(w):
        return np.array([0.0, 0.0, 1.0])
    r2 = abs(w) ** 2
    return np.array([2 * w.real, 2 * w.imag, r2 - 1]) / (1 + r2)


def P(x, v):
    return v - np.dot(v, x) * x


def X_conf(A, x):
    return -P(x, sum((x - a) / np.dot(x - a, x - a) for a in A))


def h_formula(finite, N, z):
    """h_A(z) = z - N p(z)/p'(z) with p = prod over the finite points only."""
    p = np.poly(finite) if len(finite) else np.array([1.0])
    dp = np.polyder(p)
    return np.inf if np.polyval(dp, z) == 0 else z - N * np.polyval(p, z) / np.polyval(dp, z)


worst_rel, worst_anti = 0.0, 0.0
for N in (3, 4, 5):
    for _ in range(300):
        finite = rng.normal(size=N - 1) + 1j * rng.normal(size=N - 1)
        A = [W(a) for a in finite] + [W(np.inf)]
        z = complex(*rng.normal(size=2))
        x = W(z)
        y = W(h_formula(finite, N, z))
        lhs, rhs = X_conf(A, x), 0.5 * N * P(x, y) / (1 - x @ y)
        worst_rel = max(worst_rel, np.linalg.norm(lhs - rhs) / np.linalg.norm(lhs))
        x0 = W(0j)
        y0 = W(h_formula(finite, N, 0j))
        lhs, rhs = X_conf(A, x0), 0.5 * N * P(x0, y0) / (1 - x0 @ y0)
        worst_anti = max(worst_anti, np.linalg.norm(lhs - rhs) / np.linalg.norm(lhs))
print(f"Prop 8.1 with infinity in A, random x: max rel error {worst_rel:.2e}")
print(f"Prop 8.1 with -x in A (x = -e3, a_N = e3): max rel error {worst_anti:.2e}")
