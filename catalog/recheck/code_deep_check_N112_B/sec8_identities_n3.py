# Curated by Paata Ivanisvili
"""n=3, Sections 7, 8, 9 (first part), 10: numerical test (double precision, product quadrature) of the area identity, the
curvature identities (div1),(div2),(swap),(Schange), the five scalar integrals, the bounds (pressureineq), the Gram inequality data
(mixed), Lemma 9.1 and Lemma 10.1 on explicit smooth even convex bodies of R^3 that are far from the ball.  No section equation is used."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from numpy.polynomial.legendre import leggauss, legval
rng = np.random.default_rng(3)
NT, NP = 120, 240
t, wt = leggauss(NT)
ph = 2 * np.pi * np.arange(NP) / NP
U = np.stack([(np.sqrt(1 - t[:, None] ** 2) * np.cos(ph)).ravel(), (np.sqrt(1 - t[:, None] ** 2) * np.sin(ph)).ravel(), np.repeat(t, NP)], 1)
WQ = np.repeat(wt / 2, NP) / NP
av = lambda f: float(np.sum(WQ * f))


class Body:
    """support function H(x)=sum_i sqrt(x'A_i x)*c_i (Minkowski sum of ellipsoids): smooth, positive curvature"""

    def __init__(s, mats, c):
        s.m, s.c = mats, c

    def eval(s, u):
        """values, gradient (3), Hessian (3x3) of the 1-homogeneous extension at unit vectors u"""
        h = np.zeros(len(u)); g = np.zeros((len(u), 3)); H = np.zeros((len(u), 3, 3))
        for A, c in zip(s.m, s.c):
            Au = u @ A; q = np.sqrt(np.einsum('ij,ij->i', Au, u))
            h += c * q; g += c * Au / q[:, None]
            H += c * (A[None] / q[:, None, None] - np.einsum('i,ij,ik->ijk', q ** -3, Au, Au))
        return h, g, H

    def geom(s, u):
        """F, v=nabla F (tangent vector in R^3), det A_F, tr A_F, v'Av, v'cof(A)v, R"""
        h, g, H = s.eval(u)
        v = g - h[:, None] * u
        tr = np.einsum('ijj->i', H)
        tr2 = np.einsum('ijk,ikj->i', H, H)
        det = (tr ** 2 - tr2) / 2
        vAv = np.einsum('ij,ijk,ik->i', v, H, v)
        w = np.einsum('ij,ij->i', v, v)
        return h, v, det, tr, vAv, tr * w - vAv, np.sqrt(h * h + w), g


def rand_body(k):
    M, c = [], []
    for _ in range(k):
        Q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
        M.append(Q @ np.diag(np.exp(rng.uniform(-1.2, 1.2, 3))) @ Q.T); c.append(rng.uniform(.3, 1))
    return Body(M, c)


worst = {}


def rec(name, a, b, scale=None):
    e = abs(a - b) / (scale or max(abs(a), abs(b), 1e-12))
    worst[name] = max(worst.get(name, 0), e)


def ineq(name, lhs_minus_rhs, scale=1):
    worst[name] = min(worst.get(name, 9e9), lhs_minus_rhs / scale)


P = lambda j, x: legval(x, [0] * j + [1])
for rep in range(6):
    K = rand_body(1 + rep % 3)
    h, b, det, tr, D, Pq, R, bp = K.geom(U)            # h=F for the body K; b=nabla h
    w = R ** 2 - h ** 2
    # polar body: support x=1/rho at nu=T(theta): x=1/R, R_x=1/h, |nabla x| = |b|/(hR); radial y=1/h
    Jac = h * det / R ** 3                              # dT: sigma -> sigma
    rec("mass", av(Jac), 1.0)
    # area identity for (h, rho): rho-integrals via T; rho=R, |grad rho|^2 = R^2 w/h^2
    gr2 = R ** 2 * w / h ** 2
    lhs = av(h ** 2) - av(Jac * R ** 2)
    rhs = .5 * av(w) + av(Jac * gr2 / (1 + np.sqrt(1 + gr2 / R ** 2)))
    rec("area3", lhs, rhs)
    # div1, div2 with test functions phi(F,R)
    for f, f1, f2 in ((lambda F, r: F ** 2 * r, lambda F, r: 2 * F * r, lambda F, r: F ** 2), (lambda F, r: np.sin(F) / r, lambda F, r: np.cos(F) / r, lambda F, r: -np.sin(F) / r ** 2), (lambda F, r: r ** 0 / F, lambda F, r: -1 / F ** 2, lambda F, r: 0 * r)):
        p, p1, p2 = f(h, R), f1(h, R), f2(h, R)
        rec("div1", av((2 * h * h - w) * p - h * w * p1), av((2 * p + w * p2 / R) * det + p1 * Pq + h * p2 / R * D))
        rec("div2", av(4 * h * w * p - w * w * p1), av(p * Pq + (3 * p + w * p2 / R) * D), abs(av(4 * h * w * p)) + 1e-9)
    # polar measures by direct evaluation of the polar body: x(nu)=1/rho_K(nu) computed at nu=T(theta) and curvature by formula A_{F'}=(R/F) M^-1 A^-1 M^-1
    # test (swap) through (div2) for the polar with phi=1:  <4 x |a|^2> = int dP_x+3 dD_x, dP_x <- T^*: dD_h.../..
    x_, ax2 = 1 / R, w / (h * R) ** 2                   # x and |nabla x|^2 at nu
    dDh, dPh = D, Pq
    dPx = dDh / (h ** 2 * R ** 4); dDx = dPh / (h ** 4 * R ** 2)     # densities wrt sigma(theta) after pull back
    rec("swap via div2 (phi=1)", av(Jac * 4 * x_ * ax2), av(dPx) + 3 * av(dDx))
    detx = 1 / (Jac) * 1.0                                          # det A_x * x/R_x^3 = 1/Jac  => det A_x = R_x^3/(x Jac)
    detAx = (1 / h) ** 3 / (x_ * Jac)
    p = x_; rec("swap via div1 (phi=x)", av(Jac * ((2 * x_ ** 2 - ax2) * x_ - x_ * ax2)), av(Jac * 2 * x_ * detAx) + av(dPx))
    # Schange: int phi(F,R) dS_h = < R_x/x^3 phi(1/R_x,1/x) > over nu
    rec("Schange", av(np.cos(h) * R ** 2 * det), av(Jac * (1 / h) / x_ ** 3 * np.cos(h) * R ** 2))
    # five scalar integrals (pressures); y=1/h radial of polar, q=nabla y=-b/h^2; rho=1/x with |nabla x|^2=|a|^2
    q2 = w / h ** 4; rho = R
    PP = av(dPx); P2 = av(dPx / x_ ** 2); Qh = av(dPh); Q2 = av(dPh / h ** 2); D1 = av(dDh)
    rec("PP", PP, 2 * (av(Jac * (x_ ** 3 - x_ * ax2)) - av(h ** -3.0)))
    rec("P2", P2, 2 * (av(1 / h + h * q2) - av(Jac * x_)))
    rec("Q", Qh, 2 * (av(h ** 3 - h * w) - av(Jac * rho ** 3)))
    rec("Q2", Q2, 2 * (av(Jac * (rho + rho ** 3 * ax2)) - av(h)))
    rec("D1", D1, (4 * av(h * w) - Qh) / 3)
    L, H = R.min(), R.max()
    ineq("L^2 PP<=P2", P2 - L * L * PP); ineq("P2<=H^2 PP", H * H * PP - P2); ineq("Q/H^2<=Q2", Q2 - Qh / H ** 2); ineq("Q2<=Q/L^2", Qh / L ** 2 - Q2)
    ineq("L^4P2<=D1", D1 - L ** 4 * P2); ineq("D1<=H^4P2", H ** 4 * P2 - D1)
print("identities, worst relative errors:")
for k, v in worst.items():
    if "<=" not in k:
        print("   %-28s %.1e" % (k, v))
print("inequalities, smallest slack:")
for k, v in worst.items():
    if "<=" in k:
        print("   %-28s %.3e" % (k, v))
assert all(v < 1e-6 for k, v in worst.items() if "<=" not in k) and all(v > -1e-9 for k, v in worst.items() if "<=" in k)
