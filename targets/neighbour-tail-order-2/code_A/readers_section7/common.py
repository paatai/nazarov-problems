# Curated by Paata Ivanisvili
import numpy as np
from math import lgamma
from scipy.integrate import solve_ivp


class Poly:
    """entire function given by Taylor coefficients at 0, with derivatives"""

    def __init__(self, c):
        self.c = [np.asarray(c, dtype=complex)]
        for _ in range(4):
            a = self.c[-1]
            self.c.append(a[1:] * np.arange(1, len(a)))

    def __call__(self, z, d=0):
        a = self.c[d]
        r = 0j
        for x in a[::-1]:
            r = r * z + x
        return r

    def vec(self, z, d=0):
        a = self.c[d]
        r = np.zeros_like(z, dtype=complex)
        for x in a[::-1]:
            r = r * z + x
        return r


def gef(rng, N=45):
    xi = (rng.standard_normal(N + 1) + 1j * rng.standard_normal(N + 1)) / np.sqrt(2)
    s = np.array([np.exp(-0.5 * lgamma(k + 1)) for k in range(N + 1)])
    return Poly(xi * s)


def X(f, z):
    return z - np.conj(f(z, 1) / f(z))


def F(f, z):
    q = f(z, 1) / f(z)
    return f(z, 2) / f(z) - q * q


def F1(f, z):
    """F' = (f'/f)''"""
    a, b, c, d = f(z), f(z, 1), f(z, 2), f(z, 3)
    return d / a - 3 * b * c / a**2 + 2 * b**3 / a**3


def saddles(f, R, n=40):
    """critical points of U in D(0,R) by Newton from a grid"""
    out = []
    g = np.linspace(-R - 0.3, R + 0.3, n)
    for x in g:
        for y in g:
            z = complex(x, y)
            ok = False
            for _ in range(40):
                try:
                    v = X(f, z)
                    FF = F(f, z)
                except (ZeroDivisionError, OverflowError):
                    break
                det = 1 - abs(FF) ** 2
                if det == 0 or not np.isfinite(det):
                    break
                # solve eta - conj(F eta) = -v
                eta = (-v - np.conj(FF) * np.conj(v)) / det
                if abs(eta) > 0.3:
                    eta *= 0.3 / abs(eta)
                z += eta
                if abs(z) > R + 2:
                    break
                if abs(eta) < 1e-14:
                    ok = True
                    break
            if ok and abs(z) < R and abs(X(f, z)) < 1e-10:
                if all(abs(z - w) > 1e-8 for w in out):
                    out.append(z)
    return [z for z in out if abs(F(f, z)) > 1]


def unstable_dir(f, s):
    """unit vector e with DX(s)e = (1+|F|)e, i.e. conj(F e) = -|F| e"""
    FF = F(f, s)
    # e = exp(i b): conj(F) exp(-ib) = -|F| exp(ib) -> exp(2ib) = -conj(F)/|F|
    return np.sqrt(-np.conj(FF) / abs(FF) + 0j)


def flow(f, z0, t0, t1, rtol=1e-12, atol=1e-14, dense=True, events=None, max_step=np.inf):
    def rhs(t, y):
        v = X(f, complex(y[0], y[1]))
        return [v.real, v.imag]

    return solve_ivp(rhs, (t0, t1), [z0.real, z0.imag], method="DOP853", rtol=rtol, atol=atol,
                     dense_output=dense, events=events, max_step=max_step)
