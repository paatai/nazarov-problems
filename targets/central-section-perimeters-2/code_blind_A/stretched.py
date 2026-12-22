# Curated by Paata Ivanisvili
"""Mode-m Galerkin matrix of DP(L) in stretched coordinates x=(y',h y_3): body = {x = rho(y) (y',h y_3)}, perturbation rho+eps f, f even on the y-sphere.
Weak form (no second derivatives): DP f(v) = int (X_phi . F_phi)/|X_phi| dphi, X=S(rho y), F=S(f y), S=diag(1,1,h).
Quadrature in phi refined near the top (width 1/h).  Output: sign of det relative to the ball and smallest singular value. Exploration only."""
import numpy as np, sys
from ellipsoid_modes import legendre_table


def leg_and_der(m, L, z):
    P = legendre_table(m, L + 1, z); l = np.arange(m, L + 1)[:, None]
    # (1-z^2) P_l' = (l+1) z P_l - sqrt((2l+1)/(2l+3)) sqrt((l+1)^2-m^2) P_{l+1}   (normalized functions)
    D = ((l + 1) * z * P[:-1] - np.sqrt((2 * l + 1) / (2 * l + 3)) * np.sqrt((l + 1.) ** 2 - m * m) * P[1:]) / (1 - z ** 2)
    return P[:-1], D


def pnorm(p):
    def f(z):
        s2 = 1 - z ** 2; q = s2 ** (p / 2) + np.abs(z) ** p; q1 = -p * z * s2 ** (p / 2 - 1) + p * np.sign(z) * np.abs(z) ** (p - 1)
        return q ** (-1 / p), -1 / p * q ** (-1 / p - 1) * q1
    return f


def mat(body, h, m, N, na=None, nph=None):
    st = m % 2; L = m + 2 * N + 1; na = na or 2 * L + 20; nph = nph or 4 * L + 60
    # v = (sin a,0,cos a), top latitude tau = sin a; refine near a=0 (tau ~ 1/h) as well: x=cos a
    t, w = np.polynomial.legendre.leggauss(na); T = np.arcsinh(h * np.pi / 2) ; tt = (t + 1) / 2 * T
    a = np.sinh(tt) / h; wa = w / 2 * T * np.cosh(tt) / h                         # a in (0,pi/2)
    t, w = np.polynomial.legendre.leggauss(nph); tt = (t + 1) / 2 * T; psi = np.sinh(tt) / h; wp = w / 2 * T * np.cosh(tt) / h   # phi = pi/2 - psi, psi in (0,pi/2)
    s, c = np.cos(psi), np.sin(psi)                                                # sin phi, cos phi
    ca, sa = np.cos(a)[:, None], np.sin(a)[:, None]; z = sa * s; z1 = sa * c
    r, rz = body(z); r1 = rz * z1
    y = (-ca * s, c + 0 * ca, h * sa * s); yp = (-ca * c, -s + 0 * ca, h * sa * c)
    X = [r1 * u + r * v for u, v in zip(y, yp)]; n = np.sqrt(sum(q * q for q in X))
    c0 = sum(q * v for q, v in zip(X, yp)) / n; c1 = sum(q * u for q, u in zip(X, y)) / n      # DP f = int (c0 f + c1 f_phi)
    P, D = leg_and_der(m, L, z.ravel()); P = P[st::2][:N].reshape(N, na, nph); D = D[st::2][:N].reshape(N, na, nph)
    e = (-ca * s + 1j * c) / np.sqrt(1 - z ** 2); em = e ** m; de = (-ca * c - 1j * s) / np.sqrt(1 - z ** 2) + e * z * z1 / (1 - z ** 2); dem = m * e ** (m - 1) * de if m else 0 * e
    G = 4 * np.einsum('laf,af->la', P, (c0 * em.real + c1 * dem.real) * wp) + 4 * np.einsum('laf,af->la', D, c1 * z1 * em.real * wp)
    Pv = legendre_table(m, L, np.cos(a))[st::2][:N]
    return 2 * np.einsum('ka,la,a->kl', Pv, G, wa * np.sin(a))


if __name__ == '__main__':
    one = lambda z: (np.ones_like(z), 0 * z); N = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    for p in (2., 1.5, 1.2, 1.05):
        for m in range(2, 9):
            out = []
            for h in (1, 2, 4, 6, 8, 12, 20, 40, 80):
                sg = []
                for n in (N // 2, N):
                    B = mat(one, 1., m, n); A = mat(pnorm(p), h, m, n); sg.append('+' if np.linalg.slogdet(A)[0] * np.linalg.slogdet(B)[0] > 0 else '-')
                out.append("%g:%s" % (h, "".join(sg)))
            print("p=%.2f m=%d  " % (p, m) + "  ".join(out), flush=True)
