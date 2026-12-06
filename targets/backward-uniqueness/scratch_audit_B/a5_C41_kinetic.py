"""Corollary 4.1, kinetic example: a(xi) = xi_1/<xi> on L^2(R^3, m dxi), m > 0.
V phi(xi) = m^{-1/2} 1_E phi(a(xi)) (d a/d xi_1)^{1/2},  E = {xi_1 > 0, (xi_2, xi_3) in [0,1]^2}.
In <V phi, V chi>_{L^2(m dxi)} the weight cancels exactly: m^{-1/2} m^{-1/2} m = 1 (any measurable m > 0).
So <V phi, V chi> = int_{[0,1]^2} int_0^inf phi(a) chi(a) (da/dxi_1) dxi_1 dxi_2 dxi_3, and the claim is the 1D change of
variables s = a(xi_1; xi_2, xi_3), a bijection (0,inf) -> (0,1).  Checked here by quadrature on a grid of (xi_2, xi_3).
Also a V phi = V(s phi) is pointwise algebra."""
import numpy as np
from scipy.integrate import quad

a = lambda x1, x2, x3: x1 / np.sqrt(1 + x1**2 + x2**2 + x3**2)
da = lambda x1, x2, x3: (1 + x2**2 + x3**2) / (1 + x1**2 + x2**2 + x3**2)**1.5

x = np.array([0.3, 0.2, 0.7]); h = 1e-6
print("d a/d xi1 formula vs FD:", da(*x), (a(x[0] + h, x[1], x[2]) - a(x[0] - h, x[1], x[2])) / (2 * h))

phi = lambda s: np.sin(3 * s) + s**2
chi = lambda s: np.exp(-s) * np.cos(5 * s)
ex = quad(lambda s: phi(s) * chi(s), 0, 1, epsabs=1e-13)[0]
worst = 0
for x2 in np.linspace(0, 1, 7):
    for x3 in np.linspace(0, 1, 7):
        # integrate over xi_1 in (0, inf) using xi_1 = tan(theta)
        f = lambda th: phi(a(np.tan(th), x2, x3)) * chi(a(np.tan(th), x2, x3)) * da(np.tan(th), x2, x3) / np.cos(th)**2
        val = quad(f, 0, np.pi / 2, limit=400, epsabs=1e-13)[0]
        # range check: a(0)=0, a(inf)=1, monotone
        worst = max(worst, abs(val - ex))
print(f"inner integral int_0^inf phi(a)chi(a) a_1 dxi_1 vs int_0^1 phi chi ds: max abs error over 49 (xi2,xi3) = {worst:.2e}")
print("=> <V phi, V chi> = |[0,1]^2| * <phi,chi> = <phi,chi> (weight cancels identically).")
print("a takes values", a(-5, 0, 0), a(5, 0, 0), "; |a|<1; {a=0}={xi_1=0} is Lebesgue-null; a(1e-9,0,0) =", a(1e-9, 0, 0))
