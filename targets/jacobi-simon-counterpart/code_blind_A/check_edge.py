# Curated by Paata Ivanisvili
"""Numerical evidence for the constants used in P5 (double zeros at +-2). All densities are per index j."""
import numpy as np
from numpy.polynomial import polynomial as P
from check_resonance import density
from check_cubic import H_A

lin = lambda r: np.array([-r, 1.0])
sq = lambda r: P.polymul(lin(r), lin(r))
sgn = lambda j: np.where(j % 2 == 0, 1.0, -1.0)

# (1) constant background: (5/8)(A_+ v_+^4 + A_- v_-^4)
A = P.polymul(sq(2), sq(-2))
for vp, vm in ((1, 0), (0, 1), (1, 1), (-1, 0.5)):
    r = [density(A, lambda j, l=l: l * (vp + sgn(j) * vm) * np.ones(len(j)), n=4000) / 2 / l ** 4 for l in (0.04, 0.02)]
    print("background", vp, vm, r, "predicted", 5 / 8 * 16 * (vp ** 4 + vm ** 4))

# (2) slowly varying V, A = (x-2)^2:  H = lam^{7/2} int (V''^2/2 + (5/4) V^2 V'' + (5/8) V^4)
V = lambda t: np.exp(-t ** 2) * (1 + t)
h = 1e-3
t = np.arange(-9, 9, h)
v = V(t)
v2 = np.gradient(np.gradient(v, h), h)
for s in (1.0, -1.0):
    pred = np.sum(v2 ** 2 / 2 + 1.25 * s * v ** 2 * v2 + 0.625 * v ** 4) * h
    for l in (0.05, 0.02, 0.01):
        L = int(7 / np.sqrt(l))
        x = {j: s * l * V(np.sqrt(l) * j) for j in range(-L, L + 1)}
        x = {j + 2 * L + 2: val for j, val in x.items()}
        print("KdV functional sign", s, "lam", l, H_A(sq(2), x) / l ** 3.5, "predicted", pred)

# (3) no cross terms: A = (x-2)^2 (x-x0)^2, background v + resonant wave with shifted frequency
th = 1.1
x0 = 2 * np.cos(th)
A = P.polymul(sq(2), sq(x0))
c2, t2 = 1 / np.tan(th / 2) ** 2, np.tan(th / 2) ** 2


def X(l, v, amp, tau=0.3):
    sig = l * v / np.tan(th / 2) / 2
    # exact resonance: q + 2p cos(th') = x0 with p = 1 + l v/2, q = l v
    thp = np.arccos((x0 - l * v) / (2 + l * v))

    def f(j):
        w = l * amp * np.cos(thp * j + tau)
        k = (l * amp) ** 2 / 8 * (c2 + sgn(j) * t2) * np.sin(thp * j + tau) ** 2 - (l * amp) ** 2 / 16 * c2
        return l * v + w - k

    return f


Ap = (2 - x0) ** 2
for v, amp in ((0, 1), (1, 0), (1, 1), (-1, 1), (0.5, 1)):
    r = [density(A, X(l, v, amp), n=60000) / 2 / l ** 4 for l in (0.08, 0.04, 0.02)]
    print("v", v, "amp", amp, ["%.5f" % q for q in r], "edge part", 5 / 8 * Ap * v ** 4)
