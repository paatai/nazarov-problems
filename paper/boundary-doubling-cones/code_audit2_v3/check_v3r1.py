"""Audit 2, confirmation round for version 3 revision 1 of paper/boundary-doubling-cones/main.tex.

(1) Remark 11.1: with the paper's convention E_F(w') = F(w') - w'.grad F(w'),
    (a) f = a(|y'|).y'                          gives E_f = -|y'| a'(|y'|).y'                      (unchanged text);
    (b) f = phi(|y'|) |y'| psi(theta - beta log|y'|) gives
        E_f = beta phi(|y'|) |y'| psi'(.) - |y'|^2 phi'(|y'|) psi(.)                              (revised text);
    (c) for phi(r) = 1/log log(1/r): phi -> 0, r phi'(r) = 1/(log(1/r) (log log(1/r))^2) is Dini integrable,
        while int_0 phi(r) dr/r diverges, so the first term (non-zero for beta != 0, psi nonconstant) is small but
        not Dini small and the second term cannot cancel it.
(2) Corollary 10.23(a): minimum of the consecutive cross products of the angle-sorted outer nodes of P_I, for the four
    certified intervals, in double precision and in exact rational arithmetic (paper: "these cross products exceed 1e-2").

Run: OMP_NUM_THREADS=1 nice -n 10 python3 -B check_v3r1.py > check_v3r1.txt
"""
import os
import sys
from fractions import Fraction

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import sympy as sp

print("(1) Remark 11.1, Euler defects with E_F = F - w'.grad F")
x, y, beta = sp.symbols("x y beta", real=True)
r = sp.sqrt(x ** 2 + y ** 2)
th = sp.atan2(y, x)
phi = sp.Function("phi")
psi = sp.Function("psi")
a1, a2 = sp.Function("a1"), sp.Function("a2")

rs = sp.symbols("rho", positive=True)
f_a = a1(r) * x + a2(r) * y
E_a = f_a - (x * sp.diff(f_a, x) + y * sp.diff(f_a, y))
target_a = -r * (sp.diff(a1(rs), rs).subs(rs, r) * x + sp.diff(a2(rs), rs).subs(rs, r) * y)
print(f"   (a) E_f - (-|y'| a'(|y'|).y') = {sp.simplify(sp.expand(E_a - target_a))}")

f_b = phi(r) * r * psi(th - beta * sp.log(r))
E_b = f_b - (x * sp.diff(f_b, x) + y * sp.diff(f_b, y))
arg = th - beta * sp.log(r)
u = sp.symbols("u")
target_b = beta * phi(r) * r * sp.diff(psi(u), u).subs(u, arg) - r ** 2 * sp.diff(phi(rs), rs).subs(rs, r) * psi(arg)
diff_b = sp.simplify(sp.expand(E_b - target_b))
print(f"   (b) E_f - (beta phi |y'| psi' - |y'|^2 phi' psi) = {diff_b}")
# numerical spot check of (b) with concrete phi, psi
phin = lambda s: 1 / np.log(np.log(1 / s))
dphin = lambda s: 1 / (s * np.log(1 / s) * np.log(np.log(1 / s)) ** 2)
psin = lambda t: 0.3 + 0.5 * np.cos(2 * t)
dpsin = lambda t: -np.sin(2 * t)
rng = np.random.default_rng(1)
worst = 0.0
for _ in range(2000):
    rr = 10 ** rng.uniform(-30, np.log10(np.exp(-np.e)) - 1e-3)
    tt = rng.uniform(0, 2 * np.pi)
    bb = rng.uniform(-3, 3)
    F = lambda s, t: phin(s) * s * psin(t - bb * np.log(s))
    h = 1e-6 * rr
    radial = (F(rr + h, tt) - F(rr - h, tt)) / (2 * h)
    E_num = F(rr, tt) - rr * radial
    E_formula = bb * phin(rr) * rr * dpsin(tt - bb * np.log(rr)) - rr ** 2 * dphin(rr) * psin(tt - bb * np.log(rr))
    worst = max(worst, abs(E_num - E_formula) / (rr * (abs(bb) + 1)))
print(f"   (b) numerical spot check (phi = 1/loglog(1/r), psi = 0.3+0.5cos2x, 2000 random r < e^-e, theta, |beta|<3): "
      f"max |E_num - E_formula| / (|y'|(1+|beta|)) = {worst:.1e}")
s = sp.symbols("s", positive=True)
phis = 1 / sp.log(sp.log(1 / s))
print(f"   (c) r phi'(r) = {sp.simplify(s * sp.diff(phis, s))}  (Dini integrable: substitute v = log log(1/r))")
U = sp.symbols("U", positive=True)
print(f"       int_0^(e^-e) phi(r) dr/r = int_e^oo dv/log v = {sp.integrate(1 / sp.log(U), (U, sp.E, sp.oo))} (diverges);"
      f" int_0^(e^-e) r phi'(r) dr/r = int_1^oo dw/w^2 = {sp.integrate(1 / U ** 2, (U, 1, sp.oo))}")

print("\n(2) Corollary 10.23(a): consecutive cross products of the outer nodes of P_I")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code"))
import spiral_pencil_fem as spf  # noqa: E402

PSI = lambda t: 0.3 + 0.5 * np.cos(2 * t)
for (b1, b2) in [(0.99, 1.04), (1.04, 1.08), (1.08, 1.12), (1.12, np.nextafter(1.15, 2.0))]:
    bmid = 0.5 * (b1 + b2)
    z0, tri, bmask = spf.spiral_mesh(PSI, bmid, 24)
    z = (1 + 0.02) * z0
    bidx = np.nonzero(bmask)[0]
    ang = np.arctan2(z[bidx, 1], z[bidx, 0]) % (2 * np.pi)
    bidx = bidx[np.argsort(ang)]
    P0 = z[bidx]
    P1 = np.roll(P0, -1, axis=0)
    cross = P0[:, 0] * P1[:, 1] - P0[:, 1] * P1[:, 0]
    ex = []
    for p, q in zip(P0, P1):
        X0, Y0, X1, Y1 = (Fraction(float(c)) for c in (p[0], p[1], q[0], q[1]))
        ex.append(X0 * Y1 - Y0 * X1)
    dmax = max(abs(Fraction(float(c)) - e) for c, e in zip(cross, ex))
    angsorted = np.sort(ang)
    gaps = np.diff(np.concatenate([angsorted, [angsorted[0] + 2 * np.pi]]))
    print(f"   I = [{b1}, {b2!r}]: {len(bidx)} outer nodes; min cross (double) = {cross.min():.6e}, "
          f"min cross (exact) = {float(min(ex)):.6e}, max |double - exact| = {float(dmax):.1e}; "
          f"angular gaps in [{gaps.min():.4f}, {gaps.max():.4f}] rad (sum {gaps.sum() / np.pi:.12f} pi)")
