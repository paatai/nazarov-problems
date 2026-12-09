"""Auditor 2 (v3): numerical check of Lemma 7.4 with the exact function Phi.

Psi_eps(y) = y*sum_{1<=x<=y/2} log(y/x)/x * Phi(y-x, eps^2/x)
           + y*sum_{y/2<x<y} 1/x^2 + y*sum_{x>y} log(x/y)/(x(x-y))
Phi(s,d) = int_0^1 r^(s-1) (1-r)/(1-r+d) dr, computed by quadrature in v = 1-r.
Also the uncut first part y*sum_{x<=y/2} log(y/x)/(x(y-x)) against (1/2)log^2 y,
and the large-y limit of the first part (Phi(s,d) ~ g(s d)/s, g(a) = 1 - a e^a E1(a)).
"""
import numpy as np
from scipy.integrate import quad
from scipy.special import exp1
import mpmath as mp


def Phi(s, d):
    f = lambda v: np.exp((s - 1) * np.log1p(-v)) * v / (v + d) if v < 1 else 0.0
    pts = sorted(set([min(d, 0.5), min(1.0 / s, 0.5), min(10.0 / s, 0.9), min(40.0 / s, 0.95)]))
    val, err = quad(f, 0, 1, points=pts, limit=400, epsabs=0, epsrel=1e-11)
    return val


def S(eps):
    L = np.log1p(eps**-2)
    return 2 + 3 * np.log(2) + np.pi**2 / 12 + (1 + eps**2) * (1 + L) + L**2 / 2


def third(y):
    # y*sum_{d>=1} log(1+d/y)/((y+d)d): exact sum up to D, Euler-Maclaurin-free tail bound by integral
    D = 200000 * y
    d = np.arange(1, 2000 * y + 1, dtype=float)
    s = np.sum(np.log1p(d / y) / ((y + d) * d))
    # remaining tail sum_{d>2000y} <= int_{2000y}^inf log(1+v/y)/v^2 dv  (decreasing summand)
    a = 2000 * y
    tail = float(mp.quad(lambda v: mp.log(1 + v / y) / v**2, [a, mp.inf]))
    return y * s, y * (s + tail)


def psi(y, eps):
    xs = np.arange(1, y // 2 + 1)
    p1 = y * sum(np.log(y / x) / x * Phi(y - x, eps**2 / x) for x in xs)
    xm = np.arange(y // 2 + 1, y)
    xm = xm[xm > y / 2]
    p2 = y * np.sum(1.0 / xm.astype(float)**2)
    p3lo, p3hi = third(y)
    return p1, p2, p3hi


def first_limit(eps):
    g = lambda a: 1 - a * np.exp(a) * exp1(a) if a < 600 else 1 / a - 2 / a**2
    f = lambda u: np.log(1 / u) / (u * (1 - u)) * g(eps**2 * (1 - u) / u)
    return quad(f, 0, 0.5, limit=400, points=[eps**2 / (1 + eps**2)])[0]


if __name__ == "__main__":
    ys = [1, 2, 3, 4, 5, 7, 10, 16, 31, 64, 100, 128, 257, 512, 1000, 1024, 2048, 4096, 8192]
    for eps in [0.0076, 0.0285, 0.1166, 0.1194, 0.25, 0.5]:
        print(f"eps={eps}: S(eps)={S(eps):.4f};  large-y limit of first part = {first_limit(eps):.4f}"
              f" (+ pi^2/6 third + 2 second <= {first_limit(eps) + np.pi**2/6 + 2:.4f})")
        worst = 0
        for y in ys:
            p1, p2, p3 = psi(y, eps)
            tot = p1 + p2 + p3
            worst = max(worst, tot)
            print(f"   y={y:5d}: parts {p1:8.4f} {p2:6.4f} {p3:6.4f}  Psi={tot:8.4f}  ratio to S = {tot/S(eps):.3f}")
        print(f"   max Psi over tested y = {worst:.4f} < S(eps) = {S(eps):.4f}: {worst < S(eps)}")
    print()
    print("Uncut first part y*sum_{x<=y/2} log(y/x)/(x(y-x)) vs (1/2)log^2 y:")
    for y in [2**k for k in range(4, 24, 2)]:
        x = np.arange(1, y // 2 + 1, dtype=float)
        v = y * np.sum(np.log(y / x) / (x * (y - x)))
        print(f"   y=2^{int(np.log2(y)):2d}: {v:9.4f}   (1/2)log^2 y = {0.5*np.log(y)**2:9.4f}   diff = {v-0.5*np.log(y)**2:8.4f}")
