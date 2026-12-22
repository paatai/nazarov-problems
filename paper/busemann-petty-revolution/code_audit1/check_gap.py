"""Lemmas 4.2, 4.3: the map K -> K' = polar of the intersection body, h_{K'} = 1/a (for a solution of (P5), K' = K up to a
dilation).  For K with sup kappa_K <= 1, not a ball: q>=2: sup kappa_{K'} < 1; q=1: kappa_{K'} <= 1-delta near the equator, and
sup kappa_{K''} < 1.  Also (4.4): a' = 2 sin cos I(sin^2), against finite differences.  Evidence only."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import gamma


def quad_beta(al, be, m):
    """nodes and weights for the Beta(al,be) law on (0,1), via b=sin^2 th"""
    t, w = leggauss(m)
    th = np.pi / 4 * (t + 1)
    d = np.sin(th) ** (2 * al - 1) * np.cos(th) ** (2 * be - 1) * w
    return np.sin(th) ** 2, d / d.sum()


class Law:
    def __init__(s, p, q, m=600, mb=200):
        n = p + q
        s.n = n
        S2, wS = quad_beta(0.5, (n - 2) / 2, m)
        if q == 1:
            B, wB = np.zeros(1), np.ones(1)
        elif p == 1:
            B, wB = np.ones(1), np.ones(1)
        else:
            B, wB = quad_beta((q - 1) / 2, (p - 1) / 2, mb)
        s.S2, s.w = np.repeat(S2, len(B)), np.repeat(wS, len(B)) * np.tile(wB, len(S2))
        s.B = np.tile(B, len(S2))

    def a(s, rho, phi):
        y = np.sin(phi)[:, None] ** 2
        tau = np.clip(s.S2 * y + (1 - s.S2) * s.B, 0, 1)
        return (rho(np.arccos(np.sqrt(tau))) ** (s.n - 1)) @ s.w


def polar_image(law, rho, m=4001):
    """returns phi grid, kappa of K' and rho of K' as an interpolated function"""
    phi = np.linspace(0, np.pi / 2, m)
    a = law.a(rho, phi)
    h = 1 / a
    # spline derivative with symmetric ends
    from scipy.interpolate import CubicSpline
    hs = CubicSpline(phi, h, bc_type=((1, 0.0), (1, 0.0)))
    d = hs(phi, 1)
    x, z = h * np.sin(phi) + d * np.cos(phi), h * np.cos(phi) - d * np.sin(phi)
    with np.errstate(divide="ignore", invalid="ignore"):
        kap = x * np.cos(phi) / (z * np.sin(phi))
    be, r = np.arctan2(np.maximum(x, 0), np.maximum(z, 0)), np.hypot(x, z)
    o = np.argsort(be, kind="stable")
    return phi, kap, (lambda t, B=be[o], Rr=r[o]: np.interp(t, B, Rr)), a


def ball_cap_ellipsoid(a, b):
    return lambda be: np.minimum(1.0, 1 / np.sqrt((np.sin(be) / a) ** 2 + (np.cos(be) / b) ** 2))


def cap_body(t):
    """conv(B u {+-t e}) : tangent cone from the axis point t; meridian line x sin c + z cos c = 1, cos c = 1/t"""
    c = np.arccos(1 / t)
    return lambda be: np.where(be < c, 1 / np.cos(be - c), 1.0)


if __name__ == "__main__":
    print("kappa' = kappa of (IK)^polar; [..] = range of phi used 0.02..pi/2-0.02")
    for (p, q) in [(2, 1), (3, 1), (4, 1), (2, 2), (3, 2), (2, 3), (4, 3)]:
        law = Law(p, q, 500 if q == 1 else 160, 100)
        for name, rho in [("B cap E(.8,1.5)", ball_cap_ellipsoid(.8, 1.5)), ("cap body t=1.3", cap_body(1.3)), ("cap body t=1.05", cap_body(1.05))]:
            phi, k1, r1, a = polar_image(law, rho, 1501)
            i = (phi > 0.02) & (phi < np.pi / 2 - 0.02)
            phi2, k2, r2, a2 = polar_image(law, r1, 1501)
            da = np.diff(a) / np.diff(np.sin(phi) ** 2)
            print(f"({p},{q}) {name:16s}: sup kappa' = {k1[i].max():.5f} (near equator, phi>1.2: {k1[i & (phi > 1.2)].max():.5f});"
                  f" sup kappa'' = {k2[i].max():.5f}; min da/d(sin^2) = {da.min():.2e}")
