"""R1 (Lemma G) check: X = <a,u>, Y = <b,u>, u standard complex Gaussian in C^m.
Claim: ||b|| >= K||a||  =>  P(|Y| >= (K/10)|X|) >= 0.98.

Exact reduction (proved in blind_reconstruction_B.md): with c = 1/10 and r = <a,b>/(||a|| ||b||),
P(|Y'| < c|X'|) = mu/(lam+mu), where lam - mu = 1 - c^2, lam*mu = c^2 (1-|r|^2);
the maximum over r is attained at r = 0 and equals c^2/(1+c^2) = 1/101.
This script evaluates the exact formula on a grid of |r| and compares with Monte Carlo.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 40


def exact_fail(c, r):
    """P(|Y'| < c |X'|) for standard complex Gaussians with |E X' conj(Y')| = r."""
    c2 = mp.mpf(c) ** 2
    p = c2 * (1 - mp.mpf(r) ** 2)
    # mu solves mu (mu + 1 - c2) = p
    mu = (-(1 - c2) + mp.sqrt((1 - c2) ** 2 + 4 * p)) / 2
    lam = mu + (1 - c2)
    return mu / (lam + mu)


def mc_fail(c, r, N, rng):
    X = (rng.standard_normal(N) + 1j * rng.standard_normal(N)) / np.sqrt(2)
    Z = (rng.standard_normal(N) + 1j * rng.standard_normal(N)) / np.sqrt(2)
    Y = r * X + np.sqrt(1 - r * r) * Z
    return np.mean(np.abs(Y) < c * np.abs(X))


def mc_general(m, K, N, rng, ortho=False):
    """Random a, b in C^m with ||b|| = K||a||; returns empirical P(|Y| >= (K/10)|X|)."""
    a = rng.standard_normal(m) + 1j * rng.standard_normal(m)
    b = rng.standard_normal(m) + 1j * rng.standard_normal(m)
    if ortho:
        b = b - (np.vdot(a, b) / np.vdot(a, a)) * a
    b *= K * np.linalg.norm(a) / np.linalg.norm(b)
    U = (rng.standard_normal((N, m)) + 1j * rng.standard_normal((N, m))) / np.sqrt(2)
    X = U.conj() @ a
    Y = U.conj() @ b
    return np.mean(np.abs(Y) >= (K / 10) * np.abs(X))


if __name__ == "__main__":
    rng = np.random.default_rng(12345)
    c = mp.mpf(1) / 10
    print("exact sup over r should be c^2/(1+c^2) =", mp.nstr(c**2 / (1 + c**2), 20))
    worst = max(exact_fail(c, mp.mpf(k) / 1000) for k in range(0, 1000))
    print("max over grid |r| in [0,0.999] of exact failure prob:", mp.nstr(worst, 20))
    for r in [0.0, 0.5, 0.9, 0.99]:
        print(f"r={r}: exact={mp.nstr(exact_fail(c, r), 12)}  MC={mc_fail(0.1, r, 2_000_000, rng):.6f}")
    for m, K, ortho in [(5, 1.0, True), (50, 3.0, True), (50, 3.0, False), (200, 0.2, True)]:
        p = mc_general(m, K, 400_000, rng, ortho)
        print(f"m={m} K={K} ortho={ortho}: P(|Y|>=(K/10)|X|) ~ {p:.5f} (claim >= 0.98; exact lower bound 100/101={100/101:.5f})")
