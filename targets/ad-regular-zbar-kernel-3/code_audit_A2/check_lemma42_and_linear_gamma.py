# Curated by Paata Ivanisvili
# Hostile audit of constructor_A2.md, second set of checks (evidence only).
#  T5  Lemma 4.2, Step 1: |S(z) - conj z| <= C d(z) at regular points, S = conj z + u/C', on a finite generation of a
#      non-flat Cantor set (4-corner set, 4^6 equal masses); quotient |S - conj z| / d(z) at eps-regular points
#  T6  kappa(s,t) = (s-t)gamma(s+t)+t gamma(t)-s gamma(s): degree by degree, it vanishes only for gamma of degree <= 1
#  T7  the zeta-derivative behind the auditor's remark: for gamma(t) = ct the bracket e^{aC}dX_b - e^{bC}dX_a is exact
import numpy as np, sympy as sp
rng = np.random.default_rng(7)
# ---- T5
c = np.array([0, .75, .75j, .75 + .75j]); pts = np.array([0j])
for _ in range(6): pts = (pts[:, None] / 4 + c[None, :]).ravel()
pts = pts - pts.mean(); m = 1 / len(pts); h = 4. ** -6
def fields(z):
    w = z[:, None] - pts[None, :]
    return m * np.sum(1 / w, 1), -m * np.sum(1 / w ** 2, 1), m * np.sum(np.conj(w) / w ** 2, 1), np.min(np.abs(w), 1)
for lev in (1, 2, 3, 4):
    size = 4. ** -lev; base = pts[rng.integers(0, len(pts), 1500)]
    z = base + size * (rng.uniform(-1, 1, 1500) + 1j * rng.uniform(-1, 1, 1500)); C, Cp, u, d = fields(z)
    ok = (d > .25 * size) & (d < size); z, Cp, u, d = z[ok], Cp[ok], u[ok], d[ok]
    # eps-regular: no zero of C' in B(z, d/4), tested by the winding number of C' on that circle
    ang = np.exp(2j * np.pi * np.arange(48) / 48); wind = np.array([np.sum(np.angle(np.roll(v, -1) / v)) / 2 / np.pi for v in [fields(q + .25 * r * ang)[1] for q, r in zip(z, d)]])
    reg = np.abs(wind) < .5
    print('T5 scale 4^-%d: %4d points, %4d regular; |C\'| d in [%.2f, %.2f]; max |S-conj z|/d at regular points %.2f, at all points %.1f'
          % (lev, len(z), reg.sum(), (np.abs(Cp) * d)[reg].min(), (np.abs(Cp) * d)[reg].max(), (np.abs(u / Cp) / d)[reg].max(), (np.abs(u / Cp) / d).max()))
# ---- T6
s, t = sp.symbols('s t')
print('T6 kappa for gamma = t^k:', [sp.factor((s - t) * (s + t) ** k + t ** (k + 1) - s ** (k + 1)) for k in range(5)])
# ---- T7
a, b, C, g1, C1, ze, cc = sp.symbols('a b C g1 C1 zeta c')
dX = lambda r: r * sp.exp(r * C) * (g1 + cc * r + ze * C1)
print('T7 bracket identity for gamma = ct holds:', sp.simplify(sp.expand(sp.exp(a * C) * dX(b) - sp.exp(b * C) * dX(a) - (b - a) / (a + b) * dX(a + b))) == 0)
