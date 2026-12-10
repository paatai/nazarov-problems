"""Validation of bp6conv.py.  Run: nice -n 10 python3 test_bp6conv.py > test_bp6conv.txt"""
import numpy as np
from bp6conv import BPC, c_ellipse
from bp6 import BP, fit_q

out = []
P = lambda *a: (out.append(" ".join(str(x) for x in a)), print(out[-1], flush=True))

bpc = BPC(N=16, n=6)
P(f"ball: max|r| = {np.max(np.abs(bpc.residual(np.zeros(17)))):.2e}")
for R, Z in ((1.0, 0.5), (1.0, 1.8), (0.8, 1.3)):
    c = c_ellipse(40, R, Z)
    b = BPC(N=40, n=6)
    r, RR, ZZ = b.residual_core(c)
    P(f"ellipse R={R} Z={Z}: max|r| = {np.max(np.abs(r)):.2e}, recovered R={RR:.12f} Z={ZZ:.12f}")

# cross-check of the two formulations on a non-ellipsoidal convex body: take a convex body in the varrho-parametrisation,
# compute its radial function, fit it in the rho-parametrisation of bp6, and compare h_pred*... via both residual definitions
rng = np.random.default_rng(3)
c = np.zeros(17); c[1:6] = 0.15 * rng.normal(size=5)
b = BPC(N=16, n=6, ndct=512)
hc = b.hcoef(c)
R, Z = b.RZ(hc)
P(f"test body: R={R:.6f}, Z={Z:.6f}")
# rescale c so that R = Z = 1 is not needed: compare h*A/(beta Z R^5) from bp6conv with an independent evaluation:
al = np.linspace(0.05, np.pi / 2, 9)
r1, _, _ = b.residual_core(c, al)
# independent: radial function on a fine psi grid -> direct quadrature of A with g interpolated in z
psi = np.linspace(0, np.pi / 2, 4001)
rho = b.rho_of_psi(c, psi)
from numpy.polynomial.legendre import leggauss
x, w = leggauss(200); x = 0.5 * (x + 1); w = 0.5 * w
zg = np.cos(psi)[::-1]; gg = (rho ** 5)[::-1]
from scipy.interpolate import CubicSpline
gs = CubicSpline(zg, gg)
h, _ = b.h_hp(hc, al)
A = np.array([np.sum(w * (1 - x ** 2) * gs(np.sin(a) * x)) for a in al])
r2 = np.log(h * A / (b.beta * Z * R ** 5))
P(f"BP5 defect, two evaluations (spectral inversion vs spline of rho): max diff = {np.max(np.abs(r1 - r2)):.2e}; "
  f"defect itself max = {np.max(np.abs(r1)):.3e}")

# complex-step Jacobian vs finite differences
J = b.jac(c)
Jfd = np.empty_like(J)
for j in range(len(c)):
    e = np.zeros(len(c)); e[j] = 1e-6
    Jfd[:, j] = (b.residual(c + e) - b.residual(c - e)) / 2e-6
P(f"Jacobian check: max|J_cs - J_fd| = {np.max(np.abs(J - Jfd)):.2e}")
open("test_bp6conv.txt", "w").write("\n".join(out) + "\n")
