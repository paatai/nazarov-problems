"""Curated by Paata Ivanisvili
Audit of N223, part 2, Section 6 of the report (auditor's addition): W_1 (vertical teeth) united with its mirror image W_2 (horizontal teeth).
Checked for M = (3, 40, 700), r = 1/20: for every sampled s in the projection of W_1 with |s| >= 1 the point y = s - sgn(s) has a(y) >= |s|, so that the
horizontal tooth of W_2 at height y joins the vertical tooth of W_1 at s to the square; and, for M = (3, 14) on a grid of 6000^2 points,
the share of the area of W_1 united with W_2 that lies in the component of the origin, and the same share for W_1 alone."""
import numpy as np
from scipy.ndimage import label
r = 1 / 20; v = np.linspace(-r, r, 20001); b = np.exp(-1 / np.maximum(1 - (v / r) ** 2, 1e-9)); cum = np.concatenate([[0], np.cumsum((b[1:] + b[:-1]) / 2)]); cum /= cum[-1]
mass = lambda y: np.floor(y + .5) + np.interp(y - np.floor(y + .5), v, cum, left=0.0, right=1.0); Phi = lambda u, t: mass(u) - mass(u - t)
f = lambda s: np.where(s > 0, np.exp(-1 / np.maximum(s, 1e-300)), 0.0); eta = lambda x: np.where(abs(x) <= 1, 1.0, f(2 - abs(x)) / (f(2 - abs(x)) + f(abs(x) - 1)))
gx = np.linspace(1, 2, 200001); ge = eta(gx); inv_eta = lambda c: np.interp(-c, -ge, gx)


def a(s, MS):
    c = np.ones_like(s)
    for M in MS[::-1]:
        u = (M * s) % 1; lo, hi = np.zeros_like(u), np.ones_like(u)
        for _ in range(45): mid = (lo + hi) / 2; ok = Phi(u, mid) >= c - 1e-13; hi = np.where(ok, mid, hi); lo = np.where(ok, lo, mid)
        c = hi
    e = eta(s); return np.where(c <= e, inv_eta(np.minimum(c / np.maximum(e, 1e-300), 1)), 0.0)


s = np.random.default_rng(3).uniform(1, 2, 400000); s *= np.random.default_rng(4).choice([-1, 1], len(s)); A = a(s, (3, 40, 700)); on = A > 0
print(f'teeth outside of the square: {on.sum()} sampled; joined by the horizontal tooth at y = s - sgn(s): {int((a(s[on] - np.sign(s[on]), (3, 40, 700)) >= abs(s[on]) - 1e-7).sum())}')
n = 6000; g = -2 + 4 * (np.arange(n) + .5) / n; aa = a(g, (3, 14)); W1 = abs(g)[None] < aa[:, None]
for name, W in (('W_1', W1), ('W_1 with its mirror image', W1 | W1.T)):
    lab, k = label(W); print(f'{name}: {k} components on the grid; share of the area in the component of the origin {(lab == lab[n//2, n//2]).sum() / W.sum():.5f}')
