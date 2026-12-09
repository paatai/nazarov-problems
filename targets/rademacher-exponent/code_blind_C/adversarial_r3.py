"""Adversarial search for the averaged-distance bound used in the proof of R3:
      int_0^1 dist(x'(theta), W')^2 dtheta >= (p/5) ||f||^2 .
For fixed events Omega_1 in Omega = {+-1}^n we minimise the left side / (p ||f||^2) over the coefficient
vector a (||a|| = 1) and the random constant b (|b| <= 1/20) by Nelder-Mead from many random starts.
Numerics are evidence only.
"""
import itertools
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(7)
n = 5
pts = np.array(list(itertools.product([-1.0, 1.0], repeat=n)))
N = pts.shape[0]
w = 1.0 / N


def objective(params, mask):
    X = pts[mask]
    m = X.shape[0]
    p = m * w
    a = params[:n] + 1j * params[n:2 * n]
    na = np.linalg.norm(a)
    if na < 1e-9:
        return 10.0
    a = a / na
    u = params[2 * n:2 * n + m] + 1j * params[2 * n + m:2 * n + 2 * m]
    r = np.abs(u)
    b = np.where(r > 0, u / np.maximum(r, 1e-300) * np.tanh(r) / 20.0, 0)
    J = X * np.sqrt(w)
    beta = np.sqrt(p / 400.0)
    Jp = np.column_stack([J.astype(complex), -(b * np.sqrt(w)) / beta])
    Sp = Jp.conj().T @ Jp
    ev, U = np.linalg.eigh(Sp)
    Wp = U[:, ev < p / 2]
    Pp = np.eye(n + 1) - Wp @ Wp.conj().T
    tot = 0.0
    for k in range(1, n):
        tot += abs(a[k]) ** 2 * np.real(Pp[k, k])
    z0 = np.zeros(n + 1, dtype=complex)
    z0[0] = a[0]
    z0[n] = beta
    tot += np.linalg.norm(Pp @ z0) ** 2
    return tot / p


def events():
    yield "atom s=3", np.all(pts[:, :3] == np.array([1.0, -1.0, 1.0]), axis=1)
    yield "atom s=1 (xi_0=1)", pts[:, 0] == 1.0
    m2 = (pts[:, 0] == pts[:, 1]) & (pts[:, 2] == pts[:, 3])
    yield "pairs d=2", m2
    yield "xi_0=1 and pairs", m2 & (pts[:, 0] == 1.0)
    for i in range(4):
        q = rng.uniform(0.05, 0.6)
        yield f"random q={q:.2f}", rng.uniform(size=N) < q


def main():
    overall = np.inf
    for name, mask in events():
        if mask.sum() == 0:
            continue
        m = int(mask.sum())
        best = np.inf
        for start in range(25):
            x0 = rng.normal(size=2 * n + 2 * m) * rng.choice([0.3, 1.0, 3.0])
            res = minimize(objective, x0, args=(mask,), method="Nelder-Mead",
                           options=dict(maxiter=4000, xatol=1e-7, fatol=1e-9))
            best = min(best, res.fun)
        overall = min(overall, best)
        print(f"{name:22s} p={m * w:.4f}  min ratio = {best:.4f}  (proof needs >= 0.2)")
    print("overall min:", round(overall, 4))


if __name__ == "__main__":
    main()
