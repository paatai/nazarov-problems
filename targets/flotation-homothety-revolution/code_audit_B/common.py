# Curated by Paata Ivanisvili
# Planar bodies through the Fourier series of the support function h (any integer frequencies).
import numpy as np

GL_X, GL_W = np.polynomial.legendre.leggauss(48)


class Body:
    """h(p) = c0 + sum_j a_j cos(k_j p) + b_j sin(k_j p)."""

    def __init__(self, freqs, a, b, c0=1.0):
        self.k = np.asarray(freqs, float)
        self.a = np.asarray(a, float)
        self.b = np.asarray(b, float)
        self.c0 = float(c0)

    def _cs(self, p):
        p = np.asarray(p, float)
        arg = p[..., None] * self.k
        return np.cos(arg), np.sin(arg)

    def h(self, p):
        c, s = self._cs(p)
        return self.c0 + c @ self.a + s @ self.b

    def dh(self, p):
        c, s = self._cs(p)
        return -s @ (self.k * self.a) + c @ (self.k * self.b)

    def d2h(self, p):
        c, s = self._cs(p)
        return -c @ (self.k ** 2 * self.a) - s @ (self.k ** 2 * self.b)

    def R(self, p):
        c, s = self._cs(p)
        f = 1 - self.k ** 2
        return self.c0 + c @ (f * self.a) + s @ (f * self.b)

    def X(self, p):
        h, d = self.h(p), self.dh(p)
        return np.stack([h * np.cos(p) - d * np.sin(p), h * np.sin(p) + d * np.cos(p)], -1)

    def ends(self, phi, level):
        """normal angles psi_- < phi < psi_+ of the ends of the chord <x,theta_phi> = level (bisection + Newton)."""
        phi = np.asarray(phi, float)
        level = np.broadcast_to(np.asarray(level, float), phi.shape)

        def g(psi):
            return self.h(psi) * np.cos(psi - phi) - self.dh(psi) * np.sin(psi - phi) - level

        out = []
        for sgn in (-1, 1):
            lo, hi = phi.copy(), phi + sgn * np.pi
            for _ in range(26):
                mid = 0.5 * (lo + hi)
                pos = g(mid) > 0
                lo = np.where(pos, mid, lo)
                hi = np.where(pos, hi, mid)
            psi = 0.5 * (lo + hi)
            for _ in range(4):
                psi = psi + g(psi) / (self.R(psi) * np.sin(psi - phi))
            out.append(psi)
        return out[0], out[1]

    def cap(self, phi, level):
        """area of the cap, chord ends (normal angles), chord length."""
        pm, pp = self.ends(phi, level)
        mid, half = 0.5 * (pm + pp), 0.5 * (pp - pm)
        nodes = mid[:, None] + half[:, None] * GL_X
        integrand = self.h(nodes) * self.R(nodes)
        sector = 0.5 * half * (integrand @ GL_W)
        tp = np.stack([-np.sin(phi), np.cos(phi)], -1)
        w = np.sum((self.X(pp) - self.X(pm)) * tp, -1)
        return sector - 0.5 * level * w, pm, pp, w

    def area(self):
        # (1/2) int_0^{2pi} h R
        return np.pi * self.c0 ** 2 + 0.5 * np.pi * np.sum((1 - self.k ** 2) * (self.a ** 2 + self.b ** 2))


def ellipse_defect(body, n=1024, sym=True):
    """relative size of the frequencies other than 0, 2 in h^2 (zero iff an ellipse centred at 0)."""
    p = 2 * np.pi * np.arange(n) / n
    f = np.fft.rfft(body.h(p) ** 2) / n
    g = f.copy()
    g[0] = 0
    g[2] = 0
    return np.sqrt(np.sum(np.abs(g) ** 2)) / np.abs(f[0])


def cap_residual(x, lam, KS, PHI, jac=True):
    """x = (a_k, b_k) for the even frequencies KS, h = 1 + sum.  r = (A - mean A)/(2 lam), A(phi) = cap area at the level lam*h(phi)."""
    nk = len(KS)
    B = Body(KS, x[:nk], x[nk:])
    A, pm, pp, w = B.cap(PHI, lam * B.h(PHI))
    r = (A - A.mean()) / (2 * lam)
    if not jac:
        return r, None
    mid, half = 0.5 * (pm + pp), 0.5 * (pp - pm)
    nodes = mid[:, None] + half[:, None] * GL_X
    Rn = B.R(nodes) * GL_W * half[:, None]
    arg = nodes[..., None] * KS
    Jc = np.einsum('ij,ijk->ik', Rn, np.cos(arg)) - (lam * w)[:, None] * np.cos(PHI[:, None] * KS)
    Js = np.einsum('ij,ijk->ik', Rn, np.sin(arg)) - (lam * w)[:, None] * np.sin(PHI[:, None] * KS)
    J = np.concatenate([Jc, Js], 1) / (2 * lam)
    return r, J - J.mean(0)


def gauss_newton(x, lam, KS, PHI, itmax=200, tol=1e-12, rmin=1e-3):
    """damped Gauss-Newton; the step is shortened (Levenberg-Marquardt) until min R > rmin and the residual decreases."""
    nk = len(KS)
    q = np.linspace(0, np.pi, 721)
    minR = lambda y: Body(KS, y[:nk], y[nk:]).R(q).min()
    r, J = cap_residual(x, lam, KS, PHI)
    mu = 1e-6
    for _ in range(itmax):
        nr = np.linalg.norm(r)
        if nr < tol:
            break
        U, s, Vt = np.linalg.svd(J, full_matrices=False)
        ok = False
        for _ in range(30):
            y = x - Vt.T @ (s / (s ** 2 + mu * s[0] ** 2) * (U.T @ r))
            if minR(y) > rmin:
                ry, _ = cap_residual(y, lam, KS, PHI, jac=False)
                if np.linalg.norm(ry) < nr:
                    ok = True
                    break
            mu = max(mu, 1e-14) * 5
        if not ok:
            break
        x, mu = y, mu / 10
        r, J = cap_residual(x, lam, KS, PHI)
    amp = np.abs(Body(KS, x[:nk], x[nk:]).h(q) - 1).max()
    return x, np.linalg.norm(r), amp, minR(x)
