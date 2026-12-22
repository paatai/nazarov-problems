"""Numerical checks for the audit (evidence only, no proof uses them).

A. Trace formula (1.2)/(4.1): tr_E DK(w) = (n+1)|w_{E^perp}|^2 |w|^{-n-3}.
B. The kernels: B_x(y,z) = e_x(y,z) + e_x(z,y) against the three-point formula of the positivity theorem,
   and the constants in the bounds (7.1).
C. Identity (7.4).  For an arbitrary measure
       Q_x(f mu) = 2(n-1) int f(y)^2 p^{-n-1} [ (y-x).grad u(y) - (u(y)-u(x)) ] dmu(y) + I_x(f),   u = Phi * mu;
   for a reflectionless measure grad u = 0 on the support (weakly), and this is (7.4), with the sign used there.
   For discrete measures (sums over y != z, and u, grad u at y without the mass at y) it is an algebraic identity.
D. Lemma 8.2(a): h_0(omega) = (n-1)(u(omega) + A.omega) on a centred cone.  Test: mu = H^n on two orthogonal
   n-planes in R^{2n} (not reflectionless); by symmetry A = 0 and u(omega) = b, b = int_{R^n} (1+|y|^2)^{-(n+1)/2} dy.
E. Signs of the multipliers for good and other pairs, and a direct Monte Carlo test of Q_x(nu) >= 0 for
   measures on random surfaces (n = 2, d = 4, 5).
"""
import numpy as np
from scipy.integrate import quad
from scipy.special import digamma, gamma, loggamma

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
        perp = w - E @ (E.T @ w)
        rhs = (n + 1) * perp @ perp * np.linalg.norm(w) ** (-n - 3.0)
        err = max(err, abs(np.trace(E.T @ DK @ E) - rhs) / np.linalg.norm(w) ** (-n - 1.0))
    print(f"   n={n} d={d}: {err:.1e}")

print("B. B_x = e_x(y,z)+e_x(z,y), maximal relative error; constants in (7.1)")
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
    main = 0
    for i in range(N):
        idx = np.arange(N) != i
        ee[i, idx] = e_x(x, Y[i][None], Y[idx], n)
        bb[i, idx] = B_x(x, Y[i][None], Y[idx], n)
        Phi = lambda v: -np.linalg.norm(v, axis=1) ** (1.0 - n) / (n - 1)
        du = m[idx] @ (Phi(Y[i] - Y[idx]) - Phi(x - Y[idx]))
        gu = m[idx] @ K(Y[i] - Y[idx], n)
        main += 2 * (n - 1) * m[i] * f[i] ** 2 * p[i] ** (-n - 1.0) * ((Y[i] - x) @ gu - du)
    Q = (f * m) @ bb @ (f * m)
    I = 2 * np.sum((m * f)[:, None] * m[None, :] * (f[None, :] - f[:, None]) * ee)
    print(f"   n={n} d={d}: Q={Q:+.5f}, error {abs(Q - main - I) / (abs(main) + abs(I)):.1e}")

print("D. two orthogonal n-planes: h_0(omega) by quadrature against (n-1) b")
for n in (2, 3, 4, 6):
    area = 2 * np.pi ** (n / 2) / gamma(n / 2)
    b = area * quad(lambda s: s ** (n - 1) * (1 + s * s) ** (-(n + 1) / 2), 0, np.inf)[0]
    g = lambda q: np.log(q) * ((1 + q * q) ** ((1 - n) / 2) - q ** (1.0 - n) + (n - 1) * (1 + q * q) ** (-(n + 1) / 2)) * q ** (n - 1)
    h0 = area * (quad(g, 0, 1)[0] + quad(g, 1, 50, limit=200)[0] + quad(g, 50, np.inf, limit=200)[0])
    print(f"   n={n}: h_0={h0:.8f}  (n-1)b={(n - 1) * b:.8f}")

print("E. signs of Im k_l(tau), l < 12, on a grid")


def imk(l, tau, s, d):
    t = 1j * tau
    return np.imag(np.exp(loggamma((l + s + t) / 2) + loggamma((l - 1 - t) / 2 + 0j) - loggamma((l + d - s - t) / 2) - loggamma((l + d + 1 + t) / 2)))


for n, d in ((2, 4), (3, 6), (4, 8), (5, 10), (5, 11), (4, 15), (6, 12), (7, 14)):
    good = digamma(n / 2) + digamma((d - n) / 2) <= digamma(1.5) + digamma((d + 1) / 2)
    taus = np.concatenate([np.linspace(0.02, 5, 250), np.linspace(5, 60, 100)])
    pos = all((imk(l, taus, n, d) > 0).all() for l in range(12))
    print(f"   (n,d)=({n},{d}): criterion good={good}; all positive: {pos}")

print("   Monte Carlo: Q_x(nu), nu on a random surface, x at positive distance; mean and standard error of 12 batches")
n = 2
for d in (4, 5):
    for trial in range(6):
        A = rng.normal(size=(4, d)) * np.array([1, 1, 0.5, 0.5])[:, None]
        B = rng.normal(size=(4, d)) * np.array([1, 1, 0.5, 0.5])[:, None]
        fr = np.array([[1, 0], [0, 1], [1, 1], [2, -1]])
        x = rng.normal(size=d) * 2.0
        al = rng.uniform(0, 0.9, size=2)
        vals = []
        for _ in range(12):
            th = rng.uniform(0, 2 * np.pi, size=(1200, 2))
            Y = np.cos(th @ fr.T) @ A + np.sin(th @ fr.T) @ B
            w = (1 + al[0] * np.cos(th[:, 0])) * (1 + al[1] * np.sin(th[:, 1])) / len(th)
            tot = 0.0
            for i in range(len(th)):
                idx = np.arange(len(th)) != i
                tot += w[i] * (w[idx] @ B_x(x, Y[i][None], Y[idx], n))
            vals.append(tot)
        vals = np.array(vals)
        dist = np.linalg.norm(Y - x, axis=1).min()
        print(f"   d={d} trial {trial}: dist(x, supp) ~ {dist:.2f}  Q = {vals.mean():.5f} +- {vals.std(ddof=1) / np.sqrt(12):.5f}")
