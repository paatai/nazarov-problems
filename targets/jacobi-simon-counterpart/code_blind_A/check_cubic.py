# Curated by Paata Ivanisvili
"""Numerical checks (evidence only) for the blind reconstruction A.

(1) quadratic and cubic parts of the whole-line functional H_A against the closed form symbols
    c3p(z1,z2,z3) = (1/4) sum_i a(z_i) t_j t_k,  t = (z+1)/(z-1),  z1 z2 z3 = 1
    c3m(z1,z2,z3) = c3p[a(-.)](-z1,-z2,-z3),                       z1 z2 z3 = -1
(2) the whole-line sum rule H_A = (1/4pi) int a 4 sin^2 log(1+|B|^2) + sum F_A(E).
"""
import numpy as np
from numpy.polynomial import polynomial as P

rng = np.random.default_rng(1)


def laurent_a(A):
    """coefficients of a(zeta)=A(zeta+1/zeta), array index n+deg"""
    d = len(A) - 1
    out = np.zeros(2 * d + 1)
    for k, c in enumerate(A):
        p = np.array([1.0])
        for _ in range(k):
            p = np.convolve(p, [1.0, 0.0, 1.0])
        out[d - k:d + k + 1] += c * p
    return out  # a_n = out[n+d]


def d_coeffs(A):
    a = laurent_a(A)
    D2 = np.array([1.0, 0, -2.0, 0, 1.0])
    dd = np.convolve(a, D2)
    return dd  # index n + deg+2


def build_J(x, pad, scale=1.0):
    """x: dict j->value, j even: 2(p_{j/2}-1), j odd: q_{(j-1)/2}. sites -pad..pad+max"""
    jm = max(x) // 2 + pad
    n0 = -pad
    sites = np.arange(n0, jm + 1)
    n = len(sites)
    J = np.zeros((n, n))
    for i, s in enumerate(sites):
        J[i, i] = scale * x.get(2 * s + 1, 0.0)
        if i > 0:
            J[i, i - 1] = J[i - 1, i] = 1 + scale * x.get(2 * s, 0.0) / 2
    return J


def cheb_traces(J, K):
    """traces of T_k(J), T_0=2, T_1=J"""
    n = len(J)
    T0 = 2 * np.eye(n)
    T1 = J.copy()
    tr = [np.trace(T0), np.trace(T1)]
    for _ in range(2, K + 1):
        T0, T1 = T1, J @ T1 - T0
        tr.append(np.trace(T1))
    return np.array(tr)


def H_A(A, x, scale=1.0):
    dd = d_coeffs(A)
    m = (len(dd) - 1) // 2
    pad = m + 3
    J = build_J(x, pad, scale)
    J0 = build_J(x, pad, 0.0)
    t = cheb_traces(J, m) - cheb_traces(J0, m)
    val = sum(dd[m + k] / k * t[k] for k in range(1, m + 1))
    logs = sum(np.log(1 + scale * v / 2) for j, v in x.items() if j % 2 == 0)
    return val + dd[m] * logs


def a_of(A, z):
    return P.polyval(z + 1 / z, A)


def form3(A, x):
    """evaluate the cubic form from the symbols by exact quadrature on a shifted grid"""
    M = 64
    js = np.array(sorted(x))
    xs = np.array([x[j] for j in js], float)
    sh1, sh2 = 0.1234, 0.0771
    g1 = 2 * np.pi * np.arange(M) / M + sh1
    g2 = 2 * np.pi * np.arange(M) / M + sh2
    f1, f2 = np.meshgrid(g1, g2, indexing="ij")

    def hat(f):
        return np.tensordot(np.exp(-1j * f[..., None] * js), xs, axes=([-1], [0]))

    t = lambda z: (z + 1) / (z - 1)
    z1, z2 = np.exp(1j * f1), np.exp(1j * f2)
    z3 = 1 / (z1 * z2)
    c = 0.25 * (a_of(A, z1) * t(z2) * t(z3) + a_of(A, z2) * t(z1) * t(z3) + a_of(A, z3) * t(z1) * t(z2))
    plus = np.mean(c * hat(f1) * hat(f2) * hat(-f1 - f2)) / 6
    w3 = -1 / (z1 * z2)
    y1, y2, y3 = -z1, -z2, -w3
    cm = 0.25 * (a_of(A, z1) * t(y2) * t(y3) + a_of(A, z2) * t(y1) * t(y3) + a_of(A, w3) * t(y1) * t(y2))
    minus = np.mean(cm * hat(f1) * hat(f2) * hat(np.pi - f1 - f2)) / 6
    return plus, minus


def transfer(x, phi):
    w = np.exp(1j * phi)
    D = w - 1 / w
    M = np.eye(2, dtype=complex)
    for j in sorted(x):
        v = x[j]
        if j % 2:
            Mj = np.eye(2, dtype=complex) + v / D * np.array([[1, w ** (-(j - 1))], [-w ** (j - 1), -1]])
        else:
            p = 1 + v / 2
            s, c = (p - 1 / p) / 2, (p + 1 / p) / 2
            C = (w + 1 / w) / D
            Mj = np.array([[c + s * C, 2 * s * w ** (-(j - 1)) / D], [-2 * s * w ** (j - 1) / D, c - s * C]])
        M = M @ Mj
    return M


def sumrule(A, x):
    n = 20000
    ph = (np.arange(n) + 0.5) * np.pi / n
    vals = np.array([np.log(1 + abs(transfer(x, f)[1, 0]) ** 2) for f in ph])
    integ = np.mean(P.polyval(2 * np.cos(ph), A) * 4 * np.sin(ph) ** 2 * vals) / 2
    J = build_J(x, 400)
    ev = np.linalg.eigvalsh(J)
    ev = ev[np.abs(ev) > 2 + 1e-9]
    F = 0.0
    for E in ev:
        k = np.arccosh(abs(E) / 2)
        u = (np.arange(4000) + 0.5) * k / 4000
        F += np.mean(P.polyval(np.sign(E) * 2 * np.cosh(u), A) * 4 * np.sinh(u) ** 2) * k
    return integ, F


if __name__ == "__main__":
    for trial in range(3):
        deg = [1, 2, 4][trial]
        A = rng.normal(size=deg + 1)
        x = {j: rng.normal() for j in range(2, 10)}
        # Taylor coefficients in the scale by a 9-point polynomial fit
        s = 0.05 * np.arange(-6, 7)
        y = np.array([H_A(A, x, t) for t in s])
        co = np.polyfit(s, y, 12)[::-1]
        quad = 0.0
        a = laurent_a(A)
        for j in x:
            for k in x:
                if abs(j - k) <= deg:
                    quad += 0.5 * a[deg + j - k] * x[j] * x[k]
        p, m = form3(A, x)
        print("deg", deg, "| lin %.1e | quad %.8f vs %.8f | cubic %.8f vs %.8f (imag %.1e)" % (
            abs(co[1]), co[2], quad, co[3], (p + m).real, abs((p + m).imag)))
    B = np.array([0.3, 1.0])
    A = P.polymul(B, B)
    x = {2: 0.3, 3: 0.8, 4: -0.4, 5: -0.2, 7: 0.9, 8: 0.35}
    print("sum rule: H_A = %.8f ; integral + F = %.8f + %.8f = %.8f" % ((H_A(A, x),) + sumrule(A, x) + (sum(sumrule(A, x)),)))
