# Curated by Paata Ivanisvili
"""Numerical solution of the corrected equation (7.7) of arXiv:0903.3652:

    L sin(v(x)) sinh(u(x)) = x^p  (x > 0),   v(0+) = 0,  v(+inf) = pi,
    u(x) = x + (1/pi) p.v. int_R v(e^tau)/sinh(tau - s) d tau,   x = e^s
         ( = x + rho~(x) with rho = pi - v extended evenly to the real line).

EVIDENCE ONLY (floating point).  Unknowns: v on a uniform grid in s = log x (through w = log tan((pi-v)/2)),
and log L.  The principal value is discretized by the odd-even trapezoidal rule; to the left of the grid v is
continued by its leading power e^{q s} (q = p/2 for p < 2, q = p - 1 for p > 2), to the right by v = pi.
Newton's method; the extra unknown log L is matched by one scalar condition at the left end of the grid, namely the
leading behaviour of the map at x = 0 (which the exact solution satisfies).
Usage: python3 solve_curve.py p h smin smax
"""
import sys
import numpy as np


def setup(p, h, smin, smax):
    s = np.arange(smin, smax + h / 2, h)
    n = len(s)
    idx = np.arange(n)
    diff = idx[None, :] - idx[:, None]
    odd = (diff % 2) != 0
    K = np.zeros((n, n))
    K[odd] = 2 * h / np.pi / np.sinh(diff[odd] * h)
    q = p / 2 if p < 2 else p - 1
    M = int(60 / (h * min(q, 1.0)))
    for j in range(1, M + 1):                      # virtual points smin - j h with v = v_0 e^{-q j h}
        dk = -(idx + j)
        o = (dk % 2) != 0
        K[o, 0] += 2 * h / np.pi / np.sinh(np.maximum(dk[o] * h, -600)) * np.exp(-q * j * h)
    b = s[-1] + h / 2
    tail = -np.log(np.tanh((b - s) / 2))           # v = pi on (b, inf)
    return s, K, tail


def solve(p, h, smin, smax, L0, w0=None, tol=1e-11, verbose=False):
    s, K, tail = setup(p, h, smin, smax)
    n = len(s)
    x = np.exp(s)
    lam = np.log(L0)
    if w0 is None:
        # initial guess (good for p = 1): psi_0(x) = sqrt(x^2 + 2 pi i x)
        z = np.sqrt(x.astype(complex) ** 2 + 2j * np.pi * x)
        v0 = z.imag
        rho0 = np.maximum(np.pi - v0, 1.5 * x * np.exp(-x) / L0)
        w = np.where(v0 < 1, -np.log(np.tan(np.minimum(v0, 1) / 2)), np.log(np.tan(np.minimum(rho0, 3) / 2)))
    else:
        w = w0.copy()
    V = lambda w: np.where(w > 0, 2 * np.arctan(np.exp(-np.abs(w))), np.pi - 2 * np.arctan(np.exp(-np.abs(w))))

    def F(w, lam):
        v = V(w)
        u = x + K @ v + tail
        if np.any(u <= 0):
            return None
        logsin = np.log(2) - np.logaddexp(w, -w)
        logsinh = np.where(u > 1, u + np.log1p(-np.exp(-2 * u)) - np.log(2), np.log(np.sinh(np.minimum(u, 1))))
        r = lam + logsin + logsinh - p * s
        if p < 2:
            th = np.pi / 2 * (1 - p / 2)
            bc = np.log(v[0]) - (np.log(np.sin(th)) + 0.5 * (np.log(2) - lam - np.log(np.sin(2 * th))) + p * s[0] / 2)
        else:
            bc = np.log(u[1] / u[0]) - (s[1] - s[0])
        return r, bc, v, u

    out = F(w, lam)
    it = 0
    for it in range(100):
        r, bc, v, u = out
        res = max(np.max(np.abs(r)), abs(bc))
        if verbose:
            print("   it", it, "res", res, "L", np.exp(lam))
        if res < tol:
            break
        dv = -1 / np.cosh(np.clip(w, -700, 700))    # dv/dw = -sin v
        J = np.zeros((n + 1, n + 1))
        J[:n, :n] = (1 / np.tanh(u))[:, None] * K * dv[None, :]
        J[np.arange(n), np.arange(n)] += -np.tanh(w)
        J[:n, n] = 1.0
        if p < 2:
            J[n, 0] = dv[0] / v[0]
            J[n, n] = 0.5
        else:
            J[n, :n] = (K[1] / u[1] - K[0] / u[0]) * dv
        dz = np.linalg.solve(J, -np.concatenate([r, [bc]]))
        step = 1.0
        while True:
            out1 = F(w + step * dz[:n], lam + step * dz[n])
            if out1 is not None and (max(np.max(np.abs(out1[0])), abs(out1[1])) < res * (1 - 0.1 * step) or res < 1e-9):
                break
            step /= 2
            if step < 1e-5:
                break
        if out1 is None or step < 1e-5:
            break
        w, lam, out = w + step * dz[:n], lam + step * dz[n], out1
    r, bc, v, u = out
    return s, x, u, v, np.exp(lam), res, it, w


def continuation(p, h, smin, smax, verbose=False):
    """Start from p = 1 and move to the target exponent in small steps."""
    p = float(p)
    out = solve(1.0, h, smin, smax, 0.28, verbose=verbose)
    if abs(p - 1) < 1e-14:
        return out
    nst = max(1, int(np.ceil(abs(p - 1) / 0.1)))
    q = 1.0
    shift = lambda a: (a / 2 if a < 2 else a - 1)
    for k in range(1, nst + 1):
        q1 = 1.0 + (p - 1.0) * k / nst
        if abs(q1 - 2) < 1e-9:
            q1 = 2.001
        s, w = out[0], out[7]
        w0 = w - (shift(q1) - shift(q)) * np.minimum(s, 0)
        out = solve(q1, h, smin, smax, out[4], w0=w0, verbose=verbose)
        q = q1
    return out


if __name__ == "__main__":
    p, h, smin, smax = map(float, sys.argv[1:5])
    s, x, u, v, L, res, it, w = continuation(p, h, smin, smax, verbose=len(sys.argv) > 5)
    si = abs(np.sin(np.pi * p / 2))
    print(f"p={p} h={h} s in [{smin},{smax}]: L={L:.14f}  L*|sin(pi p/2)|={L*si:.14f}  residual={res:.1e} iterations={it}")
    rho = 2 * np.arctan(np.exp(np.minimum(w, 700)))
    print("  v strictly increasing:", bool(np.all(np.diff(w) < 0)), "; u strictly increasing:", bool(np.all(np.diff(u) > 0)))
    c1 = 2 / np.pi * np.sum(rho * x) * h
    k = np.argmin(abs(x - 12))
    print(f"  c1=(2/pi)int rho={c1:.8f};  at x={x[k]:.4f}: u-x={u[k]-x[k]:.8f}, c1/x={c1/x[k]:.8f}")
