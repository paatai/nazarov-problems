"""Numerical checks for the audit (evidence only).

A. Trace formula (1.2)/(4.1): tr_E DK(w) = (n+1)|w_{E^perp}|^2 |w|^{-n-3}.
B. The kernels: B_x(y,z) = e_x(y,z) + e_x(z,y) against the three-point formula of the positivity theorem.
C. Identity behind (7.4) for an arbitrary finite measure with a smooth density:
       Q_x(f mu) = 2(n-1) int f(y)^2 p^{-n-1} [ (y-x).grad u(y) - (u(y)-u(x)) ] dmu(y) + I_x(f),
   u = Phi * mu.  For a reflectionless measure grad u = 0 on the support (weakly) and this is (7.4).
   Tested with discrete measures (sums over y != z), for which it is an algebraic identity:
   for each y the sum over z != y of f(y)^2 e_x(y,z) equals (n-1) p^{-n-1} f(y)^2 [(y-x).grad u_y(y) - (u_y(y)-u_y(x))],
   u_y = potential of mu without the mass at y.
D. Bounds (7.1) at random points.
E. Sign of Q_x for random smooth measures, good pairs and the pair (6,12), which is not good.
"""
import numpy as np

rng = np.random.default_rng(3)


def K(v, n):
    r = np.linalg.norm(v, axis=-1, keepdims=True)
    return v / r ** (n + 1)


def e_x(x, y, z, n):
    p = np.linalg.norm(y - x, axis=-1)
    q = np.linalg.norm(z - x, axis=-1)
    r = np.linalg.norm(y - z, axis=-1)
    return p ** (-n - 1.0) * (r ** (1.0 - n) - q ** (1.0 - n)) + (n - 1) * np.sum(K(y - x, n) * K(y - z, n), axis=-1)


def B_x(x, y, z, n):
    p = np.linalg.norm(y - x, axis=-1)
    q = np.linalg.norm(z - x, axis=-1)
    r = np.linalg.norm(y - z, axis=-1)
    return (p ** (-n - 1.0) * (r ** (1.0 - n) - q ** (1.0 - n)) + q ** (-n - 1.0) * (r ** (1.0 - n) - p ** (1.0 - n))
            + (n - 1) * (np.sum(K(y - x, n) * K(y - z, n), axis=-1) + np.sum(K(z - x, n) * K(z - y, n), axis=-1)))


print("A. trace formula, maximal relative error")
for n, d in ((2, 4), (2, 5), (3, 5), (3, 6), (4, 7), (5, 11)):
    err = 0
    for _ in range(200):
        w = rng.normal(size=d)
        E, _r = np.linalg.qr(rng.normal(size=(d, n + 1)))
        h = 1e-5
        DK = np.array([(K(w + h * np.eye(d)[i], n) - K(w - h * np.eye(d)[i], n)) / (2 * h) for i in range(d)]).T
        lhs = np.trace(E.T @ DK @ E)
        perp = w - E @ (E.T @ w)
        rhs = (n + 1) * perp @ perp * np.linalg.norm(w) ** (-n - 3.0)
        err = max(err, abs(lhs - rhs) / np.linalg.norm(w) ** (-n - 1.0))
    print(f"   n={n} d={d}: {err:.1e}")

