"""Balls in R^3 cut by planes <x,v> = +-cos(t0), disjoint caps: closed formulas for rho, h and A.
Recomputes numbers of Sections 9.2 and 9.3 of constructor_A2.md; own code of the audit."""
import numpy as np
g = (1 + 5 ** .5) / 2
ICO = np.array([[0, 1, g], [0, -1, g], [1, g, 0], [-1, g, 0], [g, 0, 1], [g, 0, -1]], float)       # 6 axes, 12 planes
OCT = np.eye(3)                                                                                    # 6 planes
CUB = np.array([[1, 1, 1], [1, 1, -1], [1, -1, 1], [-1, 1, 1]], float)                             # 8 planes
un = lambda X: X / np.linalg.norm(X, axis=-1, keepdims=True)


def fields(ax, t0):
    c0 = np.cos(t0)

    def phi(w):
        c = np.abs(w @ ax.T).max(-1)
        return np.where(c > c0, np.log(c0) - np.log(np.maximum(c, 1e-9)), 0.0)

    def psi(u):
        b = np.arccos(np.minimum(np.abs(u @ ax.T).max(-1), 1.0))
        return np.where(b < t0, np.log(np.cos(t0 - b)), 0.0)

    def a(u):
        cb = np.sqrt(np.maximum(1 - (u @ ax.T) ** 2, 0))          # cos of the distance of v to the great circle
        hit = cb > c0
        q = np.where(hit, c0 / np.maximum(cb, 1e-9), 1.0)
        s0 = np.arccos(q)
        return np.log(1 - np.sum(np.where(hit, 2 * (s0 - q ** 2 * np.tan(s0)) / np.pi, 0.0), -1))
    return phi, psi, a


def sphere(N, M):
    z, w = np.polynomial.legendre.leggauss(N)
    f = 2 * np.pi * (np.arange(M) + .5) / M
    Z, F = np.meshgrid(z, f, indexing='ij')
    r = np.sqrt(1 - Z ** 2)
    return np.stack([r * np.cos(F), r * np.sin(F), Z], -1).reshape(-1, 3), np.repeat(w / 2 / M, M)


def support(a, U, rad=0.5):
    """sup_w a(w) + log<w,u> by a local grid search, refined 9 times"""
    e = np.where(np.abs(U[:, :1]) < .6, np.array([[1., 0, 0]]), np.array([[0, 1., 0]]))
    p = un(np.cross(U, e)); q = np.cross(U, p)
    x = np.zeros(len(U)); y = np.zeros(len(U)); best = np.full(len(U), -9.)
    gx, gy = [v.ravel() for v in np.meshgrid(np.linspace(-1, 1, 13), np.linspace(-1, 1, 13))]
    for _ in range(9):
        X = x[:, None] + rad * gx; Y = y[:, None] + rad * gy
        W = un(U[:, None] + X[..., None] * p[:, None] + Y[..., None] * q[:, None])
        val = a(W.reshape(-1, 3)).reshape(X.shape) + np.log(np.sum(W * U[:, None], -1))
        i = val.argmax(1); r = np.arange(len(U))
        x, y = X[r, i], Y[r, i]; best = np.maximum(best, val[r, i]); rad *= 0.3
    return best


# rotate the axes: product quadrature with generic position
Rm = np.linalg.qr(np.random.default_rng(1).normal(size=(3, 3)))[0]
W, w = sphere(240, 480)
U, wu = sphere(44, 88)
half = U[:, 2] > 0
U, wu = U[half], wu[half] * 2
for name, ax, deg in (("12 planes", ICO, 24.0), ("12 planes", ICO, 28.0), ("8 planes", CUB, 35.2), ("6 planes", OCT, 40.0), ("6 planes", OCT, 44.9)):
    ax = un(ax) @ Rm
    phi, psi, a = fields(ax, np.radians(deg))
    f, h, A = phi(W), psi(W), a(W)
    E = lambda x: w @ x
    cov = lambda x, y: E(x * y) - E(x) * E(y)
    DK = -np.log(E(np.exp(3 * f))) - np.log(E(np.exp(-3 * h)))
    b = support(a, U)
    DI = -np.log(E(np.exp(3 * A))) - np.log(wu @ np.exp(-3 * b))
    d = 1e-5                                           # gradients by differences in two orthogonal directions
    def grad2(F):
        e = np.where(np.abs(W[:, :1]) < .6, np.array([[1., 0, 0]]), np.array([[0, 1., 0]]))
        p = un(np.cross(W, e)); q = np.cross(W, p)
        return E(((F(un(W + d * p)) - F(un(W - d * p))) / (2 * d)) ** 2 + ((F(un(W + d * q)) - F(un(W - d * q))) / (2 * d)) ** 2)
    print(f"{name} at {deg:4.1f} deg: d_BM<= {1/np.cos(np.radians(deg)):.4f}  D(K)={DK:.5f} D(IK)={DI:.5f} quotient {DI/DK:.3f} | Cov(phi,psi+a)/Var(phi) = {cov(f,h+A)/cov(f,f):+.3f}"
          f"  sd(psi+a)/sd(phi) = {np.sqrt(cov(h+A,h+A)/cov(f,f)):.3f}  |grad a|^2/|grad psi|^2 = {grad2(a)/grad2(psi):.3f}  e(IK)/e(K) = {(wu@b-E(A))/E(h-f):.3f}")
