"""Paper audit 2: refine the ratio for the cap density f = (1-(th/0.5)^2)_+^2 on the unit sphere at s = 1
(paper, Appendix A.6, reports 1.051).  Evidence only; single-threaded."""
import math

from scipy.integrate import quad
from scipy.optimize import minimize

from audit2_ring import PI, ring_kernel

f = lambda t: max(0.0, 1 - (t / 0.5) ** 2) ** 2


def field(P, Z, th_on=None):
    pts = [0.0, 0.5] if th_on is None or th_on >= 0.5 else [0.0, th_on, 0.5]

    def integrand(tp, comp):
        return f(tp) * math.sin(tp) * ring_kernel(math.sin(tp), P, Z - math.cos(tp))[comp]
    return [sum(quad(integrand, lo, hi, args=(c,), limit=400, epsabs=1e-13, epsrel=1e-11)[0]
                for lo, hi in zip(pts[:-1], pts[1:])) for c in (0, 1)]


sup_supp, M = 0.0, 2 * PI * quad(lambda t: f(t) * math.sin(t), 0, 0.5)[0]
for k in range(1, 1001):
    th = 0.5 * k / 1001
    er, ez = field(math.sin(th), math.cos(th), th_on=th)
    sup_supp = max(sup_supp, math.hypot(er, ez))
best = (0.0, None)
for R in [0.9, 0.95, 0.99, 1.01, 1.05, 1.1, 1.2, 1.3, 1.5]:
    for k in range(0, 21):
        ang = 0.05 * k
        v = math.hypot(*field(R * math.sin(ang), R * math.cos(ang)))
        if v > best[0]:
            best = (v, (R, ang))
res = minimize(lambda q: -math.hypot(*field(q[0] * math.sin(q[1]), q[0] * math.cos(q[1]))), list(best[1]),
               method="Nelder-Mead", options={"xatol": 1e-8, "fatol": 1e-13})
print(f"cap of A.6: M = {M:.8f}; sup over supp = {sup_supp:.8f}; max off S = {-res.fun:.8f} at |x| = {res.x[0]:.5f},"
      f" polar angle = {res.x[1]:.5f}; ratio = {-res.fun / sup_supp:.5f}  (paper A.6: 1.051)")
