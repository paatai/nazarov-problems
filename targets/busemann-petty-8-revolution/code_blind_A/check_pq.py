"""Sanity checks (evidence only) for bodies invariant under O(p) x O(q), p, q >= 2 (formulas (1.4), (3.1) and (2.2) of the report).

(a) ellipsoids {|x|^2/e^2 + |y|^2/d^2 <= 1}: A_K(u_phi) = omega_{n-1} e^p d^q / h_K(u_phi);
(b) A'(phi) = (2 sin cos/(n-1)) int c^2 g'(|b|^2 + c^2 sin^2 phi) dsigma against a difference quotient, for bodies (|x|/Q)^a + (|y|/P)^b <= 1;
(c) curvature function: S_K density lam^{p-1} mu^{q-1} R for an ellipsoid equals (e^p d^q)^2 / h^{n+1}.
"""
import numpy as np
from math import pi, gamma
from check_identities import Body, dg_formula, ball, sph

X, W = np.polynomial.legendre.leggauss(160)
A1 = (X + 1) * pi / 4; W1 = W * pi / 4

def sphere_average(F, p, q):
    """average of F(|b|^2, c^2) over (a,b,c) in S^{n-2}, a in R^{p-1}, b in R^{q-1}, c in R"""
    al, th = np.meshgrid(A1, A1, indexing="ij")
    aa, bb, cc = np.cos(al), np.sin(al) * np.cos(th), np.sin(al) * np.sin(th)
    w = aa ** (p - 2) * bb ** (q - 2) * np.sin(al) * np.outer(W1, W1)
    vals = np.array([[F(b * b, c * c) for b, c in zip(rb, rc)] for rb, rc in zip(bb, cc)])
    return (w * vals).sum() / w.sum()

for p, q in ((2, 2), (2, 3), (3, 2)):
    n = p + q
    e, d = 1.3, 0.7
    g = lambda v: ((1 - v) / e ** 2 + v / d ** 2) ** (-(n - 1) / 2)
    for phi in (0.5, 1.2):
        s = np.sin(phi) ** 2; h = np.sqrt(e ** 2 * s + d ** 2 * (1 - s))
        A = ball(n - 1) * sphere_average(lambda b2, c2: g(b2 + c2 * s), p, q)
        lam, mu, R = e ** 2 / h, d ** 2 / h, e ** 2 * d ** 2 / h ** 3
        print(f"p={p} q={q} phi={phi}: A {A:.8f} exact {ball(n-1)*e**p*d**q/h:.8f} | "
              f"density {lam**(p-1)*mu**(q-1)*R:.8f} exact {(e**p*d**q)**2/h**(n+1):.8f}")
    K = Body(1.2, 0.8, 1.7, 2.4)
    rho = lambda v: K.rho(np.arccos(np.sqrt(v))) ** (n - 1)
    for phi in (0.6, 1.1):
        AA = lambda f: ball(n - 1) * sphere_average(lambda b2, c2: rho(b2 + c2 * np.sin(f) ** 2), p, q)
        num = (AA(phi + 1e-4) - AA(phi - 1e-4)) / 2e-4
        frm = 2 * np.sin(phi) * np.cos(phi) * ball(n - 1) * sphere_average(
            lambda b2, c2: c2 * dg_formula(K, b2 + c2 * np.sin(phi) ** 2, n), p, q)
        print(f"   A' numeric {num:+.6f} formula {frm:+.6f}")
