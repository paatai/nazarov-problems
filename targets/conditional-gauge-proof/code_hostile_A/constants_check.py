"""Small constant checks for constructor A.

(1) 3G constant in R^n (2.1): sup over x,y,z of [G(x,z)G(z,y)/G(x,y)] / [G(x,z)+G(z,y)] = 2^{n-3}, at the midpoint.
(2) Section 4 'Variant': sup over z,z' in B(0,r), w in dB(0,2r) of K(z,w)/K(z',w) (Poisson kernel of B(0,2r)) = 3^n.
"""
import numpy as np

rng = np.random.default_rng(3)


def ratio3G(x, y, z, n):
    a, b, c = np.linalg.norm(x - z, axis=-1), np.linalg.norm(z - y, axis=-1), np.linalg.norm(x - y, axis=-1)
    lhs = c ** (n - 2) / (a ** (n - 2) * b ** (n - 2))
    rhs = a ** (2 - n) + b ** (2 - n)
    return lhs / rhs


for n in [3, 4, 5, 6]:
    N = 400000
    x, y, z = (rng.normal(size=(N, n)) for _ in range(3))
    r = ratio3G(x, y, z, n)
    xm, ym = np.zeros(n), np.eye(n)[0]
    zm = (xm + ym) / 2
    print(f"n={n}: random max {r.max():.6f}, midpoint {ratio3G(xm, ym, zm, n):.6f}, 2^(n-3) = {2.0**(n-3):.6f}")


def poisson(z, w, R, n):
    return (R * R - np.sum(z * z, -1)) / (R * np.linalg.norm(z - w, axis=-1) ** n)


for n in [2, 3, 4]:
    R = 2.0
    N = 400000
    u = rng.normal(size=(N, n)); u /= np.linalg.norm(u, axis=1, keepdims=True)
    w = R * u
    def inball(N):
        v = rng.normal(size=(N, n)); v /= np.linalg.norm(v, axis=1, keepdims=True)
        return v * rng.uniform(size=(N, 1)) ** (1 / n)
    z, zp = inball(N), inball(N)
    best = (poisson(z, w, R, n) / poisson(zp, w, R, n)).max()
    e = np.eye(n)[0]
    exact = poisson(e, R * e, R, n) / poisson(-e, R * e, R, n)
    print(f"n={n}: random max ratio {best:.4f}, at z=e,z'=-e,w=2e: {exact:.4f}, 3^n = {3**n}, (4/3)3^n = {4/3*3**n:.4f}")
