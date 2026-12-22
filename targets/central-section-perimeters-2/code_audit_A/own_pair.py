"""Own numerical test of the claim (written from the statement only).

K_1 = { sqrt(rho^2+a^2) + sqrt(z^2/9+a^2) <= a + sqrt(1+a^2) }  (body of revolution about the z axis, aspect ratio 3).
We look for a second origin-symmetric body K_2 = { Gamma_a + g <= 1 }, Gamma_a the gauge function of K_1,
    g = sum_{j = 0,4,8,...} h_j(z) Re (x+iy)^j   on the unit sphere, h_j even polynomials,
with  per(K_2 cap u^perp) = per(K_1 cap u^perp)  for all u.

Method: for given amplitude eps and parameter a solve  per(Gamma_a+g) - per(Gamma_a) + mu f = 0,  <g,phi> = eps  by a chord
iteration with the bordered linearization at g = 0 (block diagonal in j), then find a with mu(eps,a) = 0 by the secant method.
Verification: perimeters of both bodies for random u with a different quadrature (many more nodes, no use of symmetries,
gauge function of K_1 by bisection-safeguarded Newton), curvature of the section curves, distance of the bodies.
"""
import sys
import numpy as np


# ---------------------------------------------------------------- body K_1
def gauge(x2, z2, a, iters=60):
    """Gamma_a at a point with rho^2 = x2, z^2 = z2, |point| = 1, and the radius r = 1/Gamma"""
    c = a + np.sqrt(1 + a * a)
    r = 1 / np.sqrt(x2 + z2 / 9)
    for _ in range(iters):
        A, B = np.sqrt(r * r * x2 + a * a), np.sqrt(r * r * z2 / 9 + a * a)
        F = A + B - c
        dF = r * x2 / A + r * z2 / 9 / B
        rn = r - F / dF
        if np.max(np.abs(rn - r)) < 1e-15 * 4:
            r = rn
            break
        r = rn
    return 1 / r, r


def gauge_grad(rho, z, a):
    """Gamma, dGamma/drho, dGamma/dz (homogeneous extension) at unit vectors (rho >= 0)"""
    G, r = gauge(rho * rho, z * z, a)
    R, Z = r * rho, r * z
    A, B = np.sqrt(R * R + a * a), np.sqrt(Z * Z / 9 + a * a)
    nr, nz = R / A, Z / 9 / B
    s = nr * R + nz * Z
    return G, nr / s, nz / s


# ---------------------------------------------------------------- basis on the sphere
def basis(j, n, z):
    """n functions H_m(z), m<n: even polynomials, (1-z^2)^{j/2} H_m orthonormal on [-1,1]; and their derivatives"""
    lam = j + 0.5                                   # Gegenbauer C^{(j+1/2)}, weight (1-z^2)^j
    kmax = 2 * n - 1
    P = np.zeros((kmax + 1,) + z.shape)
    D = np.zeros_like(P)
    # orthonormal three term recurrence  z p_k = b_{k+1} p_{k+1} + b_k p_{k-1}
    b = lambda k: np.sqrt(k * (k + 2 * lam - 1) / (4.0 * (k + lam) * (k + lam - 1)))
    from math import lgamma, exp, log, pi
    norm0 = exp(0.5 * (lgamma(j + 1.5) - lgamma(j + 1) - 0.5 * log(pi)))
    P[0] = norm0
    if kmax >= 1:
        P[1] = z * P[0] / b(1)
        D[1] = P[0] / b(1)
    for k in range(1, kmax):
        P[k + 1] = (z * P[k] - b(k) * P[k - 1]) / b(k + 1)
        D[k + 1] = (P[k] + z * D[k] - b(k) * D[k - 1]) / b(k + 1)
    return P[::2], D[::2]


