"""Evidence only. The one-step construction of Section 5.6 (lacunary measures).
mu_k = uniform measure on the points x_i (level k), built from mu_{k-1} by pairs {x, x + r_k}.
1. Eigenvalues of S_k: half of them near exp(i(x + r_k/2)) (1 - n r_k^2/16), n = 2^k points.
2. phi = sum over pairs of ((1-|l|^2)/(1-conj(l) z))^4, l = these eigenvalues: |phi| <= C on the disc,
   max |phi| on supp mu_k, |tr phi(S_k)|/n, ||phi(S_k) e_j|| for |j| <= 3.
3. mu' = mu_k * (delta_0 + delta_r)/2, r << r_k, N = floor(pi/r), g odd on the pairs {x_i, x_i + r},
   g = conj sign of -i phi(S_k)_{ii}: coefficient |int g D_N(phi(S'))1 dmu'| and ||phi(S')^*(conj(g) e_j)||.
"""
import numpy as np


def shift_matrix(x):
    n = len(x)
    one = np.full(n, 1 / np.sqrt(n))
    return (np.eye(n) - np.outer(one, one)) @ np.diag(np.exp(1j * x)), one


def phi_of(S, lams, p=4):
    n = S.shape[0]
    out = np.zeros((n, n), complex)
    for l in lams:
        R = np.linalg.inv(np.eye(n) - np.conj(l) * S)
        out += np.linalg.matrix_power((1 - abs(l) ** 2) * R, p)
    return out


def phi_val(z, lams, p=4):
    return sum(((1 - abs(l) ** 2) / (1 - np.conj(l) * z)) ** p for l in lams)


def run(base, rk, r):
    base = np.asarray(base, float)
    xk = np.sort(np.concatenate([base, base + rk]))
    n = len(xk)
    Sk, one = shift_matrix(xk)
    ev = np.linalg.eigvals(Sk)
    pred = np.array([np.exp(1j * (x + rk / 2)) * (1 - n * rk ** 2 / 16) for x in base])
    near = [ev[np.argmin(np.abs(ev - p))] for p in pred]
    err = max(abs(a - b) / (n * rk ** 2 / 16) for a, b in zip(near, pred))
    others = [e for e in ev if min(abs(e - q) for q in near) > 1e-15]
    print(f"n = {n}, r_k = {rk:g}: 1. eigenvalue error / height = {err:.2e}, "
          f"other eigenvalues: max |lambda| = {max(abs(np.array(others))):.4f}")
    Pk = phi_of(Sk, near)
    tr = abs(np.trace(Pk)) / n
    grid = np.exp(1j * np.linspace(0, 2 * np.pi, 20001))
    grid = np.concatenate([grid, np.exp(1j * (xk[:, None] + np.linspace(-3 * rk, 3 * rk, 601)[None, :])).ravel()])
    sup = np.abs(phi_val(grid, near)).max()
    onsup = np.abs(phi_val(np.exp(1j * xk), near)).max()
    low = max(np.linalg.norm(Pk @ (np.exp(1j * j * xk) * one)) for j in range(-3, 4))
    print(f"   2. sup|phi| on the circle = {sup:.3f}, max on supp mu_k = {onsup:.2e}, |tr phi(S_k)|/n = {tr:.4f}, "
          f"max ||phi(S_k)e_j|| (|j|<=3) = {low:.2e}")
    x1 = np.sort(np.concatenate([xk, xk + r]))
    S1, one1 = shift_matrix(x1)
    P1 = phi_of(S1, near)
    d = np.diag(Pk)
    gk = np.conj(-1j * d / np.maximum(np.abs(d), 1e-300))
    g = np.empty(2 * n, complex)
    order = np.argsort(np.concatenate([xk, xk + r]), kind="stable")
    g[:] = np.concatenate([gk, -gk])[order]
    N = int(np.floor(np.pi / r))
    M = one1[:, None] * P1 * one1[None, :]
    t = x1[None, :] - x1[:, None]
    s = np.where(np.abs(np.sin(t / 2)) < 1e-14, 0.0,
                 (np.cos(t / 2) - np.cos((N + 0.5) * t)) / (2 * np.where(np.sin(t / 2) == 0, 1, np.sin(t / 2))))
    # <D_N(X)1, conj(g)> = sum_ab g_a conj... with D_N kernel (1/N) sum_m (e^{im(xa-xb)} - e^{-im(xa-xb)}) X_ab
    coef = np.sum(g[:, None] * M * (-2j * s) * (-1)) / N
    adj = max(np.linalg.norm(P1.conj().T @ (np.conj(g) * np.exp(1j * j * x1) * one1)) for j in range(-3, 4))
    low1 = max(np.linalg.norm(P1 @ (np.exp(1j * j * x1) * one1)) for j in range(-3, 4))
    print(f"   3. r = {r:g}, N = {N}: |int g D_N(phi(S'))1 dmu'| = {abs(coef):.4f} (2/pi*|tr|/n = {2 / np.pi * tr:.4f}), "
          f"max ||phi(S')e_j|| = {low1:.2e}, max ||phi(S')^*(conj g e_j)|| = {adj:.2e}")


print("r is chosen much smaller than the height n r_k^2/16 of the eigenvalues (phi is fixed before r)")
for base, rk in [([0.0, 1.0], 1e-2), ([0.0, 1.0], 1e-3), ([0.0, 0.7, 1.9, 3.0], 1e-3),
                 ([0.0, 0.7, 1.9, 3.0, 3.1, 4.5, 5.0, 5.9], 1e-3)]:
    n = 2 * len(base)
    run(base, rk, 1e-3 * n * rk ** 2 / 16)
