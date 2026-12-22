# Curated by Paata Ivanisvili
"""Supplement, Corollary 5 (evidence only). By Lemma S1 a positive solution nu on analytic arcs satisfies N(x) = int Im(tau(x)/(x-y)) dnu(y) = 0 at ALL points x of every charged arc.
For a bounded piece of a curve compute  min over probability measures nu on it of max |N|  (linear program, smooth kernel). It is 0 if the piece contains p^{-1}(I)."""
import numpy as np
from scipy.optimize import linprog
def curve(fs, n):                          # list of (z(u), z'(u), u0, u1)
    P, T = [], []
    for f, d, a, b in fs:
        u = a + (np.arange(n) + .5) * (b - a) / n; P.append(f(u)); t = d(u); T.append(t / abs(t))
    return np.concatenate(P), np.concatenate(T)
def lp(fs, n):
    y, _ = curve(fs, n); x, t = curve(fs, n + n // 2 + 1)
    with np.errstate(all='ignore'): A = np.imag(t[:, None] / (x[:, None] - y[None, :]))
    A[~np.isfinite(A)] = 0; N = len(y); M = len(x); one = np.ones((M, 1))
    r = linprog(np.r_[np.zeros(N), 1], A_ub=np.block([[A, -one], [-A, -one]]), b_ub=np.zeros(2 * M), A_eq=np.r_[np.ones(N), 0][None, :], b_eq=[1], bounds=[(0, None)] * (N + 1), method='highs')
    return r.fun, r.x[:N], y
def hyp(xi, Y): return [(lambda u, s=s: s * np.cos(xi + 1j * u), lambda u, s=s: -1j * s * np.sin(xi + 1j * u), -Y, Y) for s in (1, -1)]
seg = lambda a, b: (lambda u: u + 0j, lambda u: np.ones_like(u) + 0j, a, b)
tests = {'hyperbola, angle pi/4 (rectangular; expected 0)': hyp(np.pi / 4, 1.2), 'hyperbola, angle pi/3': hyp(np.pi / 3, 1.2), 'hyperbola, angle pi/6': hyp(np.pi / 6, 1.2), 'hyperbola, angle 0.7': hyp(.7, 1.2), 'hyperbola, angle 1.0': hyp(1., 1.2),
  'hyperbola, angle pi/3, with the segment [-1.3,1.3] (T_3 is real there; expected 0)': hyp(np.pi / 3, 1.2) + [seg(-1.3, 1.3)], 'hyperbola, angle 1.0, with the segment [-1.3,1.3]': hyp(1., 1.2) + [seg(-1.3, 1.3)],
  'ellipse, half axes 1.25 and 0.75': [(lambda u: 1.25 * np.cos(u) + .75j * np.sin(u), lambda u: -1.25 * np.sin(u) + .75j * np.cos(u), 0, 2 * np.pi)], 'parabola y=x^2, |x|<1.5': [(lambda u: u + 1j * u * u, lambda u: 1 + 2j * u, -1.5, 1.5)],
  'cubic y=x^3, |x|<1.2': [(lambda u: u + 1j * u ** 3, lambda u: 1 + 3j * u * u, -1.2, 1.2)], 'three segments from 0 to the cube roots of 1 (p=z^3; expected 0)': [(lambda u, w=w: w * u, lambda u, w=w: w * np.ones_like(u), 0, 1) for w in np.exp(2j * np.pi * np.arange(3) / 3)],
  'three segments with angles 0, 100, 240 degrees': [(lambda u, w=w: w * u, lambda u, w=w: w * np.ones_like(u), 0, 1) for w in np.exp(1j * np.radians([0, 100, 240]))]}
for name, fs in tests.items(): print(f"{name}: min max|N| = " + ", ".join(f"{lp(fs, n)[0]:.5f}" for n in (40, 80, 160)), flush=True)
