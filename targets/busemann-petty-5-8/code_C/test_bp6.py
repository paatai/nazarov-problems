"""Validation of bp6.py.  Run: nice -n 10 python3 test_bp6.py > test_bp6.txt"""
import numpy as np
from numpy.polynomial import chebyshev as C
from bp6 import BP, gl01

np.set_printoptions(linewidth=140, precision=4)
out = []
P = lambda *a: out.append(" ".join(str(x) for x in a))

for n in (4, 6, 8):
    bp = BP(m=12, n=n)
    P(f"n={n}: ball residual max = {np.max(np.abs(bp.residual(np.zeros(12)))):.2e}")

# ellipsoids E_{R,Z} (not normalised): beta R^(n-1) Z / A(s) must equal sqrt(Z^2 + (R^2 - Z^2) s^2)
for n in (6, 8):
    bp = BP(m=4, n=n, nquad=200)
    for R, Z in ((1.0, 0.4), (1.0, 2.5), (0.7, 1.3)):
        s = np.linspace(0, 1, 11)
        z = np.outer(s, bp.xq)
        g = (1.0 / np.sqrt((1 - z ** 2) / R ** 2 + z ** 2 / Z ** 2)) ** (n - 1)
        A = g @ bp.wk
        H = bp.beta * R ** (n - 1) * Z / A
        He = np.sqrt(Z ** 2 + (R ** 2 - Z ** 2) * s ** 2)
        P(f"n={n} ellipsoid R={R} Z={Z}: max |H/H_ell - 1| = {np.max(np.abs(H / He - 1)):.2e}")

# complex-step Jacobian versus central differences at a random point
rng = np.random.default_rng(0)
bp = BP(m=10, n=6)
q = 0.2 * rng.normal(size=10) / (1 + np.arange(10)) ** 2
J = bp.jac(q)
Jfd = np.empty_like(J)
for j in range(10):
    e = np.zeros(10); e[j] = 1e-6
    Jfd[:, j] = (bp.residual(q + e) - bp.residual(q - e)) / 2e-6
P(f"Jacobian: max |J_cs - J_fd| = {np.max(np.abs(J - Jfd)):.2e} (|J| max {np.max(np.abs(J)):.2e})")

# linearisation at the ball: singular values (full column rank expected: the normalised ball is isolated)
for m in (8, 16, 24):
    bp = BP(m=m, n=6)
    sv = np.linalg.svd(bp.jac(np.zeros(m)), compute_uv=False)
    P(f"m={m}: singular values of J at the ball: max {sv[0]:.3e}, min {sv[-1]:.3e}")

# linearisation at the ball, analytic check: J q = -(L f) with L = 1 + (n-1) R~ ; on zonal harmonic of degree 2j in R^6
# the eigenvalue is 1 + 5 lambda_{2j}.  Test with f = Gegenbauer C_{2j}^{(2)}(cos psi) normalised to vanish at both ends.
from scipy.special import eval_gegenbauer
bp = BP(m=20, n=6)
for j in (2, 3, 4):
    f = lambda psi, j=j: eval_gegenbauer(2 * j, 2.0, np.cos(psi))
    # f restricted: we need f(0) = f(pi/2) = 0; use f - a - b cos^2 (subtract the degree<=2 part that matches endpoint values)
    f0, f1 = f(0.0), f(np.pi / 2)
    ff = lambda psi: f(psi) - f1 - (f0 - f1) * np.cos(psi) ** 2
    x = np.cos(np.pi * (np.arange(200) + 0.5) / 200)
    psi = 0.5 * np.arccos(x)
    V = np.stack([(1 - x ** 2) * C.chebval(x, np.eye(20)[i]) for i in range(20)], 1)
    qf, *_ = np.linalg.lstsq(V, ff(psi), rcond=None)
    lin = bp.jac(np.zeros(20)) @ qf
    lam = (-1) ** j * np.prod([2 * i - 1 for i in range(1, j + 1)]) / np.prod([5 + 2 * i for i in range(0, j)])  # lambda_{2j}, n=6
    mult = 1 + 5 * lam
    # expected: residual_lin(alpha) = -(mult*f(alpha) - f1*6 - (f0-f1)*(L cos^2)(alpha)) ... compare up to the degree<=2 part:
    # test only the projection orthogonal to span{1, cos^2}: fit lin + mult*ff by a + b cos^2(alpha)
    al = bp.alpha
    target = -mult * ff(al)
    D = lin - target
    Mx = np.stack([np.ones_like(al), np.cos(al) ** 2], 1)
    cfit, *_ = np.linalg.lstsq(Mx, D, rcond=None)
    P(f"degree {2*j} harmonic: multiplier 1+5*lambda = {mult:.6f}; residual of lin = -mult*f mod span(1,cos^2): "
      f"{np.max(np.abs(D - Mx @ cfit)):.2e}")

open("test_bp6.txt", "w").write("\n".join(out) + "\n")
print("\n".join(out))
