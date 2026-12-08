"""Paper audit 2: refine the ratio for the cap density f = (1-(th/0.5)^2)_+^2 on the unit sphere at s = 1 (A.6).
Evidence only; single-threaded.  Uses the ring formula of audit2_curvature_sphere.py."""
import math
from scipy.integrate import quad
from scipy.optimize import minimize
from audit2_curvature_sphere import ring_kernel, PI  # noqa: E402  (module prints its own checks when imported)

f = lambda t: max(0.0, 1 - (t / 0.5) ** 2) ** 2


def field(P, Z):
    def integrand(tp, comp):
        return f(tp) * math.sin(tp) * ring_kernel(math.sin(tp), P, Z - math.cos(tp))[comp]
    return [quad(integrand, 0, 0.5, args=(c,), limit=400, epsabs=1e-13, epsrel=1e-11)[0] for c in (0, 1)]


sup_supp = 0.0
for k in range(1, 2001):
    th = 0.5 * k / 2000
    er, ez = field(math.sin(th), math.cos(th))
    sup_supp = max(sup_supp, math.hypot(er, ez))
best = (0, None)
for R in [1.01, 1.05, 1.1, 1.2, 1.3, 1.5, 0.9, 0.95, 0.99]:
    for ang in [k * 0.05 for k in range(0, 21)]:
        v = math.hypot(*field(R * math.sin(ang), R * math.cos(ang)))
        if v > best[0]:
            best = (v, (R, ang))
R, ang = best[1]
res = minimize(lambda q: -math.hypot(*field(q[0] * math.sin(q[1]), q[0] * math.cos(q[1]))), [R, ang],
               method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-12})
print(f"cap A.6: sup_supp = {sup_supp:.8f}; max off S = {-res.fun:.8f} at (R, angle) = ({res.x[0]:.5f}, {res.x[1]:.5f});"
      f" ratio = {-res.fun / sup_supp:.5f} (paper A.6: 1.051)")
