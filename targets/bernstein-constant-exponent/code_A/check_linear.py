# Curated by Paata Ivanisvili
"""EVIDENCE ONLY (floating point).  Section 4, Claim 2: the operator
   T(eta,eps) = ( -2 eps - eta(0); ((-1)^{j+1} eta(x_j) - eps[(-1)^j cos x_j + 1])_{j>=1} )
on PW_e x R, in the orthogonal basis S_0 = sinc x, S_k = sinc(x-pi k)+sinc(x+pi k): smallest singular values of N x N truncations.
Nodes: x_1..x_11 from distance.py, afterwards x_j = y + c/y, y = pi(j-1), c fitted at j = 11.
Also: R'(p) from the linearized system against a difference quotient of R.
Usage: python3 check_linear.py p1 p2 ...
"""
import sys
import numpy as np
from mpmath import mpf, nstr, diff
from distance import R, F


def nodes(p, N):
    _, xs = R(mpf(p), 14)
    xs = [float(x) for x in xs]
    c = (xs[11] - 10 * np.pi) * 10 * np.pi
    out = xs[:12]
    for j in range(12, N):
        y = np.pi * (j - 1)
        out.append(y + c / y)
    return np.array(out[:N])


def Tmat(x):
    N = len(x)
    M = np.zeros((N, N))                       # columns: eps, a_0, ..., a_{N-2}
    j = np.arange(N)
    sg = np.where(j % 2 == 0, 1.0, -1.0)       # (-1)^j
    M[:, 0] = -(sg * np.cos(x) + 1)            # at j = 0 this is -2
    sinc = lambda y: np.sinc(y / np.pi)
    M[:, 1] = -sg * sinc(x) / np.sqrt(np.pi)
    for k in range(1, N - 1):
        M[:, k + 1] = -sg * (sinc(x - np.pi * k) + sinc(x + np.pi * k)) / np.sqrt(2 * np.pi)
    return M                                   # columns normalized: ||S_0||^2 = pi, ||S_k||^2 = 2 pi


for a in sys.argv[1:]:
    line = []
    for N in (50, 100, 200, 400):
        x = nodes(a, N)
        s = np.linalg.svd(Tmat(x), compute_uv=False)
        line.append(f"N={N}: {s[-1]:.5f}, {s[-2]:.5f}, max {s[0]:.3f}")
    print(f"p={a}: smallest two and largest singular values  " + " | ".join(line), flush=True)
    # derivative of d: (dF/dp)(x_j) - g(x_j) = (-1)^j d'   <=>  T(eta,eps)_j = -(-1)^j (dF/dp)(x_j),  g = eta + eps cos, eps = d'
    x = nodes(a, 60)
    dF = np.array([0.0] + [float(diff(lambda q: F(q, mpf(float(y))), mpf(a), h=mpf(10) ** (-8))) for y in x[1:]])
    sg = np.where(np.arange(60) % 2 == 0, 1.0, -1.0)
    sol = np.linalg.solve(Tmat(x), -sg * dF)
    h = mpf('0.01')
    fd = (R(mpf(a) + h, 14)[0] - R(mpf(a) - h, 14)[0]) / (2 * h)
    print(f"      R'(p) = 2 d'(p): linearized system {2*sol[0]:.7f}, difference quotient of R {nstr(fd, 8)}", flush=True)
