"""Bodies of revolution K(eps,g) of (R1) in R^d: P_K = kappa_(d-1) and
(kappa_(d-1) - M_K)/(eps^2 |S^(d-2)|/2) = (1-S^2) Var g(St) + O(eps), for d = 7, 8 and a function g for which E g(St) - g(S) changes its sign.
Also xi_+ - xi_- = 2 eps (1-S^2)(E g(St) - g(S)) + O(eps^2), and M for -g equals M for g.  Own code, evidence only."""
import numpy as np
from math import gamma, pi
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar, brentq
kap = lambda n: pi ** (n / 2) / gamma(n / 2 + 1)


def bump(x, a, b):                                  # smooth step from 0 (x<=a) to 1 (x>=b)
    t = np.clip((x - a) / (b - a), 0, 1)
    f = lambda y: np.where(y > 0, np.exp(-1 / np.maximum(y, 1e-12)), 0)
    return f(t) / (f(t) + f(1 - t))


def g_fun(x): return bump(x, .15, .35) * np.sin(9 * x)


def body(d, eps, sign=1.0, n=40001):
    xi = np.linspace(-1, 1, n)
    g = sign * g_fun(np.abs(xi)); dg = CubicSpline(xi, g).derivative()(xi)
    I = CubicSpline(xi, xi * dg).antiderivative(); b = -(d - 1) * eps * (I(xi) - I(0.0))
    p = (1 + b) ** (1 / (d - 1))
    q = np.where(np.abs(xi) < 1e-9, 0, (p - 1) / np.where(np.abs(xi) < 1e-9, 1, xi) ** 2)
    J = CubicSpline(xi, q).antiderivative(); T = J(xi) - J(0.0)
    h = 1 + eps * g[n // 2] * xi - xi * T
    dh = eps * g[n // 2] - T - np.where(np.abs(xi) < 1e-9, 0, (p - 1) / np.where(np.abs(xi) < 1e-9, 1, xi))
    return xi, xi * h + (1 - xi ** 2) * dh, np.sqrt(1 - xi ** 2) * p          # xi, X, r


def section(d, X, r, S, tau):
    """volume of K cut by <x,u> = tau: slices x = X e + r w; radius^2 of the slice of the section: r^2 - ((tau - C X)/S)^2"""
    C = np.sqrt(1 - S * S)
    f = r ** 2 - ((tau - C * X) / S) ** 2
    return kap(d - 2) / S * np.sum((np.maximum(f[1:], 0) ** ((d - 2) / 2) + np.maximum(f[:-1], 0) ** ((d - 2) / 2)) / 2 * np.diff(X))


def P(d, xi, X, r, S):
    """projection: 1/2 int |<u,v>| dS_K via the support function of the shadow: volume of K|u^perp by Cauchy's formula"""
    C = np.sqrt(1 - S * S)
    # boundary point (xi, w): <u,v> = C xi + S sqrt(1-xi^2) s, s = <w,e1> with density c (1-s^2)^((d-4)/2); area element kappa... = |S^(d-2)| r^(d-2) dl
    s, w = np.polynomial.legendre.leggauss(200); w = w * (1 - s * s) ** ((d - 4) / 2); w /= w.sum()
    dl = np.hypot(np.gradient(X, xi), np.gradient(r, xi)); m = (np.abs(xi) < 1)
    dl[0] = dl[1]; dl[-1] = dl[-2]
    ab = np.abs(C * xi[:, None] + S * np.sqrt(np.maximum(1 - xi ** 2, 0))[:, None] * s) @ w
    f = ab * r ** (d - 2) * dl
    return .5 * (d - 1) * kap(d - 1) * np.sum((f[1:] + f[:-1]) / 2 * np.diff(xi))


for d in (7, 8):
    t = np.linspace(0, 1, 20001); wt = (1 - t * t) ** ((d - 4) / 2); wt[0] /= 2; wt[-1] /= 2; wt /= wt.sum()
    for S in (.45, .6, .75, .9):
        G = g_fun(S * t); m = wt @ G; pred = (1 - S * S) * (wt @ G ** 2 - m * m); C = np.sqrt(1 - S * S)
        out = []
        for eps in (.02, .01, .005):
            xi, X, r = body(d, eps)
            A = lambda tau: -section(d, X, r, S, tau)
            o = minimize_scalar(A, bracket=(eps * C * m - .3 * eps, eps * C * m + .3 * eps), tol=1e-10); tau = o.x
            M = -o.fun; ball = section(d, xi, np.sqrt(1 - xi ** 2), S, 0.0)
            F = 2 * (ball - M) / (eps ** 2 * (d - 1) * kap(d - 1))
            up = CubicSpline(xi, C * X - S * r - tau); lo = CubicSpline(xi, C * X + S * r - tau)
            xp, xm = brentq(up, 0.05, .9999), -brentq(lo, -.9999, -0.05)
            out.append(f"{F:.4f}/{(xp - xm) / (2 * eps * C * C):+.3f}")
        xi, X, r = body(d, .01, -1.0); M2 = -minimize_scalar(lambda tau: -section(d, X, r, S, tau), bracket=(-.02 * C * m - .01, .01), tol=1e-10).fun
        xi, X, r = body(d, .01); M1 = -minimize_scalar(lambda tau: -section(d, X, r, S, tau), bracket=(-.01, .02 * C * m + .01), tol=1e-10).fun
        print(f"d={d} S={S}: F_eps / shift for eps=.02,.01,.005: {'  '.join(out)} | predicted {pred:.4f}/{m - g_fun(S):+.3f} | P/kappa-1 = {P(d, xi, X, r, S)/kap(d-1)-1:+.1e} | M(-g)-M(g) = {M2-M1:+.1e}", flush=True)
