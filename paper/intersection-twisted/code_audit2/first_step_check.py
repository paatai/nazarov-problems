"""Paper audit 2 (evidence only): independent check of the first step of the orbits in Section 8.2.

For K = B_3 u Z(r, ell) (axisymmetric, origin-symmetric), compute with adaptive quadrature (scipy.integrate.quad, explicit
breakpoints at the kinks of the radial function):
  * rho_{IK}(alpha) = 2 int_0^{pi/2} rho(gamma(s))^2 ds,  cos gamma(s) = sin(alpha) cos(s);
  * beta(K) = |IK| / |K|^2;
  * the closed form d_BM(K, B_3) = (r^2 + (1 - r^2)^2 / ell^2)^(-1/2), derived in AUDIT_paper_2.md;
and compare with the grid transform of code/orbit_dbm.py (imported unchanged).
Single-threaded; about 1 minute.
"""
import os
import sys

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from scipy.integrate import quad

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code"))
import orbit_dbm as ob  # noqa: E402


def make_rho(r, ell):
    def rho(cg):
        """radial function as a function of c = |cos(colatitude)| in [0, 1]"""
        sg = np.sqrt(max(1.0 - cg * cg, 0.0))
        cyl = min(ell / cg if cg > 0 else np.inf, r / sg if sg > 0 else np.inf)
        return max(1.0, cyl)
    return rho


def rho_I(alpha, r, ell, rho):
    sa = np.sin(alpha)
    c1 = np.sqrt(1 - r * r)            # |cos gamma| above which the cylinder side is outside the ball
    c2 = ell / np.sqrt(ell * ell + r * r)  # corner of the cylinder
    pts = []
    for c in (c1, c2):
        if sa > c:
            pts.append(np.arccos(c / sa))
    f = lambda s: rho(sa * np.cos(s)) ** 2
    val, err = quad(f, 0.0, np.pi / 2, points=sorted(pts) or None, limit=400, epsabs=1e-13, epsrel=1e-12)
    return 2 * val


def main():
    for r, ell in [(0.1, 40.0), (0.1, 0.925 / (1.5 * 0.01)), (0.03, 0.925 / (1.5 * 0.0009)), (0.03, 0.95 / (1.5 * 0.0009))]:
        rho = make_rho(r, ell)
        c1 = np.sqrt(1 - r * r)
        c2 = ell / np.sqrt(ell * ell + r * r)
        vK = (4 * np.pi / 3) * quad(lambda g: rho(np.cos(g)) ** 3 * np.sin(g), 0, np.pi / 2,
                                    points=[np.arccos(c2), np.arccos(c1)], limit=400, epsrel=1e-12)[0]
        vK_exact = 4 * np.pi / 3 + 2 * np.pi * r * r * ell - (4 * np.pi / 3) * (1 - (1 - r * r) ** 1.5)
        # outer integral over alpha in [0, pi/2]; rho_IK varies fast near the equator alpha = pi/2
        eqpts = [np.pi / 2 - x for x in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3, 3e-4, 1e-4, 3e-5) if x < np.pi / 2]
        g = lambda a: rho_I(a, r, ell, rho) ** 3 * np.sin(a)
        vI = (4 * np.pi / 3) * quad(g, 0, np.pi / 2, points=sorted(eqpts), limit=800, epsrel=1e-10)[0]
        beta = vI / vK ** 2
        d_closed = (r * r + (1 - r * r) ** 2 / ell ** 2) ** -0.5
        # grid transform of the paper's script
        rgrid = np.maximum(1.0, np.minimum(ell / np.maximum(ob.COSG, 1e-300), r / np.maximum(ob.SING, 1e-300)))
        rIg = ob.I(rgrid)
        beta_grid = ob.vol(rIg) / ob.vol(rgrid) ** 2
        d_grid = ob.dbm_axi(rgrid)
        idx = [0, 1500, 3000, 4500, 5500, 5900, 5990, 6000]
        relerr = max(abs(rIg[i] - rho_I(ob.G[i], r, ell, rho)) / rho_I(ob.G[i], r, ell, rho) for i in idx)
        print(f"r={r}, ell={ell:.3f}: |K| quad {vK:.10f} exact {vK_exact:.10f};  beta(K) quad {beta:.7f}, grid {beta_grid:.7f};"
              f"  d_BM closed form {d_closed:.4f}, grid {d_grid:.4f};  max rel. diff of rho_IK at 8 grid angles {relerr:.1e}",
              flush=True)


if __name__ == "__main__":
    main()
