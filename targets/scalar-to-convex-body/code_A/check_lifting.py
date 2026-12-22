# Curated by Paata Ivanisvili
# Numerical cross-check of the convex body lifting lemma (Lemma 2.2(ii) of the preprint arXiv:2608.24802v2) for X = L^r, Y = C and Y = L^s.
# Evidence only. Run: nice -n 10 python3 check_lifting.py
import itertools
import numpy as np

rng = np.random.default_rng(7)


def position(u0, w, r, iters=3000):
    """u = A u0 with sum w |u|^r = 1 and m * sum w |u|^(r-2) u u^* = I (Lewis position for L^r)."""
    m = u0.shape[1]
    A = np.eye(m, dtype=u0.dtype)
    damp = min(1.0, 1.0 / r)
    for _ in range(iters):
        u = u0 @ A.T
        n = np.linalg.norm(u, axis=1)
        G = m * (u.T * (w * n ** (r - 2))) @ u.conj()
        ev, U = np.linalg.eigh(G)
        A = (U * ev ** (-0.5 * damp)) @ U.conj().T @ A
    u = u0 @ A.T
    return u, A


def test_scalar_target():
    worst_pos, worst = 0.0, 10.0
    for r in [1.0, 1.3, 1.7, 2.0, 3.0, 5.0]:
        for trial in range(8):
            m = int(rng.integers(2, 6)); pts = int(rng.integers(m + 2, 50))
            u0 = rng.normal(size=(pts, m)) * np.exp(rng.normal(size=(pts, 1)))
            if trial % 2:
                u0 = u0 + 1j * rng.normal(size=(pts, m))
            w = rng.random(pts); w /= w.sum()
            u, _ = position(u0, w, r)
            n = np.linalg.norm(u, axis=1)
            G = m * (u.T * (w * n ** (r - 2))) @ u.conj()
            worst_pos = max(worst_pos, np.abs(G - np.eye(m)).max(), abs((w * n ** r).sum() - 1))
            v = rng.normal(size=(20000, m)) + (1j * rng.normal(size=(20000, m)) if trial % 2 else 0)
            lhs = np.linalg.norm(v, axis=1)
            rhs = m ** max(1 / r, 0.5) * ((np.abs(v @ u.T) ** r) @ w) ** (1 / r)
            worst = min(worst, (rhs / lhs).min())
    return worst_pos, worst


def test_pair():
    """|| |u| ||_r || |w| ||_s <= K_G m beta for r = s = 1, u in Lewis position (A depends on u0 only); beta by brute force."""
    worst = 0.0
    for trial in range(120):
        m = int(rng.integers(2, 5)); a, b = 10, 10
        u0 = rng.normal(size=(a, m)) * np.exp(1.5 * rng.normal(size=(a, 1)))
        if trial % 2:
            u0 = np.vstack([np.eye(m)] * 6)[:a] * np.exp(rng.normal(size=(a, 1))) + 0.02 * rng.normal(size=(a, m))
        w0 = rng.normal(size=(b, m)) * np.exp(1.5 * rng.normal(size=(b, 1)))
        nu = np.full(a, 1 / a); nup = np.full(b, 1 / b)
        u, A = position(u0, nu, 1.0, 400)
        w = w0 @ np.linalg.inv(A)
        B = (u * nu[:, None]) @ (w * nup[:, None]).T
        signs = np.array(list(itertools.product([-1.0, 1.0], repeat=a)))
        beta = np.abs(signs @ B).sum(axis=1).max()
        val = (nu * np.linalg.norm(u, axis=1)).sum() * (nup * np.linalg.norm(w, axis=1)).sum()
        worst = max(worst, val / (m * beta))
    return worst


def test_mixed():
    """Lemma R2 (beta) for (r,s) = (2,1) and (1,2): || |w| ||_s / (n beta) with || |u| ||_r = 1; beta by brute force over signs."""
    worst = {}
    for (r, s) in [(2.0, 1.0), (1.0, 2.0)]:
        worst[(r, s)] = 0.0
        for trial in range(120):
            m = int(rng.integers(2, 6)); a, b = 10, 10
            u0 = rng.normal(size=(a, m)) * np.exp(rng.normal(size=(a, 1)))
            w0 = rng.normal(size=(b, m)) * np.exp(1.5 * rng.normal(size=(b, 1)))
            if trial % 2:
                w0 = np.vstack([np.eye(m)] * 6)[:b] * np.exp(rng.normal(size=(b, 1))) + 0.02 * rng.normal(size=(b, m))
            nu = np.full(a, 1 / a); nup = np.full(b, 1 / b)
            u, A = position(u0, nu, r, 400)
            w = w0 @ np.linalg.inv(A)
            ker = u @ w.T  # ker[y, x] = u(y).w(x)
            signs = np.array(list(itertools.product([-1.0, 1.0], repeat=10)))
            if s == 1.0:  # sup over psi in {-1,1}^b of the L^2(nu) norm of int psi(x) ker(., x)
                beta = np.sqrt((((signs * nup) @ ker.T) ** 2) @ nu).max()
            else:         # sup over phi in {-1,1}^a of the L^2(nu') norm of int phi(y) ker(y, .)
                beta = np.sqrt((((signs * nu) @ ker) ** 2) @ nup).max()
            val = (nup * np.linalg.norm(w, axis=1) ** s).sum() ** (1 / s)
            worst[(r, s)] = max(worst[(r, s)], val / (m * beta))
    return worst


if __name__ == "__main__":
    print("position error, min of m^{max(1/r,1/2)} ||u.v||_r / (|v| || |u| ||_r)  (should be >= 1):", test_scalar_target())
    print("max of || |u| ||_1 || |w| ||_1 / (m beta)  (should be <= K_G < 1.783):", test_pair())
    print("Lemma R2 (beta) for (2,1) and (1,2), max of || |w| ||_s / (n beta)  (should be <= K_G):", test_mixed())
