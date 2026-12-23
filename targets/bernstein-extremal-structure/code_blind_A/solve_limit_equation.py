# Curated by Paata Ivanisvili
"""Numerical evidence (NOT proof) for B3, B4, B5: solve the limiting equation directly, without polynomials.

Unknown: v on (0, X), even, continuous, v(0) = 0, piecewise linear on a graded grid; psi = z + Cauchy transform, i.e.
    u(x) = x + (1/pi) int_0^inf log|(t+x)/(t-x)| v'(t) dt,     L sin v(x) sinh u(x) = x^p.
Case "pi" : v = pi beyond X, L unknown   -> expect L = L_0 = mu(p)/|sin(pi p/2)|  (mu(1) = 0.2801694990...).
Case "0"  : v = 0  beyond X, L > L_0 given -> expect a solution with v -> 0.
The equation is imposed in the least-squares sense at the midpoints (Gauss-Newton).
Usage: nice -n 10 python3 solve_limit_equation.py
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "2")
import numpy as np


def prim(a):
    """primitive of log|a|"""
    a = np.abs(a) * 1.0
    return np.where(a > 0, a * np.log(np.where(a > 0, a, 1.0)) - a, 0.0)


def setup(n, X, g):
    t = X * (np.arange(n + 1) / n) ** g
    x = 0.5 * (t[1:] + t[:-1])
    T0, T1 = t[:-1][None, :], t[1:][None, :]
    xx = x[:, None]
    # int_{T0}^{T1} log|(t+x)/(t-x)| dt ; primitive of log|t-x| is sgn(t-x) prim(t-x)
    I = (prim(T1 + xx) - prim(T0 + xx)) - (np.sign(T1 - xx) * prim(T1 - xx) - np.sign(T0 - xx) * prim(T0 - xx))
    I = I / (T1 - T0) / np.pi
    H = np.zeros((n, n + 1))
    H[:, 1:] += I
    H[:, :-1] -= I
    A = np.zeros((n, n + 1))
    A[np.arange(n), np.arange(n)] = 0.5
    A[np.arange(n), np.arange(n) + 1] = 0.5
    return t, x, H, A


def solve(p, end, L=None, n=700, X=30.0, g=3.0, v0=None, L0=0.3, iters=60):
    t, x, H, A = setup(n, X, g)
    vend = np.pi if end == "pi" else 0.0
    v = v0(t).copy()
    v[0] = 0.0
    v[-1] = vend
    lam = L0 if L is None else L
    for it in range(iters):
        u = x + H @ v
        vm = A @ v
        su = np.sinh(np.maximum(u, 1e-12))
        q = x ** p / su
        r = np.sin(vm) - q / lam
        J = np.cos(vm)[:, None] * A + (q / lam * np.cosh(u) / su)[:, None] * H
        J = J[:, 1:-1]
        if L is None:
            J = np.column_stack((J, q / lam ** 2))
        d = np.linalg.lstsq(J, -r, rcond=None)[0]
        step = min(1.0, 0.5 / np.max(np.abs(d)))
        v[1:-1] += step * d[:n - 1]
        if L is None:
            lam += step * d[-1]
        if np.max(np.abs(d)) < 1e-11:
            break
    return t, v, lam, np.max(np.abs(r)), it


def phi(y, t, v):
    """phi(y) = y + P[v](iy) = y + (2/pi) int_0^inf arctan(t/y) v'(t) dt  -> exact for piecewise linear v, + tail constant"""
    y = np.asarray(y, float)[:, None]
    pr = lambda s: s * np.arctan(s / y) - 0.5 * y * np.log(1 + (s / y) ** 2)   # primitive of arctan(s/y)
    sl = np.diff(v) / np.diff(t)
    val = 2 / np.pi * (v[-1] * np.arctan(t[-1] / y[:, 0]) - ((pr(t[1:][None, :]) - pr(t[:-1][None, :])) * sl[None, :]).sum(1))
    tail = v[-1] * (1 - 2 / np.pi * np.arctan(t[-1] / y[:, 0]))
    return y[:, 0] + val + tail


def points(t, v, kmax):
    out = []
    for k in range(1, kmax + 1):
        a, b = max((k - 1) * np.pi, 1e-9), k * np.pi
        for _ in range(60):
            c = 0.5 * (a + b)
            if phi([c], t, v)[0] < k * np.pi:
                a = c
            else:
                b = c
        out.append(0.5 * (a + b))
    return np.array(out)


if __name__ == "__main__":
    print('case "pi": L is unknown')
    for p in (0.5, 1.0, 1.5, 3.0):
        g = 4.0 if p < 1 else 3.0
        for n in (300, 600):
            t, v, lam, res, it = solve(p, "pi", n=n, g=g, X=30.0,
                                       v0=lambda s: 2 * np.arctan((s / 2.0) ** min(1, p / 2 + 0.3)) * (s < 28) + np.pi * (s >= 28),
                                       L0=0.35)
            c1 = 2 / np.pi * np.sum((np.pi - 0.5 * (v[1:] + v[:-1])) * np.diff(t))
            print(f"p={p} n={n}: L={lam:.6f}  mu=L|s|={lam*abs(np.sin(np.pi*p/2)):.6f}  residual={res:.1e} it={it}"
                  f"  min increment of v={np.min(np.diff(v)):.1e}  c_1={c1:.4f}")
        x = points(t, v, 9); k = np.arange(1, 10)
        print("     B8: x_k-pi(k-1), k=1..9:", np.round(x - np.pi * (k - 1), 4))
        print("         k^3 (x_k-pi(k-1)-c_1/(pi(k-1))), k=2..9:", np.round(k[1:] ** 3 * (x[1:] - np.pi * (k[1:] - 1) - c1 / (np.pi * (k[1:] - 1))), 3),
              " gaps:", np.round(np.diff(np.concatenate(([0.0], x))), 4))
    print('case "0": L = r L_0 given, v -> 0')
    for p, L0 in ((1.0, 0.2801695),):
        for r in (3.0, 2.0, 1.5):
            t, v, lam, res, it = solve(p, "0", L=r * L0, n=600, g=3.0, X=30.0, v0=lambda s: 1.0 * np.sqrt(s) * np.exp(-s / 3) / r ** 0.5)
            print(f"p={p} r={r}: residual={res:.1e} it={it} max v={np.max(v):.4f} at x={t[np.argmax(v)]:.3f}")
            y = points(t, v, 9)
            print("     B7: y_j-pi(j-1), j=1..9 (tends to pi):", np.round(y - np.pi * np.arange(0, 9), 4))
