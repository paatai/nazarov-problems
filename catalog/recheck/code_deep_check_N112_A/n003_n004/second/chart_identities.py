# Curated by Paata Ivanisvili
"""Floating point test (not part of the proof) of the polar chart identities (F4), n = 3, and (G4), n = 4, before any sign is used:
  <J_1(R_x,x)> + <J_2(y,S)> + sum of int (coefficient)*(minor of A) = 0
for random polynomials and a body of revolution K° with the support function x = f(phi) (phi = angle to the axis; not centrally symmetric).
<J_2(y,S)> is computed directly on the sphere of the normals of K, with y = 1/h and the derivative of h with respect to the angle."""
import numpy as np
rng = np.random.default_rng(5)
g, wg = np.polynomial.legendre.leggauss(400)
ph = (g + 1) * np.pi / 2
wq = wg * np.pi / 2
c = rng.uniform(-1, 1, 5) * np.array([.12, .05, .02, .008, .003])           # x = 1 + sum c_k cos((k+1) phi)
k = np.arange(1, 6)
f = 1 + (c * np.cos(np.outer(ph, k))).sum(1)
f1 = -(c * k * np.sin(np.outer(ph, k))).sum(1)
f2 = -(c * k ** 2 * np.cos(np.outer(ph, k))).sum(1)
f3 = (c * k ** 3 * np.sin(np.outer(ph, k))).sum(1)
al = f2 + f                                                                  # A in the direction of the meridian
be = f1 / np.tan(ph) + f                                                     # A in the other directions
assert al.min() > 0 and be.min() > 0
R, x, w = np.hypot(f, f1), f, f1 ** 2


class Poly:
    """random polynomial of degree <= 4 in (R, x)"""

    def __init__(s):
        s.c = np.triu(rng.uniform(-1, 1, (5, 5)))[:, ::-1]

    def __call__(s, R, x, dR=0, dx=0):
        t = 0
        for i in range(5):
            for j in range(5 - i):
                if i >= dR and j >= dx:
                    t = t + s.c[i, j] * (i if dR else 1) * (j if dx else 1) * R ** (i - dR) * x ** (j - dx)
        return t


# the polar body: normal angle psi(phi), h = 1/R; everything as functions of psi
psi_ang = ph + np.arctan2(f1, f)
dpsi = 1 + (f2 * f - f1 ** 2) / (f ** 2 + f1 ** 2)
h = 1 / R
dh = (-(f * f1 + f1 * f2) / R ** 3) / dpsi                                   # dh/dpsi
y = 1 / h
q = -dh / h ** 2                                                             # dy/dpsi
S = y ** 2 / np.sqrt(y ** 2 + q ** 2)
print('S = x at the corresponding point: max error %.1e' % np.abs(S - x).max())
for n in (3, 4):
    m1 = wq * np.sin(ph) ** (n - 2)
    m2 = wq * dpsi * np.sin(psi_ang) ** (n - 2)                              # measure of the normals, computed directly
    m1, m2 = m1 / (wq * np.sin(ph) ** (n - 2)).sum(), m2 / (wq * np.sin(ph) ** (n - 2)).sum()
    jac = x * al * be ** (n - 2) / R ** n
    print('n = %d: Jacobian x det A / R^n: max error %.1e, total mass - 1 = %.1e' % (n, np.abs(m2 - m1 * jac).max() / m1.max(), m2.sum() - 1))
    for trial in range(3):
        F, G, P = Poly(), Poly(), Poly()
        w2 = y ** 2 - S ** 2
        if n == 3:
            J1 = -2 * x * F(R, x) + F(R, x, 0, 1) * w
            J2 = -2 * P(y, S) / y - P(y, S, 1, 0) * w2 / S ** 2
            Ca = F(R, x) + F(R, x, 1, 0) * w / R + P(R, x) / R ** 2
            Cg = F(R, x) + P(R, x) / x ** 2 - P(R, x, 0, 1) * w / (x * R ** 2)
            rest = Ca * al + Cg * be
        else:
            J1 = -3 * x * F(R, x) + F(R, x, 0, 1) * w
            J2 = -3 * P(y, S) / y - P(y, S, 1, 0) * w2 / S ** 2
            Cal = F(R, x) + F(R, x, 1, 0) * w / R - 2 * x * G(R, x)
            Cga = F(R, x) - 2 * x * G(R, x) + G(R, x, 0, 1) * w
            CD = 2 * G(R, x) + P(R, x) / (R * x ** 2) - P(R, x, 0, 1) * w / (x * R ** 3)
            CE = 2 * G(R, x) + G(R, x, 1, 0) * w / R + P(R, x) / R ** 3
            rest = Cal * al + Cga * 2 * be + CD * be ** 2 + CE * 2 * al * be
        parts = (J1 * m1).sum(), (J2 * m2).sum(), (rest * m1).sum()
        print('   parts %.6f %.6f %.6f   sum %.1e' % (parts + (sum(parts),)))
