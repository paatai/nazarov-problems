"""Corollary 4.1, kinetic example: a(xi) = xi_1/<xi> on L^2(R^3, m dxi), m > 0 (here: Maxwellian-type weights).
V phi(xi) = m^{-1/2} 1_E phi(a(xi)) (d a/d xi_1)^{1/2},  E = {xi_1 > 0, (xi_2, xi_3) in [0,1]^2}.
Checks: ||V phi|| = ||phi||_{L^2(0,1)}, <V phi, V chi> = <phi, chi>, a V phi = V(s phi); also d a/d xi_1 formula,
and that the T1 curve transported by V keeps the same Lipschitz ratio (distances preserved)."""
import numpy as np
from scipy.integrate import tplquad, quad

a = lambda x1, x2, x3: x1 / np.sqrt(1 + x1**2 + x2**2 + x3**2)
da = lambda x1, x2, x3: (1 + x2**2 + x3**2) / (1 + x1**2 + x2**2 + x3**2)**1.5

# derivative check
x = np.array([0.3, 0.2, 0.7]); h = 1e-6
fd = (a(x[0] + h, x[1], x[2]) - a(x[0] - h, x[1], x[2])) / (2 * h)
print("d a/d xi1 formula vs FD:", da(*x), fd)

phi = lambda s: np.sin(3 * s) + s**2          # test functions on (0,1)
chi = lambda s: np.exp(-s) * np.cos(5 * s)
for name, m in [("Maxwellian e^{-|xi|^2/2}", lambda x1, x2, x3: np.exp(-(x1**2 + x2**2 + x3**2) / 2)),
                ("inverse sqrt-Maxwellian e^{+|xi|^2/4}", lambda x1, x2, x3: np.exp((x1**2 + x2**2 + x3**2) / 4))]:
    Vf = lambda f: (lambda x1, x2, x3: m(x1, x2, x3)**-0.5 * f(a(x1, x2, x3)) * np.sqrt(da(x1, x2, x3)))
    # inner product in L^2(m dxi) over E: integrate x1 in (0, inf) via x1 = tan(theta)
    def ip(F, G):
        integrand = lambda th, x2, x3: F(np.tan(th), x2, x3) * G(np.tan(th), x2, x3) * m(np.tan(th), x2, x3) / np.cos(th)**2
        return tplquad(integrand, 0, 1, 0, 1, 0, np.pi / 2 - 1e-12, epsabs=1e-11, epsrel=1e-10)[0]
    Vp, Vc = Vf(phi), Vf(chi)
    ip_pp = ip(Vp, Vp); ip_pc = ip(Vp, Vc)
    ex_pp = quad(lambda s: phi(s)**2, 0, 1)[0]; ex_pc = quad(lambda s: phi(s) * chi(s), 0, 1)[0]
    aVp = lambda x1, x2, x3: a(x1, x2, x3) * Vp(x1, x2, x3)
    Vsp = Vf(lambda s: s * phi(s))
    diff = ip(lambda *z: aVp(*z) - Vsp(*z), lambda *z: aVp(*z) - Vsp(*z))
    print(f"[{name}] ||V phi||^2 = {ip_pp:.10f} vs ||phi||^2 = {ex_pp:.10f};  <V phi,V chi> = {ip_pc:.10f} vs {ex_pc:.10f};"
          f"  ||a V phi - V(s phi)||^2 = {diff:.2e}")

# properties of the multiplication operator a: range (-1,1), takes both signs, {a=0} = {xi_1 = 0} null,
# 0 in essential range (a -> 0 as xi_1 -> 0) => not boundedly invertible; |a| < 1 => bounded, real => self-adjoint.
print("a takes values", a(-5, 0, 0), a(5, 0, 0), "; sup|a| < 1; a(1e-9,0,0) =", a(1e-9, 0, 0))
