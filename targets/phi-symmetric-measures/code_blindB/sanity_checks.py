"""Numerical sanity checks for blind_reconstruction_B.md (evidence only, not proofs).

N1  honeycomb vertex measure: H_mu(x,t) = 0 at vertices (phi-symmetry, used as given in B3 sharpness).
N2  arc length on the unit circle: H_mu(x,t)/t^3 -> (int_0^b u^2 phi(u) du) * normal, i.e. curved supports are not
    phi-symmetric (consistent with B2(a) / B4 Step 7).
N3  3-ray star with equal densities: H = 0 at the centre, H != 0 at a point of a ray (B4 Remark 1).
N4  B1 Taylor step: int z phi(|z|/t) g(x-z) dz / t^{d+2} -> -c_phi grad g(x), d = 2.
"""
import numpy as np
from scipy.integrate import quad

B = 1.8  # support end of the admissible phi below


def _f(s):
    return np.where(s > 0, np.exp(-1.0 / np.where(s > 0, s, 1.0)), 0.0)


def phi(u):
    """Admissible: smooth, non-increasing, = 1 on [0,1], = 0 on [B, inf)."""
    u = np.asarray(u, dtype=float)
    a, c = _f(B - u), _f(u - 1.0)
    out = np.where(u <= 1.0, 1.0, np.where(u >= B, 0.0, a / np.where(a + c > 0, a + c, 1.0)))
    return out


def honeycomb(radius):
    a1, a2 = np.array([np.sqrt(3), 0.0]), np.array([np.sqrt(3) / 2, 1.5])
    n = int(radius / 1.2) + 3
    i, j = np.meshgrid(np.arange(-n, n + 1), np.arange(-n, n + 1))
    lat = i.reshape(-1, 1) * a1 + j.reshape(-1, 1) * a2
    pts = np.vstack([lat, lat + np.array([0.0, 1.0])])
    return pts[np.linalg.norm(pts, axis=1) <= radius]


def H_discrete(pts, w, x, t):
    d = x - pts
    r = np.linalg.norm(d, axis=1)
    k = phi(r / t) * w
    return (d * k[:, None]).sum(axis=0), (np.abs(d).sum(axis=1) * k).sum()


def n1():
    pts = honeycomb(60.0)
    w = np.ones(len(pts))
    print("N1 honeycomb: max |H| / (sum |x-y| phi) over vertices and t")
    worst = 0.0
    for x in [np.array([0.0, 0.0]), np.array([0.0, 1.0]), np.array([np.sqrt(3), 0.0]), np.array([np.sqrt(3) / 2, -0.5])]:
        for t in [0.7, 1.3, 2.9, 6.1, 11.7]:
            H, scale = H_discrete(pts, w, x, t)
            worst = max(worst, np.linalg.norm(H) / scale)
    print("   worst relative |H| = %.2e" % worst)
    # not symmetric about a vertex: 2*0 - (0,1) = (0,-1) is not a vertex
    print("   (0,-1) is a vertex?", bool(np.any(np.linalg.norm(pts - np.array([0.0, -1.0]), axis=1) < 1e-9)))


def n2():
    mom = quad(lambda u: u * u * float(phi(u)), 0, B, limit=200)[0]
    print("N2 circle: H_1/t^3 vs int u^2 phi = %.6f ; H_2 should be 0" % mom)
    for t in [0.2, 0.1, 0.05, 0.025]:
        th_max = 2 * np.arcsin(min(1.0, B * t / 2))
        h1 = quad(lambda th: (1 - np.cos(th)) * float(phi(2 * np.sin(abs(th) / 2) / t)), -th_max, th_max, limit=400)[0]
        h2 = quad(lambda th: (-np.sin(th)) * float(phi(2 * np.sin(abs(th) / 2) / t)), -th_max, th_max, limit=400)[0]
        print("   t=%.3f  H_1/t^3 = %.6f   H_2/t^3 = %.1e" % (t, h1 / t ** 3, h2 / t ** 3))


def ray_H(x, e, t, length=1e3):
    """H at x of H^1 restricted to the ray {s e : 0 < s < length}."""
    proj = x @ e
    lo, hi = 0.0, length
    def comp(k):
        return quad(lambda s: (x - s * e)[k] * float(phi(np.linalg.norm(x - s * e) / t)), max(lo, proj - B * t - 1),
                    min(hi, proj + B * t + 1), limit=400, points=[min(max(proj, lo), hi)])[0]
    return np.array([comp(0), comp(1)])


def n3():
    dirs = [np.array([np.cos(a), np.sin(a)]) for a in (np.pi / 2, 7 * np.pi / 6, 11 * np.pi / 6)]
    print("N3 3-ray star (equal densities)")
    for x, t in [(np.array([0.0, 0.0]), 1.0), (np.array([0.0, 0.0]), 4.0), (np.array([0.0, 2.0]), 3.0), (np.array([0.0, 2.0]), 0.5)]:
        H = sum(ray_H(x, e, t) for e in dirs)
        print("   x=%s t=%.1f  H = (%.3e, %.3e)" % (x, t, H[0], H[1]))


def n4():
    g = lambda x1, x2: 1 + 0.3 * x1 + 0.1 * x2 ** 2 + 0.05 * np.sin(x1 * x2)
    x = np.array([0.4, 0.7])
    grad = np.array([0.3 + 0.05 * x[1] * np.cos(x[0] * x[1]), 0.2 * x[1] + 0.05 * x[0] * np.cos(x[0] * x[1])])
    c_phi = np.pi * quad(lambda r: r ** 3 * float(phi(r)), 0, B, limit=200)[0]
    print("N4 B1 Taylor step: target -c_phi*grad g = %s" % (-c_phi * grad))
    rg, rw = np.polynomial.legendre.leggauss(80)
    th = np.linspace(0, 2 * np.pi, 256, endpoint=False)
    for t in [0.2, 0.1, 0.05]:
        r = 0.5 * B * t * (rg + 1)
        wr = 0.5 * B * t * rw
        R, TH = np.meshgrid(r, th, indexing="ij")
        Z1, Z2 = R * np.cos(TH), R * np.sin(TH)
        val = phi(R / t) * g(x[0] - Z1, x[1] - Z2) * R
        I1 = (wr[:, None] * Z1 * val).sum() * (2 * np.pi / len(th))
        I2 = (wr[:, None] * Z2 * val).sum() * (2 * np.pi / len(th))
        print("   t=%.3f  (K_t*g)/t^4 = (%.6f, %.6f)" % (t, I1 / t ** 4, I2 / t ** 4))


if __name__ == "__main__":
    n1(); n2(); n3(); n4()
