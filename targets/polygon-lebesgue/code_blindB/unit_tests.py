"""Unit tests for polykernel.py (evidence only)."""
import numpy as np
from scipy import integrate
from polykernel import ConvexPolygon, e, analyse

phi = (1 + 5 ** 0.5) / 2
rng = np.random.default_rng(1)

# 1. edge formula for F_W vs direct quadrature (triangle W_alpha and a 2-irrational-side triangle)
tri = ConvexPolygon([(0, 0), (1, 0), (1, phi)])
a2 = 2 ** 0.5
x2 = a2 / (phi + a2)
tri2 = ConvexPolygon([(0, 0), (1, 0), (x2, phi * x2)])


def F_direct_tri(t, s, alpha):
    fr = lambda u: (e(u * t) * (e(alpha * u * s) - 1) / (2j * np.pi * s)).real
    fi = lambda u: (e(u * t) * (e(alpha * u * s) - 1) / (2j * np.pi * s)).imag
    return integrate.quad(fr, 0, 1, limit=400)[0] + 1j * integrate.quad(fi, 0, 1, limit=400)[0]


for _ in range(5):
    t, s = rng.uniform(-20, 20, 2)
    print("F tri edge vs direct:", tri.F(np.array(t), np.array(s)), F_direct_tri(t, s, phi))
# near the line t + phi s = 0
t, s = -phi * 7.3 + 1e-7, 7.3
print("near line:", tri.F(np.array(t), np.array(s)), F_direct_tri(t, s, phi))

# 2. discrete kernel by brute force at one point, lambda = 7
lam = 7
ms, n1, n2 = tri.columns(lam)
pts = [(m, n) for m, a, b in zip(ms, n1, n2) for n in range(a, b + 1)]
brute = [(m, n) for m in range(0, lam + 1) for n in range(0, int(np.floor(phi * m)) + 1)]
print("lattice sets equal:", sorted(pts) == sorted(brute), len(pts))

# 3. small-lambda run: remainder should be O(log lambda)
for lam in [8, 16]:
    out = analyse(tri, lam, over=4)
    out8 = analyse(tri, lam, over=8)
    print(lam, {k: round(v, 4) for k, v in out.items() if isinstance(v, float)})
    print(lam, "over=8:", {k: round(v, 4) for k, v in out8.items() if isinstance(v, float)})
