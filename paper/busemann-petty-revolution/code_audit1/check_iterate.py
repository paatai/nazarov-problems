"""Evidence for Theorems 2 and 3: iterate K -> (IK)^polar and K -> Pi K from bodies of revolution far from ellipsoids and
follow sup kappa / inf kappa on normals with 0.05 <= phi <= pi/2 - 0.05.  Independent of the audited formulas:
K -> Pi K uses Cauchy's formula for a polygonal meridian; K -> (IK)^polar uses formula (2.7)."""
import numpy as np
from scipy.special import betainc, gamma
from check_projection import sph, om
from check_gap import Law, cap_body


def pi_map(x, z, n, u):
    """x increasing, z decreasing: vertices of the meridian in the first quadrant; returns support points of Pi K at (1,u)"""
    A, B = z[:-1] - z[1:], x[1:] - x[:-1]
    w2 = np.diff(x ** (n - 1)) / np.where(B > 1e-15, (n - 1) * B, 1)          # mean of x^{n-2} on the edge
    w2 = np.where(B > 1e-15, w2, ((x[:-1] + x[1:]) / 2) ** (n - 2))
    with np.errstate(divide="ignore", invalid="ignore"):
        c = np.where(A > 0, u[:, None] * B / A, np.inf)
    c = np.minimum(c, 1.0)
    cn = gamma((n - 1) / 2) / (np.sqrt(np.pi) * gamma((n - 2) / 2))
    P, E = betainc(0.5, (n - 2) / 2, c ** 2), 2 * cn * (1 - c * c) ** ((n - 2) / 2) / (n - 2)
    k = sph(n - 1)
    return k * (w2 * A * E).sum(1), k * (w2 * B * P).sum(1)


def run_pi(n, x, z, steps):
    ph = np.linspace(0, np.pi / 2, 1202)[1:-1]
    u = 1 / np.tan(ph)
    out = []
    for i in range(steps):
        X, Z = pi_map(x, z, n, u)
        kap = u * X / Z
        m = (ph > .05) & (ph < np.pi / 2 - .05)
        out.append(kap[m].max() / kap[m].min())
        x, z = np.concatenate([[0], X, [X[-1]]]), np.concatenate([[Z[0]], Z, [0]])
        x, z = np.maximum.accumulate(x) / x[-1], np.minimum.accumulate(z) / z[0]
    return out


def polar_step(law, rho, m=1601):
    """K -> (IK)^polar without smoothness: h = 1/a, one-sided differences at the ends, exact radial function of the polygon
    (0,Z),(x_i,z_i),(R,0), so that facets, edges and corners are kept"""
    phi = np.linspace(0, np.pi / 2, m)
    h = 1 / law.a(rho, phi)
    d = np.gradient(h, phi, edge_order=2)
    x, z = h * np.sin(phi) + d * np.cos(phi), h * np.cos(phi) - d * np.sin(phi)
    with np.errstate(divide="ignore", invalid="ignore"):
        kap = x * np.cos(phi) / (z * np.sin(phi))
    X = np.maximum.accumulate(np.concatenate([[0], np.clip(x, 0, h[-1]), [h[-1]]]))
    Z = np.minimum.accumulate(np.concatenate([[h[0]], np.clip(z, 0, h[0]), [0]]))
    X, Z = X / h[0], Z / h[0]
    be = np.arctan2(X, Z)
    keep = np.concatenate([[True], np.diff(be) > 1e-13])
    X, Z, be = X[keep], Z[keep], be[keep]

    def r(b):
        i = np.clip(np.searchsorted(be, b, side="right") - 1, 0, len(be) - 2)
        dx, dz = X[i + 1] - X[i], Z[i + 1] - Z[i]
        return (X[i + 1] * Z[i] - X[i] * Z[i + 1]) / (np.cos(b) * dx - np.sin(b) * dz)
    return phi, kap, r


if __name__ == "__main__":
    t = np.linspace(0, np.pi / 2, 1501)
    import sys, warnings
    warnings.filterwarnings("ignore")
    print("K -> Pi K (bodies of revolution): sup/inf of kappa after 1, 5, 20, 60, 120 steps")
    for n in (() if 'skip' in sys.argv else (3, 4, 5)):
        for name, (k, l) in {"near cylinder": (8, 8), "near double cone": (1.08, 1.08), "mixed": (5, 1.3), "cylinder": (None, None)}.items():
            if k is None:
                x, z = np.array([0, 1., 1.]), np.array([.8, .8, 0])
            else:
                x, z = np.sin(t) ** (2 / k), np.maximum(np.cos(t), 0) ** (2 / l)
            r = run_pi(n, x, z, 120)
            print(f"  n={n} {name:17s}", " ".join(f"{r[i - 1]:.4g}" for i in (1, 5, 20, 60, 120)))
    print("K -> (IK)^polar: sup/inf of kappa after 1, 3, 10, 30 steps")
    for p, q in [(2, 1), (3, 1), (4, 1), (2, 2), (3, 2)]:
        law = Law(p, q, 400 if q == 1 else 120, 60)
        for name, rho in [("cap body 2", cap_body(2.0)), ("|x|+|z|<=1", lambda b: 1 / (np.sin(b) + np.cos(b))), ("max(|x|,|z|)<=1", lambda b: 1 / np.maximum(np.sin(b), np.cos(b)))]:
            r = []
            for i in range(30):
                phi, kap, rho = polar_step(law, rho)
                m = (phi > .05) & (phi < np.pi / 2 - .05)
                r.append(kap[m].max() / kap[m].min())
            print(f"  ({p},{q}) {name:16s}", " ".join(f"{r[i - 1]:.5g}" for i in (1, 3, 10, 30)))
