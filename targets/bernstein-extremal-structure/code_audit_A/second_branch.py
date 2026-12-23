# Curated by Paata Ivanisvili
"""Hostile audit A, independent check of Theorem 3 (EVIDENCE ONLY, double precision).

Solves  L sin v(x) sinh u(x) = x^p,  u(x) = x + (1/pi) p.v. int_R v(e^tau)/sinh(tau - s) dtau,  x = e^s,
in the class v -> 0 (v even, so psi(z) = z + (1/pi) int_R v(t) dt/(t-z)), for PRESCRIBED L.
Unknown w with v = 2 arctan(e^w).  Odd-even trapezoidal rule for the principal value (spectrally accurate here).
Continuation from a large L downwards.  Prints, for each E = L |sin(pi p/2)|,
  the residual, max v, the point X where v falls below pi/2 for the last time, d = (1/pi) int_R v,
  the alternation points y_k/pi from phi(y_k) = pi k, phi(x) = x + (2x/pi) int_0^inf v dt/(t^2+x^2).
Theorem 3 predicts: solvable exactly for E > mu(p), with X -> infinity as E -> mu(p)+.
Usage: python3 second_branch.py p h smin smax E1 E2 ...   (decreasing list, first one large)
"""
import sys
import numpy as np


def kernel(s, h):
    n = len(s)
    i = np.arange(n)
    d = i[None, :] - i[:, None]
    K = np.zeros((n, n))
    o = d % 2 != 0
    with np.errstate(over='ignore'):
        K[o] = 2 * h / np.pi / np.sinh(d[o] * h)
    return K


def residual(w, s, K, L, p):
    x = np.exp(s)
    v = 2 * np.arctan(np.exp(w))
    u = x + K @ v
    if np.any(u <= 0):
        return None
    lsh = np.where(u > 1, u - np.log(2) + np.log1p(-np.exp(-2 * np.maximum(u, 1))), np.log(np.sinh(np.minimum(u, 1))))
    lsin = np.log(2) - np.logaddexp(w, -w)
    return np.log(L) + lsin + lsh - p * s, v, u


def newton(w, s, K, L, p, tol=1e-11, maxit=60):
    out = residual(w, s, K, L, p)
    if out is None:
        return None
    for it in range(maxit):
        r, v, u = out
        res = np.abs(r).max()
        if res < tol:
            break
        J = (1 / np.tanh(u))[:, None] * K * (1 / np.cosh(np.clip(w, -700, 700)))[None, :]
        J[np.arange(len(s)), np.arange(len(s))] -= np.tanh(w)
        dw = np.linalg.solve(J, -r)
        t = 1.0
        while t > 1e-4:
            o1 = residual(w + t * dw, s, K, L, p)
            if o1 is not None and (np.abs(o1[0]).max() < res * (1 - 0.05 * t) or res < 1e-9):
                break
            t /= 2
        else:
            return None
        w, out = w + t * dw, o1
        if res < 1e-9 and np.abs(out[0]).max() >= res:
            break
    r, v, u = out
    return w, v, u, np.abs(r).max(), it


def phi(xx, x, v, h):
    return np.array([a + 2 * a / np.pi * h * np.sum(v * x / (x * x + a * a)) for a in np.atleast_1d(xx)])


def main():
    p, h, smin, smax = map(float, sys.argv[1:5])
    Es = [float(a) for a in sys.argv[5:]]
    si = abs(np.sin(np.pi * p / 2))
    s = np.arange(smin, smax + h / 2, h)
    x = np.exp(s)
    K = kernel(s, h)
    L = Es[0] / si
    # start: for large L, v is small except near 0; psi ~ solution of  L v u = x^p, a crude guess is enough
    v0 = np.minimum(x ** p / (L * np.sinh(np.minimum(x, 700)) + x ** (p / 2) * np.sqrt(L)), 1.0)
    w = np.log(np.tan(np.maximum(v0, 1e-300) / 2))
    cur = None
    for E in Es:
        # adaptive continuation from the last solved value cur to E (step halving, secant-free)
        out, step, tries = None, None, 0
        if cur is None:
            out = newton(w, s, K, E / si, p)
        else:
            step = np.log(E / cur)
            while tries < 400:
                tgt = E if abs(np.log(E / cur)) <= abs(step) * 1.0000001 else cur * np.exp(step)
                o = newton(w, s, K, tgt / si, p, maxit=25)
                tries += 1
                if o is None or o[3] > 1e-9:
                    step /= 2
                    if abs(step) < 1e-7:
                        break
                    continue
                w, cur, step = o[0], tgt, step * 1.5
                if tgt == E:
                    out = o
                    break
        if out is None or out[3] > 1e-8:
            print(f"p={p} E={E}: NO CONVERGENCE; the continuation stops at E = {cur:.12g}")
            continue
        cur = E
        w, v, u, res, it = out
        big = np.where(v > np.pi / 2)[0]
        X = x[big[-1]] if len(big) else 0.0
        d = 2 / np.pi * h * np.sum(v * x)
        ys = []
        for k in range(1, 8):
            lo, hi = np.pi * (k - 1), np.pi * k
            for _ in range(60):
                mid = (lo + hi) / 2
                if phi(mid, x, v, h)[0] < np.pi * k:
                    lo = mid
                else:
                    hi = mid
            ys.append(lo / np.pi)
        ph = phi(np.linspace(0.05, 40, 400), x, v, h) - np.linspace(0.05, 40, 400)
        print(f"p={p} E={E:.10g}: residual {res:.1e} it {it}; max v = {v.max():.6f}; X(v=pi/2 downwards) = {X:.4f}; d = {d:.6f};"
              f" 0<phi-x<pi: {bool((ph > 0).all() and (ph < np.pi).all())}")
        print("    y_k/pi:", " ".join(f"{a:.7f}" for a in ys))
        print("    v at x=1,2,3,5,8,10:", " ".join(f"{np.interp(np.log(a), s, v):.6f}" for a in (1, 2, 3, 5, 8, 10)),
              " u-x+d/x at x=30:", f"{np.interp(np.log(30), s, u - x) + d / 30:.2e}")


main()
