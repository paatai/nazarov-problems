# Curated by Paata Ivanisvili
"""Independent test of the principle "the mode-4 operator is singular iff the determinant of the null solutions vanishes" (evidence only).
Body: gauge (|x'|^2+d^2 x_3^2/h^2)^{1/2}+(x_3^2/h^2+d^2|x'|^2)^{1/2}, d=0.2.  (A) critical height h* from nullspace.detA (Volterra marching from the equator).
(B) Galerkin matrix of DP(L) on functions that are smooth on the whole sphere (Legendre functions P_l^4, l=4,6,..), weak form, no use of null solutions:
sign of the determinant relative to the ball, and smallest singular value, for h around h*."""
import numpy as np
from nullspace import detA, body, grid


def legendre(m, L, x):
    P = np.zeros((L - m + 2, len(x))); c = .5
    for k in range(1, m + 1): c *= (2 * k + 1) / (2 * k)
    P[0] = np.sqrt(c) * (1 - x * x) ** (m / 2); P[1] = np.sqrt(2 * m + 3) * x * P[0]
    for l in range(m + 2, L + 2): P[l - m] = np.sqrt((4 * l * l - 1) / (l * l - m * m)) * (x * P[l - m - 1] - np.sqrt(((l - 1) ** 2 - m * m) / (4 * (l - 1) ** 2 - 1)) * P[l - m - 2])
    l = np.arange(m, L + 1)[:, None]; D = ((l + 1) * x * P[:-1] - np.sqrt((2 * l + 1) / (2 * l + 3)) * np.sqrt((l + 1.) ** 2 - m * m) * P[1:]) / (1 - x * x)
    return P[:-1], D


def matrix(bd, h, m, n):
    L = m + 2 * n + 1; na, nph = 3 * n + 60, 5 * n + 100; S = np.arcsinh(h * np.pi / 2)
    x, w = np.polynomial.legendre.leggauss(na); q = (x + 1) / 2 * S; a = np.sinh(q) / h; wa = w / 2 * S * np.cosh(q) / h                      # latitude of the top, refined near 0
    x, w = np.polynomial.legendre.leggauss(nph); q = (x + 1) / 2 * S; ps = np.sinh(q) / h; wp = w / 2 * S * np.cosh(q) / h                   # phi = pi/2-psi, refined near the top
    s, c = np.cos(ps), np.sin(ps); ca, sa = np.cos(a)[:, None], np.sin(a)[:, None]; z, z1 = sa * s, sa * c; r, rz, _ = bd(z); r1 = rz * z1
    y = (-ca * s, c + 0 * ca, h * sa * s); yp = (-ca * c, -s + 0 * ca, h * sa * c); X = [r1 * u + r * v for u, v in zip(y, yp)]; N = np.sqrt(sum(q * q for q in X))
    c0 = sum(q * v for q, v in zip(X, yp)) / N; c1 = sum(q * u for q, u in zip(X, y)) / N; P, D = legendre(m, L, z.ravel())
    P = P[::2][:n].reshape(n, na, nph); D = D[::2][:n].reshape(n, na, nph); g = np.sqrt(1 - z * z); e = (-ca * s + 1j * c) / g; de = (-ca * c - 1j * s) / g + e * z * z1 / g ** 2
    G = np.einsum('laf,af->la', P, (c0 * (e ** m).real + c1 * (m * e ** (m - 1) * de).real) * wp) + np.einsum('laf,af->la', D, c1 * z1 * (e ** m).real * wp)
    return 8 * np.einsum('ka,la,a->kl', legendre(m, L, np.cos(a))[0][::2][:n], G, wa * np.sin(a))


if __name__ == '__main__':
    bd = body([1., .2], [.2, 1.], 1); ball = body([1.], [1.], 4)
    for fr in ((.86, .97), (.92, .98), (.96, .99), (.975, .99)):          # the condition is read off at two latitudes; they have to be near the pole
        lo, hi = 3.6, 5.
        for _ in range(11): mid = (lo + hi) / 2; lo, hi = (mid, hi) if detA(bd, mid, 4, 300, 8, fr) > 0 else (lo, mid)
        s = np.cos(grid(300, mid)[[int(fr[0] * 300), int(fr[1] * 300)]]); print("(A) latitudes at distance %.4f, %.4f from the pole: critical height h* = %.4f" % (s[0], s[1], (lo + hi) / 2), flush=True)
    for n in (30, 50, 70):
        s0 = np.linalg.slogdet(matrix(ball, 1., 4, n))[0]; v = []
        for h in (3.8, 4.10, 4.12, 4.4):
            M = matrix(bd, h, 4, n); v.append(np.linalg.svd(M, compute_uv=False)[-1] * np.linalg.slogdet(M)[0] * s0)
        print("(B) n=%d  signed smallest singular value at h=3.8, 4.10, 4.12, 4.4: %s   zero (linear interpolation in [4.10,4.12]): h* = %.4f" % (n, " ".join("%+.2e" % q for q in v), 4.10 + .02 * v[1] / (v[1] - v[2])), flush=True)