class Grid:
    def __init__(self, modes, nlat_basis, nu, nt, nbeta):
        self.modes, self.nb = modes, nlat_basis
        x, w = np.polynomial.legendre.leggauss(2 * nu)
        self.cu, self.wu = x[nu:], w[nu:]           # cos of the colatitude of u in (0,1)
        self.su = np.sqrt(1 - self.cu ** 2)
        t = np.pi * (np.arange(nt) + 0.5) / nt      # half of the circle, period pi
        self.nt, self.t = nt, t
        ct, st = np.cos(t), np.sin(t)
        # u = (su,0,cu); circle: cos t (-cu,0,su) + sin t (0,1,0)
        self.z = self.su[:, None] * ct[None, :]
        self.zt = -self.su[:, None] * st[None, :]
        self.q = -self.cu[:, None] * ct[None, :] + 1j * st[None, :]
        self.qt = self.cu[:, None] * st[None, :] + 1j * ct[None, :]
        self.rho = np.abs(self.q)
        self.beta = (np.arange(nbeta) + 0.5) * np.pi / (4 * nbeta)
        self.nbeta = nbeta
        self.H, self.dH = {}, {}
        for j in modes:
            self.H[j], self.dH[j] = basis(j, nlat_basis, self.z)

    def body(self, a):
        G, Gr, Gz = gauge_grad(self.rho, self.z, a)
        rt = np.real(np.conj(self.q) * self.qt) / np.where(self.rho > 0, self.rho, 1)
        return G, Gr * rt + Gz * self.zt

    def fields(self, coef):
        """g and g_t for all beta: arrays (nbeta, nu, nt)"""
        g = np.zeros((self.nbeta,) + self.z.shape)
        gt = np.zeros_like(g)
        for j in self.modes:
            h = np.tensordot(coef[j], self.H[j], 1)
            dh = np.tensordot(coef[j], self.dH[j], 1)
            qj = self.q ** j
            qjt = j * self.q ** (j - 1) * self.qt if j else np.zeros_like(self.q)
            for k, b in enumerate(self.beta):
                ph = np.exp(1j * j * b)
                g[k] += h * np.real(qj * ph)
                gt[k] += dh * self.zt * np.real(qj * ph) + h * np.real(qjt * ph)
        return g, gt

    def per(self, G, Gt):
        return 2 * np.sum(np.sqrt(G * G + Gt * Gt) / G ** 2, axis=-1) * np.pi / self.nt

    def to_modes(self, F):
        """F(beta,u) -> dict j -> values at the latitudes"""
        out = {}
        for j in self.modes:
            c = np.cos(j * self.beta)
            out[j] = (c[:, None] * F).sum(axis=0) / (c * c).sum()
        return out

    def linear(self, a):
        """matrices of g -> d per (at g=0) in every mode: rows latitudes, columns basis functions"""
        G, Gt = self.body(a)
        E = np.sqrt(G * G + Gt * Gt)
        Ey = -(G * G + 2 * Gt * Gt) / (G ** 3 * E)
        Ep = Gt / (G * G * E)
        M = {}
        for j in self.modes:
            qj = np.real(self.q ** j)
            qjt = np.real(j * self.q ** (j - 1) * self.qt) if j else np.zeros_like(self.z)
            val = Ey * qj * self.H[j] + Ep * (self.dH[j] * self.zt * qj + self.H[j] * qjt)
            M[j] = 2 * val.sum(axis=-1).T * np.pi / self.nt
        return M


def solve(gr, a, eps, phi, f, lin, coef=None, tol=1e-14, itmax=60, verbose=False):
    """chord iteration for per(Gamma_a+g)-per(Gamma_a)+mu f = 0, <coef_4,phi> = eps ; lin = inverse operators"""
    G, Gt = gr.body(a)
    p0 = gr.per(G, Gt)
    if coef is None:
        coef = {j: np.zeros(gr.nb) for j in gr.modes}
        coef[4] = eps * phi
    mu = 0.0
    last = np.inf
    for it in range(itmax):
        g, gt = gr.fields(coef)
        F = gr.to_modes(gr.per(G + g, Gt + gt) - p0)
        r4 = np.r_[F[4] + mu * f, coef[4] @ phi - eps]
        size = max(np.max(np.abs(F[j])) for j in gr.modes if j != 4)
        size = max(size, np.max(np.abs(r4)))
        if verbose:
            print("     it", it, "residual %.2e" % size, "mu %.3e" % mu)
        if size < tol or (it > 8 and size > 0.7 * last):
            break
        last = size
        d = lin[4] @ r4
        coef[4] = coef[4] - d[:-1]
        mu -= d[-1]
        for j in gr.modes:
            if j != 4:
                coef[j] = coef[j] - lin[j] @ F[j]
    return coef, mu, size


def lowest(gr, a):
    """smallest singular direction of the mode 4 block"""
    M = gr.linear(a)
    W = np.sqrt(gr.wu)[:, None]
    U, S, Vt = np.linalg.svd(W * M[4])
    return M, S, Vt[-1], U[:, S.size - 1] / np.sqrt(gr.wu)


def find_pair(nb, nu, nt, nbeta, J, eps, a0=0.1555, verbose=True):
    modes = list(range(0, J + 1, 4))
    gr = Grid(modes, nb, nu, nt, nbeta)
    # locate the singular parameter of the mode 4 block (sign change of the bordered multiplier)
    M, S, phi, f = lowest(gr, a0)

    def mult(a):
        L = gr.linear(a)[4]
        A = np.block([[L, f[:, None]], [phi[None, :], np.zeros((1, 1))]])
        return np.linalg.lstsq(A, np.r_[np.zeros(gr.cu.size), 1.0], rcond=None)[0][-1]
    a1, a2 = a0 - 0.002, a0 + 0.002
    m1, m2 = mult(a1), mult(a2)
    for _ in range(12):
        a3 = a2 - m2 * (a2 - a1) / (m2 - m1)
        a1, m1, a2, m2 = a2, m2, a3, mult(a3)
        if abs(a2 - a1) < 1e-13:
            break
    astar = a2
    M, S, phi, f = lowest(gr, astar)
    if verbose:
        print(f" nb={nb} nu={nu} nt={nt} J={J}: singular parameter a* = {astar:.10f}, multipliers at a*-+0.002: "
              f"{mult(astar - .002):+.3e} {mult(astar + .002):+.3e}, two smallest singular values {S[-1]:.1e} {S[-2]:.1e}")
    lin = {}
    for j in modes:
        if j == 4:
            A = np.block([[M[4], f[:, None]], [phi[None, :], np.zeros((1, 1))]])
            lin[4] = np.linalg.pinv(A)
        else:
            lin[j] = np.linalg.pinv(M[j])
    a, b = astar, astar + 1.5e-4
    ca, ma, _ = solve(gr, a, eps, phi, f, lin)
    cb, mb, _ = solve(gr, b, eps, phi, f, lin, {j: v.copy() for j, v in ca.items()})
    for _ in range(10):
        c = b - mb * (b - a) / (mb - ma)
        cc, mc, res = solve(gr, c, eps, phi, f, lin, {j: v.copy() for j, v in cb.items()})
        a, ma, b, mb, cb = b, mb, c, mc, cc
        if abs(b - a) < 1e-14 or abs(mc) < 1e-16:
            break
    if verbose:
        print(f"   solution: a = {b:.10f}, mu = {mb:.1e}, residual on the grid {res:.1e}")
    return b, cb, modes


