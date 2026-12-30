# Curated by Paata Ivanisvili
# Numerical check of two exact identities of the paper:
#   (4.5)  (k-1) int chi |F_perp|^2 = int ((T - T_{b,e}) grad chi).(y + k h e),
#   (9.1)  the identity with the Weiss energy.
# Test functions: random harmonic polynomials of degree 3 (d = 3, 4), and u = |x.a - b| (d = 3), where the measure is not zero.
import numpy as np
from itertools import product
rng = np.random.default_rng(7)

def harmonic(d):
    """list of functions x -> (value, gradient); x has the shape (n, d)"""
    L = []
    def lin(i):
        def f(x):
            g = np.zeros_like(x); g[:, i] = 1; return x[:, i].copy(), g
        return f
    def xy(i, j):
        def f(x):
            g = np.zeros_like(x); g[:, i] = x[:, j]; g[:, j] = x[:, i]; return x[:, i]*x[:, j], g
        return f
    def sq(i, j):
        def f(x):
            g = np.zeros_like(x); g[:, i] = 2*x[:, i]; g[:, j] = -2*x[:, j]; return x[:, i]**2 - x[:, j]**2, g
        return f
    def cub(i, j):
        def f(x):
            g = np.zeros_like(x); g[:, i] = 3*x[:, i]**2 - 3*x[:, j]**2; g[:, j] = -6*x[:, i]*x[:, j]
            return x[:, i]**3 - 3*x[:, i]*x[:, j]**2, g
        return f
    for i in range(d):
        L.append(lin(i))
        for j in range(d):
            if i < j: L += [xy(i, j), sq(i, j)]
            if i != j: L.append(cub(i, j))
    c = rng.normal(size=len(L))
    def u(x):
        v = 0; g = 0
        for ck, f in zip(c, L):
            a, b = f(x); v = v + ck*a; g = g + ck*b
        return v, g
    return u

def unit(d):
    e = rng.normal(size=d); return e/np.linalg.norm(e)

def check45(d):
    k = d - 1; u = harmonic(d); e = unit(d); b = rng.uniform(.5, 1); z = rng.normal(size=d)*.3; c = rng.normal(size=d)*.3
    n, w = np.polynomial.hermite.hermgauss(8)
    X = np.array(list(product(n, repeat=d))) + c; W = np.array([np.prod(p) for p in product(w, repeat=d)])
    _, F = u(X); Fe = F @ e; Fp = F - np.outer(Fe, e); gradchi = -2*(X - c)
    h = (X - z) @ e; Y = (X - z) - np.outer(h, e); Z = Y + k*np.outer(h, e)
    Tg = F*np.sum(F*gradchi, 1)[:, None] - .5*np.sum(F*F, 1)[:, None]*gradchi
    Tb = b*b*(np.outer(gradchi @ e, e) - .5*gradchi)
    return (k - 1)*np.sum(W*np.sum(Fp**2, 1)), np.sum(W*np.sum((Tg - Tb)*Z, 1))

def sphere(cuts=()):
    """nodes and weights on S^2, polar axis e_3, split at the given values of cos(theta)"""
    g, w = np.polynomial.legendre.leggauss(24); c = [-1.] + sorted(cuts) + [1.]
    s = np.concatenate([(q - p)/2*g + (q + p)/2 for p, q in zip(c, c[1:])]); ws = np.concatenate([(q - p)/2*w for p, q in zip(c, c[1:])])
    ph = 2*np.pi*np.arange(48)/48
    N = np.array([[np.sqrt(1 - t*t)*np.cos(f), np.sqrt(1 - t*t)*np.sin(f), t] for t in s for f in ph])
    return N, np.repeat(ws, 48)*2*np.pi/48

def right_minus_left(u, z, r, e, M, ball2, ballp, cuts=()):
    """right side minus left side of (9.1), and the size of the right side"""
    N, w = sphere(cuts); w = w*r*r; X = z + r*N
    v, F = u(X); v0 = u(z[None])[0][0]; ut = v - v0; Fe = F @ e; Fp = F - np.outer(Fe, e); h = (X - z) @ e; psi = ut - h*Fe; ne = N @ e
    W = r**-3*ball2 - r**-4*np.sum(w*ut**2)
    R = np.sum(w*(r*ne**2*np.sum(Fp**2, 1) + 2*psi*np.sum(Fp*N, 1)))
    return R - (2*ballp + 2*M + r**3*W + np.sum(w*psi**2)/r), R

for d in (3, 4):
    for _ in range(3):
        a, b = check45(d); print("(4.5) d=%d  left %.10f  right %.10f" % (d, a, b)); assert abs(a - b) < 1e-9*(1 + abs(a))

g, w = np.polynomial.legendre.leggauss(12)
for _ in range(3):
    u = harmonic(3); z = rng.normal(size=3)*.4; r = rng.uniform(.5, 1.5); e = unit(3); N, ws = sphere(); b2 = bp = 0
    for t, wt in zip((g + 1)*r/2, w*r/2):
        _, F = u(z + t*N); Fp = F - np.outer(F @ e, e); b2 += wt*t*t*np.sum(ws*np.sum(F*F, 1)); bp += wt*t*t*np.sum(ws*np.sum(Fp*Fp, 1))
    D, R = right_minus_left(u, z, r, e, 0., b2, bp); print("(9.1) harmonic      right side %.8f  difference %.1e" % (R, D)); assert abs(D) < 1e-8*(1 + abs(R))

for _ in range(4):
    # u = |x_3 - b|; the ball B(z,r) meets the plane; M = int (u - u(z)) d(Delta u) = -2 u(z) * area(plane in the ball)
    b = rng.normal(); r = rng.uniform(.5, 1.5); s = rng.uniform(-.9, .9)*r; z = np.array([rng.normal(), rng.normal(), b - s]); e = unit(3)
    def u(x, b=b):
        G = np.zeros_like(x); G[:, 2] = np.sign(x[:, 2] - b); return np.abs(x[:, 2] - b), G
    vol = 4*np.pi*r**3/3; M = -2*abs(s)*np.pi*(r*r - s*s)
    D, R = right_minus_left(u, z, r, e, M, vol, vol*(1 - e[2]**2), cuts=(s/r,)); print("(9.1) u = |x_3 - b|  right side %.8f  difference %.1e" % (R, D)); assert abs(D) < 1e-9*(1 + abs(R))
print("all checks passed")
