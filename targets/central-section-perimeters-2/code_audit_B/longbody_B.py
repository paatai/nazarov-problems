# Independent check of Lemma 9.2: the pole conditions c^2 D_i A_k for long bodies with exact spherical ends against their limits
#   I_2i L(A_k) + I_(2i+2) m(A_k),  L(a) = int psi a, m(a) = int a.
# Profile (the family used in Section 12 of the text): psi = (1-w) exp(-v^2) + w v^2 exp(-v^2), G = 1 + q/c^2, q'' = psi, for v <= v_c.
import sys
import numpy as np
from scipy.special import erf
from scipy.optimize import brentq
from mode4_B import Body, Solution, nodes, T4, xg, wg

sp = np.sqrt(np.pi)


def body(c, w):
    E = lambda v: np.exp(-v * v)
    q = lambda v: (1 - w) * (v * sp / 2 * erf(v) - (1 - E(v)) / 2) + w * (v * (sp / 4 * erf(v) - v / 2 * E(v)) - (1 - (1 + v * v) * E(v)) / 2)
    q1 = lambda v: (1 - w) * sp / 2 * erf(v) + w * (sp / 4 * erf(v) - v / 2 * E(v))
    q2 = lambda v: ((1 - w) + w * v * v) * E(v)
    p0, p1 = (1 - w) * sp / 2 + w * sp / 4, 0.5
    nu, th = 1 - p1 / c ** 2, p0 / c ** 2
    h = np.hypot(nu, th)
    Rc = (1 - th * c) / h
    vc = (c + Rc * th / h) / (Rc * nu / h)
    B = np.sqrt((c / Rc) ** 2 - 1)
    return Body(lambda v: 1 + q(v) / c ** 2, lambda v: q1(v) / c ** 2, lambda v: q2(v) / c ** 2), vc, B


def matrix(c, w):
    bd, vc, B = body(c, w)
    e = np.concatenate([np.arange(0, 6, .5), np.linspace(6, vc, max(1, int(np.ceil((vc - 6) / 1.0))) + 1)]) if vc > 6.2 else np.linspace(0, vc, 13)
    A = Solution(bd, e)

    def Lam(P):
        v, q = nodes(P, e, top=vc)
        return (1 + P * P) * ((q * bd.k(P * P - v * v, v) * T4(v / P)) @ A(v))

    W = lambda i, x: x ** (2 * i) * np.sqrt(1 - x * x) * B * B / (x * x + B * B)
    D = np.zeros((2, 2))
    x0 = B / (2 * vc)                                                        # P >= 2 v_c: Gauss-Legendre in x
    for x, u in zip(x0 * (xg + 1) / 2, wg * x0 / 2):
        l = Lam(B / x)
        for i in (0, 1):
            D[i] += u * W(i, x) * l
    s1 = np.arcsinh(np.sqrt(3) * vc)                                         # v_c < P < 2 v_c: P^2 = v_c^2 + sinh(s)^2
    n = int(np.ceil(s1 / 1.0))
    for a in range(n):
        for s, u in zip((a + (xg + 1) / 2) * s1 / n, wg * s1 / n / 2):
            P = np.sqrt(vc ** 2 + np.sinh(s) ** 2)
            l = Lam(P)
            for i in (0, 1):
                D[i] += u * np.sinh(s) * np.cosh(s) / P * B / P ** 2 * W(i, B / P) * l
    return c * c * D, A


I = {0: np.pi / 4, 2: np.pi / 16, 4: np.pi / 32}


def limit(w, A):
    psi = lambda v: ((1 - w) + w * v * v) * np.exp(-v * v)
    Lp, m = A.integral(psi), A.integral(lambda v: np.ones_like(v))
    return np.array([I[0] * Lp + I[2] * m, I[2] * Lp + I[4] * m]), Lp, m


if __name__ == '__main__':
    cyl = Body(lambda v: np.ones_like(v), lambda v: 0 * v, lambda v: 0 * v)
    A0 = Solution(cyl, np.concatenate([np.arange(0, 12, .5), np.arange(12, 60.5, 1.)]))
    m = A0.integral(lambda v: np.ones_like(v)) * 1.0
    f = lambda w: np.linalg.det(limit(w, A0)[0])
    print('limit: zero of the determinant at w = %.4f; L(A_*) at w = 0.5, 1: %.5f %.5f' % (
        brentq(f, 0.5, 1.2), *[limit(w, A0)[1] @ np.array([m[1], -m[0]]) for w in (0.5, 1.0)]))
    for c in (6., 12., 24., 48.):
        g = lambda w: np.linalg.det(matrix(c, w)[0])
        M = matrix(c, 0.8)[0]
        print('c = %4.0f: c^2 D at w = 0.8:' % c, M.ravel(), ' limit:', limit(0.8, A0)[0].ravel(), flush=True)
        w0 = brentq(g, 0.4, 1.1, xtol=1e-6)
        print('          det(w=0.4) = %+.3e, det(w=1.1) = %+.3e, zero at w = %.4f' % (g(0.4), g(1.1), w0), flush=True)
