# Curated by Paata Ivanisvili
"""Supplement, Corollary 5 (evidence only). By Lemma S1 a positive solution nu on analytic arcs satisfies N(x) = int Im(tau(x)/(x-y)) dnu(y) = 0 at ALL points x of every charged arc.
For a bounded piece of a curve compute  min over probability measures nu on it of max |N|  (linear program, smooth kernel). It is 0 if the piece contains p^{-1}(I). Only clearly positive values are informative: the problem is ill-posed, and for sets
with several branches the minimum can be very small without being 0 (three segments from 0 with the angles 0, 100, 240 degrees: about 4e-6, although 0 is impossible there)."""
import numpy as np
from scipy.optimize import linprog
def curve(fs, n):                          # list of (z(u), z'(u), u0, u1)
    P, T = [], []
    for f, d, a, b in fs:
        u = a + (np.arange(n) + .5) * (b - a) / n; P.append(f(u)); t = d(u); T.append(t / abs(t))
    return np.concatenate(P), np.concatenate(T)
def lp(fs, n, part=None):
    y, _ = curve(fs, n); x, t = curve(fs, n + n // 2 + 1)
    with np.errstate(all='ignore'): A = np.imag(t[:, None] / (x[:, None] - y[None, :]))
    A[abs(x[:, None] - y[None, :]) < 1e-9] = 0; N = len(y); M = len(x); one = np.ones((M, 1))
    U, b = np.block([[A, -one], [-A, -one]]), np.zeros(2 * M)
    if part is not None: U = np.vstack([U, np.r_[-part(y).astype(float), 0]]); b = np.r_[b, -.5]
    r = linprog(np.r_[np.zeros(N), 1], A_ub=U, b_ub=b, A_eq=np.r_[np.ones(N), 0][None, :], b_eq=[1], bounds=[(0, None)] * (N + 1), method='highs')
    return (r.fun if r.status == 0 else float('nan')), y
def hyp(xi, Y): return [(lambda u, s=s: s * np.cos(xi + 1j * u), lambda u, s=s: -1j * s * np.sin(xi + 1j * u), -Y, Y) for s in (1, -1)]
seg = lambda a, b: (lambda u: u + 0j, lambda u: np.ones_like(u) + 0j, a, b)
tests = [('hyperbola, angle pi/4 (rectangular; expected 0)', hyp(np.pi / 4, 1.2), None)] + [(f'hyperbola, angle {n}', hyp(x, 1.2), None) for n, x in (('pi/3', np.pi / 3), ('pi/6', np.pi / 6), ('0.7', .7), ('1.0', 1.))] + [
  ('ellipse, half axes 1.25 and 0.75', [(lambda u: 1.25 * np.cos(u) + .75j * np.sin(u), lambda u: -1.25 * np.sin(u) + .75j * np.cos(u), 0, 2 * np.pi)], None),
  ('parabola y=x^2, |x|<1.5', [(lambda u: u + 1j * u * u, lambda u: 1 + 2j * u, -1.5, 1.5)], None), ('cubic y=x^3, |x|<1.2', [(lambda u: u + 1j * u ** 3, lambda u: 1 + 3j * u * u, -1.2, 1.2)], None)]
for name, fs, part in tests: print(f"{name}: min max|N| = " + ", ".join(f"{abs(lp(fs, n, part)[0]):.5f}" for n in (30, 60, 120)), flush=True)
