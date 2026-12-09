"""Numerical check of constructor A, Theorem 3.1 (k = 1 and k = 2), n = 3, G = 1/(4 pi r).

q = 1_{B(0,1)}, pole y = 2 e1, I(w) = y + (w-y)/|w-y|^2, q*(w) = |w-y|^-4 q(I(w)) = |w-y|^-4 1_{B(4/3 e1, 1/3)}(w).
k = 1:  G_2(x,y)/G(x,y)  vs  G q*(x*).
k = 2:  G_3(x,y)/G(x,y) = int int G(x,z1) q(z1) G(z1,z2) q(z2) G(z2,y) / G(x,y)  vs  int int G(x*,w1) q*(w1) G(w1,w2) q*(w2),
estimated by Monte Carlo with the same number of samples (independent estimates).
"""
import numpy as np

rng = np.random.default_rng(7)
y = np.array([2.0, 0, 0])


def G(a, b):
    return 1.0 / (4 * np.pi * np.linalg.norm(a - b, axis=-1))


def I(w):
    d = w - y
    return y + d / np.sum(d * d, axis=-1, keepdims=True)


def unif_ball(c, r, N):
    v = rng.normal(size=(N, 3))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    rad = r * rng.uniform(size=(N, 1)) ** (1 / 3)
    return c + rad * v


def gauss_ball(c, r, n=40):
    gr, wr = np.polynomial.legendre.leggauss(n)
    gt, wt = np.polynomial.legendre.leggauss(n)
    rr = r * (gr + 1) / 2
    wr = wr * r / 2
    ph = 2 * np.pi * (np.arange(n) + 0.5) / n
    R, CT, PH = np.meshgrid(rr, gt, ph, indexing="ij")
    W = (wr[:, None, None] * R ** 2) * wt[None, :, None] * (2 * np.pi / n)
    ST = np.sqrt(1 - CT ** 2)
    P = np.stack([R * ST * np.cos(PH), R * ST * np.sin(PH), R * CT], -1) + c
    return P.reshape(-1, 3), W.reshape(-1)


if __name__ == "__main__":
    x = np.array([-2.0, 0, 0])
    xs = I(x[None, :])[0]
    cstar, rstar = np.array([4 / 3, 0, 0]), 1 / 3
    # sanity: I maps B(0,1) onto B(4/3 e1, 1/3)
    pts = unif_ball(np.zeros(3), 1.0, 20000)
    print("max |I(z)-c*| over B(0,1) samples:", np.max(np.linalg.norm(I(pts) - cstar, axis=1)), "(should be <= 1/3)")
    # k = 1, deterministic quadrature
    P, W = gauss_ball(np.zeros(3), 1.0)
    lhs1 = np.sum(W * G(x, P) * G(P, y)) / G(x, y)
    Ps, Ws = gauss_ball(cstar, rstar)
    rhs1 = np.sum(Ws * G(xs, Ps) * np.linalg.norm(Ps - y, axis=1) ** -4)
    print(f"k=1: G2/G = {lhs1:.10f}   Gq*(x*) = {rhs1:.10f}   (closed form R(2)/2 = {0.6364760900080606/2:.10f})")
    # k = 2, Monte Carlo (independent samples on each side)
    N = 2_000_000
    vol1, vol2 = 4 * np.pi / 3, 4 * np.pi / 3 * rstar ** 3
    z1, z2 = unif_ball(np.zeros(3), 1, N), unif_ball(np.zeros(3), 1, N)
    f = G(x, z1) * G(z1, z2) * G(z2, y) / G(x, y) * vol1 ** 2
    w1, w2 = unif_ball(cstar, rstar, N), unif_ball(cstar, rstar, N)
    g = G(xs, w1) * np.linalg.norm(w1 - y, axis=1) ** -4 * G(w1, w2) * np.linalg.norm(w2 - y, axis=1) ** -4 * vol2 ** 2
    print(f"k=2: G3/G = {f.mean():.6f} +- {f.std()/np.sqrt(N):.6f}   Kelvin side = {g.mean():.6f} +- {g.std()/np.sqrt(N):.6f}")
