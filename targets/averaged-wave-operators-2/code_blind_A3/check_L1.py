"""Evidence only. ||D_N(S^M)1||_{L^1(mu)} for M, N ~ c/scale on discrete models of singular measures.
By (5.1), (5.2): D_N(S^M)1(x) = - sum_y mu(y) Phi_N(x-y)(v(x)-v(y)), v = S^M 1.
With the multiplier g = conj(sign) this norm is the coefficient |<D_N(g S^M)1,1>|.
"""
import itertools
import numpy as np


def Phi(N, t):
    s = np.sin(t / 2)
    small = np.abs(s) < 1e-13
    s = np.where(small, 1.0, s)
    val = np.exp(-1j * t / 2) * np.sin(N * t / 2) * np.sin((N + 1) * t / 2) / (N * s ** 2)
    return np.where(small, N + 1.0, val)


def run(x, w, scale, label):
    w = np.asarray(w, float) / np.sum(w)
    x = np.asarray(x, float)
    one = np.sqrt(w)
    S = (np.eye(len(x)) - np.outer(one, one)) @ np.diag(np.exp(1j * x))
    T = x[:, None] - x[None, :]
    best = (0, None)
    for cM in (0.5, 1.0, 1.5, 2.0, 3.0):
        M = max(1, int(round(cM / scale)))
        v = (np.linalg.matrix_power(S, M) @ one) / one
        for cN in (0.5, 1.0, 2.0, 3.0, 4.0):
            N = max(1, int(round(cN / scale)))
            Dv = -(Phi(N, T) * (v[:, None] - v[None, :])) @ w
            val = np.sum(np.abs(Dv) * w)
            if val > best[0]:
                best = (val, (cM, cN))
    print(f"   {label}: max ||D_N(S^M)1||_L1 = {best[0]:.4f} at (M*scale, N*scale) = {best[1]}")


def cantor(level):
    pts = np.array([0.0])
    for k in range(1, level + 1):
        pts = np.concatenate([pts, pts + 2 * 3.0 ** (-k)])
    return np.sort(pts)


print("a. middle-thirds Cantor measure, level 9 (512 points)")
x = cantor(9)
for k in range(1, 7):
    run(x, np.ones(len(x)), 3.0 ** (-k), f"scale 3^-{k}")

print("b. Bernoulli measure x = sum eps_k r_k, r = 1, 0.03, 5e-4")
eps = np.array(list(itertools.product((0, 1), repeat=3)))
r = np.array([1.0, 0.03, 5e-4])
x = np.sort(eps @ r)
for k in (1, 2):
    run(x, np.ones(len(x)), r[k], f"scale r_{k + 1}")

print("c. comparison: a measure satisfying (c) at the tested scale (tight clusters, no pairs at distance ~scale)")
x = np.concatenate([np.linspace(0, 1e-5, 8) + 2 * np.pi * j / 8 for j in range(8)])
run(x, np.ones(len(x)), 1e-2, "scale 0.01")

print("d. adjoint condition: g = conj sign of D_N(S^M)1, ||S*^M (conj g)||_L2 and ||S^M 1||_L2 along the scales")


def adj(x, w, scale, cM, cN, label):
    w = np.asarray(w, float) / np.sum(w)
    one = np.sqrt(w)
    S = (np.eye(len(x)) - np.outer(one, one)) @ np.diag(np.exp(1j * x))
    T = x[:, None] - x[None, :]
    M = max(1, int(round(cM / scale)))
    N = max(1, int(round(cN / scale)))
    SM = np.linalg.matrix_power(S, M)
    v = (SM @ one) / one
    Dv = -(Phi(N, T) * (v[:, None] - v[None, :])) @ w
    g = np.conj(Dv) / np.maximum(np.abs(Dv), 1e-300)
    coef = np.sum(g * Dv * w)
    a = np.linalg.norm(SM.conj().T @ (np.conj(g) * one))
    print(f"   {label}: |<D_N(g S^M)1,1>| = {abs(coef):.4f}, ||S^M 1|| = {np.linalg.norm(SM @ one):.4f}, "
          f"||S*^M conj(g)|| = {a:.4f}")


x = cantor(9)
for k in range(1, 7):
    adj(x, np.ones(len(x)), 3.0 ** (-k), 3.0, 2.0, f"Cantor, scale 3^-{k}")
x = np.sort(eps @ r)
for k in (1, 2):
    adj(x, np.ones(len(x)), r[k], 0.5, 2.0, f"Bernoulli, scale r_{k + 1}")
