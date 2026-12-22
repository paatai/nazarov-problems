# Curated by Paata Ivanisvili
# Own test (evidence only) of the two limit functionals behind Section 4 of the paper, in double precision.
# (a) x_j = lam U(lam^{1/2} j), A with a double zero at 2 (and one at -2): H_A(x)/lam^{7/2} should tend to
#     A_1 int (U''^2/2 + (5/4)U^2 U'' + (5/8)U^4) ds.
# (b) x_j = lam[U + (-1)^j W + 2Re(Z zeta^j)](lam j) - lam^2 K_sharp, double zeros at 2, -2 and 2cos(th): H_A(x)/lam^3 -> int
#     D(|Z'|^2 - g Im(conj(Z) Z') + g^2|Z|^2/4) + A_z|Z|^4 + (5/8)(A_1U^4 + A_{-1}W^4), g = U cot(th/2) - W tan(th/2).
#     The sign of the W part of the cross term is not tested in code/check_formulas.py.
import numpy as np
from theorem2_growth import local_terms

trap = lambda f, s: float(((f[1:] + f[:-1]) / 2 * np.diff(s)).sum())


def H(x, A):                                       # x on j = 0..2M-1, zero near both ends
    q, p = x[1::2], 1 + x[0::2] / 2
    return local_terms(p, q, A)[30:-30].sum()


def poly(roots):
    P = np.poly1d([1.0])
    for r in roots:
        P = P * np.poly1d([1.0, -r])
    return P


for roots, name in (([2, 2], "(x-2)^2"), ([2, 2, -2, -2], "(4-x^2)^2"), ([2, 2, 0.5, 0.5], "(x-2)^2(x-1/2)^2")):
    P = poly(roots)
    A1 = np.polyval(P.deriv(2), 2.0) / 2
    s = np.linspace(-12, 12, 200001)
    U = lambda s: 0.9 * np.exp(-s**2 / 2) * (1 - 0.8 * s)
    d1 = np.gradient(U(s), s); d2 = np.gradient(d1, s)
    pred = A1 * trap(d2**2 / 2 + 1.25 * U(s)**2 * d2 + 0.625 * U(s)**4, s)
    out = []
    for lam in (0.02, 0.005, 0.00125):
        M = int(11 / lam**0.5) + 40
        j = np.arange(-2 * M, 2 * M)
        out.append(H(lam * U(lam**0.5 * j), P.c[::-1]) / lam**3.5)
    print("(a) A = %s: H/lam^(7/2) = %s, predicted %.5f" % (name, np.round(out, 5), pred))

th = 1.1
P = poly([2, 2, -2, -2] + [2 * np.cos(th)] * 2)
Az, A1, Am = [np.polyval(P.deriv(2), y) / 2 for y in (2 * np.cos(th), 2.0, -2.0)]
D, c1, c2 = 4 * Az * np.sin(th)**2, 1 / np.tan(th / 2), np.tan(th / 2)
for u0, w0 in ((0.7, 0.0), (0.0, 0.6), (0.5, -0.7)):
    U = lambda s: u0 * np.exp(-(s / 4)**2)
    W = lambda s: w0 * np.exp(-(s / 3)**2)
    Z = lambda s: 0.6 * np.exp(-(s / 3)**2 + 0.9j * np.sin(s / 2))
    s = np.linspace(-20, 20, 400001)
    z, dz = Z(s), np.gradient(Z(s), s)
    g = U(s) * c1 - W(s) * c2
    base = Az * np.abs(z)**4 + 0.625 * (A1 * U(s)**4 + Am * W(s)**4) + D * (np.abs(dz)**2 + g**2 * np.abs(z)**2 / 4)
    cross = D * g * np.imag(np.conj(z) * dz)
    out = []
    for lam in (0.02, 0.01, 0.005):
        M = int(9 / lam) + 40
        j = np.arange(-2 * M, 2 * M)
        t = lam * j
        zz = Z(t)
        osc = 2 * np.real(zz**2 * np.exp(2j * th * j))
        # K_sharp: products of zeta, conj(zeta) with frequencies +-zeta^2, +-zeta^-2 (the frequencies 1 and -1 are zeros of b)
        K = -(c1**2 + (-1.0)**j * c2**2) / 8 * osc
        x = lam * (U(t) + (-1.0)**j * W(t) + 2 * np.real(zz * np.exp(1j * th * j))) - lam**2 * K
        out.append(H(x, P.c[::-1]) / lam**3)
    print("(b) U0=%g, W0=%g: H/lam^3 = %s, predicted %.5f (with the opposite sign of the cross term %.5f)" % (
        u0, w0, np.round(out, 5), trap(base - cross, s), trap(base + cross, s)))