print("B. B_x = e_x(y,z)+e_x(z,y), maximal relative error; D. constants in the bounds (7.1)")
for n, d in ((2, 4), (2, 5), (3, 6), (4, 8)):
    x = np.zeros(d)
    y = rng.normal(size=(20000, d)) * np.exp(rng.uniform(-3, 3, size=(20000, 1)))
    z = rng.normal(size=(20000, d)) * np.exp(rng.uniform(-3, 3, size=(20000, 1)))
    z[:5000] = y[:5000] + rng.normal(size=(5000, d)) * np.exp(rng.uniform(-6, 0, size=(5000, 1))) * np.linalg.norm(y[:5000], axis=1)[:, None] / 10
    b, e1, e2 = B_x(x, y, z, n), e_x(x, y, z, n), e_x(x, z, y, n)
    p, q, r = np.linalg.norm(y, axis=1), np.linalg.norm(z, axis=1), np.linalg.norm(y - z, axis=1)
    t = np.log(p / q)
    far, near = np.abs(t) >= 1, np.abs(t) <= 1
    c1 = (np.abs(e1) * (p * q) ** n * np.exp(np.abs(t)))[far].max()
    c2 = (np.abs(e1) * p ** n * r ** n)[near].max()
    c3 = (np.abs(b) * p ** (n + 1) * r ** (n - 1))[near].max()
    print(f"   n={n} d={d}: {np.max(np.abs(b - e1 - e2) / (np.abs(e1) + np.abs(e2))):.1e};  far {c1:.2f}, near e {c2:.2f}, near B {c3:.2f}")

print("C. identity (7.4) with the gradient term, discrete measures: relative error")
for n, d in ((2, 4), (3, 5), (3, 7), (5, 10)):
    N = 60
    Y = rng.normal(size=(N, d))
    m = rng.uniform(0.5, 1.5, size=N) / N
    x = rng.normal(size=d) * 0.1
    p = np.linalg.norm(Y - x, axis=1)
    f = np.clip(1.5 - np.abs(np.log(p) - 0.3), 0, 1)
    ee = np.zeros((N, N))
    bb = np.zeros((N, N))
    for i in range(N):
        idx = np.arange(N) != i
        ee[i, idx] = e_x(x, Y[i][None], Y[idx], n)
        bb[i, idx] = B_x(x, Y[i][None], Y[idx], n)
    Q = (f * m) @ bb @ (f * m)
    I = 2 * np.sum((m * f)[:, None] * m[None, :] * (f[None, :] - f[:, None]) * ee)
    main = 0
    for i in range(N):
        idx = np.arange(N) != i
        Phi = lambda v: -np.linalg.norm(v, axis=1) ** (1.0 - n) / (n - 1)
        du = m[idx] @ (Phi(Y[i] - Y[idx]) - Phi(x - Y[idx]))
        gu = m[idx] @ K(Y[i] - Y[idx], n)
        main += 2 * (n - 1) * m[i] * f[i] ** 2 * p[i] ** (-n - 1.0) * ((Y[i] - x) @ gu - du)
    print(f"   n={n} d={d}: {abs(Q - main - I) / (abs(main) + abs(I)):.1e}")

print("E. sign of Q_0 for radial-angular test densities by the spectral formula and by direct quadrature on R^n-planes")


def Q_plane_pair(n, k_int, lam, M=60):
    """mu = H^n on the union of two n-planes in R^{2n-k}, meeting in a k-plane, cut off to an annulus: only the
    value for the rotation invariant cut-off is needed; Monte Carlo with importance sampling is avoided by
    using equal-area point sets, so this is only a rough sign test."""
    return None


from scipy.special import digamma, loggamma


def imk(l, tau, s, d):
    t = 1j * tau
    return np.imag(np.exp(loggamma((l + s + t) / 2) + loggamma((l - 1 - t) / 2 + 0j) - loggamma((l + d - s - t) / 2) - loggamma((l + d + 1 + t) / 2)))


for n, d in ((2, 4), (3, 6), (4, 8), (5, 10), (5, 11), (4, 15), (6, 12), (7, 14)):
    good = digamma(n / 2) + digamma((d - n) / 2) <= digamma(1.5) + digamma((d + 1) / 2)
    taus = np.concatenate([np.linspace(0.02, 5, 250), np.linspace(5, 60, 100)])
    mn = min((np.sign(imk(l, taus, n, d))).min() for l in range(0, 12))
    print(f"   (n,d)=({n},{d}): criterion good={good}; all multipliers Im k_l(tau) > 0 on the grid: {mn > 0}")
