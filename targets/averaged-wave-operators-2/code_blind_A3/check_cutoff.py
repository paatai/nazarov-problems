"""Evidence only. One-scale operators X = g (q_a - q_b)(S), b > a, on discrete models, with
q_a(z) = exp(-C int (xi+z)/(xi-z) 1_{V_a}(xi) dm(xi)), V_a = a-neighbourhood of supp mu:
|q_a| <= 1, |q_a| = e^{-C} on V_a, q_a ~ 1 at heights >> a.  g = conj sign of D_N((q_a - q_b)(S))1.
Printed: |<D_N(X)1,1>|, ||(q_a - q_b)(S)1||, ||(q_a - q_b)(S)^* conj(g)||.  C = 4.
"""
import itertools
import numpy as np



def Phi(N, t):
    s = np.sin(t / 2)
    small = np.abs(s) < 1e-13
    s = np.where(small, 1.0, s)
    val = np.exp(-1j * t / 2) * np.sin(N * t / 2) * np.sin((N + 1) * t / 2) / (N * s ** 2)
    return np.where(small, N + 1.0, val)


def cantor(level):
    pts = np.array([0.0])
    for k in range(1, level + 1):
        pts = np.concatenate([pts, pts + 2 * 3.0 ** (-k)])
    return np.sort(pts)


def arcs(x, a):
    x = np.sort(np.mod(x, 2 * np.pi))
    out = []
    for t in x:
        lo, hi = t - a, t + a
        if out and lo <= out[-1][1]:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    return out


def q(z, V, C):
    h = np.zeros_like(z, dtype=complex)
    for lo, hi in V:
        # int over the arc of (xi+z)/(xi-z) dm = -(hi-lo)/(2 pi) + (1/(pi i)) [log(xi - z)]
        r = (np.exp(1j * hi) - z) / (np.exp(1j * lo) - z)
        ang = np.angle(r)
        ang = np.where(ang < 0, ang + 2 * np.pi, ang)     # argument increases along the arc for |z| < 1
        h += -(hi - lo) / (2 * np.pi) + (np.log(np.abs(r)) + 1j * ang) / (np.pi * 1j)
    return np.exp(-C * h)


def test(x, w, scale, a, b, cN, label, C=4.0):
    w = np.asarray(w, float) / np.sum(w)
    one = np.sqrt(w)
    S = (np.eye(len(x)) - np.outer(one, one)) @ np.diag(np.exp(1j * x))
    lam, W = np.linalg.eig(S)
    vals = q(lam, arcs(x, a), C) - q(lam, arcs(x, b), C)
    A = W @ (vals[:, None] * np.linalg.inv(W))
    N = max(1, int(round(cN / scale)))
    T = x[:, None] - x[None, :]
    v = (A @ one) / one
    Dv = -(Phi(N, T) * (v[:, None] - v[None, :])) @ w
    g = np.conj(Dv) / np.maximum(np.abs(Dv), 1e-300)
    print(f"   {label}: N = {N}, coefficient = {abs(np.sum(g * Dv * w)):.3f}, "
          f"||A1|| = {np.linalg.norm(A @ one):.3f}, ||A* conj g|| = {np.linalg.norm(A.conj().T @ (np.conj(g) * one)):.3f}, "
          f"||A|| = {np.linalg.norm(A, 2):.2f}")


if __name__ == "__main__":
    print("cut-off operators")
    r = np.array([1.0, 0.03, 5e-4])
    eps = np.array(list(itertools.product((0, 1), repeat=3)))
    x = np.sort(eps @ r)
    for k in (1, 2):
        for ca in (0.02, 0.1):
            test(x, np.ones(len(x)), r[k], ca * r[k], 0.3 * r[k - 1], 2.0,
                 f"Bernoulli, scale r_{k + 1}, a = {ca} r_{k + 1}, b = 0.3 r_{k}")
    x = cantor(6)
    for k in range(2, 5):
        s = 3.0 ** (-k)
        test(x, np.ones(len(x)), s, 0.1 * s, 3 * s, 2.0, f"Cantor level 6, scale 3^-{k}, a = 0.1 s, b = 3 s")
    print("cut-off operators with a >= scale")
    r = np.array([1.0, 0.03, 5e-4, 5e-6])
    eps = np.array(list(itertools.product((0, 1), repeat=4)))
    x = np.sort(eps @ r)
    for C in (4.0, 12.0):
        for k in (1, 2, 3):
            for ca in (1.0, 3.0):
                test(x, np.ones(len(x)), r[k], ca * r[k], min(30 * ca * r[k], 0.5 * r[k - 1]), 2.0,
                     f"C = {C}, Bernoulli 4 levels, scale r_{k + 1}, a = {ca} r_{k + 1}", C)
        x3 = cantor(6)
        for k in range(2, 5):
            s = 3.0 ** (-k)
            test(x3, np.ones(len(x3)), s, s, 9 * s, 2.0, f"C = {C}, Cantor level 6, scale 3^-{k}, a = s, b = 9 s", C)
