"""Crater + spur: g(z) = z (z^N - rho^N) exp(q(z)), q real cubic chosen so that u = U|_R has critical points at
prescribed 0 < x_m < x_s < x_r (max, min, max).  x_s is a real saddle with vertical descent; by conjugation symmetry it is
a loop saddle iff its upper descending separatrix ends at a REAL zero (0 or +-rho).  Evidence only."""
import numpy as np, sys
from poly_model import PModel


def build(N, rho, xm, xs, xr, q0=()):
    pts = [xm, xs, xr]
    # need q'(x) = -1/x + x - N x^{N-1}/(x^N - rho^N) at the three points; q'(x) = c1 + 2 c2 x + 3 c3 x^2
    A = np.array([[1, 2 * x, 3 * x * x] for x in pts])
    rhs = np.array([-1 / x + x - N * x ** (N - 1) / (x ** N - rho ** N) for x in pts])
    c1, c2, c3 = np.linalg.solve(A, rhs)
    zeros = [0.0] + list(rho * np.exp(2j * np.pi * np.arange(N) / N))
    return PModel(zeros, [0.0, c1, c2, c3]), (c1, c2, c3)


def run(N, rho, xm, xs, xr, verbose=True):
    m, c = build(N, rho, xm, xs, xr)
    ws = [m.G(complex(x))[1].real for x in (xm, xs, xr)]
    s = complex(xs)
    hit, zend, path = m.trace(s + 1e-6j, sign=-1, targets=list(m.zeros), smax=80, Rmax=40)
    loop = hit is not None and abs(hit.imag) < 1e-9
    if verbose:
        print("N=%d rho=%.2f (xm,xs,xr)=(%.2f,%.2f,%.2f) q'=(%.3f,%.3f,%.3f) w=(%.3f,%.3f,%.3f) -> %s %s" % (
            N, rho, xm, xs, xr, c[0], 2 * c[1], 3 * c[2], *ws,
            ("zero %.3f%+.3fi" % (hit.real, hit.imag)) if hit is not None else ("escape/other %.2f%+.2fi" % (zend.real, zend.imag)),
            "LOOP" if loop else ""))
    return loop, ws, m, path


if __name__ == "__main__":
    for N in (6, 8, 12):
        for rho in (1.6, 2.2):
            for (xm, xs, xr) in [(0.3, 0.45, 0.9), (0.5, 0.65, 1.0), (0.6, 0.75, 1.1), (0.4, 0.5, 0.8)]:
                run(N, rho, xm, xs, xr)
