"""Bodies of revolution in R^n, h = h(theta), theta = angle to the axis.  Radii of curvature: h''+h (once), h + h' cot(theta) (n-2 times).
f = product = density of S_K divided by that of the unit ball.  Tests (own quadrature, evidence only):
 (1) E|h'|^2 - (n-1) Var h <= (n-1) chi, chi = E h - E[hf]/E f (E h = 1);   (2) E rho^n = E[h f] >= (1-chi)^n;
 (3) V_2 formula against the mixed-volume polynomial of K + s B (n = 3, 4: coefficients of |K+sB|)."""
import numpy as np
from math import gamma, comb

rng = np.random.default_rng(5)


def gl(m):
    x, w = np.polynomial.legendre.leggauss(m)
    return (x + 1) * np.pi / 2, w * np.pi / 2


th, wq = gl(1200)


def mean(F, n):
    d = np.sin(th) ** (n - 2) * wq
    return np.sum(F * d) / np.sum(d)


def body(n, amp, deg=8):
    """h = 1 + sum a_k cos^k (even k), scaled so that K is convex"""
    c = np.cos(th); s = np.sin(th)
    ks = np.arange(2, deg + 1, 2); a = rng.normal(size=len(ks)); a *= amp / np.abs(a).sum()
    for _ in range(60):
        h = 1 + sum(ak * c ** k for ak, k in zip(a, ks))
        h1 = sum(-ak * k * c ** (k - 1) * s for ak, k in zip(a, ks))
        h2 = sum(ak * (k * (k - 1) * c ** (k - 2) * s ** 2 - k * c ** k) for ak, k in zip(a, ks))
        h1cot = sum(-ak * k * c ** k for ak, k in zip(a, ks))
        r1, r2 = h2 + h, h + h1cot
        if min(r1.min(), r2.min()) > 0: break
        a *= .8
    return h, h1, r1, r2


bad = 0; tight = 9; tightv = 9
for n in (3, 4, 5, 7, 10, 20, 40):
    for t in range(400):
        h, h1, r1, r2 = body(n, rng.uniform(.01, 1.5), deg=int(rng.choice([2, 4, 6, 8, 12])))
        m = mean(h, n); h, h1, r1, r2 = h / m, h1 / m, r1 / m, r2 / m
        f = r1 * r2 ** (n - 2)
        x2 = mean((h - 1) ** 2, n); en = mean(h1 ** 2, n) - (n - 1) * x2
        chi = 1 - mean(h * f, n) / mean(f, n)
        vol = mean(h * f, n)
        # rho from the boundary point: x = h w + h' w', |x|^2 = h^2+h1^2, direction angle phi; volume check by polar coordinates
        if en > (n - 1) * chi + 1e-9 or vol < (1 - chi) ** n - 1e-9: bad += 1
        tight = min(tight, (n - 1) * chi / en); tightv = min(tightv, (vol - (1 - chi) ** n) / x2)
print("violations of (1), (2):", bad, "; smallest quotient (n-1) chi / energy:", round(tight, 4), "; smallest (vol-(1-chi)^n)/x^2:", round(tightv, 4))

# V_2 formula: |K+sB| = kappa_n * E[(h+s)(r1+s)(r2+s)^(n-2)] = kappa_n * sum binom(n,j) V_(n-j) s^j
for n in (3, 4, 6):
    h, h1, r1, r2 = body(n, .3)
    ss = np.linspace(0, 2, n + 1); vals = [mean((h + s) * (r1 + s) * (r2 + s) ** (n - 2), n) for s in ss]
    co = np.polyfit(ss, vals, n)[::-1]                       # coefficients of s^j
    V = [co[n - j] / comb(n, j) for j in range(n + 1)]       # V_j = V(K[j],B[n-j])/kappa_n
    print(f"n={n}: V_1, V_2 from the volume polynomial {V[1]:.10f} {V[2]:.10f}; formulas {mean(h, n):.10f} {mean(h*h, n)-mean(h1*h1, n)/(n-1):.10f}; "
          f"V_(n-1), V_n: {V[n-1]:.10f} {V[n]:.10f}; {mean(r1*r2**(n-2), n):.10f} {mean(h*r1*r2**(n-2), n):.10f}")

# multipliers of the great-subsphere mean: lambda_4, lambda_6
for n in (3, 4, 7, 12):
    from numpy.polynomial import Polynomial as Po
    # zonal harmonic of degree k as a polynomial in t = <w,e>; value of R at u=e is the value at t=0
    def zonal(k, n):
        a = np.zeros(k + 1); a[k] = 1.0
        for j in range(k, 1, -2):                            # (1-t^2)q'' - (n-1) t q' + k(k+n-2) q = 0
            a[j - 2] = -a[j] * j * (j - 1) / (k * (k + n - 2) - (j - 2) * (j - 2 + n - 2))
        return Po(a)
    z4, z6 = zonal(4, n), zonal(6, n)
    print(f"n={n}: lambda_4 {z4(0)/z4(1):.10f} = {3/((n-1)*(n+1)):.10f}, lambda_6 {z6(0)/z6(1):.10f} = {-15/((n-1)*(n+1)*(n+3)):.10f}")
