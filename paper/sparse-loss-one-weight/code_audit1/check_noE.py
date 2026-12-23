# Curated by Paata Ivanisvili
"""Numerical plausibility check for the optional Proposition (families without (E)), n = 2, p = 2.

Weight: eps = 1/N, delta = N^-2, u = e_2, z_k = 2^k u,
    w(x) = |x|^(2-eps) * min(1, delta + 8*2^-k*|x-z_k|)^-3   on 2^(k-1/2) <= |x| < 2^(k+1/2).
w(2x) = 2^(2-eps) w(x), so T is a block Toeplitz operator over the annuli, with the blocks
    2^(l*eps/2) K(x - 2^l y),  x, y in A_0,
and the norm on L^2(w) is the supremum over theta of the norm of sum_l e^(i l theta) M_l.
The mesh is graded at u.  This is not a proof: the claim is only that norm/N stays bounded for
kernels that vanish at u, and that it grows for a kernel that does not.
"""
import numpy as np

def mesh(delta, nang=20, per_oct=2):
    pts, area = [], []
    r = [0.0, delta / 2]
    while r[-1] < 1:
        r.append(min(1.0, r[-1] * 2 ** (1 / per_oct)))
    for a, b in zip(r[:-1], r[1:]):
        rm = np.sqrt((a * a + b * b) / 2)
        for j in range(nang):
            ph = 2 * np.pi * (j + 0.5) / nang
            pts.append((rm * np.cos(ph) / 8, 1 + rm * np.sin(ph) / 8))
            area.append(np.pi * (b * b - a * a) / nang / 64)
    R = np.linspace(2 ** -0.5, 2 ** 0.5, 11)
    na = 72
    for a, b in zip(R[:-1], R[1:]):
        rm = np.sqrt((a * a + b * b) / 2)
        for j in range(na):
            ph = 2 * np.pi * (j + 0.5) / na
            p = (rm * np.cos(ph), rm * np.sin(ph))
            if np.hypot(p[0], p[1] - 1) >= 0.125:
                pts.append(p)
                area.append(np.pi * (b * b - a * a) / na)
    return np.array(pts), np.array(area)

KER = {
    'R1 (zero at u)': lambda x, y, r: x / r ** 3,
    'u1^3 (zero at u)': lambda x, y, r: x ** 3 / r ** 5,
    'u1^2 u2 (zero at u)': lambda x, y, r: x * x * y / r ** 5,
    'R2 (no zero at u)': lambda x, y, r: y / r ** 3,
}

def norm(ker, N, thetas):
    eps, delta = 1 / N, N ** -2.0
    P, a = mesh(delta)
    rho = np.hypot(P[:, 0], P[:, 1] - 1)
    w = np.hypot(P[:, 0], P[:, 1]) ** (2 - eps) * np.minimum(1, delta + 8 * rho) ** -3.0
    left, right = np.sqrt(w * a), np.sqrt(a / w)
    L = 12
    blocks = {}
    for l in range(-L, L + 1):
        dx = P[:, None, 0] - 2.0 ** l * P[None, :, 0]
        dy = P[:, None, 1] - 2.0 ** l * P[None, :, 1]
        r = np.hypot(dx, dy)
        if l == 0:
            np.fill_diagonal(r, 1.0)
        M = ker(dx, dy, r)
        if l == 0:
            np.fill_diagonal(M, 0.0)
        blocks[l] = 2 ** (l * eps / 2) * M * left[:, None] * right[None, :]
    K0 = ker(P[:, 0], P[:, 1], np.hypot(P[:, 0], P[:, 1])) * left
    best = 0.0
    for th in thetas:
        q = np.exp(-1j * th) * 2 ** (-eps / 2)
        S = sum(np.exp(1j * l * th) * B for l, B in blocks.items())
        S = S + np.outer(K0, right) * q ** (L + 1) / (1 - q)
        v = right.astype(complex) + 1e-3 * np.random.default_rng(0).normal(size=len(right))
        s = 0.0
        for _ in range(60):
            v /= np.linalg.norm(v)
            y = S @ v
            s = np.linalg.norm(y)
            v = S.conj().T @ y
        best = max(best, s)
    return best

if __name__ == '__main__':
    print('norm / N on L^2(w), for the four kernels')
    for name, ker in KER.items():
        print(f'{name:22s}', '  '.join(f'N={N}: {norm(ker, N, (0.0, 0.05, 0.3, 1.5, 3.1)) / N:8.3f}' for N in (2, 4, 8, 16, 32)))
