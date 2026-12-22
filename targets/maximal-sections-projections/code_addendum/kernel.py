"""Curated by Paata Ivanisvili

Kernel of the quadratic term R in  phi G = (1/2) theta A^{-1}V + R[G],  dimension d >= 4 (evidence only; the proof is in the text).
alpha = (d-2)/2, T(z) = P(t >= z), v = 1/S^2, S = 1, x <= y < 1:
   2 R(1;x,y) = (2/Gamma(alpha)) (W^alpha F)(1),   F(v) = x (1-x^2 v)^(alpha-1) T(y sqrt v) + y (1-y^2 v)^(alpha-1) [T(x sqrt v) - T(x/y)]  for v < 1/y^2.
 1. moments: int int 2R x^i y^j dx dy/(x y) = b(i+j)/(b(i) b(j)) - 1/b(i) - 1/b(j),  b(q) = q / E t^q;
 2. minimum of 2R/(xy) on a grid;  3. minimum of (-d/dv)^n F, n = alpha (d even), alpha + 1/2 (d odd), the function whose positivity is proved.
"""
import numpy as np
from math import comb
from scipy.special import gamma, betainc, poch


def make(al):
    half = al != int(al); p = int(al); n = p + 1 if half else p; c = 2 * gamma(al + .5) / (np.sqrt(np.pi) * gamma(al))
    ff = lambda a, j: np.prod([a - i for i in range(j)]) if j else 1.0
    pw = lambda x, X, j: ff(al - 1, j) * x ** (2 * j) * X ** (al - 1 - j) if ff(al - 1, j) else 0 * X      # (-d)^j (1-x^2 v)^(al-1), X = 1 - x^2 v
    TT = lambda X: betainc(al, .5, X)                                                                    # T(z), X = 1 - z^2
    mT = lambda y, Y, v, i: c / 2 * y * sum(comb(i - 1, l) * poch(.5, l) * v ** (-.5 - l) * pw(y, Y, i - 1 - l) for l in range(i))   # (-d)^i T(y sqrt v)

    def D(x, y, v, X, Y):
        T1 = TT(Y); T2 = TT(X) - TT(1 - x * x / (y * y))
        return x * (pw(x, X, n) * T1 + sum(comb(n, j) * pw(x, X, j) * mT(y, Y, v, n - j) for j in range(n))) + y * (pw(y, Y, n) * T2 + sum(comb(n, j) * pw(y, Y, j) * mT(x, X, v, n - j) for j in range(n)))
    ga, wa = np.polynomial.legendre.leggauss(60); a = np.pi / 4 * (1 + ga); wa = wa * np.pi / 4

    def K(x, y):                                                                                         # arrays, x < y
        if not half: return 2 / gamma(al) * D(x, y, np.ones_like(x), 1 - x * x, 1 - y * y)
        out = np.zeros_like(x); V = 1 / (y * y)
        for ai, wi in zip(a, wa):                                                                        # v = 1 + (V-1) sin^2 a
            v = 1 + (V - 1) * np.sin(ai) ** 2; out = out + wi * D(x, y, v, 1 - x * x * v, (1 - y * y) * np.cos(ai) ** 2) * 2 * np.sqrt(V - 1) * np.cos(ai)
        return 2 / gamma(al) / np.sqrt(np.pi) * out
    lam = lambda q: gamma(al + .5) * gamma((q + 1) / 2) / (gamma(.5) * gamma(q / 2 + al + .5)); b = lambda q: q / lam(q)
    return K, b, D, n


if __name__ == "__main__":
    g, w = np.polynomial.legendre.leggauss(80); u = (1 + g) / 2; w = w / 2
    y = 1 - u[:, None] ** 2; wy = 2 * u * w; s = 1 - u[None, :] ** 2; y, s = np.broadcast_arrays(y, s); W2 = wy[:, None] * wy[None, :]
    for d in (4, 5, 6, 7, 8, 9, 10, 11, 13, 16, 21, 30):
        K, b, D, n = make((d - 2) / 2); k = K(y * s, y); out = []
        for i, j in ((1, 1), (2, 4), (.5, 3)):
            I = np.sum(W2 * k * ((y * s) ** i * y ** j + (y * s) ** j * y ** i) / (y * s)); out.append(I / (b(i + j) / (b(i) * b(j)) - 1 / b(i) - 1 / b(j)) - 1)
        md = min(np.min(D(y * s, y, 1 + (1 / y ** 2 - 1) * q, 1 - (y * s) ** 2 * (1 + (1 / y ** 2 - 1) * q), (1 - y ** 2) * (1 - q)) / (y * y * s)) for q in np.linspace(0, .98, 25))
        print(f"d={d:2d}: moments {out[0]:+.0e} {out[1]:+.0e} {out[2]:+.0e};  min 2R/(xy) = {np.min(k / (y * y * s)):.3e};  min (-d/dv)^{n}F/(xy) = {md:.3e}")
