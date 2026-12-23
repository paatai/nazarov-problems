# Curated by Paata Ivanisvili
# Second paper audit of version 3: test of the optional addition "N = 4 is Morse-Smale" (optional_2.diff).
# F(z) = 1 - (2 - eta) z^2 + (4/sqrt 3) z^3 - z^4.  Exact critical points for eta = 0, and the flow for small eta.
import numpy as np
import sympy as sp
from flow import skeleton, to_sphere

x, r = sp.symbols("x rho", real=True)
z, zb = sp.symbols("z zb")
q3 = sp.sqrt(3)
F = 1 - 2 * z ** 2 + 4 / q3 * z ** 3 - z ** 4
E = sp.expand((zb * (4 * F - z * sp.diff(F, z)) - sp.diff(F, z)) / 4)
a = 4 * x ** 2 - 2 * r + 2 * x * (r - 3) / q3
b = 2 * x * (1 - r) - r * (r - 3) / q3
assert sp.simplify(sp.expand((a * z + b).subs({r: z * zb, x: (z + zb) / 2})) - E) == 0
assert sp.expand(E.subs({zb: x, z: x}) - x / q3 * (x ** 3 - 3 * x + 2 * q3)) == 0
rho = (3 + sp.sqrt(6)) / (1 + sp.sqrt(6))
at = {x: rho / sp.sqrt(2), r: rho}
assert sp.simplify(a.subs(at)) == 0 and sp.simplify(b.subs(at)) == 0
J = sp.Matrix([[sp.diff(a, x), sp.diff(a, r)], [sp.diff(b, x), sp.diff(b, r)]]).det()
assert sp.simplify(J.subs(at) + 8 + 4 * sp.sqrt(6)) == 0
t = rho / sp.sqrt(2) + sp.I * sp.sqrt(rho - rho ** 2 / 2)
print("eta = 0: x_0 =", [sp.N(s, 8) for s in sp.Poly(x ** 3 - 3 * x + 2 * q3, x).nroots() if abs(sp.im(s)) < 1e-12], " t =", sp.N(t, 8),
      " U(t) - U(0) =", sp.N(sp.log(sp.Abs(F.subs(z, t))) - 2 * sp.log(1 + rho), 8), " Jacobian =", sp.N(J.subs(at), 8))

rng = np.random.default_rng(44)
chart = lambda y: complex(np.round((y[0] + 1j * y[1]) / (1 - y[2]), 5))
for eta in (0.05, 0.01, 0.002):
    A = to_sphere(np.roots([-1, 4 / np.sqrt(3), -(2 - eta), 0, 1]).astype(complex))
    M, s, out = skeleton(A, rng, starts=3000)
    deg = np.bincount(np.array([q for (_, q) in out]).ravel(), minlength=len(M))
    assert all(-1 not in zz + q for (zz, q) in out)
    print(f"eta = {eta}: M = {len(M)}, S = {len(s)}; maxima {[chart(m) for m in M]} with degrees {deg.tolist()}; saddles {[chart(y) for (y, _, _) in s]};"
          f" pairs of zeros {[tuple(sorted(int(i) for i in zz)) for (zz, _) in out]}")
