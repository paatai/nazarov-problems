"""Audit B: an upper bound for sigma_alpha and C = 2 m sqrt(2 sigma) at alpha = 3/4 by monotone Riemann sums with an explicit
tail bound (float64 with explicit safety margins; not interval arithmetic). Single-threaded.

sigma = alpha 2^alpha A1 + int_1^oo h(x) dx,  A1 = 1/(2 q1),  q1 = int_0^1 (1-t)(1+t^2)^(-alpha) dt,
h(x) = Psi''(x) b(x),  b(x) = 2 m^2/(p(x)^2 x)       [(2^a-1)A1 + (1-(1-a)2^a) min(A1,B1) = a 2^a A1 since B1 > A1].
 * q1: the integrand is decreasing on [0,1], so the right Riemann sum is a LOWER bound for q1 (upper bound for A1).
 * h is decreasing on [1, oo) for alpha = 3/4 (checked on the grid); the left Riemann sum is an UPPER bound.
 * p(x) = m I_u(1/2, a-1/2) = m (1 - I_{1-u}(a-1/2, 1/2)), u = x^2/(1+x^2) (scipy betainc, rel. error ~1e-15);
   we use p(x)(1 - 1e-9) to be safe (upper bound for b).
 * tail: for x >= X, Psi''(x) <= 2a (1+x^2)^(a-1) <= 2a x^(2a-2) (since 1 + (2a-1)x^2 <= 1 + x^2 and a < 1), and
   b(x) <= 2 m^2/(p(X)^2 x), so int_X^oo h <= (2 m^2/p(X)^2) 2a X^(2a-2)/(2-2a).
"""
import numpy as np
from scipy.special import betainc, beta as Beta

a = 0.75
m = 0.5 * Beta(0.5, a - 0.5)


def p(x):
    # I_u(1/2, a-1/2) = 1 - I_{1-u}(a-1/2, 1/2) with 1-u = 1/(1+x^2): no cancellation in u for large x
    return m * (1 - betainc(a - 0.5, 0.5, 1 / (1 + x * x)))


def Psi2(x):
    return 2 * a * (1 + x * x) ** (a - 2) * (1 + (2 * a - 1) * x * x)


def main():
    N = 2_000_000
    t = np.linspace(0, 1, N + 1)
    f = (1 - t) * (1 + t * t) ** (-a)
    assert np.all(np.diff(f) <= 0)
    q1_low = np.sum(f[1:]) / N * (1 - 1e-12)
    A1_up = 1 / (2 * q1_low)
    X = 1e16
    K = 4_000_000
    x = np.geomspace(1.0, X, K + 1)
    px = p(x) * (1 - 1e-9)
    h = Psi2(x) * 2 * m * m / (px * px * x)
    mono = bool(np.all(np.diff(h) <= 1e-15 * h[:-1]))
    I_up = np.sum(h[:-1] * np.diff(x))
    tail = (2 * m * m / (p(X) * (1 - 1e-9)) ** 2) * 2 * a * X ** (2 * a - 2) / (2 - 2 * a)
    sigma_up = a * 2 ** a * A1_up + I_up + tail
    C_up = 2 * m * np.sqrt(2 * sigma_up)
    print(f"alpha = {a}: m = {m:.12f}, q1 >= {q1_low:.12f}, A1 <= {A1_up:.12f}")
    print(f"h decreasing on the grid: {mono}; int_1^X h <= {I_up:.9f}; tail(X={X:g}) <= {tail:.3e}")
    print(f"sigma <= {sigma_up:.9f};  C = 2 m sqrt(2 sigma) <= {C_up:.6f};  non-uniform m sqrt(2 sigma) <= {C_up/2:.6f}")


if __name__ == "__main__":
    main()
