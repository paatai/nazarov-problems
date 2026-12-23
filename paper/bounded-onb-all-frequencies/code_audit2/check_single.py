"""Single eigenfunctions of (D+D*)/2 can be large, even for real separated frequencies.

This answers the question at the end of Section 1 (see optional_E.diff, Proposition 2.11).
J = (-1/2, 1/2), dl = 1/10, r_j = (-1)^j dl/|j| for 1 <= |j| <= n, r_0 = 1 - (sum of the others),
R(z) = sum_j r_j/(z - 2 pi j).  R has exactly one zero xi_k in (2 pi k - pi/2, 2 pi k + pi/2), 1 <= |k| <= n.
Z = {0, xi_k (1 <= |k| <= n), 2 pi j (n < |j| <= M)}.  For M -> infinity the normalized even function v
in the kernel of (D+D*)/2 tends to  const * (1 + r_0 + 2 dl sum_{j<=n} cos(2 pi j x)/j).

Part 1: this set, matrices (D+D*)/2 = ((xi+eta)/2 * Gram) against the formula.
Part 2: the perturbed lattice 2 pi k - eps sgn(k) (-1)^k, |k| <= M (no proof; logarithmic growth).
Part 3: complex frequencies from Landau's functions on a half-line, direct computation against
        |v(x)|^2 = |1 + Theta_x(0)|^2/|Theta'(0)|.
"""
import numpy as np
import scipy.linalg as sl
from scipy.optimize import brentq


def kernel_function(xi, ngrid=2001):
    """normalized eigenvector with the eigenvalue next to 0; returns the eigenvalue, |v(0)|, sup d|v|^2,
    the maximum over all eigenvectors and the mean over all eigenvectors of sup d|v|^2."""
    d = xi[None, :] - xi[:, None]
    G = np.sinc(d / (2 * np.pi))
    lam, V = sl.eigh(0.5 * (xi[:, None] + xi[None, :]) * G, G)
    x = np.linspace(-0.5, 0.5, ngrid)
    F = np.abs(np.exp(1j * np.outer(x, xi)) @ V)
    s = ((0.5 - np.abs(x))[:, None] * F ** 2).max(axis=0)
    j = np.argmin(np.abs(lam))
    return lam[j], F[ngrid // 2, j], s[j], s.max(), s.mean()


def example(n, dl):
    j = np.arange(-n, n + 1)
    with np.errstate(divide="ignore"):
        r = np.where(j == 0, 0.0, (-1.0) ** j * dl / np.abs(j))
    r[n] = 1 - r.sum()
    R = lambda z: np.sum(r / (z - 2 * np.pi * j))
    k1 = np.arange(1, n + 1)
    y = 2 * np.pi * np.concatenate([k1 - 0.25, k1 + 0.25])
    low = min(R(t) * t for t in y)
    zeros = []
    for k in range(1, n + 1):
        p = 2 * np.pi * k
        left = r[n + k] > 0            # R -> -infinity to the left of the pole
        a, b = (p - np.pi / 2, p - 1e-9) if left else (p + 1e-9, p + np.pi / 2)
        zeros.append(brentq(R, a, b, xtol=1e-13))
    return r, np.array(zeros), low


print("Part 1: n, M, min z R(z) at z = 2 pi (k +- 1/4) (proved: >= 1/10), eigenvalue, |v(0)|, limit by the formula, sup d|v|^2, mean")
for dl in (0.1,):
    for n, M in ((5, 20), (20, 80), (20, 320), (80, 320), (300, 900)):
        r, z, low = example(n, dl)
        far = 2 * np.pi * np.arange(n + 1, M + 1)
        xi = np.concatenate([-far[::-1], -z[::-1], [0], z, far])
        lam, v0, s, mx, mean = kernel_function(xi)
        jj = np.arange(1, n + 1)
        lim = (1 + r[n] + 2 * dl * np.sum(1 / jj)) / np.sqrt((1 + r[n]) ** 2 + 2 * dl ** 2 * np.sum(1.0 / jj ** 2))
        print(f"  dl={dl} n={n:4d} M={M:4d}  {low:.3f}  {lam:.1e}  {v0:.5f}  {lim:.5f}  {s:.4f}  {mean:.4f}")

print("Part 2: eps, M, |v(0)|, sup d|v|^2, mean over all eigenvectors")
for eps in (0.5, 1.0, 1.4):
    for M in (10, 40, 160, 640):
        k = np.arange(-M, M + 1)
        lam, v0, s, mx, mean = kernel_function(2 * np.pi * k - eps * np.sign(k) * (-1.0) ** k)
        print(f"  eps={eps} M={M:4d}  {v0:.4f}  {s:.4f}  {mean:.4f}")


def landau(n):
    a = np.ones(n + 1)
    for k in range(1, n + 1):
        a[k] = a[k - 1] * (2 * k - 1) / (2 * k)
    return a, np.sum(a ** 2), n - 2 * np.sum(np.arange(n + 1) * a) / np.sum(a)


def halfline(n, m, Rr, panels=600):
    a, L, fp = landau(n)
    Z = []
    for om in np.polynomial.polynomial.polyroots(a):
        for k in range(m):
            rho = om ** (1 / m) * np.exp(2j * np.pi * k / m)
            Z.append(-2j * m * (1 - rho) / (1 + rho))
    Z = np.array(Z)
    t, w = np.polynomial.legendre.leggauss(16)
    h = Rr / panels
    x = (h * np.arange(panels)[:, None] + h * (t + 1) / 2).ravel()
    B = np.exp(1j * np.outer(x, Z)) * np.sqrt(2 * Z.imag)
    q, r = np.linalg.qr(np.sqrt(np.tile(w * h / 2, panels))[:, None] * B)
    ri = np.linalg.inv(r)
    D = r @ np.diag(Z) @ ri
    lam, V = np.linalg.eigh((D + D.conj().T) / 2)
    j = np.argmin(np.abs(lam))
    val = (np.minimum(x, Rr - x) * np.abs(B @ (ri @ V[:, j])) ** 2).max()
    al = np.array([1j * (z - np.conj(z)) * np.prod([(z - np.conj(y)) / (z - y) for y in np.delete(Z, i)])
                   for i, z in enumerate(Z)])
    X = np.linspace(0, n + 2, 4001)
    integ = (np.exp(1j * np.outer(X, Z)) - 1) @ (-al / (1j * Z))
    T = np.sum(2 * Z.imag / np.abs(Z) ** 2)
    form = (X * np.abs(2 - integ) ** 2 / T).max()
    print(f"  n={n} m={m} #Z={len(Z)}  sup d|v|^2 direct {val:.4f}, formula {form:.4f}")


print("Part 3: Landau's functions")
for n, m, Rr in ((3, 7, 40), (5, 5, 60), (7, 5, 80), (9, 7, 100)):
    halfline(n, m, Rr)
