"""K = cube [-sqrt3, sqrt3]^n (isotropic).  f(u) = density of <X,u> at 0 = (1/pi) int_0^oo prod sinc(sqrt3 u_i s) ds,
a = log f, b = log of the support function of the body with radial function f.  Monte Carlo over u:
e = <b-a>, <|grad a|^2>/2, Var a, D = -log(|IK||(IK)^o|/kappa_n^2).
Evidence only: Theorem 2 predicts D <= C (log n)^2/n; for the cube n D should tend to a positive constant."""
import numpy as np
rng = np.random.default_rng(7)
DS = 0.03
S = np.arange(DS / 2, 12, DS)
r3 = np.sqrt(3)


def sinc(x):
    return np.where(np.abs(x) < 1e-4, 1 - x * x / 6, np.sin(x) / np.where(np.abs(x) < 1e-4, 1, x))


def dlog(x):                                       # sinc'(x)/sinc(x)
    y = np.where(np.abs(x) < 1e-3, 1, x)
    s = np.sin(y)
    return np.where(np.abs(x) < 1e-3, -x / 3, np.cos(y) / np.where(np.abs(s) < 1e-12, 1e-12, s) - 1 / y)


def fg(U):
    """log f and its tangential gradient at the rows of U"""
    X = r3 * U[:, :, None] * S
    P = np.prod(sinc(X), axis=1)
    f = P.sum(1) * DS / np.pi
    G = np.einsum('ms,mns->mn', P * S, dlog(X)) * r3 * DS / np.pi / f[:, None]
    G -= np.sum(G * U, 1)[:, None] * U
    return np.log(f), G


def run(n, m, batch):
    A, B, G2 = [], [], []
    for _ in range(m // batch):
        U = rng.normal(size=(batch, n))
        U /= np.linalg.norm(U, axis=1)[:, None]
        a, g = fg(U)
        V, gv = U.copy(), g
        for _ in range(8):                         # the normal at v is parallel to v - grad a(v): solve v - grad a(v) || u
            V = U / np.sum(U * V, 1)[:, None] + gv
            V /= np.linalg.norm(V, axis=1)[:, None]
            av, gv = fg(V)
        A.append(a)
        B.append(av + np.log(np.sum(U * V, 1)))
        G2.append(np.sum(g * g, 1))
    a, b, g2 = map(np.concatenate, (A, B, G2))
    e = np.mean(b - a)
    D = n * e - n * n / 2 * (np.var(a) + np.var(b))
    Dex = -np.log(np.mean(np.exp(n * (a - a.mean())))) - np.log(np.mean(np.exp(-n * (b - a.mean()))))
    return e, np.mean(g2) / 2, np.var(a), D, Dex, np.min(b - a)


if __name__ == "__main__":
    for n, m, batch in ((10, 6000, 200), (20, 6000, 200), (40, 4000, 100), (80, 2400, 50), (160, 1200, 25)):
        e, g, va, D, Dex, mn = run(n, m, batch)
        print(f"n={n:4d}: n^2 e = {n*n*e:.4f}, n^2 <|grad a|^2>/2 = {n*n*g:.4f}, n^3 Var a = {n**3*va:.4f}, "
              f"n D = {n*D:.4f} (direct exponentials {n*Dex:.4f}), min(b-a) = {mn:.1e}", flush=True)
