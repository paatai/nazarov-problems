"""Auditor 2 scratch check for Lemma 2.12 (lem:ball) of main.tex.

Four-corner set: S_j(z) = c_j + (z - c_j)/4, c_j in {1+i, -1+i, -1-i, 1-i}; delta_1 = 1.
Take v = empty word, v' = (1), p = c_1 = 1+i (the fixed point of S_1, a point of E_1).
Then a = r_{v'} delta_1 = 1/4 and b = r_v delta_1 = 1.  The proof of Lemma 2.12 claims that
A = {y in E : a <= |p-y| < b} is contained in E_v minus E_{v'} = E minus E_1.
The cylinder E_{12} = S_1 S_2 (E) lies in E_1, but every point of it is at distance in
[0.375, 0.516] from p, so E_{12} is contained in A; it has mass 1/16.
The script checks this with exact enclosing squares and with sample points.
"""
import itertools
import numpy as np

c = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j])
r = 0.25


def S(j, z):
    return c[j] + (z - c[j]) * r


# E is contained in the square [-1,1]^2; E_j is contained in S_j([-1,1]^2).
def square_image(word):
    corners = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j])
    for j in reversed(word):
        corners = S(j, corners)
    return corners


p = c[0]
a, b = r * 1.0, 1.0

# first-level separation delta_1 (between enclosing squares; E has points at the square corners)
sq = [square_image((j,)) for j in range(4)]
d1 = min(min(abs(x - y) for x in sq[i] for y in sq[k]) for i in range(4) for k in range(4) if i < k)
print(f"delta_1 (corner-to-corner distance of first-level squares) = {d1:.6f}")

q = square_image((0, 1))  # enclosing square of E_{12}
xs, ys = q.real, q.imag
xlo, xhi, ylo, yhi = xs.min(), xs.max(), ys.min(), ys.max()
# distance from p to the closest and farthest points of the square
dx_min = max(xlo - p.real, 0, p.real - xhi)
dy_min = max(ylo - p.imag, 0, p.imag - yhi)
dmin = np.hypot(dx_min, dy_min)
dmax = max(abs(z - p) for z in q)
print(f"E_12 enclosed in [{xlo},{xhi}]x[{ylo},{yhi}]; distance to p in [{dmin:.4f}, {dmax:.4f}]")
print(f"a = {a}, b = {b}: E_12 contained in the annulus a <= |p-y| < b: {a <= dmin and dmax < b}")

# sample points of E_{12} (level-8 cylinder fixed points under the prefix 12)
pts = []
for w in itertools.product(range(4), repeat=6):
    z = 0j
    for j in reversed((0, 1) + w):
        z = S(j, z)
    pts.append(z)
pts = np.array(pts)
dist = np.abs(pts - p)
print(f"sampled {len(pts)} points of E_12: min |p-y| = {dist.min():.4f}, max = {dist.max():.4f}")
print("mass of E_12 = 1/16 = 0.0625 lies in A but not in E minus E_1, so the inclusion in the proof fails.")
