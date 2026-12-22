# Curated by Paata Ivanisvili
"""Audit of (2.3) of constructor_A5.md for bodies that are NOT smooth (planar profile, body of revolution in R^3).

K = convex hull of the ball and two points +-lam*e on the axis ("double cap"), and its polar (ball cut by a slab).
For both the measures are explicit; mu = Lap h + 2h (with respect to the area of S^2), S_K the surface area measure.
Total masses:  mu(S) = 2*int h,  S_K(S) = surface area.  The claim used in (2.3) is
   singular part of mu >= 0   and   density of mu >= 2*(density of S_K)^(1/2) a.e.
"""
import numpy as np

N = 400001
b = np.linspace(0, np.pi / 2, N)                        # angle to the axis, upper half
db = b[1] - b[0]


def area(f):
    """2*int over the upper half sphere"""
    g = f * np.sin(b)
    return 2 * 2 * np.pi * (g[:-1] + g[1:]).sum() / 2 * db


for lam in (1.01, 1.1, 1.5):
    # hull of ball and points: h = max(1, lam cos b); normal cone at the vertex |b| < b0, cos b0 = 1/lam
    b0 = np.arccos(1 / lam)
    h = np.maximum(1, lam * np.cos(b))
    dens = np.where(b < b0, 0.0, 2.0)                   # vertex: both radii 0; ball part: both radii 1
    jump = lam * np.sin(b0)                             # jump of h' at b0 (from -lam sin b0 to 0)
    sing = 2 * 2 * np.pi * np.sin(b0) * jump
    sK = np.where(b < b0, 0.0, 1.0)
    cone = 2 * np.pi * np.sin(b0)**2 / np.cos(b0) * 0 + 2 * np.pi * np.sin(b0) * np.sqrt(lam**2 - 1)   # two cones
    print("hull, lam=%.2f: 2 int h = %.6f = density part %.6f + singular part %.6f; error %.1e; dens-2 sqrt(s) >= %.1e; S_K has a singular part of mass %.4f"
          % (lam, 2 * area(h), area(dens), sing, 2 * area(h) - area(dens) - sing, (dens - 2 * np.sqrt(sK)).min(), cone))
    # ball cut by |x3| <= 1/lam: face with normal e; h = sin b*sqrt(1-1/lam^2) + cos b/lam for b < b0, else 1
    c = 1 / lam
    r = np.sqrt(1 - c * c)
    h = np.where(b < b0, c * np.cos(b) + r * np.sin(b), 1.0)
    with np.errstate(divide="ignore"):
        dens = np.where(b < b0, r / np.sin(np.maximum(b, 1e-300)), 2.0)   # radii: 0 along the meridian (edge), r/sin b
    dens[0] = 0
    sK = np.where(b < b0, 0.0, 1.0)
    d = dens * np.sin(b)
    print("cut ball, lam=%.2f: 2 int h = %.6f, density part %.6f, no singular part of mu (atom of S_K at e: %.4f); dens-2 sqrt(s) >= %.1e"
          % (lam, 2 * area(h), 2 * 2 * np.pi * ((d[1:-1]).sum() * db + r * db / 2 + d[-1] * db / 2), np.pi * r * r, (dens[1:] - 2 * np.sqrt(sK[1:])).min()))
