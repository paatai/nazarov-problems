"""Spur design: g(z) = z exp(p(z)), p real polynomial, U = log|z| + Re p(z) - |z|^2/2.
The real profile u(x) = log x - x^2/2 + p(x) has critical points at prescribed 0 < x_m < x_s < x_r
(x u'(x) = 1 + (2b-1)x^2 + a x + 3c x^3 = 3c (x-x_m)(x-x_s)(x-x_r) for p = a z + b z^2 + c z^3).
x_s is then a local min of u, i.e. a real saddle with vertical descent; by conjugation symmetry it is a
loop saddle iff its upper descending separatrix terminates at 0.  Evidence only."""
import numpy as np, sys
from poly_model import PModel


def coeffs(xm, xs, xr):
    c3 = -1.0 / (xm * xs * xr)            # = 3c
    e1 = xm + xs + xr; e2 = xm * xs + xm * xr + xs * xr
    # 3c(x^3 - e1 x^2 + e2 x - e3) ; e3*3c = -1
    A2 = -c3 * e1; A1 = c3 * e2
    b = (A2 + 1) / 2.0; a = A1; c = c3 / 3.0
    return a, b, c


def run(xm, xs, xr, verbose=True, extra=()):
    a, b, c = coeffs(xm, xs, xr)
    hc = [0.0, a, b, c] + list(extra)
    m = PModel([0.0], hc)
    out = {}
    for nm, x in (('m', xm), ('s', xs), ('r', xr)):
        G, w = m.G(complex(x))
        out[nm] = (abs(G), w.real)
    s = complex(xs)
    hit, zend, path = m.trace(s + 1e-6j, sign=-1, targets=[0.0], smax=60, Rmax=30)
    if verbose:
        print("p = %.4f z + %.4f z^2 + %.4f z^3" % (a, b, c), " w(m)=%.3f w(s)=%.3f w(r)=%.3f" % (out['m'][1], out['s'][1], out['r'][1]),
              " upper sep ->", "ZERO 0 (LOOP)" if hit is not None else "end %.3f%+.3fi" % (zend.real, zend.imag))
    return hit is not None, m, path


if __name__ == "__main__":
    for (xm, xs, xr) in [(0.5, 0.8, 1.5), (0.4, 0.7, 1.3), (0.3, 0.6, 1.2), (0.5, 0.7, 1.1), (0.6, 0.9, 2.0), (0.2, 0.5, 1.0)]:
        run(xm, xs, xr)
