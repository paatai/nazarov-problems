# Curated by Paata Ivanisvili
"""All local null solutions of mode m (dimension M=floor(m/2)) from the equator, and the determinant of their singular parts at the pole.
f = G(y_3) Re(y_1+i y_2)^m; D=(1-z^2)^m G ~ A_0+A_1 s^2+..; kernel of DP_m(L) <=> det(A_i^(j)) = 0.  Exploration only."""
import numpy as np, sys, time


def grid(n, h):
    x = np.linspace(0, 1, 20001); t = x * np.pi / 2; e = .6 / h
    d = 1 / np.sqrt(t ** 2 + e * e) + 1 / np.sqrt((np.pi / 2 - t) ** 2 + e * e) + .5; c = np.concatenate([[0], np.cumsum((d[1:] + d[:-1]) / 2)]); c /= c[-1]
    return np.interp(np.linspace(0, 1, n + 1), c, t)[:-1]


def body(a, b, p):
    A = np.asarray(a, float) ** 2; B2 = np.asarray(b, float) ** 2; A = A / np.sum(A ** (p / 2)) ** (2 / p); B2 = B2 / np.sum(B2 ** (p / 2)) ** (2 / p); B = B2 - A; k = p / 2
    def f(z):
        Q = [Aj + Bj * z * z for Aj, Bj in zip(A, B)]; F = sum(q ** k for q in Q); F1 = sum(k * q ** (k - 1) * 2 * Bj * z for q, Bj in zip(Q, B))
        F2 = sum(k * ((k - 1) * q ** (k - 2) * (2 * Bj * z) ** 2 + q ** (k - 1) * 2 * Bj) for q, Bj in zip(Q, B)); e = -1 / p
        r = F ** e; return r, e * F ** (e - 1) * F1, e * F ** (e - 1) * F2 + e * (e - 1) * F ** (e - 2) * F1 ** 2
    return f


def nullspace(bd, h, m, n=150, ng=8):
    M = m // 2; odd = m % 2; th = grid(n, h); Z = np.sin(th); xg, wg = np.polynomial.legendre.leggauss(ng); G = np.zeros((n, M))
    for j in range(M): G[:M + odd, j] = Z[:M + odd] ** (2 * j + odd)          # free data on the first nodes
    for i in range(M + odd, n):
        tau = Z[i]; ca = np.cos(th[i]); psi = np.arccos(np.minimum(Z[:i + 1] / tau, 1)); H = h * tau
        u = np.arcsinh(H * psi); a, b = u[1:], u[:-1]; p = (a + b)[:, None] / 2 + (b - a)[:, None] / 2 * xg; w = (b - a)[:, None] / 2 * wg * np.cosh(p) / H; p = np.sinh(p) / H
        sp, cp = np.cos(p), np.sin(p); z = tau * sp; r, rz, rzz = bd(z); r1 = rz * tau * cp; r2 = rzz * (tau * cp) ** 2 - rz * z
        X1 = -ca * (r1 * sp + r * cp); X2 = r1 * cp - r * sp; X3 = h * tau * (r1 * sp + r * cp)
        e = (ca * sp + 1j * cp) ** m; W = r * (r * r + 2 * r1 ** 2 - r * r2) / (X1 ** 2 + X2 ** 2 + X3 ** 2) ** 1.5 * e.real * w
        t = np.arcsin(np.minimum(z, 1)); lam = (t - th[:i, None]) / (th[1:i + 1] - th[:i])[:, None]
        c = np.zeros(i + 1); c[:-1] += (W * (1 - lam)).sum(1); c[1:] += (W * lam).sum(1); G[i] = -(c[:-1] @ G[:i]) / c[-1]
    return th, Z, G


def detA(bd, h, m, n=150, ng=8, fr=(.96, .99), eq=(.12, .3)):
    """basis-independent: det of singular parts at the pole / det of the Taylor parts at the equator; ball gives +1 (normalized by detball)"""
    M = m // 2; odd = m % 2; th, Z, G = nullspace(bd, h, m, n, ng); s2 = 1 - Z ** 2; D = s2[:, None] ** m * G
    ip = np.linspace(fr[0] * n, fr[1] * n, M).astype(int) if M > 1 else np.array([int(fr[1] * n)]); ie = np.linspace(eq[0] * n, eq[1] * n, M).astype(int)
    P = D[ip] / 1.; E = D[ie] / Z[ie][:, None] ** odd; R = np.linalg.solve(E.T, P.T).T                # P = R E
    return np.linalg.det(R) * np.linalg.det(np.vander(Z[ie] ** 2, M, increasing=True)) / np.linalg.det(np.vander(s2[ip], M, increasing=True)) * (-1) ** (M * (M - 1) // 2)


if __name__ == '__main__':
    ball = body([1.], [1.], 4)
    for m in range(2, 5): print("m=%d ball:" % m, " ".join("%+.3e" % detA(ball, 1., m, n) for n in (100, 150, 200, 300)), " ellipsoid h=4:", " ".join("%+.3e" % detA(ball, 4., m, n) for n in (100, 200)), " h=.3:", " ".join("%+.3e" % detA(ball, .3, m, n) for n in (100, 200)), flush=True)
