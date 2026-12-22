# Curated by Paata Ivanisvili
"""Numerical sanity checks for paper audit 2 (evidence only, no part of a proof).

Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 checks.py > checks.txt
"""
import numpy as np
from numpy.polynomial import legendre as L

rng = np.random.default_rng(20261222)


def haar(q):
    """Haar matrix of order q = 2^mu as in the proof of Lemma 2.1."""
    cols = [np.full(q, q ** -0.5)]
    s = 1
    while s < q:
        w = q // s
        for l in range(s):
            c = np.zeros(q)
            c[l * w:l * w + w // 2] = (s / q) ** 0.5
            c[l * w + w // 2:(l + 1) * w] = -(s / q) ** 0.5
            cols.append(c)
        s *= 2
    return np.array(cols).T


def absorb(M, A):
    """The matrix O of Lemma 2.1."""
    D = len(M)
    O = np.eye(D)
    big = [j for j in range(D) if M[j] > 2 * A]
    small = [j for j in range(D) if M[j] <= 2 * A]
    for j in big:
        x = M[j] ** 2 / (4 * A * A)
        q = 1
        while 2 * q < x:
            q *= 2
        assert x / 2 <= q < x
        idx = [j] + [small.pop() for _ in range(q - 1)]
        O[np.ix_(idx, idx)] = haar(q)
    return O


print("1. Lemma 2.1")
for q in (1, 2, 4, 64, 256):
    H = haar(q)
    print("   q=%3d  |H^T H - 1| = %.1e, largest row sum without the first column %.4f (< 2.4143)"
          % (q, abs(H.T @ H - np.eye(q)).max(), abs(H[:, 1:]).sum(axis=1).max() if q > 1 else 0))
worst = 0
for trial in range(300):
    D = int(rng.integers(1, 400))
    M = rng.random(D) ** float(rng.uniform(-3, 0)) if trial % 2 else np.where(rng.random(D) < 0.02, 30.0, 1.0)
    A = (np.sum(M ** 2) / D) ** 0.5
    O = absorb(M, A)
    assert abs(O @ O.T - np.eye(D)).max() < 1e-12
    worst = max(worst, (abs(O) @ M).max() / A)
print("   300 random vectors M: largest row sum %.3f A (bound 8 A)" % worst)

print("2. Cut-off function of Section 2.2")
r = np.linspace(0, 1, 100001)[:-1]
val = 6 * (1 + r ** 2) / (1 - r ** 2) ** 2 * (1 - r ** 2) ** 3
print("   max of psi'' theta on (1,2): %.6f (bound 6)" % val.max())

print("3. Lemma 2.3 in the plane: smallest second moment and Z")
x = np.linspace(-9, 9, 1801)
X, Y = np.meshgrid(x, x)
gauss = np.exp(-(X ** 2 + Y ** 2) / 2)


def theta(t):
    t = abs(t)
    return np.where(t <= 1, 1.0, np.where(t < 2, (1 - (t - 1) ** 2) ** 3, 0.0))


mn, zmin = 9, 9
for trial in range(12):
    m = int(rng.integers(3, 60))
    b = rng.normal(size=(m, 2))
    tau = 1.0
    b *= (tau ** 0.5) / np.sqrt((b ** 2).sum(axis=1)).max()
    B = max(1.0, np.linalg.eigvalsh(b.T @ b)[-1])
    T = (2 * tau * np.log(28 * B / tau)) ** 0.5
    w = gauss.copy()
    for v in b:
        w *= theta((X * v[0] + Y * v[1]) / T)
    Z = w.sum() / gauss.sum()
    C = np.array([[(w * X * X).sum(), (w * X * Y).sum()], [(w * X * Y).sum(), (w * Y * Y).sum()]]) / w.sum()
    mn = min(mn, np.linalg.eigvalsh(C)[0])
    zmin = min(zmin, Z)
print("   12 families: smallest second moment %.4f (bound 0.5), smallest Z %.4f (bound exp(-2/27) = %.4f)"
      % (mn, zmin, np.exp(-2 / 27)))

print("4. Example after Proposition 3.1 (one point with multiplicity N = 7, a = 2)")
N, a = 7, 2.0
R = N / a
u = np.linspace(0, 1, 2000001)[1:-1]
# integral of eta = a/pi (1 - sqrt(1 - R^2/t^2)) over |t| > R by t = R/u, plus a/pi on (-R, R)
tail = 2 * np.mean(a / np.pi * (1 - np.sqrt(1 - u ** 2)) * R / u ** 2)
print("   integral of eta = %.5f (N = %d)" % (tail + 2 * R * a / np.pi, N))


def V(b, y):
    """V(b+iy) by integration of V_y = Im-part of -ia + ia sqrt(1-R^2/z^2) along the vertical line."""
    s = np.linspace(0, 1, 20001)
    yy = y * s
    z = b + 1j * yy + 1e-14j
    root = np.sqrt(1 - R ** 2 / z ** 2)
    root = np.where(root.real < 0, -root, root)
    Fp = -1j * a + 1j * a * root
    return np.trapezoid(-Fp.imag, yy) if hasattr(np, "trapezoid") else np.trapz(-Fp.imag, yy)


q = max(V(b, y) / (a * y) for b in (R, 1.01 * R, 1.5 * R, 4 * R) for y in (0.01, 0.3, 2, 50))
p = min(V(b, y) for b in (R, 1.01 * R, 1.5 * R, 4 * R) for y in (0.01, 0.3, 2, 50))
print("   largest V(b+iy)/(a y) = %.4f (bound 1), smallest V = %.2e (bound 0)" % (q, p))

print("5. Optional part A: identity behind (5.3), K(0,0) = 2 n alpha on a half-line")
for n in (2, 4, 6):
    lam = np.sort(rng.uniform(-3 * n, 3 * n, n))
    al = 2.0
    mu = al + 1j * lam
    G = 1 / (mu[:, None] + mu[None, :].conj())
    K = np.ones(n) @ np.linalg.solve(G, np.ones(n))
    print("   n=%d: %.6f, 2 n alpha = %.1f" % (n, K.real, 2 * n * al))

print("6. Optional part A: Lemma 5.3 for polynomials and for two clusters, sup |f|^2 / (n^2 ||f||^2) at 2 and 2+1/(8n^2)")


def legendre_values(n, x):
    """orthonormal polynomials of degree < n in L^2(-1,2) at the points x"""
    t = (2 * np.asarray(x) - 1) / 3
    return np.array([L.legval(t, np.eye(n)[k]) * ((2 * k + 1) / 3) ** 0.5 for k in range(n)])


g0_x, g0_w = L.leggauss(24)


def composite(panels):
    """composite Gauss quadrature on (-1,2)"""
    e = np.linspace(-1, 2, panels + 1)
    h = np.diff(e) / 2
    m = (e[1:] + e[:-1]) / 2
    return (m[:, None] + h[:, None] * g0_x).ravel(), (h[:, None] * g0_w).ravel()


gx, gw = composite(150)


def kernel(n, D, pts):
    """reproducing kernel of P_{n-1} + e^{iDx} P_{n-1} in L^2(-1,2), diagonal values at pts"""
    P = legendre_values(n, gx)
    A = np.vstack([P, P * np.exp(1j * D * gx)]) * np.sqrt(gw)
    Q = legendre_values(n, pts)
    B = np.vstack([Q, Q * np.exp(1j * D * np.asarray(pts))])
    G = A @ A.conj().T
    return np.einsum("ij,ij->j", B.conj(), np.linalg.solve(G, B)).real


for n in (4, 8, 16, 32):
    Q = legendre_values(n, [2.0, 2 + 1 / (8 * n * n)])
    k1 = (Q ** 2).sum(axis=0) / n ** 2
    k2 = kernel(n, 6.0 * n, [2.0, 2 + 1 / (8 * (2 * n) ** 2)]) / (2 * n) ** 2
    print("   n=%2d: polynomials %.4f %.4f;  two clusters at distance 6n %.4f %.4f" % (n, k1[0], k1[1], k2[0], k2[1]))

print("7. Optional part A: Lemma 7.1, norm of the cross-Gram matrix of P_{n-1} and e^{iDx} P_{n-1} times D/n^2")
for n in (4, 8, 16):
    row = []
    for D in (2.0 * n * n, 4.0 * n * n, 8.0 * n * n, 16.0 * n * n):
        xs, ws = composite(int(D / 2) + 40)
        P = legendre_values(n, xs)
        C = (P * ws * np.exp(1j * D * xs)) @ P.T
        row.append(np.linalg.norm(C, 2) * D / n ** 2)
    print("   n=%2d, D = 2, 4, 8, 16 n^2: " % n + " ".join("%.4f" % v for v in row))
