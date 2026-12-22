"""Single eigenfunctions of (D+D*)/2 can be large (question at the end of Section 1).

Landau's function f(w) = w^n q(1/w)/q(w), q = Taylor polynomial of degree n of (1-w)^(-1/2),
is a finite Blaschke product with f(1) = 1, |f'(1)| <= n and
sum of the first n+1 Taylor coefficients at w = 1:  L_n = sum_{k<=n} (binom(2k,k)/4^k)^2 ~ (1/pi) log n.
For odd n and m let Theta = -f(u_m), u_m(l) = ((1-il/2m)/(1+il/2m))^m, and let Z be the set of
the poles of Theta (n*m points of the upper half-plane).  Then 0 is an eigenvalue of (D+D*)/2 on
H(Z) in L^2(0,infinity), and the normalized eigenfunction satisfies
    |v(x)|^2 = |1 + Theta_x(0)|^2 / |Theta'(0)|,   Theta_x(0) = 1 - int_0^x k_0.
Test 1: direct computation in L^2(0,R) (QR, eigenvalue problem) against this formula.
Test 2: the limit m -> infinity, x in (n, n+1): x |v|^2 -> (x/f'(1)) (L_n - 1)^2.
"""
import numpy as np
from numpy.polynomial import polynomial as Po


def landau(n):
    a = np.ones(n + 1)
    for k in range(1, n + 1):
        a[k] = a[k - 1] * (2 * k - 1) / (2 * k)
    L = np.sum(a ** 2)
    fp = n - 2 * np.sum(np.arange(n + 1) * a) / np.sum(a)
    return a, L, fp


def taylor_partial_sum(a, n):
    """sum of the first n+1 Taylor coefficients of f at 0, by power series division."""
    p, c = a[::-1], np.zeros(n + 1)
    for k in range(n + 1):
        c[k] = (p[k] - np.dot(a[1:k + 1], c[k - 1::-1][:k] if k else [])) / a[0]
    return c.sum()


for n in (3, 5, 9, 21, 101):
    a, L, fp = landau(n)
    print(f"n={n:4d}  L_n={L:.6f}  partial sum by division={taylor_partial_sum(a, n):.6f}  "
          f"f'(1)={fp:.4f} <= n;  all zeros of q outside the disc: {np.abs(Po.polyroots(a)).min() > 1}")


def frequencies(n, m):
    a, L, fp = landau(n)
    Z = []
    for om in Po.polyroots(a):
        for k in range(m):
            rho = om ** (1 / m) * np.exp(2j * np.pi * k / m)
            Z.append(-2j * m * (1 - rho) / (1 + rho))
    return np.array(Z), L, fp


def direct(n, m, R, panels=600):
    Z, L, fp = frequencies(n, m)
    t, w = np.polynomial.legendre.leggauss(16)
    h = R / panels
    x = (h * np.arange(panels)[:, None] + h * (t + 1) / 2).ravel()
    ww = np.tile(w * h / 2, panels)
    B = np.exp(1j * np.outer(x, Z)) * np.sqrt(2 * Z.imag)
    q, r = np.linalg.qr(np.sqrt(ww)[:, None] * B)
    ri = np.linalg.inv(r)
    D = r @ np.diag(Z) @ ri
    lam, V = np.linalg.eigh((D + D.conj().T) / 2)
    F = np.abs(B @ (ri @ V)) ** 2
    d = np.minimum(x, R - x)
    j = np.argmin(np.abs(lam))
    val = (d * F[:, j]).max()
    # formula: Theta_x(0) = 1 - int_0^x k_0, k_0 = sum of residues of 1 - Theta
    al = np.array([1j * (z - np.conj(z)) * np.prod([(z - np.conj(y)) / (z - y) for y in np.delete(Z, i)])
                   for i, z in enumerate(Z)])
    # Theta = prod (l - conj z)/(l - z); 1 - Theta = -sum res/(l - z); transform of e^{izx} is 1/(i(l-z))
    k0 = lambda X: (np.exp(1j * np.outer(X, Z)) @ (-al))
    X = np.linspace(0, n + 2, 4001)
    integ = (np.exp(1j * np.outer(X, Z)) - 1) @ (-al / (1j * Z))
    T = np.sum(2 * Z.imag / np.abs(Z) ** 2)
    form = X * np.abs(1 + 1 - integ) ** 2 / T
    print(f"n={n} m={m} #Z={len(Z)} cond={np.linalg.cond(r):.1e} eigenvalue next to 0: {lam[j]:.1e}; "
          f"sup d|v|^2 direct {val:.4f}, formula {form.max():.4f} at x={X[form.argmax()]:.2f}; T={T:.4f} f'(1)={fp:.4f}; "
          f"mean over all eigenfunctions of sup d|v|^2: {(d[:, None] * F).max(axis=0).mean():.4f}")


direct(3, 3, 40)
direct(3, 7, 40)
direct(5, 5, 60)
direct(7, 5, 80)
direct(9, 7, 100)

print("limit m -> infinity:")
for n in (5, 21, 101, 1001, 10001, 100001):
    a, L, fp = landau(n)
    print(f"n={n:7d}  sup x|v|^2 >= (n+1)/f'(1) (L_n-1)^2 = {(n + 1) / fp * (L - 1) ** 2:.3f}")