def verify(a, coef, modes, nb, nrand=60, nt=6000, seed=1, sign=1):
    """independent check: random normals u, full circle, nt nodes, no symmetries used"""
    rng = np.random.default_rng(seed)
    t = 2 * np.pi * np.arange(nt) / nt
    dmax, d1max, kmin, lo, hi, gm = 0, 0, np.inf, np.inf, 0, 0
    for i in range(nrand):
        u = rng.normal(size=3)
        if i % 5 == 0:
            u[2] *= 0.02
        if i % 5 == 1:
            u[:2] *= 0.05
        u /= np.linalg.norm(u)
        e1 = np.cross(u, [0.3, -0.5, 0.8]); e1 /= np.linalg.norm(e1)
        e2 = np.cross(u, e1)
        X = np.cos(t)[:, None] * e1 + np.sin(t)[:, None] * e2
        Xt = -np.sin(t)[:, None] * e1 + np.cos(t)[:, None] * e2
        rho = np.hypot(X[:, 0], X[:, 1])
        G, Gr, Gz = gauge_grad(rho, X[:, 2], a)
        Gt = Gr * (X[:, 0] * Xt[:, 0] + X[:, 1] * Xt[:, 1]) / np.where(rho > 0, rho, 1) + Gz * Xt[:, 2]
        q, qt = X[:, 0] + 1j * X[:, 1], Xt[:, 0] + 1j * Xt[:, 1]
        g, gt = np.zeros(nt), np.zeros(nt)
        for j in modes:
            H, dH = basis(j, nb, X[:, 2])
            h, dh = coef[j] @ H, coef[j] @ dH
            g += h * np.real(q ** j)
            gt += dh * Xt[:, 2] * np.real(q ** j) + (h * np.real(j * q ** (j - 1) * qt) if j else 0)
        per = lambda A, B: np.sum(np.sqrt(A * A + B * B) / A ** 2) * 2 * np.pi / nt
        p1, p2 = per(G, Gt), per(G + g, Gt + gt)
        dmax = max(dmax, abs(p1 - p2)); lo, hi = min(lo, p1), max(hi, p1); gm = max(gm, np.max(np.abs(g / G)))
        # only the first-order mode 4 part
        H, dH = basis(4, nb, X[:, 2])
        g4 = (coef[4] @ H) * np.real(q ** 4)
        g4t = (coef[4] @ dH) * Xt[:, 2] * np.real(q ** 4) + (coef[4] @ H) * np.real(4 * q ** 3 * qt)
        d1max = max(d1max, abs(per(G + g4, Gt + g4t) - p1))
        # convexity of the section of K_2: Gamma + Gamma'' > 0 along the circle (spectral second derivative)
        k = np.fft.fftfreq(nt, 1 / nt)
        S = G + g
        fh = np.fft.fft(S); fh[np.abs(k) > 700] = 0
        kmin = min(kmin, np.min(S + np.real(np.fft.ifft(-k * k * fh))))
    return dmax, d1max, gm, lo, hi, kmin


if __name__ == "__main__":
    eps = float(sys.argv[1]) if len(sys.argv) > 1 else 1e-3
    for nb, nu, nt, nbeta, J in ((24, 40, 300, 6, 16), (36, 56, 400, 7, 20), (50, 76, 520, 8, 24), (66, 100, 640, 9, 28)):
        a, coef, modes = find_pair(nb, nu, nt, nbeta, J, eps)
        d, d1, gm, lo, hi, kmin = verify(a, coef, modes, nb)
        print(f"   random normals: max |per K_2 - per K_1| = {d:.2e} (mode 4 part alone: {d1:.1e}); max |Gamma_2/Gamma_1 - 1| = "
              f"{gm:.3e}; perimeters in [{lo:.3f},{hi:.3f}]; min (Gamma+Gamma'') on sections of K_2 = {kmin:.3f}")
        print("   sizes of the modes:", " ".join(f"{j}:{np.linalg.norm(coef[j]):.1e}" for j in modes), flush=True)
