"""K = cube [-sqrt3, sqrt3]^n (isotropic).  f(u) = density of <X,u> at 0 = (1/pi) int_0^oo prod sinc(sqrt3 u_i s) ds, a = log f, b = log of the support function of the body with radial function f.
Monte Carlo over u: e = <b-a>, <|grad a|^2>/2, Var a, D = -log(|IK||(IK)^o|/kappa_n^2), eta = <(Lap a)^2> (from the degree 4 part, leading order).
Evidence only: Theorem 2 predicts D <= C (log n)^2/n; for the cube n D should tend to a positive constant."""
import numpy as np
rng = np.random.default_rng(7)
S = np.arange(0.01, 14, 0.02); DS = 0.02
r3 = np.sqrt(3)


def sinc(x): return np.where(np.abs(x) < 1e-4, 1 - x * x / 6, np.sin(x) / np.where(np.abs(x) < 1e-4, 1, x))
def dlog(x):                                                    # sinc'(x)/sinc(x)
    y = np.where(np.abs(x) < 1e-3, 1, x)
    return np.where(np.abs(x) < 1e-3, -x / 3, np.cos(y) / np.where(np.abs(np.sin(y)) < 1e-12, 1e-12, np.sin(y)) - 1 / y)


def fg(U):
    """f and the tangential gradient of log f at the rows of U"""
    X = r3 * U[:, :, None] * S                                 # (m, n, s)
    P = np.prod(sinc(X), axis=1)                               # (m, s)
    f = P.sum(1) * DS / np.pi
    G = np.einsum('ms,mns->mn', P * S, dlog(X)) * r3 * DS / np.pi
    G = G / f[:, None]
    G -= np.sum(G * U, 1)[:, None] * U
    return np.log(f), G


def run(n, m, batch=200):
    A, B, G2 = [], [], []
    for _ in range(m // batch):
        U = rng.normal(size=(batch, n)); U /= np.linalg.norm(U, axis=1)[:, None]
        a, g = fg(U)
        V = U.copy(); gv = g
        for _ in range(12):                                    # normal at v is v - grad a(v): solve v - grad a(v) || u
            V = U / np.sum(U * V, 1)[:, None] + gv; V /= np.linalg.norm(V, axis=1)[:, None]
            av, gv = fg(V)
        A.append(a); B.append(av + np.log(np.sum(U * V, 1))); G2.append(np.sum(g * g, 1))
    a, b, g2 = map(np.concatenate, (A, B, G2))
    e = np.mean(b - a)
    D = n * e - n * n / 2 * (np.var(a) + np.var(b))
    Dex = -np.log(np.mean(np.exp(n * (a - a.mean())))) - np.log(np.mean(np.exp(-n * (b - a.mean()))))
    return e, np.mean(g2) / 2, np.var(a), D, Dex, np.min(b - a)


for n, m in ((10, 8000), (20, 8000), (40, 6000), (80, 4000), (160, 2000)):
    e, g, va, D, Dex, mn = run(n, m)
    print(f"n={n:4d}: n^2 e = {n*n*e:.4f}, n^2 <|grad a|^2>/2 = {n*n*g:.4f}, n^3 Var a = {n**3*va:.4f}, n D = {n*D:.4f} (direct exponentials {n*Dex:.4f}), min(b-a) = {mn:.1e}")
