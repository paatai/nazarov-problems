"""Numerical check of the transform identity (5.3), (L - E) U(E) = alpha*y1 - beta*y0, in a finite-dimensional model
(signs and boundary terms only; not used in any proof).

Model: L = -A with a complex non-normal matrix A whose spectrum has large real part, V_1(t) a complex step potential.
u is the solution of u'' + V_1 u + L u = 0 on [0, inf) that decays at infinity; for moderate E all integrals converge.
"""
import numpy as np
from scipy.linalg import expm, sqrtm

rng = np.random.default_rng(7)
d = 4
A = np.diag([30.0, 35.0, 42.0, 50.0]).astype(complex)
A += np.triu(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)), 1) * 3 + 1j * np.diag(rng.normal(size=d))
L = -A
Id = np.eye(d)
edges = np.array([0.0, 0.3, 0.7, 1.1, 1.6])
vals = [0.8 + 0.5j, -1.0 + 0.2j, 0.3 - 0.9j, -0.4 - 0.4j]
vinf = 0.2 + 0.1j

# decaying solution for t >= edges[-1]: u' = -S u, S = sqrt(A - vinf), Re spec S > 0
S = sqrtm(A - vinf * Id)
uT = rng.normal(size=d) + 1j * rng.normal(size=d)
state = np.concatenate([uT, -S @ uT])


def block(v):
    M = np.zeros((2 * d, 2 * d), complex)
    M[:d, d:] = Id
    M[d:, :d] = -(v * Id + L)
    return M


gl_x, gl_w = np.polynomial.legendre.leggauss(40)


def psi_on(E, alpha, beta):
    """Values of (psi, psi') at the edges, psi'' = -(V_1+E) psi, psi(0)=alpha, psi'(0)=beta."""
    out = [np.array([alpha, beta], complex)]
    for v, a, b in zip(vals, edges[:-1], edges[1:]):
        m = np.array([[0, 1], [-(v + E), 0]], complex)
        out.append(expm(m * (b - a)) @ out[-1])
    return out


def transform(E, alpha, beta):
    ps = psi_on(E, alpha, beta)
    us = [None] * len(edges)
    us[-1] = state
    for i in range(len(vals) - 1, -1, -1):
        us[i] = expm(-block(vals[i]) * (edges[i + 1] - edges[i])) @ us[i + 1]
    U = np.zeros(d, complex)
    for i, v in enumerate(vals):
        a, b = edges[i], edges[i + 1]
        m = np.array([[0, 1], [-(v + E), 0]], complex)
        for x, w in zip(gl_x, gl_w):
            t = 0.5 * (b - a) * (x + 1)
            U += 0.5 * (b - a) * w * (expm(m * t) @ ps[i])[0] * (expm(block(v) * t) @ us[i])[:d]
    # tail: psi = c+ e^{ikt} + c- e^{-ikt}, u = e^{-S t} uT
    k = np.sqrt(vinf + E + 0j)
    q, dq = ps[-1]
    cp, cm = 0.5 * (q + dq / (1j * k)), 0.5 * (q - dq / (1j * k))
    U += cp * np.linalg.solve(S - 1j * k * Id, uT) + cm * np.linalg.solve(S + 1j * k * Id, uT)
    y0, y1 = us[0][:d], us[0][d:]
    return U, y0, y1


worst = 0.0
for _ in range(50):
    E = complex(rng.normal(0, 4), rng.normal(0, 4))
    alpha, beta = rng.normal(size=2) + 1j * rng.normal(size=2)
    U, y0, y1 = transform(E, alpha, beta)
    rhs = alpha * y1 - beta * y0
    worst = max(worst, np.linalg.norm((L - E * Id) @ U - rhs) / np.linalg.norm(rhs))
print("max relative error of (L-E)U(E) = alpha*u'(0) - beta*u(0):", worst)
