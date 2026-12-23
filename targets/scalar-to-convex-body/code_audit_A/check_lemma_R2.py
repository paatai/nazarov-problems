# Curated by Paata Ivanisvili
# Hostile audit A. Lemma R2 of preprint_check.md, Section 9 (position for L^r, all 1 <= r, s < infinity), and the Khintchine/Paley-Zygmund constants
# used in Lemma R1 (3).  (alpha): |om| <= n^{max(1/r,1/2)} ||om.u||_r ;  (beta): || |w| ||_s <= K_G n beta.
# beta is replaced by a LOWER bound (alternating maximization from many starts), so the printed ratio is an upper bound for the true ratio.
# Run: nice -n 10 python3 check_lemma_R2.py
import numpy as np

rng = np.random.default_rng(77)


def position(u0, nu, r, iters=4000):
    """maximize |det A| subject to ||A u0||_r = 1  (fixed point iteration for (R.3))."""
    n = u0.shape[1]
    A = np.eye(n, dtype=complex)
    damp = 0.5 * min(1.0, 1.0 / r)
    for _ in range(iters):
        u = u0 @ A.T
        a = np.linalg.norm(u, axis=1)
        G = n * (u.T * (nu * a ** (r - 2))) @ u.conj()
        ev, U = np.linalg.eigh(G)
        A = (U * ev ** (-damp)) @ U.conj().T @ A
        if np.abs(ev - 1).max() < 1e-12:
            break
    u = u0 @ A.T
    a = np.linalg.norm(u, axis=1)
    G = n * (u.T * (nu * a ** (r - 2))) @ u.conj()
    return u, np.abs(G - np.eye(n)).max() + abs((nu * a ** r).sum() - 1)


def lr(v, nu, r):
    return (nu * np.abs(v) ** r).sum() ** (1 / r)


def dual(v, nu, r):
    """phi with ||phi||_{r'} = 1 and int phi v = ||v||_r."""
    a = np.abs(v)
    N = lr(v, nu, r)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(a > 0, a ** (r - 2) * v.conj(), 0) * N ** (1 - r)


worst_a, worst_b, err = np.inf, 0.0, 0.0
rs = [(1, 1), (1, 1.5), (1.2, 1), (1.2, 3), (1.5, 1.5), (2, 1), (2, 1.8), (3, 1), (3, 1.3), (6, 1.1)]
for r, s in rs:
    for trial in range(10):
        n = int(rng.integers(2, 5)); a, b = 14, 12
        cplx = trial % 2
        u0 = rng.normal(size=(a, n)) * np.exp(1.5 * rng.normal(size=(a, 1))) + cplx * 1j * rng.normal(size=(a, n))
        w = rng.normal(size=(b, n)) * np.exp(1.5 * rng.normal(size=(b, 1))) + cplx * 1j * rng.normal(size=(b, n))
        nu = rng.random(a); nu /= nu.sum()
        nup = rng.random(b); nup /= nup.sum()
        u, e = position(u0.astype(complex), nu, r)
        err = max(err, e)
        if trial % 3 == 0:                                   # w close to the extremal direction for (beta)
            w = np.vstack([np.eye(n)] * b)[:b] * np.exp(rng.normal(size=(b, 1))) + 0j
        om = rng.normal(size=(6000, n)) + cplx * 1j * rng.normal(size=(6000, n))
        val = n ** max(1 / r, 0.5) * ((np.abs(om @ u.T) ** r) @ nu) ** (1 / r) / np.linalg.norm(om, axis=1)
        worst_a = min(worst_a, val.min())
        beta = 0.0
        for start in range(12):
            psi = rng.normal(size=b) + cplx * 1j * rng.normal(size=b)
            for _ in range(60):
                y = (nup * psi) @ w                           # int psi w
                phi = dual(u @ y, nu, r)
                x = (nu * phi) @ u
                psi = dual(w @ x, nup, s)
            beta = max(beta, abs(((nu * phi) @ u) @ ((nup * psi) @ w)))
        worst_b = max(worst_b, lr(np.linalg.norm(w, axis=1), nup, s) / (n * beta))
print("position error (R.3):", f"{err:.1e}")
print("min of n^{max(1/r,1/2)} ||om.u||_r / |om| (should be >= 1):", round(worst_a, 4))
print("max of || |w| ||_s / (n beta) with beta from below (should be <= K_G < 1.783):", round(worst_b, 4))
