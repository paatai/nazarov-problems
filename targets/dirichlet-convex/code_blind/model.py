"""Random-phase model for rho(a,b), normalized b=1, a=t (evidence only).

g(eta) = sqrt(t^2 eta1^2 + eta2^2)
J(t)   = int_Q g^{-3/2}
A2(t)  = int_Q (sum_m g(xi+m)^{-3})^{1/2}
N0(t)  = int_Q E| sum_m g(xi+m)^{-3/2} cos(theta_m) |
rho(t) = N0 / ((2/pi) J)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np
from scipy import integrate, special

def J_exact(t):
    A, B = t / 2.0, 0.5
    ph = np.arctan(B / A)
    f1 = lambda p: (A / np.cos(p)) ** 0.5
    f2 = lambda p: (B / np.sin(p)) ** 0.5
    i1 = integrate.quad(f1, 0, ph, epsabs=1e-13, epsrel=1e-13)[0]
    i2 = integrate.quad(f2, ph, np.pi / 2, epsabs=1e-13, epsrel=1e-13, limit=200)[0]
    return (4.0 / t) * 2.0 * (i1 + i2)

def colsum(u, y, nmax=60, mdirect=400):
    """P(u,y) = sum_{m in Z} (u^2 + (y+m)^2)^{-3/2}, vectorized, u>0."""
    u = np.asarray(u, float); y = np.asarray(y, float)
    u, y = np.broadcast_arrays(u, y)
    out = np.empty(u.shape)
    big = u >= 0.35
    if big.any():
        ub, yb = u[big], y[big]
        s = 2.0 / ub ** 2
        for n in range(1, nmax + 1):
            s = s + (8 * np.pi * n / ub) * special.k1(2 * np.pi * n * ub) * np.cos(2 * np.pi * n * yb)
        out[big] = s
    sm = ~big
    if sm.any():
        us, ys = u[sm], y[sm]
        m = np.arange(-mdirect, mdirect + 1)
        s = np.zeros(us.shape)
        for mm in m:
            s += (us ** 2 + (ys + mm) ** 2) ** -1.5
        # tail |m|>mdirect: approx integral
        M = mdirect + 0.5
        s += 2 * (1.0 / us ** 2) * (1 - M / np.sqrt(us ** 2 + M ** 2))
        out[sm] = s
    return out

def Gsum(t, x1, x2, M1=400):
    """G = sum_{m in Z^2} g(xi+m)^{-3} with g = sqrt(t^2 e1^2 + e2^2)."""
    G = np.zeros(np.broadcast(x1, x2).shape)
    for m1 in range(-M1, M1 + 1):
        u = t * np.abs(x1 + m1)
        if m1 == 0:
            G = G + colsum(np.maximum(u, 1e-300), x2)
        else:
            if abs(m1) < 6:
                G = G + colsum(u, x2)
            else:
                G = G + 2.0 / u ** 2
    # tail |m1|>M1 : sum 2/(t^2 (m1+x1)^2) approx 2*2/(t^2 M1)
    G = G + 4.0 / (t ** 2 * (M1 + 0.5))
    return G

def gl_panels(edges, n):
    xg, wg = np.polynomial.legendre.leggauss(n)
    X, W = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        X.append(0.5 * (b - a) * xg + 0.5 * (a + b)); W.append(0.5 * (b - a) * wg)
    return np.concatenate(X), np.concatenate(W)

def grids(t, n=12):
    e1 = [0.0]
    x = 1.0 / (4 * t)
    while x < 0.5:
        e1.append(x); x *= 2
    e1.append(0.5)
    X1, W1 = gl_panels(np.array(e1), n)
    e2 = np.array([0, 1 / 64, 1 / 32, 1 / 16, 1 / 8, 1 / 4, 0.375, 0.5])
    X2, W2 = gl_panels(e2, n)
    return X1, W1, X2, W2

def A2(t, n=12):
    X1, W1, X2, W2 = grids(t, n)
    x1, x2 = np.meshgrid(X1, X2, indexing="ij")
    G = Gsum(t, x1, x2)
    g0 = (t ** 2 * x1 ** 2 + x2 ** 2)
    br = np.sqrt(G) - g0 ** -0.75   # bounded bracket
    I = 4 * np.einsum("i,j,ij->", W1, W2, br)
    return J_exact(t) + I

def N0(t, n=10, K2=40, nmc=4000, seed=1, fresh=False):
    """fresh=True draws independent phase samples for each xi1-row (errors then average out over rows)."""
    rng = np.random.default_rng(seed)
    X1, W1, X2, W2 = grids(t, n)
    J = J_exact(t)
    tot = 0.0
    th = rng.uniform(0, 2 * np.pi, size=(nmc, 3 * (2 * K2 + 1)))
    cth = np.cos(th)
    for i, x1 in enumerate(X1):
        if fresh:
            cth = np.cos(rng.uniform(0, 2 * np.pi, size=(nmc, 3 * (2 * K2 + 1))))
        x2 = X2
        G = Gsum(t, np.full_like(x2, x1), x2)
        cs = []
        for m1 in (-1, 0, 1):
            for m2 in range(-K2, K2 + 1):
                cs.append((t ** 2 * (x1 + m1) ** 2 + (x2 + m2) ** 2) ** -0.75)
        cs = np.array(cs)            # (nterms, n2)
        rest = np.maximum(G - np.sum(cs ** 2, axis=0), 0.0)
        sig = np.sqrt(0.5 * rest)    # std of remaining sum
        X = cth @ cs                 # (nmc, n2)
        # E|X + sig Z|
        s = np.maximum(sig, 1e-300)
        F = s * np.sqrt(2 / np.pi) * np.exp(-X ** 2 / (2 * s ** 2)) + X * special.erf(X / (s * np.sqrt(2)))
        EabsS = F.mean(axis=0)
        c0 = (t ** 2 * x1 ** 2 + x2 ** 2) ** -0.75
        br = EabsS - (2 / np.pi) * c0
        tot += W1[i] * np.dot(W2, br)
    I = 4 * tot
    return (2 / np.pi) * J + I

if __name__ == "__main__":
    import sys
    ts = [float(s) for s in sys.argv[1:]] or [1, 2, 4, 8, 16, 32, 64, 128, 256, 1024]
    c0 = special.gamma(0.5) * special.gamma(0.25) / special.gamma(0.75)
    print("c0 = B(1/2,1/4) =", c0, " 2sqrt2 c0 =", 2 * np.sqrt(2) * c0)
    print(f"{'t':>7} {'t*J':>9} {'t*A2':>9} {'rhoL(1/sqrt6)':>13} {'rhoU(1/sqrt2)':>13} {'rho_model':>10} {'0.0865log(t/2)':>14}")
    for t in ts:
        J = J_exact(t); a2 = A2(t)
        n0 = N0(t)
        den = (2 / np.pi) * J
        print(f"{t:7.1f} {t*J:9.4f} {t*a2:9.4f} {a2/np.sqrt(6)/den:13.4f} {a2/np.sqrt(2)/den:13.4f} {n0/den:10.4f} {0.08647*np.log(max(t/2,1)):14.4f}", flush=True)
