# Curated by Paata Ivanisvili
"""H_A on the line: local formula and scattering formula.
x_{2n} = 2(p_n - 1), x_{2n+1} = q_n;  J e_n = p_n e_{n-1} + q_n e_n + p_{n+1} e_{n+1}."""
import numpy as np
from numpy.polynomial import polynomial as P
from scipy.integrate import quad


def moments(kmax):
    """(1/pi) int_{-2}^2 t^k sqrt(4-t^2) dt = 2 * Catalan(k/2)."""
    from math import comb
    return [0.0 if k % 2 else 2.0 * comb(k, k // 2) / (k // 2 + 1) for k in range(kmax + 1)]


def phi_poly(A):
    """Phi with Phi(0)=0, Phi'(z) = zA(z) - (1/pi) int (A(t)-A(z))/(t-z) sqrt(4-t^2) dt; and c_A."""
    A = np.asarray(A, dtype=float)
    d = len(A) - 1
    mu = moments(d + 1)
    dPhi = np.zeros(d + 2)
    dPhi[1:d + 2] += A
    # (t^k - z^k)/(t-z) = sum_{i=0}^{k-1} t^i z^{k-1-i}
    for k in range(1, d + 1):
        for i in range(k):
            dPhi[k - 1 - i] -= A[k] * mu[i]
    Phi = np.concatenate([[0.0], dPhi / np.arange(1, d + 3)])
    cA = sum(A[k] * mu[k] for k in range(d + 1))
    return Phi, cA


def matrices(p, q):
    n = len(q)
    J = np.diag(q) + np.diag(p[1:], 1) + np.diag(p[1:], -1)
    return J


def H_local(p, q, A):
    """p, q arrays of equal length n (p[i], q[i] at site i); 1 and 0 outside. Exact (dense matrix powers)."""
    Phi, cA = phi_poly(A)
    L = len(Phi)
    n = len(q)
    pp = np.concatenate([np.ones(2 * L), p, np.ones(2 * L)])
    qq = np.concatenate([np.zeros(2 * L), q, np.zeros(2 * L)])
    J, J0 = matrices(pp, qq), matrices(np.ones_like(pp), np.zeros_like(qq))

    def pol(M):
        R = np.zeros_like(M)
        I = np.eye(len(M))
        for c in Phi[::-1]:
            R = R @ M + c * I
        return np.diag(R)

    d = pol(J) - pol(J0)
    return np.sum(d[L:-L]) - cA * np.sum(np.log(p))


def a2(p, q, phi):
    """|a(phi)|^2 for y = 2 cos phi: u_n = e^{i n phi} on the right, u = a e^{i n phi} + b e^{-i n phi} on the left."""
    n = len(q)
    y = 2 * np.cos(phi)
    # sites 0..n-1; p[i] couples i-1 and i; p_n = 1
    un1 = np.exp(1j * (n + 1) * phi)  # u_{n+1}
    un = np.exp(1j * n * phi)
    # equation at site i: p_i u_{i-1} + q_i u_i + p_{i+1} u_{i+1} = y u_i
    pe = np.concatenate([p, [1.0]])
    u1, u0 = un, None
    # site n: p_n=1,q_n=0 free: u_{n-1}
    u_prev = (y * un - un1) / 1.0 if False else None
    up, uc = un1, un  # u_{i+1}, u_i with i=n
    # site n equation: pe[n] * u_{n-1} + 0 * u_n + 1 * u_{n+1} = y u_n
    um = (y * uc - up) / pe[n]
    up, uc = uc, um  # now i = n-1
    for i in range(n - 1, -1, -1):
        um = ((y - q[i]) * uc - pe[i + 1] * up) / pe[i]
        up, uc = uc, um
    # now uc = u_{-1}, up = u_0 ; free region for sites <= -1 (coupling p_0 between -1 and 0 used); u_{-2}:
    um = y * uc - pe[0] * up
    # uc = u_{-1}, um = u_{-2}: a e^{-i phi} + b e^{i phi} = uc, a e^{-2i phi} + b e^{2 i phi} = um
    a = (uc * np.exp(1j * phi) - um) / (1 - np.exp(-2j * phi)) * np.exp(1j * phi) * np.exp(-1j * phi)
    a = (um - uc * np.exp(1j * phi)) / (np.exp(-2j * phi) - 1)
    return np.abs(a) ** 2


def F_A(y, A):
    s = abs(y)
    if s <= 2:
        return 0.0
    sg = 1 if y > 0 else -1
    val, _ = quad(lambda r: 2 * r * P.polyval(sg * (2 + r * r), A) * np.sqrt((2 + r * r) ** 2 - 4), 0, np.sqrt(s - 2), epsabs=1e-14, epsrel=1e-12)
    return val


def H_scatt(p, q, A, pad=400, G=200001):
    phi = np.linspace(0, np.pi, G)[1:-1]
    y = 2 * np.cos(phi)
    integrand = P.polyval(y, A) * 4 * np.sin(phi) ** 2 * 0.5 * np.log(np.maximum(a2(p, q, phi), 1.0))
    I = np.sum(integrand) * (np.pi / (G - 1)) / np.pi
    pp = np.concatenate([np.ones(pad), p, np.ones(pad)])
    qq = np.concatenate([np.zeros(pad), q, np.zeros(pad)])
    ev = np.linalg.eigvalsh(matrices(pp, qq))
    ev = ev[np.abs(ev) > 2 + 1e-9]
    return I + sum(F_A(e, A) for e in ev), I, ev


def Apoly(k, x0k=0):
    """(4-y^2)^{2k} * y^{2 x0k}"""
    A = np.array([1.0])
    for _ in range(2 * k):
        A = P.polymul(A, [4.0, 0.0, -1.0])
    for _ in range(2 * x0k):
        A = P.polymul(A, [0.0, 1.0])
    return A
