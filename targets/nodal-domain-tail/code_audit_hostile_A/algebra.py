# Independent checks of the exact solution in Section 4 and of the 6x6 matrix in Section 9 (all in floating point / exact Gamma sums).
from math import gamma, sqrt, factorial, comb
from fractions import Fraction
import numpy as np
from scipy.integrate import quad

w = (1 + sqrt(13 + 4 * sqrt(5))) / 2
s, eta = w + 3, 3 - w
print("w^2-w-3-sqrt5 = %.2e, eta=%.12f, eta/(2-eta)=%.12f" % (w * w - w - 3 - sqrt(5), eta, eta / (2 - eta)))


def T(poly, S, s=s):
    """int_0^inf int_0^inf poly(p,q)(S+p+q)^(-s) dp dq, poly = {(i,j): coeff}"""
    return sum(c * S ** (i + j + 2 - s) * factorial(i) * factorial(j) * gamma(s - i - j - 2) / gamma(s) for (i, j), c in poly.items())


def mul(a, b):
    r = {}
    for (i, j), c in a.items():
        for (k, l), d in b.items():
            r[(i + k, j + l)] = r.get((i + k, j + l), 0) + c * d
    return r


def lin(c, dp=0, dq=0):
    return {(0, 0): c, (1, 0): dp, (0, 1): dq}


# (4.2)
P = mul(mul(lin(1, dq=1), lin(1, dq=1)), lin(1, dp=1))
print("(4.2): 2*I = %.12f, 1/(s-3) = %.12f" % (2 * T(P, 1.0), 1 / (s - 3)))


def H(su, sv, U, V):
    """exact: bracket is a polynomial in p=U'-U, q=V'-V; the top order p^2 q^2 cancels"""
    a = mul(mul(lin(U + V, dq=1), lin(U + V, dq=1)), mul(lin(U + V, dp=1), lin(U + V, dp=1)))
    b = mul(mul(lin(su + V, dq=1), lin(su + V, dq=1)), mul(lin(sv + U, dp=1), lin(sv + U, dp=1)))
    d = {k: a.get(k, 0) - b.get(k, 0) for k in set(a) | set(b)}
    d = {k: v for k, v in d.items() if abs(v) > 1e-13}
    assert all(i + j + 2 < s for i, j in d), d
    return T(d, U + V)


for (su, sv, U, V) in [(0, 0, 1, 1), (0.3, 0.2, 1, 0.7), (1, 0.5, 1, 2), (0.9, 0.0, 1, 3)]:
    dF = lambda x: 2 * (x + sv) * (V - sv) / (x + V) ** 3  # density of U'
    g = lambda z: dF(U * np.exp(z)) * H(su, V, U * np.exp(z), V) * U * np.exp(z)
    val = ((U + sv) / (U + V)) ** 2 * H(su, V, U, V) + quad(g, 0, 45, limit=400)[0]
    g2 = lambda z: (lambda y: 2 * (y + su) * (U - su) / (y + U) ** 3 * H(U, sv, U, y) * y)(V * np.exp(z))
    val2 = ((V + su) / (V + U)) ** 2 * H(U, sv, U, V) + quad(g2, 0, 45, limit=400)[0] if su < U else float("nan")
    print("harmonic?", (su, sv, U, V), "H=%.9f  E[I-step]=%.9f  E[J-step]=%.9f" % (H(su, sv, U, V), val, val2))
print("dead state H(U,V;U,V) =", H(1.3, 0.8, 1.3, 0.8))

A = np.array([[-1, 1, 0, 0, 0, 0], [0, -2, 2, 0, 0, 0], [1, 1, -3, 0, 0, 1], [1, 0, 0, -2, 1, 0], [0, 1, 0, 0, -3, 2], [0, 0, 0, 1, 1, -4]], float)
ev = np.linalg.eigvals(A)
print("eigenvalues of A:", np.sort_complex(ev)[::-1].round(9), " -eta = %.9f" % -eta)
h = lambda l: np.array([1, 1 + l, (1 + l) * (2 + l) / 2, 1 + l, l * l + 3 * l + 1, (2 + l) * (l * l + 4 * l + 1) / 2])
print("A h + eta h =", np.abs(A @ h(-eta) + eta * h(-eta)).max(), " h =", h(-eta).round(4))
